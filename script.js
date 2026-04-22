function predict(){

let data = {

age:document.getElementById("age").value,
sex:document.getElementById("sex").value,
vaccine_type:document.getElementById("vaccine_type").value,
doses:document.getElementById("doses").value,
days_since_last_dose:document.getElementById("days_since_last_dose").value,
bmi:document.getElementById("bmi").value,
smoking:document.getElementById("smoking").value,
diabetes:document.getElementById("diabetes").value,
hypertension:document.getElementById("hypertension").value,
cholesterol:document.getElementById("cholesterol").value,
heart_rate:document.getElementById("heart_rate").value,
systolic_bp:document.getElementById("systolic_bp").value,
prior_covid_infection:document.getElementById("prior_covid_infection").value,
myocarditis_history:document.getElementById("myocarditis_history").value,
troponin:document.getElementById("troponin").value

};

fetch("/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify(data)

})

.then(response=>response.json())

.then(data=>{

let result=document.getElementById("result");

result.innerHTML=data.prediction;

if(data.prediction.includes("High")){

result.className="high";

}else{

result.className="low";

}

});

}