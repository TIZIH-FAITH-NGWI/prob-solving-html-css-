
const form= document.getElementById("formId");


form.addEventListener("submit",function(event){
event.preventDefault();


const fullName =
document.getElementById("fullName").value;

const email =
document.getElementById("email").value;

const phoneNumber =
document.getElementById("phoneNumber").value;

const emailSubjects =
document.getAnimations("emailSubjects").value;

const Message =
document.getElementByIdlement("Message").value;

const textId =
document.getElementById("textId").value;

if(fullName ==="" || email ==="" || phoneNumber ==="" || emailSubjects ==="" || Message ==="" || textId ===""){
    alert("Fill in all the fields");
}else{
    alert("Form Submitted Successfully");
}

console.log("FullName:", fullName);
console.log("Email:", email);
console.log("PhoneNumber:", phoneNumber);
console.log("EmailSubjects:", emailSubjects);
console.log("Message:", Message);
console.log("Button:", textId);

form.reset();
});

