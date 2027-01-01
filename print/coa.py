from openpyxl import Workbook
from openpyxl.drawing.image import Image as XI
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from PIL import Image
im=Image.open('logo.png'); im=im.crop(im.getbbox()); im.save('logo_c.png')
wb=Workbook(); ws=wb.active; ws.title="CoA"
sp=wb.create_sheet("Specs")
sp.append(["Grade","Ca(OH)2 min %","Moisture max %","Acid insoluble max %","Passing 200 mesh min %"])
for r in [(92,92,0.8,1.06,98.5),(90,90,1.0,3,98),(85,85,1.5,5,95),(80,80,2.0,8,90)]: sp.append(r)
sp.column_dimensions['A'].width=10
for c in "BCDE": sp.column_dimensions[c].width=22
sp.sheet_state="hidden"
NAVY="13202E"; RED="B5271F"; GREY="4A5562"; LINE=Side(style="thin",color="BCC2CA")
B=Border(top=LINE,bottom=LINE,left=LINE,right=LINE)
for c,w in zip("ABCDEF",[30,16,18,16,14,4]): ws.column_dimensions[c].width=w
ws.sheet_view.showGridLines=False
lg=XI('logo_c.png'); r=lg.height/lg.width; lg.width=220; lg.height=int(220*r); ws.add_image(lg,"A1")
ws["E1"]="+91 98927 27068"; ws["E2"]="akshaykhadav123@gmail.com"; ws["E3"]="calvaralabs.com"
for a in ("E1","E2","E3"): ws[a].alignment=Alignment(horizontal="right"); ws[a].font=Font(name="Calibri",size=9,color=GREY)
ws.row_dimensions[1].height=18
ws["A6"]="CERTIFICATE OF ANALYSIS"; ws["A6"].font=Font(name="Calibri",size=18,bold=True,color=NAVY)
ws["A7"]="Hydrated lime, calcium hydroxide Ca(OH)₂ · CAS 1305-62-0 · HSN 2522"; ws["A7"].font=Font(name="Calibri",size=10,color=GREY)
info=[("Grade","90"),("Lot / batch no.","CLM/HL/"),("Date of manufacture",None),("Date of testing",None),("Customer",None),("Invoice no. and date",None),("Quantity","" ),("Packing","25 kg bags")]
row=9
for k,v in info:
    ws.cell(row,1,k).font=Font(name="Calibri",size=10,bold=True,color=NAVY)
    c=ws.cell(row,2,v); ws.merge_cells(start_row=row,start_column=2,end_row=row,end_column=5)
    c.font=Font(name="Calibri",size=11); c.border=Border(bottom=LINE)
    row+=1
ws["B9"].value=90; ws["B9"].alignment=Alignment(horizontal="left")
dv=DataValidation(type="list",formula1='"92,90,85,80"',allow_blank=False); ws.add_data_validation(dv); dv.add("B9")
for a in ("B11","B12"): ws[a].number_format="dd-mmm-yyyy"
row+=1; hdr=row
for i,t in enumerate(["Parameter","Method","Specification","Result","Status"],1):
    c=ws.cell(row,i,t); c.font=Font(name="Calibri",size=10,bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor=NAVY); c.alignment=Alignment(horizontal="center" if i>1 else "left",vertical="center"); c.border=B
ws.row_dimensions[row].height=20
params=[("Available lime, Ca(OH)₂ %","IS 1514","≥",2,"min"),("Moisture %","IS 1514","≤",3,"max"),("Acid insoluble %","IS 1514","≤",4,"max"),("Passing 200 mesh (75 µm) %","IS 1514","≥",5,"min")]
for name,meth,sym,col,kind in params:
    row+=1
    ws.cell(row,1,name); ws.cell(row,2,meth)
    look=f'INDEX(Specs!${"ABCDE"[col-1]}$2:${"ABCDE"[col-1]}$5,MATCH($B$9,Specs!$A$2:$A$5,0))'
    ws.cell(row,3,f'="{sym} "&{look}')
    res=ws.cell(row,4); res.number_format="0.00"; res.fill=PatternFill("solid",fgColor="FFF8E1")
    op=">=" if kind=="min" else "<="
    ws.cell(row,5,f'=IF(D{row}="","",IF(D{row}{op}{look},"Pass","Fail"))')
    for i in range(1,6):
        c=ws.cell(row,i); c.border=B; c.font=Font(name="Calibri",size=11,bold=(i==5)); c.alignment=Alignment(horizontal="left" if i==1 else "center",vertical="center")
    ws.row_dimensions[row].height=22
last=row
ws.conditional_formatting.add(f"E{hdr+1}:E{last}",FormulaRule(formula=[f'E{hdr+1}="Pass"'],font=Font(color="1E7E4A",bold=True)))
ws.conditional_formatting.add(f"E{hdr+1}:E{last}",FormulaRule(formula=[f'E{hdr+1}="Fail"'],font=Font(color=RED,bold=True),fill=PatternFill("solid",fgColor="FBE9E7")))
row+=2
ws.cell(row,1,"Conclusion").font=Font(name="Calibri",size=10,bold=True,color=NAVY)
ws.cell(row,2,f'=IF(COUNTA(D{hdr+1}:D{last})<{len(params)},"Enter all results",IF(COUNTIF(E{hdr+1}:E{last},"Fail")=0,"The lot conforms to the specification of grade "&B9&".","The lot does NOT conform to grade "&B9&"."))')
ws.merge_cells(start_row=row,start_column=2,end_row=row,end_column=5); ws.cell(row,2).font=Font(name="Calibri",size=11,bold=True)
row+=4
ws.cell(row,1,"Tested by"); ws.cell(row,4,"Approved by")
for c in (1,4): ws.cell(row,c).font=Font(name="Calibri",size=10,color=GREY); ws.cell(row-1,c).border=Border(bottom=Side(style="thin",color=NAVY))
ws.cell(row-1,2).border=Border(bottom=Side(style="thin",color=NAVY)); ws.cell(row-1,5).border=Border(bottom=Side(style="thin",color=NAVY))
row+=1; ws.cell(row,4,"Akshay Khadav, IIT Bombay").font=Font(name="Calibri",size=9,color=GREY); ws.merge_cells(start_row=row,start_column=4,end_row=row,end_column=5)
row+=2
foot=["Calvara Labs & Minerals · Works: Ransigaon, Tehsil Bilara, District Jodhpur, Rajasthan",
      "Office: 54 Patrakar Colony, Section 7 Extension, New Power House Road, Jodhpur, Rajasthan 342003 · GSTIN 08ETMPK7731R1ZN",
      "Results relate only to the lot sampled. Store dry and covered. Safety Data Sheet available on request."]
for t in foot:
    ws.cell(row,1,t).font=Font(name="Calibri",size=8,color=GREY); row+=1
ws.print_area=f"A1:E{row}"; ws.page_setup.paperSize=9; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=1
ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_margins.left=ws.page_margins.right=0.6
ws.print_options.horizontalCentered=True
wb.save("out/Calvara-CoA-Template-Hydrated-Lime.xlsx")
