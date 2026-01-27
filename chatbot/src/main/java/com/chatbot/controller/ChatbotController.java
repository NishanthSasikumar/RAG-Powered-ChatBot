package com.chatbot.controller;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.chatbot.DTO.Answer;
import com.chatbot.DTO.Question;
import com.chatbot.service.ChatbotService;

@RestController
@RequestMapping("/chat")
public class ChatbotController {
	@Autowired
	ChatbotService chatbotser;
	
	@PostMapping("/ask")
    public Answer askQuestion(@RequestBody Question request) {
        String answer = chatbotser.getAnswer(request.getQuestion());
        return new Answer(answer);
    }
	
	
}
