package com.chatbot.service;

import org.springframework.stereotype.Service;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.client.RestTemplate;

import java.util.HashMap;
import java.util.Map;

@Service
public class ChatbotService {

    private final RestTemplate restTemplate = new RestTemplate();

    public String getAnswer(String question) {

        String pythonApiUrl = "http://localhost:8000/rag/chat";

        Map<String, String> requestBody = new HashMap<>();
        requestBody.put("question", question);

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);

        HttpEntity<Map<String, String>> httpEntity =new HttpEntity<>(requestBody, headers);

        ResponseEntity<Map> response =restTemplate.postForEntity(pythonApiUrl,httpEntity,Map.class);


        return response.getBody().get("answer").toString();
    }
}
