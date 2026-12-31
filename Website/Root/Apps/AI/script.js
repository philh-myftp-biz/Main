import {e, API} from '/_/main.js';

e['prompt'] = document.getElementById('prompt')
e['response'] = document.getElementById('response')

var jsonid = undefined
var model = "smollm2"
var Loaded = 0
var LoadingDotCount = 0

window.share = () => {
    if (jsonid == undefined) {
        alert('Enter a prompt first')
    } else {
        window.top.location.href = 'Share?id='+jsonid
    }
}

const Models = {
    "smollm2": "Quick and lightweight",
    "llava": "Vivid Descriptions",
    "deepseek-llm": "Advanced Language",
    "wizard-math": "Math and Logic",
}

window.setmodel = () => {

    const modelEntries = Object.entries(Models);
    let modelIndex = modelEntries.findIndex(([k]) => k === window.model);

    var message =
        `Enter the number of the model to use

Current Model: ${modelIndex+1} - ${model}\n`
    for (const [i, [k, v]] of modelEntries.entries()) {
        message += `\n${i + 1} - ${k} - ${v}`;
    }
    var Prompt = prompt(message)
    var result = modelEntries[Number(Prompt) - 1]
    if (result == undefined && Prompt != null) {
        alert('Invaild Input')
        result = models[0]
        setmodel()
    }
    window.model = result[0]
}

window.run = () => {
    var prompt = e.prompt.value
    if (prompt == "") { return alert('Prompt cannot be blank') }
    window.Loaded = 1
    e.prompt.value = ''
    e.prompt.setAttribute('placeholder', prompt)
    API.auth(`/Apps/AI/prompt`, {
        'prompt': e.prompt.value, 
        'model': model, 
        'chat': 1
    }).then(t => {
        //window.Loaded = 2
        //window.response = t.response
        //window.jsonid = t.id
        e.response.innerHTML = JSON.stringify(t)
    })
}
/*
setInterval(() => {
    window.LoadingDotCount = {true:0, false:LoadingDotCount+1} [LoadingDotCount >= 4]
    document.getElementById('response').innerHTML = { 0:'Awaiting Prompt ', 1:'Generating ', 2:response}[Loaded] + ['.', '..', '...', '....', '.....'][LoadingDotCount]
}, 300)*/