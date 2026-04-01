from collections import defaultdict

import pandas as pd
import requests

cord_list = ['4005759838', '4005007245', '3995468821', '3997873639', '3997362708', '3994276557', '3985987467', '4007801761',
        '3999682288', '4005872437', '4001643626', '3943827846', '3931156184',
        '4003925242', '3994493753', '3994282164', '3998223244', '3992308209', '3983507169', '4000731821', '3997743407',
        '4006200033', '3999295820', '3996430521', '3987035485', '4003299046',
        '3968550642', '3930113493', '3993287982', '3995604304', '4003603971', '3998013331', '4003604676', '3987952704',
        '3983563904', '3992888596', '3980180947', '4001884452',
        '3984092264', '3996316609', '4004315640', '3986411270', '3989054975', '4000150756', '3992412932', '4000993233',
        '3982416593', '4001504807', '3998067908', '3984895771', '3989127799',
        '4005788319', '4004917578', '4004746017', '3984400931', '3989354261', '3976013984', '4004535391', '3996345619',
        '3967428518', '4000046702', '3992861600', '3989052248', '4006072776',
        '3998445713', '3981869248', '4006412933', '3996396856', '3994824058', '3989124754', '3984412739', '4006060455',
        '4000683484', '3981479038', '4003684249', '4000695738', '3995363003', '2431', '3994289613', '4004901690',
        '3999670578', '3998041140', '4002677241', '4000622031', '4005823625', '4004348250', '3994842124', '3984420143',
        '3982494740', '4005383781',
        '4006410202', '3998448765', '3986862893', '4007350192', '3999424828', '3999916042', '4007567055', '3994291424',
        '3998223785', '4004312331', '3984418270', '3996966118', '4001852598',
        '4005036133', '3970519064', '4004912790', '3991268682', '3936587434', '3996489872', '4004749044', '3997068828',
        '4005853317', '4001213253']

cookies = {
    'bcookie': '"v=2&4ec4f6d8-1e39-4dfc-8cb6-d3a2e4e95c07"',
    'li_sugr': 'f4acab7b-479c-4789-aa30-9a2db212bf1f',
    'bscookie': '"v=1&20230419022659451e5cfe-83d7-4a29-8704-ce561b5fcbd7AQH-AAdJLvRmjCbXV4bZ9NOoyyj0nk8I"',
    'li_theme': 'light',
    'li_theme_set': 'app',
    'li_rm': 'AQH2t1Ei4Mz5YQAAAYoGOApNU3j9esFkn5jfUYNfy3YBZwSsj3q-IMMZxmxsDe4jOB00zdNV9pFdURxgks93PI4gbpmASOF0EHCNpSU_MMKLTFvVnYGQTIhR',
    '__ssid': 'e68db17f-4703-45d2-bb5d-3c5d625e2d25',
    'aam_uuid': '51087699299418305282339932681577524550',
    's_fid': '5F311225E15CB3C1-2C8D88AE66C29009',
    'timezone': 'Asia/Calcutta',
    'gpv_pn': 'developer.linkedin.com%2Fproduct-catalog%2Ftalent',
    's_tp': '1422',
    's_ips': '1419',
    's_tslv': '1715509781876',
    'mbox': 'PC#e24471b953864a299ac30e6566e28a0a.41_0#1731061782|session#92005b426eb64d069c0183abfc930bab#1715511642',
    '_guid': '6545c051-e0ed-419f-b41c-298d72dbf6ec',
    'visit': 'v=1&M',
    '_gcl_au': '1.1.1743883539.1718730029',
    'g_state': '{"i_l":0}',
    'liap': 'true',
    'JSESSIONID': '"ajax:4362338482484834421"',
    'li_at': 'AQEDAT23fLcCIS17AAABkIbISHUAAAGRjG8YIU0AYGYVLfule0ZF7woiX8iaxho3V4W3_QLp3DfWsiK3-N8iUTMW7WuCddFNh_CJFpj17bJ0GWc82dbpfayu18LPHWXPoa8VgBq4092OjCS1ceU3IW--',
    'AnalyticsSyncHistory': 'AQIHBCZyL65U_wAAAZFuBcOpNLcHZgrRVdAvSPjTajbgOHuxmHe5WQyuVkzOnnvqnp6k5PUKE1HpvS5PoBzNhQ',
    'lms_ads': 'AQFHW4meIm9G4gAAAZFuBcUC_PN37CaLrBbxxH9pGUe7dHS7y44RlzFkvaOEmD0MQ0hQg5Uqjf31lAla3iMRr7hLdcRDNgS6',
    'lms_analytics': 'AQFHW4meIm9G4gAAAZFuBcUC_PN37CaLrBbxxH9pGUe7dHS7y44RlzFkvaOEmD0MQ0hQg5Uqjf31lAla3iMRr7hLdcRDNgS6',
    'dfpfpt': '1d491664828f420fa65e6b71be556455',
    'lang': 'v=2&lang=en-us',
    'AMCVS_14215E3D5995C57C0A495C55%40AdobeOrg': '1',
    'AMCV_14215E3D5995C57C0A495C55%40AdobeOrg': '-637568504%7CMCIDTS%7C19956%7CMCMID%7C50560823146118984432357127929083960973%7CMCAAMLH-1724762328%7C12%7CMCAAMB-1724762328%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1724164728s%7CNONE%7CvVersion%7C5.1.1%7CMCCIDH%7C717994732',
    'fptctx2': 'taBcrIH61PuCVH7eNCyH0AHEYHVht29NHm46S5qgUjaG0iT4mZarWDTmIBP3Ku8m7eXSCjmm0eJDix%252bhpqNN5vdjWMCqbw5ET115DNY61O624GkDA6MVqZVSSJJbAzmGHOEGiWJSbCS8UmGxsDTwiOWjWg%252f2GtHyOTP3qpJwaXYEQMiBfwm2NB1ytM%252ftAtPTP2GkIG9Zkv5YmbPRYuZzArDaCPPr5w%252f9PI%252faR8lrO191iV1rGT79fYKdhf6Yye2Ox%252biuUKAfvSzUZ1Impja7xLCRTmCLq13Ty2b5T3Psw1NZsBnY%252fP5TjfCCD1GwHFwihAj4g%252fLH%252fTyDprAqypzG%252ftXyhjg950B4xIvHBTVLoHA%253d',
    'UserMatchHistory': 'AQJNfrreUvyjeQAAAZFwAZhVXlo_EY0AV0sscIXrJiCZ6I5FTpaImPJu48-wM7QDCmumv0J4Ob8aJ11wS6Df8oZKE8y4L8UxGJKg87PRqap3hEscqpujn8A0iSKFKdfON8L6IDUao4JGd0yFx2oai_wNFlgepMBWvFk8tubpmBQVmk1-Y-qVpaX_ATkegEgehYQFZOHc18JSOaSPWx-hyiR_fCifJm_MbLXAvOfS336YJzImGiEky-tpOb7VuFABlc2Psnz438zfsBVf9NvcKSiYCoLkUAuCOb4LbOilzHOohdKsrYMUza5x906m3Fa-18FPqG4pOWOWJk-aXSnTcc380lDGWTXpWIUqokNKczJ8RLuRDA',
    'lidc': '"b=VB91:s=V:r=V:a=V:p=V:g=5535:u=346:x=1:i=1724161039:t=1724229083:v=2:sig=AQEnQ3L8ed6BAEmdOEyw01qYNlroRdz0"',
}

headers = {
    'accept': 'application/vnd.linkedin.normalized+json+2.1',
    'accept-language': 'en-US,en;q=0.9',
    # 'cookie': 'bcookie="v=2&4ec4f6d8-1e39-4dfc-8cb6-d3a2e4e95c07"; li_sugr=f4acab7b-479c-4789-aa30-9a2db212bf1f; bscookie="v=1&20230419022659451e5cfe-83d7-4a29-8704-ce561b5fcbd7AQH-AAdJLvRmjCbXV4bZ9NOoyyj0nk8I"; li_theme=light; li_theme_set=app; li_rm=AQH2t1Ei4Mz5YQAAAYoGOApNU3j9esFkn5jfUYNfy3YBZwSsj3q-IMMZxmxsDe4jOB00zdNV9pFdURxgks93PI4gbpmASOF0EHCNpSU_MMKLTFvVnYGQTIhR; __ssid=e68db17f-4703-45d2-bb5d-3c5d625e2d25; aam_uuid=51087699299418305282339932681577524550; s_fid=5F311225E15CB3C1-2C8D88AE66C29009; timezone=Asia/Calcutta; gpv_pn=developer.linkedin.com%2Fproduct-catalog%2Ftalent; s_tp=1422; s_ips=1419; s_tslv=1715509781876; mbox=PC#e24471b953864a299ac30e6566e28a0a.41_0#1731061782|session#92005b426eb64d069c0183abfc930bab#1715511642; _guid=6545c051-e0ed-419f-b41c-298d72dbf6ec; visit=v=1&M; _gcl_au=1.1.1743883539.1718730029; g_state={"i_l":0}; liap=true; JSESSIONID="ajax:4362338482484834421"; li_at=AQEDAT23fLcCIS17AAABkIbISHUAAAGRjG8YIU0AYGYVLfule0ZF7woiX8iaxho3V4W3_QLp3DfWsiK3-N8iUTMW7WuCddFNh_CJFpj17bJ0GWc82dbpfayu18LPHWXPoa8VgBq4092OjCS1ceU3IW--; AnalyticsSyncHistory=AQIHBCZyL65U_wAAAZFuBcOpNLcHZgrRVdAvSPjTajbgOHuxmHe5WQyuVkzOnnvqnp6k5PUKE1HpvS5PoBzNhQ; lms_ads=AQFHW4meIm9G4gAAAZFuBcUC_PN37CaLrBbxxH9pGUe7dHS7y44RlzFkvaOEmD0MQ0hQg5Uqjf31lAla3iMRr7hLdcRDNgS6; lms_analytics=AQFHW4meIm9G4gAAAZFuBcUC_PN37CaLrBbxxH9pGUe7dHS7y44RlzFkvaOEmD0MQ0hQg5Uqjf31lAla3iMRr7hLdcRDNgS6; dfpfpt=1d491664828f420fa65e6b71be556455; lang=v=2&lang=en-us; AMCVS_14215E3D5995C57C0A495C55%40AdobeOrg=1; AMCV_14215E3D5995C57C0A495C55%40AdobeOrg=-637568504%7CMCIDTS%7C19956%7CMCMID%7C50560823146118984432357127929083960973%7CMCAAMLH-1724762328%7C12%7CMCAAMB-1724762328%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1724164728s%7CNONE%7CvVersion%7C5.1.1%7CMCCIDH%7C717994732; fptctx2=taBcrIH61PuCVH7eNCyH0AHEYHVht29NHm46S5qgUjaG0iT4mZarWDTmIBP3Ku8m7eXSCjmm0eJDix%252bhpqNN5vdjWMCqbw5ET115DNY61O624GkDA6MVqZVSSJJbAzmGHOEGiWJSbCS8UmGxsDTwiOWjWg%252f2GtHyOTP3qpJwaXYEQMiBfwm2NB1ytM%252ftAtPTP2GkIG9Zkv5YmbPRYuZzArDaCPPr5w%252f9PI%252faR8lrO191iV1rGT79fYKdhf6Yye2Ox%252biuUKAfvSzUZ1Impja7xLCRTmCLq13Ty2b5T3Psw1NZsBnY%252fP5TjfCCD1GwHFwihAj4g%252fLH%252fTyDprAqypzG%252ftXyhjg950B4xIvHBTVLoHA%253d; UserMatchHistory=AQJNfrreUvyjeQAAAZFwAZhVXlo_EY0AV0sscIXrJiCZ6I5FTpaImPJu48-wM7QDCmumv0J4Ob8aJ11wS6Df8oZKE8y4L8UxGJKg87PRqap3hEscqpujn8A0iSKFKdfON8L6IDUao4JGd0yFx2oai_wNFlgepMBWvFk8tubpmBQVmk1-Y-qVpaX_ATkegEgehYQFZOHc18JSOaSPWx-hyiR_fCifJm_MbLXAvOfS336YJzImGiEky-tpOb7VuFABlc2Psnz438zfsBVf9NvcKSiYCoLkUAuCOb4LbOilzHOohdKsrYMUza5x906m3Fa-18FPqG4pOWOWJk-aXSnTcc380lDGWTXpWIUqokNKczJ8RLuRDA; lidc="b=VB91:s=V:r=V:a=V:p=V:g=5535:u=346:x=1:i=1724161039:t=1724229083:v=2:sig=AQEnQ3L8ed6BAEmdOEyw01qYNlroRdz0"',
    'csrf-token': 'ajax:4362338482484834421',
    'priority': 'u=1, i',
    'referer': 'https://www.linkedin.com/jobs/search/?currentJobId=4001643626&keywords=python&origin=SWITCH_SEARCH_VERTICAL',
    'sec-ch-ua': '"Not)A;Brand";v="99", "Google Chrome";v="127", "Chromium";v="127"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36',
    'x-li-lang': 'en_US',
    'x-li-page-instance': 'urn:li:page:d_flagship3_search_srp_jobs;2/Ca9vG7SgWadeRouQZ7eQ==',
    'x-li-prefetch': '1',
    'x-li-track': '{"clientVersion":"1.13.21804","mpVersion":"1.13.21804","osName":"web","timezoneOffset":5.5,"timezone":"Asia/Calcutta","deviceFormFactor":"DESKTOP","mpName":"voyager-web","displayDensity":1.25,"displayWidth":1920,"displayHeight":1080}',
    'x-restli-protocol-version': '2.0.0',
}
main_value = ''
for value in cord_list:
    card = 'urn%3Ali%3Afsd_jobPostingCard%3A%28' + str(value) + '%2CJOB_DETAILS%29,'
    main_value += card
main_value = main_value[:-1]
url = (('https://www.linkedin.com/voyager/api/graphql?includeWebMetadata=true&variables=('
        'jobCardPrefetchQuery:('
        'jobUseCase:JOB_DETAILS,prefetchJobPostingCardUrns:List(') + main_value +
       ')))&queryId=voyagerJobsDashJobCards.617730e6a8b142afb6fd54af63bed3c8')

response = requests.get(
    url=url,
    cookies=cookies,
    headers=headers,
)


# print(response.text)
main_dict = defaultdict(dict)
location_dict = defaultdict(dict)
for data in response.json()['included']:
    try:
        data_type = str(data['$type']).split('.')[-1]
        if data_type in ["SaveState", "WorkplaceType", "JobPostingVerification", 'Company',
                         "JobSeekerApplicationDetail", "JobVerifiedHiringInsight",
                         "PremiumUpsellSlotContent"]:
            continue
        card_id = str(data["entityUrn"]).split(":")[-1].strip('()').split(',')[0]

        if "Geo" == data_type:
            location_dict[card_id]["abbreviatedLocalizedName"] = data.get("abbreviatedLocalizedName")
            location_dict[card_id]["defaultLocalizedName"] = data.get("defaultLocalizedName")
            continue

        main_dict[card_id]["card_id"] = card_id
        if "JobSkillMatchInsight" == data_type:
            main_dict[card_id]["match_status"] = data.get("insightSummary").get("text").get("text")

        if "JobDescription" == data_type:
            main_dict[card_id]["posted_on_date"] = data.get("postedOnText")
            main_dict[card_id]["job_description"] = data.get("descriptionText").get("text")

        if "JobPosting" == data_type:
            main_dict[card_id]["title"] = data.get("title")
            main_dict[card_id]["poster_id"] = data.get("posterId")
            main_dict[card_id]["created_at"] = data.get("createdAt")
            main_dict[card_id]["location_id"] = str(data.get('*location')).split(':')[-1]
            main_dict[card_id]["company_id"] = \
                data.get("companyDetails").get("jobCompany").get("*company").split(':')[-1]

        if "JobPostingCard" == data_type:
            main_dict[card_id]["company_loc"] = data.get("tertiaryDescription").get("text")
            main_dict[card_id]["company_lpt"] = data.get("navigationBarSubtitle")
            main_dict[card_id]["company_name"] = data.get("primaryDescription").get("text")
            main_dict[card_id]["company_emp_cont"] = \
                data.get("jobInsightsV2ResolutionResults")[1].get("insightViewModel").get("text").get(
                    "text")

    except Exception as e:
        print('\n\n')
        print(data)
        break
        print(e, "--------------")

df = pd.DataFrame(list(main_dict.values()))
print(df.to_string())