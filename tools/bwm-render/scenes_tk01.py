# Trail Kit 01 Build With Me: shot list (times from the Descript SRT of the locked narration)
M = 'file:///home/claude/kit01/handoff/media/'
END = 545.84

def scr(n): return f'TK01_scr_{n}.png'
def pg(n): return f'TK01_page_{n}.png'

# Kit page crops are fractions of the page: (x, y, w, h)
SHOTS = []
def add(t, layout, **kw): SHOTS.append(dict(t=t, layout=layout, **kw))

# S01
add(0.0, 'intro', scene='S01')
# S02-S04
add(7.68, 'guide', scene='S02', penny='Penny_Scene01_MeetMe_1200.jpg',
    heading="Your team's email, already on the record",
    text='Emails and meetings land on the right Contact, Lead and Account.')
add(26.2, 'side', scene='S03', eyebrow='THE GOAL', heading="Where we're headed",
    text="A test email and a calendar event on a Contact's activity timeline.",
    img=scr('test4c_header_only_email'), crop=(0, 0, 760, 745))
add(32.25, 'guide', scene='S04', penny='Penny_Pointing_Right_1024.png',
    heading='Plan it · Build it<br>Test it · Prove it', text='Proof you can show an employer.')
# S05
add(40.0, 'kit', scene='S05', section='Before you start', label='Kit page 2', title='Have five things ready',
    page=pg('BeforeYouStart'), crop=(0.05, 0.50, 0.63, 0.33))
add(74.3, 'kit', scene='S05b', section='Before you start', label='Kit page 2', title='Plan on two days',
    page=pg('BeforeYouStart'), crop=(0.68, 0.55, 0.26, 0.16))
# S06
add(79.92, 'beat', scene='S06', n=2, title='Plan', line="Decide what it should do and who it's for.",
    penny='Penny_Scene02_NextStep_1200.jpg')
# S07-S10
add(87.6, 'kit', scene='S07', section='Plan', label='Kit page 4', title='What should sync?',
    page=pg('PrepareSyncWho'), crop=(0.05, 0.37, 0.62, 0.25))
add(104.55, 'kit', scene='S07b', section='Plan', label='Kit page 4', title='Who should it cover?',
    page=pg('PrepareSyncWho'), crop=(0.05, 0.62, 0.62, 0.28))
add(108.0, 'kit', scene='S08', section='Plan', label='Kit page 5', title='Who can see captured email',
    page=pg('PrepareSharing'), crop=(0.05, 0.35, 0.62, 0.18))
add(123.5, 'kit', scene='S09', section='Plan', label='Kit page 6', title='What success looks like',
    page=pg('PrepareSuccess'), crop=(0.05, 0.52, 0.62, 0.30))
add(131.04, 'kit', scene='S10', section='Prepare', label='Kit page 7', title='Load your practice data',
    page=pg('PrepareTestData'), crop=(0.05, 0.21, 0.62, 0.165))
# S11-S14 test data steps
TD = 'Test data'
add(148.7, 'step', scene='S11', badge='Step 3', title='Launch the Data Import Wizard', prog=(TD, 3, 6), img=scr('data3_wizard_launch'), crop=(0, 0, 760, 812))
add(153.8, 'step', scene='S12', badge='Step 4', title='Accounts and Contacts › Add new and update', prog=(TD, 4, 6), img=scr('data4a_accounts_contacts'))
add(156.8, 'step', scene='S12b', badge='Step 4', title='Accounts and Contacts › Add new and update', prog=(TD, 4, 6), img=scr('data4b_field_mapping'))
add(160.65, 'step', scene='S12c', badge='Step 4', title='Accounts and Contacts › Add new and update', prog=(TD, 4, 6), img=scr('data4c_review_start'))
add(162.75, 'side', scene='S13', eyebrow='STEP 4', heading='You should see',
    text="Six contacts. The Account job shows 1 failed record: Casey's blank account name. That's expected.",
    img=scr('data4d_bulk_jobs'))
add(168.0, 'side', scene='S13b', eyebrow='STEP 4', heading='You should see',
    text="Six contacts. The Account job shows 1 failed record: Casey's blank account name. That's expected.",
    img=scr('data5_contacts_list'))
add(181.7, 'step', scene='S14', badge='Step 6', title='Create your test user', prog=(TD, 6, 6), img=scr('data6a_users'))
add(187.6, 'step', scene='S14b', badge='Step 6', title='Create your test user', prog=(TD, 6, 6), img=scr('data6b_license_profile'))
add(191.1, 'step', scene='S14c', badge='Step 6', title='Create your test user', prog=(TD, 6, 6), img=scr('data6c_uncheck_password'))
add(196.85, 'step', scene='S14d', badge='Step 6', title='Create your test user', prog=(TD, 6, 6), img=scr('data6d_user_saved'))
# S15
add(198.72, 'beat', scene='S15', n=3, title='Build', line='One step at a time. Check each one.',
    penny='Penny_Scene03_TryTogether_1200.jpg')
# S16-S29 build steps
B = 'Build'
add(206.08, 'step', scene='S16', badge='Step 1', title='Open Einstein Activity Capture settings', prog=(B, 1, 16), img=scr('step01_quick_find'))
add(216.2, 'step', scene='S16b', badge='Step 1', title='Open Einstein Activity Capture settings', prog=(B, 1, 16), img=scr('step01_welcome'))
add(219.55, 'step', scene='S17', badge='Steps 2–3', title='Get Started, then accept the terms', prog=(B, 3, 16), img=scr('step02_terms'))
add(221.25, 'step', scene='S17b', badge='Steps 2–3', title='Get Started, then accept the terms', prog=(B, 3, 16), img=scr('step03_authorized'))
add(226.25, 'step', scene='S18', badge='Steps 4–5', title='Pick your email service, then User Level', prog=(B, 5, 16), img=scr('step04_select_service'))
add(236.7, 'step', scene='S18b', badge='Steps 4–5', title='Pick your email service, then User Level', prog=(B, 5, 16), img=scr('step05_user_level'))
add(243.76, 'step', scene='S19', badge='Step 6', title='Name your configuration', prog=(B, 6, 16), img=scr('step06_name_config'))
add(254.7, 'step', scene='S19b', badge='Step 6', title='Name your configuration', prog=(B, 6, 16), img=scr('step06_review_sync'))
add(266.9, 'step', scene='S20', badge='Step 7', title='Choose what syncs', prog=(B, 7, 16), img=scr('step07_sync_settings'))
add(272.7, 'step', scene='S21', badge='Step 8', title='Advanced Settings', prog=(B, 8, 16), img=scr('step08_advanced'))
add(279.9, 'step', scene='S21b', badge='Step 8', title='Advanced Settings', prog=(B, 8, 16), img=scr('step08_header_only'))
add(289.7, 'step', scene='S22', badge='Step 9', title='Choose who it covers', prog=(B, 9, 16), img=scr('step09_profiles'))
add(293.95, 'step', scene='S22b', badge='Step 9', title='Choose who it covers', prog=(B, 9, 16), img=scr('step09_selected'))
add(297.65, 'step', scene='S23', badge='Steps 10–11', title='Leave addresses out, then Finish', prog=(B, 11, 16), img=scr('step10_exclude'))
add(302.7, 'step', scene='S23b', badge='Steps 10–11', title='Leave addresses out, then Finish', prog=(B, 11, 16), img=scr('step10_ready_to_launch'))
add(306.35, 'step', scene='S23c', badge='Steps 10–11', title='Leave addresses out, then Finish', prog=(B, 11, 16), img=scr('step11_settings_page'))
add(307.84, 'guide', scene='S24', penny='Penny_Pointing_Right_1024.png', heading='Each person needs',
    bullets=['A verified email', 'The permission set', 'A place in a configuration'])
add(314.85, 'step', scene='S25', badge='Step 12', title='Check your email is verified', prog=(B, 12, 16), img=scr('step12_user'))
add(318.15, 'step', scene='S25b', badge='Step 12', title='Check your email is verified', prog=(B, 12, 16), img=scr('step12_verified'))
add(322.25, 'step', scene='S26', badge='Step 13', title='Assign the permission set', prog=(B, 13, 16), img=scr('step13_permission_sets'))
add(329.0, 'step', scene='S26b', badge='Step 13', title='Assign the permission set', prog=(B, 13, 16), img=scr('step13_add_assignment'))
add(336.5, 'step', scene='S26c', badge='Step 13', title='Assign the permission set', prog=(B, 13, 16), img=scr('step13_assigned'))
add(339.6, 'step', scene='S27', badge='Step 14', title='Open Email and Calendar Accounts', prog=(B, 14, 16), img=scr('step14_quick_find_connected'))
add(342.8, 'step', scene='S27b', badge='Step 14', title='Open Email and Calendar Accounts', prog=(B, 14, 16), img=scr('step14_smarter_email'))
add(347.1, 'step', scene='S28', badge='Step 15', title='Read and accept the sharing terms', prog=(B, 15, 16),
    clip='TK01_clip_step15-16a_connect_terms.mp4')
add(356.2, 'step', scene='S29', badge='Step 16', title='Connect your account', prog=(B, 16, 16),
    clip='TK01_clip_step15-16b_connect_google.mp4')
# S30-S31
add(367.68, 'classic', scene='S30', title='End of day one', text='Leave the first sync running. Test tomorrow.')
add(375.52, 'beat', scene='S31', n=4, title='Test', line='A test meant to fail tells you just as much.',
    penny='Penny_Scene05_CompareReveal_1200.jpg')
# S32-S40
V = 'Verify'
add(382.4, 'kit', scene='S32', section='Verify', label='Kit page 12', title='Run your test script',
    page=pg('VerifyTest'), crop=(0.05, 0.31, 0.62, 0.38))
add(391.1, 'side', scene='S33', eyebrow='TEST 1', heading='You should see',
    text="The email on the Contact's timeline. Ours took about 7 minutes.", img=scr('test1_email_on_timeline'))
add(400.0, 'side', scene='S34', eyebrow='TEST 2', heading='You should see',
    text='The meeting on the related record.', img=scr('test2_meeting_on_timeline'))
add(405.1, 'step', scene='S35', badge='Test 3', title="Your test user isn't covered", prog=(V, 3, 7), img=scr('test3_user_health'))
add(411.5, 'step', scene='S36', badge='Test 4', title='Turn on Login Access Policies', prog=(V, 4, 7), img=scr('test4a_login_access_policies'))
T4 = 'If they can open the Contact, they can open the email. With Header Only, no subject or body.'
add(422.6, 'side', scene='S37', eyebrow='TEST 4', heading='You should see', text=T4, img=scr('test4b_login_button'))
add(425.7, 'side', scene='S37b', eyebrow='TEST 4', heading='You should see', text=T4,
    img=scr('test4c_header_only_email'), crop=(0, 0, 760, 745))
add(441.9, 'side', scene='S38', eyebrow='TESTS 5–6', heading='You should see',
    text='Nothing saved for an address that matches no one, or one you left out.', img=scr('test6_casey_not_captured'))
add(449.65, 'step', scene='S39', badge='Test 7', title='Check data storage again', prog=(V, 7, 7), img=scr('test7_storage'))
add(453.3, 'guide', scene='S40', penny='Penny_Scene05_CompareReveal_1200.jpg',
    heading="A fail isn't a problem", text='It tells you what to fix.')
# S41-S44
add(456.8, 'beat', scene='S41', n=5, title='When it breaks', line='What changed since it last worked?',
    penny='Penny_Scene06_PauseTryAgain_1200.jpg')
add(463.12, 'classic', scene='S42', title='“Can’t connect a new account”',
    text="The permission set isn't enough. Add the person or their profile in Configurations.")
add(476.95, 'side', scene='S43', eyebrow='WHEN IT GOES WRONG', heading='Two records, one address',
    text='Riley and Morgan share an address. Ours attached to only one.', img=scr('riley_timeline'))
add(486.4, 'kit', scene='S44', section='When it goes wrong', label='Kit page 13', title='More fixes',
    page=pg('VerifyWrong'), crop=(0.06, 0.14, 0.60, 0.40))
# S45-S46
add(494.32, 'beat', scene='S45', n=6, title='Prove it', line='People remember the decision, not the button.',
    penny='Penny_Scene04_TeachItBack_1200.jpg')
add(502.0, 'kit', scene='S46', section='Prove it', label='Kit page 15', title='Five things to collect',
    page=pg('VerifyProve'), crop=(0.06, 0.23, 0.58, 0.14))
add(523.3, 'kit', scene='S46b', section='Prove it', label='Kit page 15', title='Watch the 90-second version',
    page=pg('VerifyProve'), crop=(0.49, 0.79, 0.17, 0.14))
# S47-S49
add(527.68, 'beat', scene='S47', n=7, title='Milestone', line='You planned it, built it and proved it.',
    penny='Penny_Scene08_Milestone_1200.jpg')
add(535.04, 'kit', scene='S48', section='Go live', label='Kit page 16', title='Go-live checklist',
    page=pg('GoLive'), crop=(0.05, 0.20, 0.62, 0.45))
add(540.4, 'outro', scene='S49')

for i, s in enumerate(SHOTS):
    s['dur'] = round((SHOTS[i + 1]['t'] if i + 1 < len(SHOTS) else END) - s['t'], 3)
