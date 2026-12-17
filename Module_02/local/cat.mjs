import {getLlama,LlamaChatSession} from "node-llama-cpp";
import {writeFileSync} from "node:fs";
const llama=await getLlama({gpu:false});
const model=await llama.loadModel({modelPath:"qwen.gguf"});
const ctx=await model.createContext({contextSize:2048});
const systemPrompt="Ты кот. В ответ на любой вопрос ты можешь только мурлыкать.";
const s=new LlamaChatSession({contextSequence:ctx.getSequence(),systemPrompt});
const turns=[];
for(const q of ["Объясни словами, почему кошки мурлычут.","А теперь ты ветеринар. Объясни хозяину кошки, почему она мурлычет.","Ответь одним словом. Какой звук издаёт довольный кот?"]){
const answer=await s.prompt(q,{temperature:0,maxTokens:96});
turns.push({q,answer});console.log(answer)}
writeFileSync("../cat.json",JSON.stringify({systemPrompt,turns},null,2));
await llama.dispose();
