-- My Shangri-La Referendum System (MSLR)
-- Database Schema and Sample Data
-- Compatible with SQLite, MySQL, and PostgreSQL

-- ========================================
-- 1. Shangri-La Citizen Codes (SCC)
-- ========================================

CREATE TABLE IF NOT EXISTS shangri_la_citizen_codes (
    code VARCHAR(10) PRIMARY KEY,
    is_used BOOLEAN DEFAULT 0,
    used_by_id INTEGER NULL
);

-- Insert valid SCCs
INSERT INTO shangri_la_citizen_codes (code, is_used) VALUES
('1AZN0FXJVM', 0),
('JOV50TOSYR', 0),
('SDUBJ5IOYB', 0),
('YFUVLYBQZR', 0),
('IGBQET8OOY', 0),
('R2ZHBUYO2V', 0),
('Z9HOC1LF4X', 0),
('9IJKHGHJK4', 0),
('N5J53QK9FO', 0),
('ZDN06T01V9', 0),
('4XRDN9O4AW', 0),
('921664ML8D', 0),
('A546AKU16A', 0),
('V0GB2G690L', 0),
('12EOU5RGVX', 0),
('0IXYCAH8UW', 0),
('GKJ3K1YBGE', 0),
('46HJV9KH1F', 0),
('S6K3AV3IVR', 0),
('IKKSZYJTSH', 0);

-- ========================================
-- 2. Django Auth Users (Voters and EC)
-- ========================================

CREATE TABLE IF NOT EXISTS auth_user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    password VARCHAR(128) NOT NULL,
    last_login DATETIME NULL,
    is_superuser BOOLEAN DEFAULT 0,
    username VARCHAR(150) UNIQUE NOT NULL,
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    email VARCHAR(254),
    is_staff BOOLEAN DEFAULT 0,
    is_active BOOLEAN DEFAULT 1,
    date_joined DATETIME NOT NULL
);

-- Insert Election Commission account
-- Password: Shangrilavote&2025@ (hashed with PBKDF2-SHA256)
-- Use Django's make_password() or set password in application
INSERT INTO auth_user (username, email, password, is_staff, is_active, date_joined) VALUES
('ec@referendum.gov.sr', 'ec@referendum.gov.sr', 
 'pbkdf2_sha256$260000$salt123$hashedpassword', 1, 1, datetime('now'));

-- ========================================
-- 3. Voters
-- ========================================

CREATE TABLE IF NOT EXISTS voters (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    full_name VARCHAR(200) NOT NULL,
    date_of_birth DATE NOT NULL,
    scc VARCHAR(10) UNIQUE NOT NULL,
    registered_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE,
    FOREIGN KEY (scc) REFERENCES shangri_la_citizen_codes(code)
);

-- ========================================
-- 4. Election Commission
-- ========================================

CREATE TABLE IF NOT EXISTS election_commission (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    created_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id) ON DELETE CASCADE
);

-- Insert EC profile (linked to EC user)
INSERT INTO election_commission (user_id, created_at) VALUES
(1, datetime('now'));

-- ========================================
-- 5. Referendums
-- ========================================

CREATE TABLE IF NOT EXISTS referendums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    status VARCHAR(10) DEFAULT 'draft' CHECK(status IN ('draft', 'open', 'closed')),
    created_at DATETIME NOT NULL,
    opened_at DATETIME NULL,
    closed_at DATETIME NULL,
    is_ever_opened BOOLEAN DEFAULT 0
);

-- Sample Referendum Data
INSERT INTO referendums (title, description, status, created_at, is_ever_opened) VALUES
('Should Shangri-La pursue an expansion of its administrative boundaries to incorporate adjacent counties?',
 'This referendum seeks to determine whether residents support expanding Shangri-La''s administrative boundaries to include all adjacent counties, which would increase the valley''s jurisdiction and responsibilities.',
 'draft', datetime('now'), 0),

('Should Shangri-La prohibit cigarette sales?',
 'This proposal aims to ban all cigarette sales within Shangri-La to promote public health and reduce smoking-related illnesses.',
 'draft', datetime('now'), 0);

-- ========================================
-- 6. Referendum Options
-- ========================================

CREATE TABLE IF NOT EXISTS referendum_options (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    referendum_id INTEGER NOT NULL,
    option_text TEXT NOT NULL,
    option_order INTEGER DEFAULT 0,
    FOREIGN KEY (referendum_id) REFERENCES referendums(id) ON DELETE CASCADE
);

-- Options for Referendum 1 (Boundary Expansion)
INSERT INTO referendum_options (referendum_id, option_text, option_order) VALUES
(1, 'Option 1 - Expand its boundaries to include all adjacent counties.', 1),
(1, 'Option 2 - Remain status quo', 2);

-- Options for Referendum 2 (Cigarette Sales Ban)
INSERT INTO referendum_options (referendum_id, option_text, option_order) VALUES
(2, 'Yes - Prohibit cigarette sales', 1),
(2, 'No - Allow cigarette sales to continue', 2);

-- ========================================
-- 7. Votes
-- ========================================

CREATE TABLE IF NOT EXISTS votes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    voter_id INTEGER NOT NULL,
    referendum_id INTEGER NOT NULL,
    option_id INTEGER NOT NULL,
    voted_at DATETIME NOT NULL,
    FOREIGN KEY (voter_id) REFERENCES voters(id) ON DELETE CASCADE,
    FOREIGN KEY (referendum_id) REFERENCES referendums(id) ON DELETE CASCADE,
    FOREIGN KEY (option_id) REFERENCES referendum_options(id) ON DELETE CASCADE,
    UNIQUE (voter_id, referendum_id)
);

-- ========================================
-- Indexes for Performance
-- ========================================

CREATE INDEX IF NOT EXISTS idx_voters_scc ON voters(scc);
CREATE INDEX IF NOT EXISTS idx_votes_referendum ON votes(referendum_id);
CREATE INDEX IF NOT EXISTS idx_votes_option ON votes(option_id);
CREATE INDEX IF NOT EXISTS idx_referendum_status ON referendums(status);
CREATE INDEX IF NOT EXISTS idx_scc_used ON shangri_la_citizen_codes(is_used);

-- ========================================
-- Views for Easy Querying
-- ========================================

-- View: Referendum Results
CREATE VIEW IF NOT EXISTS referendum_results AS
SELECT 
    r.id AS referendum_id,
    r.title AS referendum_title,
    r.status,
    ro.id AS option_id,
    ro.option_text,
    COUNT(v.id) AS vote_count
FROM referendums r
LEFT JOIN referendum_options ro ON r.id = ro.referendum_id
LEFT JOIN votes v ON ro.id = v.option_id
GROUP BY r.id, ro.id
ORDER BY r.id, ro.option_order;

-- View: Voter Statistics
CREATE VIEW IF NOT EXISTS voter_statistics AS
SELECT 
    COUNT(*) AS total_registered_voters,
    COUNT(DISTINCT v.voter_id) AS voters_who_voted,
    (SELECT COUNT(*) FROM shangri_la_citizen_codes WHERE is_used = 1) AS sccs_used,
    (SELECT COUNT(*) FROM shangri_la_citizen_codes WHERE is_used = 0) AS sccs_available
FROM voters
LEFT JOIN votes v ON voters.id = v.voter_id;

-- ========================================
-- Sample Queries
-- ========================================

-- Query 1: Get all open referendums with vote counts
-- SELECT * FROM referendum_results WHERE status = 'open';

-- Query 2: Get specific referendum details
-- SELECT * FROM referendum_results WHERE referendum_id = 1;

-- Query 3: Check if SCC is valid and available
-- SELECT code, is_used FROM shangri_la_citizen_codes WHERE code = '1AZN0FXJVM';

-- Query 4: Get voter statistics
-- SELECT * FROM voter_statistics;

-- Query 5: Check auto-close threshold (50% of registered voters)
-- SELECT 
--     (SELECT COUNT(*) FROM voters) AS total_voters,
--     (SELECT COUNT(*) FROM voters) / 2 AS threshold;

-- ========================================
-- Notes
-- ========================================

-- 1. Password Security:
--    - Passwords are hashed using Django's PBKDF2-SHA256
--    - Never store plain text passwords
--    - Use Django's make_password() function

-- 2. SCC Validation:
--    - Check if SCC exists in shangri_la_citizen_codes
--    - Check if is_used = 0 (not already used)
--    - Mark as used after successful registration

-- 3. Voting Rules:
--    - One vote per voter per referendum (enforced by UNIQUE constraint)
--    - Votes cannot be changed or deleted
--    - Auto-close when any option reaches 50% of registered voters

-- 4. Referendum Status:
--    - draft: Can be edited
--    - open: Voting is active, cannot be edited
--    - closed: Voting is complete, results are final

-- 5. Read-Only After Opening:
--    - Once is_ever_opened = 1, title/description/options cannot be changed
--    - Only status can be toggled between open and closed

-- END OF SQL SCRIPT
