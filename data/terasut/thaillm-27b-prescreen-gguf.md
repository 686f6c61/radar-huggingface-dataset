# terasut/ThaiLLM-27B-Prescreen-GGUF

## Resumen

ThaiLLM-27B-Prescreen-GGUF es la versión cuantizada en formato GGUF del modelo ThaiLLM-27B-Prescreen, un ajuste fino mediante LoRA del modelo médico MedGemma 27B (google/medgemma-27b-text-it) orientado al triaje clínico inicial a partir de conversaciones entre médico y paciente. El modelo predice la posible enfermedad o condición, el departamento médico recomendado y el nivel de gravedad. Lo publica el usuario terasut en Hugging Face, a partir del adaptador LoRA del equipo ThaiLLM, y está pensado para su ejecución local mediante llama.cpp y clientes compatibles.

La relevancia de esta ficha radica en que combina el conocimiento médico de MedGemma con una adaptación específica al tailandés y a la tarea de preselección clínica, todo empaquetado en cuantizaciones de 4 y 6 bits que reducen el peso del modelo de 27.009.002.240 parámetros a un tamaño manejable en hardware de consumo. El contexto, la licencia y los detalles de entrenamiento del adaptador no están documentados en la información disponible.

Se trata de un modelo de solo texto (la variante text-only de MedGemma), con tokenizer y plantilla de chat de Gemma 3, vocabulario de 262.144 tokens y soporte para tailandés e inglés. Su uso previsto es la investigación, el prototipado y la exploración de apoyo a la decisión clínica, nunca como dispositivo médico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 27B, variante text-only de MedGemma) |
| Parametros totales | 27.009.002.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits), Q6_K (6 bits) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | no disponible en la ficha; los pesos base se rigen por los HAI-DEF Terms of Use de google/medgemma-27b-text-it y el adaptador se atribuye a ThaiLLM |
| Formato de pesos | GGUF (fusionado en bfloat16, convertido con convert_hf_to_gguf.py y cuantizado con llama-quantize) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-27b-text-it, la variante de solo texto de MedGemma 27B construida sobre la arquitectura Gemma 3. Sobre esa base se aplica un adaptador LoRA (ThaiLLM/ThaiLLM-27B-Prescreen) que se fusiona en bfloat16 para producir el modelo final, que después se convierte a GGUF y se cuantiza con llama.cpp. El tokenizer es el de Gemma 3 / MedGemma, con vocab_size de 262.144 y tokens válidos entre 0 y 262.143, y se emplea la plantilla de chat estándar de Gemma 3.

Durante la conversión fue necesario eliminar el token especial multimodal `<image_soft_token>` (ID 262144) de los ficheros de configuración del tokenizer, ya que excedía el límite de vocabulario de llama.cpp; al ser un modelo de solo texto, la eliminación de ese token de visión no afecta a la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del adaptador ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el propio pipeline de fusión de LoRA y cuantización GGUF que permite ejecutar un modelo médico de 27B en entornos locales.

## Capacidades

- Generación de texto conversacional en tailandés e inglés con plantilla de chat de Gemma 3.
- Preselección médica inicial: predicción de posible enfermedad o condición a partir de una conversación médico-paciente.
- Recomendación del departamento médico adecuado para el caso descrito.
- Estimación del nivel de gravedad del cuadro clínico.
- Razonamiento clínico básico heredado del ajuste médico de MedGemma.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y otros runners GGUF.
- Servidor compatible con la API de OpenAI a través de llama-server.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles (modelo de solo texto).

## Casos de uso

- Triaje inicial en consulta: el modelo procesa la transcripción de una conversación médico-paciente y devuelve una posible condición, el departamento recomendado y la gravedad, lo que permite derivar al paciente al especialista adecuado antes de la consulta formal.
- Prototipado de asistentes clínicos en tailandés: sirve para construir demos de chatbots de orientación médica en tailandés con despliegue local, aprovechando la adaptación idiomática del adaptador LoRA.
- Investigación en NLP médico: permite experimentar con la fusión de LoRA y cuantización GGUF sobre un modelo médico de 27B sin necesidad de infraestructura de GPU de datacenter.
- Apoyo a la documentación clínica: a partir de una conversación, el modelo puede estructurar la información en campos (condición, departamento, gravedad) para alimentar sistemas de registro electrónico de salud en fase de prototipo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, los datos de pacientes no salen del equipo, lo que facilita el cumplimiento en entornos de investigación con datos sensibles.
- Evaluación comparativa de cuantizaciones: los ficheros Q4_K_M y Q6_K permiten medir el compromiso entre calidad clínica y huella de memoria en un mismo modelo, útil para calibrar despliegues en hardware limitado.
- Formación y simulación: generación de casos clínicos sintéticos en tailandés para entrenamiento de personal sanitario o para pruebas de sistemas de triaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 16-17 GB de pesos más overhead de contexto; viable en GPUs de 24 GB.
- VRAM estimada para Q6_K: en torno a 22-23 GB de pesos más overhead; requiere GPUs de 24 GB o superiores con margen ajustado.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con comodidad y Q6_K con contexto limitado; A100 40/80 GB y H100 para despliegues con contexto amplio y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M; en GPUs de 16 GB solo con cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan y cualquier runner compatible con GGUF y plantilla Gemma 3.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ThaiLLM-27B-Prescreen-GGUF | 27,0 B | no disponible | th, en | no disponible (base HAI-DEF) | GGUF (Q4_K_M, Q6_K) |
| google/medgemma-27b-text-it | 27 B | no disponible | en (principal) | HAI-DEF Terms of Use | safetensors |
| ThaiLLM/ThaiLLM-27B-Prescreen | 27 B (base + LoRA) | no disponible | th, en | no disponible | safetensors / adaptador LoRA |

La comparación con alternativas de la misma categoría (modelos médicos de 27B en tailandés) no está disponible en la información proporcionada. Frente a su modelo base, la versión GGUF añade cuantización para ejecución local y la adaptación al tailandés y a la tarea de preselección, a costa de una posible pérdida de precisión por la cuantización de 4 y 6 bits.

## Limitaciones y advertencias

- No es un dispositivo médico certificado: no debe sustituir el consejo, diagnóstico o tratamiento de profesionales sanitarios.
- Riesgo de alucinación clínica: al ser un modelo generativo, puede producir condiciones, departamentos o niveles de gravedad incorrectos, especialmente fuera de los patrones vistos en el adaptador.
- Sesgos conocidos: no documentados en la información disponible; al estar adaptado al tailandés y a un contexto sanitario concreto, su comportamiento en otros idiomas o poblaciones puede degradarse.
- Limitaciones de contexto: la longitud de contexto no está especificada; conversaciones largas pueden truncarse o perder información relevante.
- Restricciones de licencia: la licencia del adaptador no está indicada y los pesos base se rigen por los HAI-DEF Terms of Use de MedGemma, que pueden imponer condiciones al uso comercial; es necesario revisarlas antes de cualquier despliegue en producción.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo en bfloat16, lo que puede afectar a la calidad del triaje en casos límite.
- El modelo es de solo texto: no procesa imágenes ni audio, pese a provenir de una familia con variantes multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terasut/ThaiLLM-27B-Prescreen-GGUF
- Modelo base MedGemma: https://huggingface.co/google/medgemma-27b-text-it
- Adaptador LoRA original: https://huggingface.co/ThaiLLM/ThaiLLM-27B-Prescreen
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
