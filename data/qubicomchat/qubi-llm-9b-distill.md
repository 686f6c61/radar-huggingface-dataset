# qubicomchat/Qubi-LLM-9B-Distill

## Resumen

Qubi-LLM 9B Distill es un modelo de lenguaje especializado en el dominio de las telecomunicaciones, desarrollado por qubicomchat. Se trata de un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B, destilado a partir de las respuestas de un profesor de mayor tamano (Qwen/Qwen3.8-27B) que fueron filtradas por un juez local para garantizar que estuvieran fundamentadas en los documentos recuperados. El modelo esta disenado especificamente para su uso dentro de un pipeline de generacion aumentada por recuperacion (RAG) orientado a responder preguntas tecnicas en coreano sobre 3GPP, IETF RFC, ITU, O-RAN y literatura de investigacion 6G.

La arquitectura subyacente es la del modelo base Qwen3.5-9B, un transformer multimodal con capacidad de entrada imagen-texto, aunque solo se ha ajustado la parte del modelo de lenguaje; el codificador de vision permanece sin cambios y no fue evaluado. El modelo conserva la arquitectura `Qwen3_5ForConditionalGeneration` y cuenta con 9.409.813.744 parametros totales. Su ventana de contexto en el entrenamiento fue de 6.144 tokens, y la configuracion de servicio recomendada por el autor permite hasta 16.384 tokens.

El modelo es relevante porque aborda un nicho muy concreto: la generacion de respuestas tecnicas citadas y fundamentadas en documentacion de estandares de telecomunicaciones, con un formato de prompt y salida disenado para integrarse en un servicio RAG en produccion. Su licencia Apache 2.0 facilita su adopcion comercial, aunque el autor lo marca explicitamente como experimental y no desplegado en produccion. El entrenamiento utilizo unicamente 1.165 ejemplos, lo que limita su generalizacion pero lo hace adecuado para tareas muy acotadas dentro de su dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con atencion lineal en el modelo de lenguaje; codificador de vision sin ajustar |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 6.144 tokens en entrenamiento; 16.384 tokens recomendados en servicio (vLLM `--max-model-len 16384`) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para entrenamiento; pesos finales fusionados en BF16. No se documentan otras cuantizaciones publicadas |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), compatible con vLLM y OpenAI API |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con codificador de vision y modelo de lenguaje con atencion estandar y lineal. El ajuste fino se realizo mediante QLoRA SFT con cuantizacion 4-bit NF4 y doble cuantizacion, con rango LoRA 32, alpha 64 y dropout 0.05, aplicado a las proyecciones de atencion (incluyendo las proyecciones `in_proj_*` y `out_proj` de la atencion lineal) y a las proyecciones MLP del modelo de lenguaje. Los pesos se fusionaron posteriormente en BF16. La optimizacion uso learning rate 5e-5, scheduler coseno, warmup del 5 %, 2 epocas, batch 1 con acumulacion de gradientes de 8, 292 pasos y precision bf16. La longitud maxima de secuencia fue de 6.144 tokens, con la funcion de perdida calculada unicamente sobre los tokens de respuesta (prompt enmascarado). La perdida de evaluacion descendio de 0.629 a 0.572 en 58 ejemplos reservados, sin senales de sobreajuste.

El entrenamiento se baso en destilacion de respuestas de Qwen/Qwen3.8-27B (con thinking desactivado para las respuestas). Se generaron 1.165 ejemplos de entrenamiento (1.091 respuestas y 74 rechazos) y 58 de evaluacion, todos en el formato exacto de mensajes del servicio RAG Qubi-LLM. Las respuestas del profesor se filtraron con un juez local (Qwen3.8-27B con thinking activado) que evaluo si las afirmaciones centrales estaban respaldadas por los documentos; ademas, se exigio que todas las citas `[출처 N]` apuntaran a documentos proporcionados, que la linea `<<RELATED>>` fuera valida y que la respuesta no estuviera truncada. Se prefirieron las respuestas que pasaban la regla estricta y las generadas con menor temperatura. Los rechazos correctos se limitaron al 10 % del conjunto. Los documentos de los prompts provenian de 3GPP, IETF RFC, ITU, O-RAN, arXiv, notas tecnicas, casos sinteticos de troubleshooting y noticias coreanas de telecomunicaciones. No se utilizaron salidas de Claude para el entrenamiento; Anthropic Claude se uso solo como juez independiente de evaluacion.

## Capacidades

- Generacion de texto en coreano e ingles, con tono amable y formato conversacional segun el system prompt de Qubi-LLM.
- Respuesta a preguntas tecnicas de telecomunicaciones basada exclusivamente en documentos proporcionados en el prompt (3GPP, IETF RFC, ITU, O-RAN, 6G).
- Citacion estructurada mediante etiquetas `[출처 N]` que referencian los documentos de entrada.
- Generacion de una linea final `<<RELATED>>` con preguntas de seguimiento relacionadas en formato JSON, que el servicio elimina antes de mostrar la respuesta.
- Capacidad de rechazo controlado: cuando los documentos no contienen la informacion, responde con la frase "제공된 문서에선 확인이 어려워요" en lugar de inventar datos.
- Modo thinking desactivado por defecto (`enable_thinking=False`) tanto en entrenamiento como en servicio.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta disenado para respuesta directa en un solo turno dentro de un pipeline RAG.
- Capacidades multimodales: el checkpoint conserva el codificador de vision del modelo base, pero no fue ajustado ni evaluado; no se documenta su uso practico.
- Capacidades especiales: formato de prompt y salida especifico para integracion con el servicio Qubi-LLM (system prompt, formato de documentos, reglas de citacion y linea `<<RELATED>>`).

## Casos de uso

- Atencion al cliente tecnica en telecomunicaciones: el modelo puede responder consultas de usuarios sobre especificaciones 3GPP u O-RAN utilizando documentos recuperados de una base de conocimiento, citando las fuentes con `[출처 N]` para que el agente humano pueda verificar la respuesta antes de enviarla.
- Asistente interno para ingenieros de redes: integrado en una herramienta RAG corporativa, permite consultar rapidamente RFCs de IETF o documentos de ITU y obtener respuestas citadas, reduciendo el tiempo de busqueda manual en estandares extensos.
- Generacion de documentacion tecnica de soporte: el modelo puede redactar respuestas de troubleshooting a partir de casos sinteticos y notas internas, manteniendo el formato de citacion y la linea de preguntas relacionadas para enriquecer la base de conocimiento.
- Pipeline de RAG con control de rechazo: gracias a su capacidad de rechazar preguntas sin documentos de soporte (87,2 % de rechazo en preguntas sin documentos segun la evaluacion interna), es adecuado para sistemas donde la precision es critica y no se toleran respuestas inventadas.
- Chatbot especializado en normativa 6G para investigadores: el modelo puede resumir y citar articulos de arXiv y documentos de investigacion incluidos en el prompt, facilitando la revision bibliografica en coreano.
- Integracion en servicios OpenAI-compatibles: al desplegarse con vLLM y la API compatible con OpenAI, puede conectarse a frameworks de orquestacion existentes sin cambios en el codigo del cliente, usando `extra_body` para desactivar el thinking.
- Generacion de preguntas de seguimiento: la linea `<<RELATED>>` permite construir interfaces conversacionales que sugieren al usuario preguntas relacionadas, mejorando la navegacion en bases de conocimiento tecnicas.

## Benchmarks y rendimiento

Evaluacion interna del autor (conjuntos no publicados: 300 preguntas generales, 88 preguntas respondibles reservadas y 48 preguntas sin documentos de soporte). Juez local Qwen3.8-27B con thinking activado; kappa de acuerdo en el nucleo de 0,47 frente a Claude.

| Metrica | Qwen3.5-9B base | Qubi-LLM-9B-Distill | Test pareado |
|---|---|---|---|
| Sin guardia: nucleo (fundamentado) ↑ | 24,2 % | 35,8 % | p=0,005 |
| Sin guardia: tasa de respuesta general | 88,5 % | 76,8 % | p<0,001 |
| Sin guardia: rechazo a preguntas respondibles ↓ | 13,3 % | 26,6 % | p=0,007 |
| Sin guardia: rechazo a preguntas sin documentos ↑ | 82,6 % | 87,2 % | n.s. |
| Con guardia: nucleo ↑ | 28,2 % | 35,9 % | p=0,071 |
| Con guardia: rechazo a preguntas respondibles ↓ | 48,7 % | 52,0 % | n.s. |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion 4-bit (si se genera una version GGUF/AWQ no documentada): aproximadamente 5-6 GB para los pesos, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado; el autor sugiere `--gpu-memory-utilization 0.25` en vLLM, lo que implica que con 24 GB de VRAM se reservan unos 6 GB para el modelo, insuficiente en BF16, por lo que en consumer GPU seria necesario cuantizar.
- Cabe en GPU de consumo: si se dispone de una cuantizacion 4-bit o 8-bit, podria caber en RTX 4090 (24 GB) o RTX 3090 (24 GB); en BF16 no cabe en GPU de 24 GB.
- Opciones de despliegue: vLLM (recomendado por el autor, con API compatible con OpenAI), transformers con `AutoModelForImageTextToText` y `device_map="auto"`. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qubi-LLM-9B-Distill | 9,4 B | 6.144 (entrenamiento) / 16.384 (servicio) | Apache 2.0 | RAG telecom coreano, destilado de Qwen3.8-27B | Hugging Face, 240 descargas |
| Qwen/Qwen3.5-9B (base) | 9,4 B | No disponible en la informacion | No disponible en la informacion | Modelo generalista multimodal | Hugging Face |
| Qwen/Qwen3.8-27B (profesor) | 27 B (aproximado, no confirmado) | No disponible en la informacion | No disponible en la informacion | Modelo generalista de mayor tamano, usado como profesor y juez | Hugging Face |

No se dispone de datos de benchmarks publicos comparables para estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explicitamente que esta version no ha sido desplegada en produccion.
- Uso fuera de alcance: no debe usarse en modo closed-book (sin documentos). Al igual que el modelo base, puede inventar numeros de especificaciones y cifras inexistentes cuando no se le proporcionan documentos.
- Riesgo de alucinacion: aunque el entrenamiento filtra respuestas no fundamentadas, el modelo puede generar citas o afirmaciones no respaldadas por los documentos; las respuestas no deben tomarse como texto normativo autoritativo sin verificar las fuentes citadas.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado con datos de telecomunicaciones coreanas, puede presentar sesgos hacia ese dominio y estilo.
- Limitaciones de idioma: solo coreano e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Limitaciones de contexto: el entrenamiento se realizo con secuencias de hasta 6.144 tokens; el servicio recomienda 16.384, pero no se documenta el comportamiento mas alla de la longitud de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que deben verificarse.
- Datos de entrenamiento no publicados: el conjunto de 1.165 ejemplos no se ha liberado, lo que dificulta la reproducibilidad y la evaluacion independiente.
- Evaluacion limitada: los conjuntos de evaluacion son internos y no publicos; el acuerdo del juez local con Claude es moderado (kappa 0,47 en el nucleo), lo que introduce incertidumbre en las metricas reportadas.
- Codificador de vision sin evaluar: aunque el checkpoint conserva la arquitectura multimodal, no se ha ajustado ni evaluado la parte de vision; no se recomienda su uso para tareas de imagen.
- Formato de prompt rigido: el modelo espera el formato exacto de Qubi-LLM (system prompt, documentos con `[출처 N]`, reglas de citacion y linea `<<RELATED>>`); usarlo con otro formato puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/qubicomchat/Qubi-LLM-9B-Distill
- Repositorio GitHub del servicio Qubi-LLM: https://github.com/qubicom1/qubi-llm
- System prompt de referencia: https://github.com/qubicom1/qubi-llm/blob/main/src/qubi/core/api/rag_service.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
