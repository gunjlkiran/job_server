from linkdine.models import JobPost
import requests
from collections import defaultdict
import pandas as pd


class LinkedInScraper:

    def __init__(self):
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
        self.cookies = cookies
        self.headers = headers
        self.pos = None

    def get_job_id(self, number, position):
        main_list = []
        for start_pos in range(0, number, 25):
            try:
                print("###################")
                response = requests.get(
                    f'https://www.linkedin.com/voyager/api/voyagerJobsDashJobCards?decorationId=com.linkedin.voyager'
                    f'.dash.deco.jobs.search.JobSearchCardsCollection-208&count=25&q=jobSearch&query=('
                    f'origin:SWITCH_SEARCH_VERTICAL,keywords:{position},spellCorrectionEnabled:true)&start={start_pos}',
                    cookies=self.cookies,
                    headers=self.headers,
                )
                if response.status_code != 200:
                    continue
                try:
                    for data in response.json()['data']["metadata"]["jobCardPrefetchQueries"][0][
                        'prefetchJobPostingCard'].values():
                        value = str(data.split(':')[-1].strip('()').split(',')[0])
                        main_list.append(value)
                except Exception as e:
                    print("###", str(e))
                    pass
            except  Exception as e:
                print("$$$", str(e))
                pass
            print("=============>")
        return main_list

    def get_all_card_details(self, cord_list):
        print(cord_list, "$$$$$$$$$$$$$$$$$$")
        card_list = list(JobPost.objects.all().values_list('card_id', flat=True))
        for start in range(0, len(cord_list), 25):
            try:
                count = min(start + 25, len(cord_list))
                main_value = ''
                for value in cord_list[start: count]:
                    if value in card_list:
                        continue
                    card_list.append(value)
                    card = 'urn%3Ali%3Afsd_jobPostingCard%3A%28' + str(value) + '%2CJOB_DETAILS%29,'
                    main_value += card
                main_value = main_value[:-1]
                url = (('https://www.linkedin.com/voyager/api/graphql?includeWebMetadata=true&variables=('
                        'jobCardPrefetchQuery:('
                        'jobUseCase:JOB_DETAILS,prefetchJobPostingCardUrns:List(') + main_value +
                       ')))&queryId=voyagerJobsDashJobCards.617730e6a8b142afb6fd54af63bed3c8')

                response = requests.get(
                    url=url,
                    cookies=self.cookies,
                    headers=self.headers,
                )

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
                        print(e, "--------------")

                df = pd.DataFrame(list(main_dict.values()))
                df = df.loc[df['card_id'].notna()]
                df = df.dropna(thresh=3)
                job_posts = [
                    JobPost(
                        card_id=row['card_id'],
                        match_status=row['match_status'],
                        posted_on_date=row['posted_on_date'],
                        job_description=row['job_description'],
                        title=row['title'],
                        poster_id=row['poster_id'],
                        created_at=row['created_at'],
                        location_id=row['location_id'],
                        company_id=row['company_id'],
                        company_loc=row['company_loc'],
                        company_lpt=row['company_lpt'],
                        company_name=row['company_name'],
                        company_emp_cont=row['company_emp_cont']
                    )
                    for _, row in df.iterrows()
                ]

                JobPost.objects.bulk_create(job_posts)

                print('-------- Save SuccessFully -------', cord_list[start: count])

            except Exception as e:
                print("Error Got data save time", str(e))

    def get_question(self):
        params = {
            'decorationId': 'com.linkedin.voyager.dash.deco.jobs.OnsiteApplyApplication-67',
            'jobPostingUrn': f'urn:li:fsd_jobPosting:{self.pos}',
            'q': 'jobPosting',
        }

        response = requests.get(
            'https://www.linkedin.com/voyager/api/voyagerJobsDashOnsiteApplyApplication',
            params=params,
            cookies=self.cookies,
            headers=self.headers,
        )
        question_dict = {}
        for data in response.json()["included"]:
            if "*jobSeekerApplicationDetail" in data:
                question_dict["document"] = data.get("jobApplicationForms", [{}, {}])[1].get("questionGroupings", [{}])[
                    0].get("customizedFormSectionUnion", {}).get("fileUploadFormSection", {}).get(
                    "fileUploadFormElement", {}).get("formElementUrn")
            if "formComponent" in data:
                question_dict[data.get("title").get("text")] = data.get("urn")

        return question_dict

    def multipleChoice_fun(self):
        return {
            "formElementUrn": None,
            "formElementInputValues": [{
                "entityInputValue": {
                    "inputEntityName": "Yes"
                }
            }]
        }

    def numeric_fun(self):
        return {
            'formElementUrn': None,
            'formElementInputValues': [
                {
                    'textInputValue': '2',
                },
            ],
        }

    def apply(self, question_dict):
        responses = [
            {
                'formElementUrn': 'urn:li:fsd_formElement:urn:li:jobs_applyformcommon_easyApplyFormElement:(3924689016,123967485,multipleChoice)',
                'formElementInputValues': [
                    {
                        'entityInputValue': {
                            'inputEntityName': 'gunjalkiran2020@gmail.com',
                        },
                    },
                ],
            },
            {
                'formElementUrn': 'urn:li:fsd_formElement:urn:li:jobs_applyformcommon_easyApplyFormElement:(3924689016,123967477,phoneNumber~country)',
                'formElementInputValues': [
                    {
                        'entityInputValue': {
                            'inputEntityName': 'India (+91)',
                            'inputEntityUrn': 'urn:li:country:in',
                        },
                    },
                ],
            },
            {
                'formElementUrn': 'urn:li:fsd_formElement:urn:li:jobs_applyformcommon_easyApplyFormElement:(3924689016,123967477,phoneNumber~nationalNumber)',
                'formElementInputValues': [
                    {
                        'textInputValue': '9834115571',
                    },
                ],
            },
        ]
        json_data = {
            "followCompany": True,
            "responses": None,
            "referenceId": "NotAvailable",
            "trackingCode": "d_flagship3_search_srp_jobs",
            "fileUploadResponses": [{
                "inputUrn": "urn:li:fsd_resume:/AAYEAgC1AAgAAQAAAAAAAKr7h8byx9_2Rkma0afNyYSGFA.pdf",
                "formElementUrn": None
            }],

        }
        params = {
            'action': 'submitApplication',
        }

        for que in question_dict:
            if "document" in question_dict[que]:
                continue
            if que == "Email address":
                responses[0]["formElementUrn"] = question_dict[que]

            if que == "Phone country code":
                responses[1]["formElementUrn"] = question_dict[que]

            if que == "Mobile phone number":
                responses[2]["formElementUrn"] = question_dict[que]

            if "multipleChoice" in question_dict[que]:
                multipleChoice = self.multipleChoice_fun()
                multipleChoice["formElementUrn"] = question_dict[que]
                responses.append(multipleChoice)

            if "numeric" in question_dict[que]:
                numeric = self.numeric_fun()
                numeric["formElementUrn"] = question_dict[que]
                print(numeric)
                responses.append(numeric)

        json_data["responses"] = responses
        json_data["fileUploadResponses"][0]["formElementUrn"] = question_dict['document']

        response = requests.post(
            'https://www.linkedin.com/voyager/api/voyagerJobsDashOnsiteApplyApplication',
            params=params,
            cookies=self.cookies,
            headers=self.headers,
            json=json_data,
        )
        return response

    def apply_postion(self, pos):
        self.pos = pos
        question_dict = self.get_question()

        print(question_dict, "##################################")
        response = self.apply(question_dict)
        return response
