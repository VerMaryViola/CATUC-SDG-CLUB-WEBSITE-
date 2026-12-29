-- The 17 SDG Goals
INSERT INTO sdg_goals VALUES (1, 'No Poverty', 'End Poverty');
INSERT INTO sdg_goals VALUES (2, 'Zero Hunger', 'End Hunger');
INSERT INTO sdg_goals VALUES (3, 'Good Health and Wellbeing', 'Improve Wealth');
INSERT INTO sdg_goals VALUES (4, 'Quality Education', 'Improve access to Education');
INSERT INTO sdg_goals VALUES (5, 'Gender Equality', 'Promote Equal Rights');
INSERT INTO sdg_goals VALUES (6, 'Clean Water and Sanitation', 'Improve access to clean water');
INSERT INTO sdg_goals VALUES (7, 'Affordable and Clean Energy', 'Promote Clean Energy');
INSERT INTO sdg_goals VALUES (8, 'Decent Work and Economic Growth', 'Support Decent Jobs');
INSERT INTO sdg_goals VALUES (9, 'Industry, Innovation and Infastructure', 'Support Innovation');
INSERT INTO sdg_goals VALUES (10, 'Reduced Inequalities','Reduce Inequality');
INSERT INTO sdg_goals VALUES (11, 'Sustianable cities and communities', 'Improve communities');
INSERT INTO sdg_goals VALUES (12, 'Responsible consumption and production', 'Reduce waste');
INSERT INTO sdg_goals VALUES (13, 'Climate Action', 'Act on Climate Change');
INSERT INTO sdg_goals VALUES (14, 'Life Below Water','Protect Oceans');
INSERT INTO sdg_goals VALUES (15, 'Life on Land', 'Protect Land Ecosystems');
INSERT INTO sdg_goals VALUES (16, 'Peace, Justice and Strong Institutions', 'Improve Peace and Justice');
INSERT INTO sdg_goals VALUES (17, 'Partnership for the goals', 'Encourage cooperation');

INSERT INTO projects (project_id, title, description)
VALUES (1, 'Campus Garden', 'Students plan to grow plants on campus');

INSERT INTO projects (project_id, title, description)
VALUES (2, 'SDG Awareness', 'Students talk about SDGs');

INSERT INTO projects (project_id, title, description)
VALUES (3, 'Campus Clean-up', 'Students plan to clean up shared spaces');

INSERT INTO project_goals VALUES (1, 2);
INSERT INTO project_goals VALUES (1, 15);
INSERT INTO project_goals VALUES (2, 4);
INSERT INTO project_goals VALUES (3, 12);


INSERT INTO activities (activity_id, project_id, title, description)
VALUES (1,1, 'Garden Planning', 'Discuss where to plant');

INSERT INTO activities (activity_id, project_id, title, description)
VALUES (2,2, 'SDG Talk', 'Introduce the 17 Goals');

INSERT INTO activities (activity_id, project_id, title, description)
VALUES (3,3, 'Clean-up Planing', 'Plan for clean-up day');
