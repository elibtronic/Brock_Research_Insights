import streamlit as st
import plotly.express as px
import requests
import pandas as pd
from urllib.parse import urlparse

@st.cache_data(ttl=3600, show_spinner="Please wait, downloadin data...", show_time=True)
def get_data():
	return pd.read_csv("https://docs.google.com/spreadsheets/d/e/2PACX-1vQzygCvwtLMntovyqRVjgZUmRPrl4Buo8j9x2j9XecRrSGM7erBu3003UfZenbdwkOjEPgeozJ7ZRbf/pub?output=csv")


def page_intro():
	st.markdown("# Research Insights")
	st.write("_Last updated: November 26, 2026._")
	st.write(
	"""
	
	This site shares some interesting details about the publication output of Brock University as well as describes the importance of Open Access publication and what Brock Library is doing to increase the reach of journal articles published by Brock scholars. 
	
	_Please use the menu on the left to navigate._
	
	""")
	
	with st.expander("More information about how we build this"):
		st.write("""
		The data used is collected and analyzed by the Research Lifecycle Department in the Library. It is source primarily from [OpenAlex](https://openalex.org/) and yearly information is presented by acadmic year, IE. July 1, to June 30. Further, it only show journal articles published by Brock affiliated authors.
	
		""")
	
		st.download_button(
		label = "Download Data",
		data = df.to_csv().encode("utf-8"),
		file_name = "brock_research_insights",
		mime = "text/csv",
		icon = ":material/download:"
		)

	st.write("""
	
	_Have any questions:question: Contact Tim [:mailbox:](https://researchguides.library.brocku.ca/prf.php?id=2bbc13f2-7cd6-11ed-8528-0266e2e2286e)._

	""")

def page_total():
	st.markdown("## Total Publications")
	
	st.write("""
	The total number of journal articles published by Brock Researchers is shown here. This is presented for the academic year, and only for journal articles that have a DOI.
	
	You can see that in 2026 the proportion of _open access_ articles has grown by quite a bit.
	""")
	fig_total = px.bar(df, 
				 x="year",
				 y=["total_pubs_closed","total_pubs_oa"],
				 labels = {
				 	"year" : "Year",
				 	"value" : "Number of Publications"
				 },
				 title = "Total Publications",
				 text_auto=True,
				 )
	st.plotly_chart(fig_total)

	
def page_apc():
	st.markdown("## Article Processing Charges")

	st.write("""
	
	Article Processing Charges (APC) are fees that you pay to make your work _open access_. As you can see from these charts, these cost quite a bit.
	
	""")

	fig_apc_total = px.bar(df,\
					x="year",
					y="apc_total",
					labels = {
				 	"year" : "Year",
				 	"apc_total" : "Total $ spent on APCS (in millions)"
				 	},
				 title = "Total APC Spend",
				 text_auto = True,
				 )
					
	st.plotly_chart(fig_apc_total)


	fig_apc_avg = px.bar(df,\
					x="year",
					y="apc_avg",
					labels = {
				 	"year" : "Year",
				 	"apc_avg" : "Average $ for APC",
				 	},
				 title = "APC per year",
				 text_auto = True,
				 )
					
	st.plotly_chart(fig_apc_avg)
	
	
	st.write("""
	### APC Support?
	The Library now has an app that will help you determine if your publication is eligible for a discount to these fees, or to have them waived entirely. You can search both by publisher and journal title.
	
	[APC Discount Finder](https://brock-apc-info.streamlit.app/)
	
	""")



def page_green_pathways():
	st.markdown("## Green Open Access Pathways")
	
	st.write("""
	
	Often when you publish an article there is a way to create an _open access_ version of your publication **without paying a fee**! We can this a **Green Open Access** pathway. The only catch is that you might need to share the _Preprint_ or _Postprint_ version of your paper to accomplish this. Please consult the [Check My Paper](page_check_doi) page to see the exact Open Access status of an article and to connect through to our Green Open Access service. 
	
	Every year during _Open Access Week_ we ask Brock researchers to consider submitting a Green Open Access version of their paper. We only ask in cases were this can be done for free, and for when the Brock reseacher is the primarly author. This charts shows how many emails we sent for each year and how many submissions we received within one month of that ask.
	
	
	""")
					
					
	fig_green_subs = px.bar(df,\
					x="year",
					y=["green_emails_sent","green_one_month_submissions"],
					labels = {
				 	"year" : "Year",
				 	},
				 title = "Open Access asked and Submitted",
				 text_auto = True,
				 )
					
	st.plotly_chart(fig_green_subs)		
					

def page_sosp():
	
	st.write(
	"""
	For further breakdown by year please see our _State of Scholarly Publishing_ Reports.
	- [2025](https://elibtronic.github.io/2025_state_of_scholarly_communication/)
	- [2026](https://elibtronic.github.io/2026_state_of_scholarly_communication/)
	
	""")

	
	
def page_reading_list():
	st.write("""
	
	Looking at research metrics requires some nuance. There is no clear consensus on what measures to pay attention to, or which ones provide an honest assement of research output. Lots has been said on these topics. Please consult the following readings to explore these discussions:
		
	""")
	
	st.markdown("""
	
	|   | 
	|---|
	|Cantrell MH, Caldwell R, Mezick JA, Estill M, Collister LB (2026) “The system is obviously bonkers”: The APC Trap and the bind of scholarly publishing across four research intensive institutions in the U.S.. _PLOS ONE_ 21(7): e0351430. [https://doi.org/10.1371/journal.pone.0351430](https://doi.org/10.1371/journal.pone.0351430)    |
	|Ribaric, T. & Moorhead, E. (2026). Constructing a (Meaningful) Scholarly Publishing Narrative: Bootstrapping Green Open Access Submissions for Open Access Week. _Journal of Librarianship and Scholarly Communication_, 14(1), eP21406. https://doi.org/10.31274/jlsc.21406    |
	|Gingras, Y. (2016). Bibliometrics and research evaluation : uses and abuses. The MIT Press. [Catalogue Link](https://ocul-bu.primo.exlibrisgroup.com/permalink/01OCUL_BU/1355ikl/alma991009282093205152) |
	
	""")

def page_check_doi():
	
	st.write("""
	### What is the status of my paper?
	
	Making journal article publications Open Access is critical for accessibility as well as increating the reach of your work. This lookup app will provide you with some information about any journal article DOI you provide it. It will be able to tell you if an Open Access version of the paper exists, funder details, APCs associated with the journal, and provide you with a link to our _Green Open Access_ service if there is no Open Access version found. This lookup is particularly useful if you need to determine if your paper meets Tri-Council Open Access requirements.
	
	Please see our [Getting Your Research Out](https://researchguides.library.brocku.ca/getting-your-research-out) guide for more details.
	
	""")
	#10.1016/j.ijme.2017.01.003
	doi_in = st.text_input("📄 DOI", "10.1016/j.ijme.2017.01.003")
	if st.button("Look Up",type="primary"):		
		st.write("#### Retrieving info for: "+doi_in+" ...")
		try:
			#need to trim doi if it comes in with https, to get the link to Green OA to work
			if doi_in.startswith("https:") or doi_in.startswith("http:"):
				doi_c = doi_in.split("/")
				doi_c = "/".join(doi_c[3:])
			else:
				doi_c  = doi_in
			
			
			#Log it!
			form_data = {
				"entry.2014634859": doi_in,
			}
			log = requests.post("https://docs.google.com/forms/d/e/1FAIpQLSfxdcJbmDk-p3jL3W1BYLMijDWNSBkZXQ-cjqC9N3BFj6BlMg/formResponse",data=form_data)
			
			res = requests.get("https://api.openalex.org/works/"+doi_in)
			dj = res.json()
			
			if dj.get("title"):
				st.write("... entitled: " + dj["title"]+".")
			
			if dj["primary_location"]["source"].get("display_name"):
				st.write("... published in: " + dj["primary_location"]["source"]["display_name"])
			
			if dj.get("publication_date"):
				st.write("... from: " + dj["publication_date"]+".")
			
			if dj.get('funders'):
				for funder in dj['funders']:
					st.write("... funded by: " + funder['display_name']+".")
			
			if dj.get('apc_list'):
				if dj['apc_list'].get('value_usd'):
					st.write("... this journal typically has an APC of: " + str(dj['apc_list']['value_usd'])+ " USD.")
			
			
			st.write("### Here is what I can tell you... ")
			
			if dj.get("primary_location"):
				if dj["primary_location"].get("is_oa") == False:
					st.write("⛔ The publisher version: "+dj["primary_location"].get("landing_page_url")+" of this work does not appear to be **Open Access**")
			
			if dj.get("best_oa_location"):
				if dj["best_oa_location"].get("is_oa"):
					if dj["best_oa_location"]["is_oa"] == True:
						st.write("✅ Good new. There is an **Open Acess** version of this paper: "+dj["best_oa_location"].get("landing_page_url"))
			else:
				st.write("⛔ This _no_ **Open Access** version of this paper! You might be able to make this create an Open Access version of this work using our [Green Open Access Service](https://researchguides.library.brocku.ca/getting-your-research-out/green-open-access/?doi="+doi_c+")")						
		except:
			st.write("☠ Sorry, could not retrieve information for this item ☠")
		
		#st.write(dj)
	


	
		
df = get_data()

st.image("images/logo.png")
pg = st.navigation([
	st.Page(page_intro, title="Brock Research Insights"),
	st.Page(page_check_doi, title="Check My Paper", icon="📄"),
	st.Page(page_total,title="Total Publications",icon="📘"),
	st.Page(page_apc,title="Article Processing Charges",icon="💲"),
	st.Page(page_green_pathways,title="Green Pathways", icon="📗"),
	st.Page(page_sosp,title="State of Scholarly Publishing", icon="📙"),
	st.Page(page_reading_list, title="Reading List", icon="📑")
])

pg.run()

