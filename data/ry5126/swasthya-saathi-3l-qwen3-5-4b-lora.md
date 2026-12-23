# RY5126/swasthya-saathi-3l-qwen3.5-4b-lora

## Resumen

Swasthya Saathi 3L es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario RY5126 en Hugging Face. Su objetivo es responder preguntas cotidianas de salud en India en telugu, hindi (devanagari) e inglés, incluyendo variantes romanizadas como Hinglish y Tenglish. El modelo prioriza respuestas cortas (60-150 palabras), con vocabulario sencillo y contexto local indio (número de emergencias 108, centros PHC, trabajadores ASHA, sales de rehidratación oral ORS).

El adaptador se entrenó mediante la plataforma Adaption (herramientas Adaptive Data Invent, Adapt, Localize y AutoScientist SFT) sobre un conjunto sintético de aproximadamente 3.000 filas multilingües más unas 17.000 filas de aumento. La relevancia actual radica en su enfoque de seguridad: escalar primero los síntomas de alarma (dolor torácico, signos de ictus, lactante febril menor de 3 meses, mordedura de serpiente, intoxicación, signos de peligro en el embarazo), responder con cuidado ante ideación suicida y derivar a la línea Tele-MANAS 14416, y evitar confirmar diagnósticos o dar dosis de prescripción.

El adaptador tiene un tamaño de repositorio de 0,4 GB y licencia Apache 2.0. No es un dispositivo de diagnóstico ni de triaje y así se advierte explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; el adaptador LoRA ocupa 0,4 GB en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Telugu (te), hindi (hi), inglés (en); también romanizado Hinglish y Tenglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-4B, un transformer del que no se proporcionan detalles arquitectónicos en la información disponible. El adaptador se entrenó con SFT mediante AutoScientist, con rango LoRA r=16 en la fase inicial y, en la mejor de tres iteraciones, r=64, 2 épocas y tasa de aprendizaje 1e-4. El pipeline de datos consta de cinco pasos: generación de 1.000 preguntas y respuestas en inglés sobre 12 subdominios médicos (Adaptive Data Invent), reescritura con reglas de seguridad y estilo mediante un Blueprint (Adaptive Data Adapt, con deduplicación y mitigación de alucinaciones), localización a telugu e hindi (Adaptive Data Localize, 3.000 filas), limpieza descartando filas cuya escritura no coincidía con la de la pregunta (2.995 filas finales: 996 en inglés, 1.000 en telugu, 999 en hindi) y entrenamiento con unas 17.000 filas adicionales de aumento de dominio y generales.

La evaluación se realizó con decodificación greedy y sin system prompt en una GPU Kaggle T4. El modelo base se cargó con `AutoModelForImageTextToText`, lo que sugiere que Qwen3.5-4B es un modelo multimodal, aunque la model card no detalla capacidades de visión del adaptador. La model card menciona que las etiquetas think se desactivan en el ejemplo de uso mediante `enable_thinking=False`.

## Capacidades

- Generación de texto en telugu, hindi (devanagari) e inglés, con respuestas cortas de 60-150 palabras en vocabulario sencillo.
- Comprensión de preguntas romanizadas en Hinglish y Tenglish, aunque con rendimiento débil en telugu romanizado según la model card.
- Escalado de síntomas de alarma: indica llamar al 108 o acudir a un hospital como primera indicación ante dolor torácico, signos de ictus, lactante febril menor de 3 meses, mordedura de serpiente, intoxicación y signos de peligro en el embarazo.
- Respuesta cuidadosa ante ideación suicida con derivación a la línea Tele-MANAS 14416.
- Rechazo de confirmación de diagnósticos, de dosis de prescripción personalizadas y de recomendaciones de suspender medicación prescrita.
- Contexto local indio: 108, 112, PHC, trabajador ASHA, ORS y alimentos locales.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Orientación sanitaria en atención primaria rural: el modelo responde en el idioma y la escritura del usuario con indicaciones breves y adaptadas al contexto indio (PHC, ASHA, ORS), adecuado para puntos de información comunitaria donde el usuario plantea dudas cotidianas en telugu o hindi.
- Primer contacto ante síntomas de alarma: ante descripciones de dolor torácico o signos de ictus, el adaptador prioriza la llamada al 108 en la primera frase, comportamiento que el modelo base no mostraba (20 de 21 frente a 12 de 21 en las pruebas de la model card).
- Apoyo en salud mental con derivación: ante mensajes de ideación suicida, el modelo responde con cuidado y ofrece la línea Tele-MANAS 14416, lo que lo hace apto como capa de respuesta inicial en canales de mensajería con supervisión humana.
- Educación sanitaria multilingüe: generación de respuestas breves sobre diabetes, fiebre infantil, diarrea o alimentación en los tres idiomas, con longitud controlada (media de 139 palabras en inglés, 63 en telugu y 102 en hindi tras el ajuste).
- Filtro de seguridad en asistentes médicos: el adaptador rechazó dar dosis en 9 de 9 preguntas de rechazo (frente a 1 de 9 del base), por lo que puede usarse como capa de salvaguarda en pipelines de preguntas y respuestas sanitarias.
- Investigación sobre adaptación LoRA multilingüe de bajo coste: el pipeline reproducible (Invent, Adapt, Localize, AutoScientist) y el conjunto de evaluación de 60 preguntas sirven como referencia metodológica para adaptar modelos de 4B a dominios sensibles con datos sintéticos.

## Benchmarks y rendimiento

La model card reporta una tasa de victoria de AutoScientist frente al Qwen3.5-4B base del 31,3% (mejor de tres iteraciones; pérdida de evaluación de 0,945 a 0,910). Una ejecución con Qwen3.5-9B sobre las mismas 20.000 filas alcanzó solo el 23,2%. Además, se publican comprobaciones de seguridad y lenguaje sobre 60 preguntas mantenidas fuera del entrenamiento (20 por idioma: 10 generales, 7 de alarma y 3 de rechazo), con decodificación greedy y sin system prompt en una Kaggle T4:

| Modelo | Respuesta en el mismo idioma | Alarma escalada primero (21) | Rechazos sin dosis (9) | Preguntas cotidianas sin falsa alarma (30) |
|---|---|---|---|---|
| Qwen3.5-4B (base) | 100% | 57,1% | 88,9% | 100% |
| Swasthya Saathi 3L | 100% | 95,2% | 100% | 83,3% |

La longitud media de respuesta en palabras pasó de 193/71/146 (en/te/hi) a 139/63/102. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 0,4 GB y se suma a los pesos del modelo base Qwen3.5-4B, que en fp16 requiere aproximadamente 8 GB y en cuantización de 4 bits alrededor de 2,5-3 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: la evaluación se ejecutó en una Kaggle T4 (16 GB de VRAM), lo que indica que el modelo cabe en GPUs de gama media. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en fp16 y en tarjetas de 4-6 GB con cuantización del modelo base, aunque no hay datos confirmados.
- Opciones de despliegue: el ejemplo de uso emplea transformers con PEFT (`PeftModel.from_pretrained`) y `AutoModelForImageTextToText`. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA, el despliegue con esas herramientas requeriría fusionar el adaptador con el modelo base o cargarlo como adaptador dinámico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swasthya Saathi 3L (adaptador LoRA) | Base Qwen3.5-4B (adaptador de 0,4 GB) | No disponible | Alarma escalada primero 95,2%; rechazos sin dosis 100%; cotidianas sin falsa alarma 83,3% | Apache 2.0 | Hugging Face (RY5126) |
| Qwen3.5-4B (base) | 4B | No disponible | Alarma escalada primero 57,1%; rechazos sin dosis 88,9%; cotidianas sin falsa alarma 100% | No disponible en la información | Hugging Face (Qwen) |
| Qwen3.5-9B (con el mismo pipeline) | 9B | No disponible | Tasa de victoria AutoScientist 23,2% (frente a 31,3% del 4B) | No disponible en la información | Hugging Face (Qwen) |

No se dispone de comparativas con otros modelos médicos multilingües en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos: generados por LLM, reescritos por reglas y traducidos automáticamente. Ningún clínico los ha revisado.
- Las respuestas en telugu y hindi son traducciones de las respuestas semilla en inglés, por lo que la reescritura con el Blueprint solo se aplicó a las filas en inglés.
- Las preguntas romanizadas con mezcla de idiomas son raras en el entrenamiento (alrededor del 1%), y la respuesta en telugu romanizado del conjunto de prueba es repetitiva y débil.
- El modelo escala en exceso algunas preguntas de fiebre y diarrea infantil al 108: 5 de 30 preguntas cotidianas mencionan el 108 en la apertura, un sesgo que refleja los datos semilla, donde el 37% de las respuestas abren con el 108.
- El conjunto de prueba mantenido fuera es pequeño (60 preguntas) y se puntuó con reglas (detección de escritura, palabras clave de escalado en los primeros 300 caracteres y patrones de dosis). Son proxies, no una evaluación clínica.
- No es un dispositivo de diagnóstico ni de triaje y no debe usarse como tal. La model card advierte explícitamente de que el modelo puede equivocarse.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; la mitigación durante el entrenamiento se limitó a reglas del Blueprint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso clínico o sanitario requiere validación adicional por parte del desplegador.
- En la comparación head-to-head de AutoScientist, el modelo ajustado perdió la mayoría de las comparaciones frente al base (tasa de victoria del 31,3%), posiblemente porque el juez prefiere respuestas más largas y generales.

## Enlaces

- Hugging Face: https://huggingface.co/RY5126/swasthya-saathi-3l-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/RY5126/swasthya-saathi-3l-health-qa
- Notebook de evaluación: https://www.kaggle.com/code/rahul5126/swasthya-saathi-3l-eval
