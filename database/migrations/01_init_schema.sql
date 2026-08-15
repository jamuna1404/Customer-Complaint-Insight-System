-- Database Migration: 01_init_schema.sql
-- Description: Creates core entities, relationships, indexes, enables RLS, establishes granular RLS policies, and grants privileges.
-- Target: Supabase PostgreSQL (v15+)

-- Table 1: business_units
CREATE TABLE IF NOT EXISTS business_units (
    business_unit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'Active',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Table 2: complaints
CREATE TABLE IF NOT EXISTS complaints (
    complaint_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    business_unit_id UUID NOT NULL REFERENCES business_units(business_unit_id) ON DELETE RESTRICT,
    complaint_source VARCHAR(50) NOT NULL,
    title VARCHAR(255) NOT NULL,
    complaint_text TEXT NOT NULL,
    complaint_date TIMESTAMP WITH TIME ZONE NOT NULL,
    complaint_channel VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100),
    status VARCHAR(50) NOT NULL DEFAULT 'Open',
    sentiment VARCHAR(50),
    category VARCHAR(100),
    priority VARCHAR(50),
    keywords TEXT,
    language VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Table 3: analysis_sessions
CREATE TABLE IF NOT EXISTS analysis_sessions (
    analysis_session_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    business_unit_id UUID NOT NULL REFERENCES business_units(business_unit_id) ON DELETE CASCADE,
    analysis_name VARCHAR(255) NOT NULL,
    analysis_period_start DATE NOT NULL,
    analysis_period_end DATE NOT NULL,
    total_complaints INTEGER NOT NULL DEFAULT 0,
    processed_complaints INTEGER NOT NULL DEFAULT 0,
    processing_status VARCHAR(50) NOT NULL DEFAULT 'Running',
    processing_time DOUBLE PRECISION,
    overall_sentiment VARCHAR(50),
    complaint_growth_rate DECIMAL(5, 2),
    top_categories JSONB,
    top_keywords JSONB,
    trend_summary TEXT,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Table 4: analysis_complaints
CREATE TABLE IF NOT EXISTS analysis_complaints (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    analysis_session_id UUID NOT NULL REFERENCES analysis_sessions(analysis_session_id) ON DELETE CASCADE,
    complaint_id UUID NOT NULL REFERENCES complaints(complaint_id) ON DELETE CASCADE,
    CONSTRAINT unique_session_complaint UNIQUE (analysis_session_id, complaint_id)
);

-- Table 5: ai_insights
CREATE TABLE IF NOT EXISTS ai_insights (
    insight_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    analysis_session_id UUID NOT NULL REFERENCES analysis_sessions(analysis_session_id) ON DELETE CASCADE,
    executive_summary TEXT,
    root_cause TEXT,
    business_risk TEXT,
    recommendation TEXT,
    confidence_score DECIMAL(3, 2),
    model_name VARCHAR(100),
    generated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_session_insight UNIQUE (analysis_session_id)
);

-- Table 6: reports
CREATE TABLE IF NOT EXISTS reports (
    report_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    analysis_session_id UUID NOT NULL REFERENCES analysis_sessions(analysis_session_id) ON DELETE CASCADE,
    report_name VARCHAR(255) NOT NULL,
    report_type VARCHAR(50) NOT NULL,
    storage_path TEXT NOT NULL,
    generated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Table 7: notifications
CREATE TABLE IF NOT EXISTS notifications (
    notification_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    analysis_session_id UUID NOT NULL REFERENCES analysis_sessions(analysis_session_id) ON DELETE CASCADE,
    notification_type VARCHAR(100) NOT NULL,
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    priority VARCHAR(50) NOT NULL DEFAULT 'Medium',
    is_read BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_complaints_business_unit_id ON complaints(business_unit_id);
CREATE INDEX IF NOT EXISTS idx_complaints_complaint_date ON complaints(complaint_date);
CREATE INDEX IF NOT EXISTS idx_analysis_sessions_business_unit_id ON analysis_sessions(business_unit_id);
CREATE INDEX IF NOT EXISTS idx_analysis_complaints_session_id ON analysis_complaints(analysis_session_id);
CREATE INDEX IF NOT EXISTS idx_analysis_complaints_complaint_id ON analysis_complaints(complaint_id);
CREATE INDEX IF NOT EXISTS idx_reports_session_id ON reports(analysis_session_id);
CREATE INDEX IF NOT EXISTS idx_notifications_session_id ON notifications(analysis_session_id);
CREATE INDEX IF NOT EXISTS idx_notifications_is_read ON notifications(is_read);

-- Enable Row Level Security (RLS) on all tables
ALTER TABLE business_units ENABLE ROW LEVEL SECURITY;
ALTER TABLE complaints ENABLE ROW LEVEL SECURITY;
ALTER TABLE analysis_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE analysis_complaints ENABLE ROW LEVEL SECURITY;
ALTER TABLE ai_insights ENABLE ROW LEVEL SECURITY;
ALTER TABLE reports ENABLE ROW LEVEL SECURITY;
ALTER TABLE notifications ENABLE ROW LEVEL SECURITY;

-- Drop existing policies if any to ensure clean script re-runability
DROP POLICY IF EXISTS "Allow authenticated SELECT on business_units" ON business_units;
DROP POLICY IF EXISTS "Allow authenticated INSERT on business_units" ON business_units;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on business_units" ON business_units;
DROP POLICY IF EXISTS "Allow authenticated DELETE on business_units" ON business_units;

DROP POLICY IF EXISTS "Allow authenticated SELECT on complaints" ON complaints;
DROP POLICY IF EXISTS "Allow authenticated INSERT on complaints" ON complaints;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on complaints" ON complaints;
DROP POLICY IF EXISTS "Allow authenticated DELETE on complaints" ON complaints;

DROP POLICY IF EXISTS "Allow authenticated SELECT on analysis_sessions" ON analysis_sessions;
DROP POLICY IF EXISTS "Allow authenticated INSERT on analysis_sessions" ON analysis_sessions;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on analysis_sessions" ON analysis_sessions;
DROP POLICY IF EXISTS "Allow authenticated DELETE on analysis_sessions" ON analysis_sessions;

DROP POLICY IF EXISTS "Allow authenticated SELECT on analysis_complaints" ON analysis_complaints;
DROP POLICY IF EXISTS "Allow authenticated INSERT on analysis_complaints" ON analysis_complaints;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on analysis_complaints" ON analysis_complaints;
DROP POLICY IF EXISTS "Allow authenticated DELETE on analysis_complaints" ON analysis_complaints;

DROP POLICY IF EXISTS "Allow authenticated SELECT on ai_insights" ON ai_insights;
DROP POLICY IF EXISTS "Allow authenticated INSERT on ai_insights" ON ai_insights;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on ai_insights" ON ai_insights;
DROP POLICY IF EXISTS "Allow authenticated DELETE on ai_insights" ON ai_insights;

DROP POLICY IF EXISTS "Allow authenticated SELECT on reports" ON reports;
DROP POLICY IF EXISTS "Allow authenticated INSERT on reports" ON reports;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on reports" ON reports;
DROP POLICY IF EXISTS "Allow authenticated DELETE on reports" ON reports;

DROP POLICY IF EXISTS "Allow authenticated SELECT on notifications" ON notifications;
DROP POLICY IF EXISTS "Allow authenticated INSERT on notifications" ON notifications;
DROP POLICY IF EXISTS "Allow authenticated UPDATE on notifications" ON notifications;
DROP POLICY IF EXISTS "Allow authenticated DELETE on notifications" ON notifications;

-- RLS Policies for business_units
CREATE POLICY "Allow authenticated SELECT on business_units" ON business_units FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on business_units" ON business_units FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on business_units" ON business_units FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on business_units" ON business_units FOR DELETE TO authenticated USING (true);

-- RLS Policies for complaints
CREATE POLICY "Allow authenticated SELECT on complaints" ON complaints FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on complaints" ON complaints FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on complaints" ON complaints FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on complaints" ON complaints FOR DELETE TO authenticated USING (true);

-- RLS Policies for analysis_sessions
CREATE POLICY "Allow authenticated SELECT on analysis_sessions" ON analysis_sessions FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on analysis_sessions" ON analysis_sessions FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on analysis_sessions" ON analysis_sessions FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on analysis_sessions" ON analysis_sessions FOR DELETE TO authenticated USING (true);

-- RLS Policies for analysis_complaints
CREATE POLICY "Allow authenticated SELECT on analysis_complaints" ON analysis_complaints FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on analysis_complaints" ON analysis_complaints FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on analysis_complaints" ON analysis_complaints FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on analysis_complaints" ON analysis_complaints FOR DELETE TO authenticated USING (true);

-- RLS Policies for ai_insights
CREATE POLICY "Allow authenticated SELECT on ai_insights" ON ai_insights FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on ai_insights" ON ai_insights FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on ai_insights" ON ai_insights FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on ai_insights" ON ai_insights FOR DELETE TO authenticated USING (true);

-- RLS Policies for reports
CREATE POLICY "Allow authenticated SELECT on reports" ON reports FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on reports" ON reports FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on reports" ON reports FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on reports" ON reports FOR DELETE TO authenticated USING (true);

-- RLS Policies for notifications
CREATE POLICY "Allow authenticated SELECT on notifications" ON notifications FOR SELECT TO authenticated USING (true);
CREATE POLICY "Allow authenticated INSERT on notifications" ON notifications FOR INSERT TO authenticated WITH CHECK (true);
CREATE POLICY "Allow authenticated UPDATE on notifications" ON notifications FOR UPDATE TO authenticated USING (true) WITH CHECK (true);
CREATE POLICY "Allow authenticated DELETE on notifications" ON notifications FOR DELETE TO authenticated USING (true);

-- Explicit privileges for authenticated users on all tables
GRANT ALL ON TABLE business_units TO authenticated;
GRANT ALL ON TABLE complaints TO authenticated;
GRANT ALL ON TABLE analysis_sessions TO authenticated;
GRANT ALL ON TABLE analysis_complaints TO authenticated;
GRANT ALL ON TABLE ai_insights TO authenticated;
GRANT ALL ON TABLE reports TO authenticated;
GRANT ALL ON TABLE notifications TO authenticated;
