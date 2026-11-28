library(ggplot2)
args<-commandArgs(trailingOnly=FALSE); fa<-sub("^--file=","",args[grep("^--file=",args)])
root<-if(length(fa)) dirname(dirname(normalizePath(fa))) else getwd()
d<-read.csv(file.path(root,"data","cbp_2018_2023_annual_payroll_selected_states.csv"),colClasses=c(STATE="character"))
ord<-c("Delaware","District of Columbia","Maryland","Pennsylvania","Virginia")
stopifnot(setequal(d$NAME,ord),nrow(d)==5)
long<-rbind(data.frame(NAME=d$NAME,YEAR=2018,PAYROLL_B=d$PAYANN_2018/1e6),data.frame(NAME=d$NAME,YEAR=2023,PAYROLL_B=d$PAYANN_2023/1e6))
chg<-setNames((d$PAYANN_2023-d$PAYANN_2018)/1e6,d$NAME); long$NAME<-factor(long$NAME,levels=ord)
labs<-setNames(sprintf("%s (+$%.1fB)",ord,chg[ord]),ord)
cols<-c("Delaware"="#1f77b4","District of Columbia"="#ff7f0e","Maryland"="#2ca02c","Pennsylvania"="#d62728","Virginia"="#9467bd")
p<-ggplot(long,aes(YEAR,PAYROLL_B,group=NAME,color=NAME))+geom_line(linewidth=.9)+geom_point(size=3.2)+
 scale_color_manual(values=cols,breaks=ord,labels=labs,name=NULL)+
 scale_x_continuous(breaks=c(2018,2023),labels=c("2018","2023"),limits=c(2017.75,2023.25))+
 scale_y_continuous(limits=c(0,400),breaks=seq(0,400,50),expand=expansion(mult=c(0,.02)))+
 labs(title="Annual Payroll by Selected Geography, 2018–2023",subtitle="County Business Patterns • Total for all sectors • Nominal dollars",x=NULL,y="Annual payroll ($ billions, nominal)",caption="Source: U.S. Census Bureau, County Business Patterns (CBP), 2018 and 2023.\nNote: Annual payroll is shown in nominal dollars; values are not adjusted for inflation.")+
 theme_minimal(base_size=13)+theme(plot.title=element_text(size=18,face="bold"),plot.subtitle=element_text(size=14),axis.title.y=element_text(size=14),panel.grid.major.x=element_blank(),panel.grid.minor=element_blank(),panel.grid.major.y=element_line(color="grey85",linewidth=.4),legend.position="right",legend.text=element_text(size=11),plot.caption=element_text(hjust=0,size=9.5,margin=margin(t=18)),plot.margin=margin(15,20,15,15))
out<-file.path(root,"results","charts","CBP_SlopeDiagram_2018_2023_AnnualPayroll_R.png"); dir.create(dirname(out),recursive=TRUE,showWarnings=FALSE)
ggsave(out,p,width=12.8,height=7.2,dpi=200); cat("Saved:",out,"\n")
