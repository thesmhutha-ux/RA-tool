from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
wb=Workbook()
def sheet(ws,head,rows,widths):
    ws.append(head); [ws.append(r) for r in rows]
    line=Side(style='thin',color='D0D0D0')
    for r in ws.iter_rows():
        for c in r:
            h=c.row==1
            c.font=Font(name='Arial',size=10,bold=h,color='FFFFFF' if h else '161616')
            c.alignment=Alignment(wrap_text=True,vertical='top'); c.border=Border(left=line,right=line,top=line,bottom=line)
            if h: c.fill=PatternFill('solid',fgColor='161616')
    for i,w in enumerate(widths): ws.column_dimensions[chr(65+i)].width=w
    ws.freeze_panes='C2'; ws.auto_filter.ref=ws.dimensions
    ws.page_setup.orientation='landscape'; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToHeight=0; ws.print_title_rows='1:1'

AM,RV,AP,VW,SA='Asset Manager','Reviewer','Approver','Viewer','Super Admin'
p=wb.active; p.title='User Personas'
sheet(p,['Persona','Role','Who they are','Goals','Main tasks','Pain points','What the UI must do','Success looks like'],[
['Priya Nair',AM,'Looks after the OT asset inventory of one or more sites. Uses the tool most days.','Keep asset data correct and get reports approved without rework.','Manage assets; answer assessment questions; generate reports; fix rejected reports; check zones and conduits.','Large asset lists; long question sets; unclear reason for rejection.','Save drafts, show progress, put reviewer comments next to the item.','Report approved on the first submission.'],
['Rohan Mehta',RV,'Security specialist who checks the report before it goes to approval. Uses it a few times a week.','Catch wrong or weak findings early.','Agree or disagree with asset errors; comment; send or schedule to approver; reject.','Hard to see what changed between versions; repeated reading.','Show errors in one table with evidence and version history.','Every disagreement has a clear comment.'],
['Meera Kulkarni',AP,'Accountable manager who signs off. Little time, occasional user.','Decide quickly and be able to justify the decision later.','Accept or decline each item; approve or reject the report.','Too much detail; unsure what is still undecided.','Show only what needs a decision, with a pending count.','Decision made in one visit with an audit trail.'],
['Kiran Shah',VW,'Stakeholder such as an auditor or plant lead. Read only.','Find the latest approved record and understand risk.','View reports and approved records; view zones and conduits.','Not sure which version is current; technical wording.','Label the current version; use plain language; hide edit actions.','Finds the right record without asking anyone.'],
['Ananya Rao',SA,'Administers users and roles.','Give each person the right access and no more.','Create roles; assign roles; set permissions.','Mistakes in access are hard to notice.','Confirm changes and show who can do what.','No access-related support requests.']],
[18,15,30,28,34,28,32,26])

U=[('UC-01',AM,'Generate an assessment report','Signed in; site data exists','Choose site, building or zone > set reviewer and approver > save draft or send','Report created as Draft or sent onward','High'),
('UC-02',AM,'Answer assessment questions','A report scope is selected','Answer Yes or No per domain > give a reason for each No > submit','Answers saved and submitted for review','High'),
('UC-03',AM,'Edit or delete a draft','Report is a Draft','Open draft > edit or delete','Draft updated or removed','Medium'),
('UC-04',AM,'Rework a rejected report','Report is Rejected','Read comments > fix > regenerate or resubmit','New version sent for review','High'),
('UC-05',RV,'Review a report','Report is Pending Review','Agree or disagree with each error > comment > send, schedule or reject','Report moves to approver or back to Asset Manager','High'),
('UC-06',AP,'Approve or reject a report','Report is Pending Approval','Accept or decline each item > approve or reject','Report recorded as Approved or Rejected','High'),
('UC-07',VW,'View reports and records','Has view access','Open Reports or Approved Records > open a version','Read-only report shown','Medium'),
('UC-08',AM,'View zones and conduits','Assets are mapped','Pick site > zoom and pan > select zone or conduit','Mapping and issues understood; nothing changed','Medium'),
('UC-09',AM,'Export data','Has Export permission','Choose data > export','File downloaded','Low'),
('UC-10',SA,'Manage roles and access','Signed in as Super Admin','Create role > set permissions > assign to user','New access applied','High')]
u=wb.create_sheet('Use Cases')
sheet(u,['ID','Persona (role)','Use case','Precondition','Main steps','Expected result','Priority','Error cases'],
 [list(x)+[f"=COUNTIFS('Error Management'!$B:$B,A{i+2})"] for i,x in enumerate(U)],[9,16,30,26,48,32,10,12])

IN,PR='In prototype','Proposed'
E=[('UC-01','No scope chosen','Generate without a site, building or zone','Select a reporting scope first','Highlight the scope field and keep other entries','Medium',IN),
('UC-01','Same report generated twice','Double click on Generate','Generating report…','Disable the button until finished','Medium',PR),
('UC-02','Unanswered questions','Submit with blanks','Answer all … (count shown)','Jump to the first blank question','High',IN),
('UC-02','No answer without reason','Submit a No with no comment','Add a reason for each No answer','Focus the empty comment box','High',IN),
('UC-02','Browser storage full','Save fails on this device','Local storage full. Export a backup.','Offer the export action in the message','High',IN),
('UC-02','Connection lost while saving','Network drops (live product)','Not saved. We will retry when you reconnect.','Keep answers on screen and retry','High',PR),
('UC-03','Wrong role edits a draft','Non Asset Manager tries to edit','Only the Asset Manager can edit a draft','Hide the action for other roles','Medium',IN),
('UC-03','Draft deleted by mistake','Delete clicked','Draft deleted. Undo?','Confirm first or allow undo','Medium',PR),
('UC-04','Regenerating a report that was not rejected','Action used on another status','Only rejected reports can be regenerated','Show the action only when rejected','Low',IN),
('UC-05','Disagreement without comment','Send with an empty comment','Add a comment for each disagreement','Focus the missing comment','High',IN),
('UC-05','Items still undecided','Send before all are marked','Agree or disagree with every asset error first','Show pending count and jump to next','High',IN),
('UC-05','Schedule time in the past','Past date and time picked','Choose a date and time in the future','Keep the dialog open','Low',IN),
('UC-06','Decline or reject without comment','Comment left empty','A comment is required to decline / reject','Focus the comment box','High',IN),
('UC-06','Approve with items pending','Approve before all are accepted','Accept every asset error first','Explain what blocks approval','High',IN),
('UC-06','Report changed while open','Another user updates it (live product)','This report has a newer version. Reload to continue.','Block the decision until reloaded','High',PR),
('UC-07','No access to the page','Role opens a restricted page','Access denied for …','Say who can grant access','Medium',IN),
('UC-07','Nothing to show','No reports yet','No reports yet. Approved reports appear here.','Empty state with next step','Low',PR),
('UC-08','Asset search has no match','Unknown name or ID','No mapped asset on this site matches "…"','Keep the text so it can be corrected','Low',IN),
('UC-08','Mapping data is stale or missing','Developer feed fails (live product)','Mapping last updated [time]. Refresh failed.','Show last good data with its time','High',PR),
('UC-09','No export permission','Export clicked','Export permission required','Disable the button with a reason','Low',IN),
('UC-09','Nothing to export','Empty result set','Nothing to export','Suggest clearing filters','Low',IN),
('UC-10','Duplicate role name','Existing name entered','Enter a unique role name','Keep the form and focus the name','Medium',IN),
('UC-10','Unauthorised role assignment','Non admin assigns a role','Only Super Admin or authorized administrators can assign roles','Hide the control from others','High',IN),
('UC-10','Session expired','Signed out after inactivity (live product)','Your session ended. Sign in again.','Return to the same page after sign-in','Medium',PR)]
e=wb.create_sheet('Error Management')
sheet(e,['Error ID','Use case ID','Error scenario','Trigger','Message to user','Recovery / UI behaviour','Severity','Source'],
 [[f'ER-{i+1:02d}',*x] for i,x in enumerate(E)],[10,12,34,34,44,40,10,14])
for r in e.iter_rows(min_row=2):
    r[6].fill=PatternFill('solid',fgColor={'High':'FDE0E0','Medium':'FFF0D6','Low':'EAF5EA'}[r[6].value])
for col,opts in (('G','High,Medium,Low'),('H','In prototype,Proposed')):
    d=DataValidation(type='list',formula1=f'"{opts}"'); e.add_data_validation(d); d.add(f'{col}2:{col}200')

s=wb.create_sheet('Summary')
R="'Error Management'!"
sheet(s,['Severity','In prototype','Proposed','Total'],
 [[v]+[f'=COUNTIFS({R}$G:$G,$A{i},{R}$H:$H,{c}$1)' for c in 'BC']+[f'=B{i}+C{i}'] for i,v in enumerate(['High','Medium','Low'],2)]+[['Total','=SUM(B2:B4)','=SUM(C2:C4)','=SUM(D2:D4)']],[16,16,14,10])
s.auto_filter.ref=None
for i,t in enumerate(['Personas are draft assumptions based on the prototype roles. Validate them with user interviews.','"In prototype" = the check exists in the current HTML (message may be shortened). Recovery text is the recommended behaviour.','"Proposed" = suggested message and behaviour, not built yet.'],7):
    c=s.cell(i,1,t); c.font=Font(name='Arial',size=10,italic=True)
wb.save('OT_Personas_UseCases_Errors.xlsx')
