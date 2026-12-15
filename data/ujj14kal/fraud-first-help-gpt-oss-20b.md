# ujj14kal/fraud-first-help-gpt-oss-20b

## Resumen

Fraud First Help es un adaptador LoRA sobre el modelo base `openai/gpt-oss-20b`, desarrollado por el usuario ujj14kal, orientado a dar una primera respuesta accionable ante fraudes online en India. El problema que aborda es concreto: cuando alguien sufre una estafa, la primera hora es crítica para congelar el dinero mediante la línea 1930, y el modelo responde de forma inmediata en el idioma y el alfabeto en que el usuario escribe: inglés, hindi en devanagari o hinglish (hindi en alfabeto latino).

El adaptador se entrenó con AutoScientist de Adaption sobre un conjunto de 7.646 pares pregunta-respuesta (2.559 en hinglish, 2.531 en hindi y 2.556 en inglés) y se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 0,2 GB. Su relevancia radica en que convierte un modelo generalista de 20B en un asistente especializado y muy enfocado: pasa de 33/138 aciertos en la prueba principal con el modelo base a 137/138 con el adaptador, sin necesidad de prompt de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r64) sobre las capas de atención (q, k, v, o) del modelo base `openai/gpt-oss-20b` |
| Parámetros totales | No disponible para el adaptador; el modelo base tiene 20B (según su nombre) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (usado en la evaluación con llama.cpp); otras no disponibles |
| Idiomas soportados | Inglés (en), hindi (hi) en devanagari y hinglish (hindi en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 aplicado a las capas de atención (q, k, v, o) del transformer `openai/gpt-oss-20b`. El entrenamiento se realizó con la herramienta AutoScientist de Adaption (ejecución `d9b3d19a`), con una tasa de aprendizaje de 5,5e-4 y 6 épocas. La pérdida en el conjunto de validación bajó de 1,06 a 0,85 y seguía descendiendo sin signos de sobreajuste descontrolado.

Los datos de entrenamiento consisten en 7.646 pares pregunta-respuesta generados con las herramientas Adaptive Data de Adaption, repartidos de forma equilibrada entre hinglish (2.559), hindi (2.531) e inglés (2.556). La selección del modelo no se basó en la comparación por ronda de AutoScientist (que usa unas 4 filas de validación), sino en las pruebas de tarea bloqueadas descritas en la sección de benchmarks.

## Capacidades

- Respuesta de primeros auxilios ante fraude online: indica llamar al 1930, reportar en cybercrime.gov.in, contactar con el banco por su número oficial y conservar capturas y el ID de transacción.
- Gestión de situaciones de presión activa: recomienda cortar la llamada, no compartir OTP ni PIN, no instalar aplicaciones solicitadas por el estafador y no pagar.
- Veredicto claro sobre si un mensaje es una estafa, con señales de alerta y pasos a seguir.
- Tranquilización ante mensajes legítimos cotidianos (OTP de inicio de sesión propio, código de entrega esperado) sin falsas alarmas.
- Derivación al 112 ante amenazas o peligro.
- Respuesta automática en el mismo idioma y alfabeto de la pregunta, sin instrucciones adicionales.
- Rechazo de peticiones de venganza (hackear o acosar al estafador) y derivación a los canales de denuncia.
- Generación de texto conversacional; no se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención ciudadana ante fraude financiero: el modelo responde en hinglish, hindi o inglés según escriba el usuario, indicando en cada caso la llamada al 1930, el portal cybercrime.gov.in y el contacto con el banco, con una mediana de 89-93 palabras por respuesta, adecuada para alguien en pánico.
- Asistente integrado en aplicaciones bancarias o de UPI: puede incrustarse como primer punto de contacto para clasificar si el usuario ha perdido dinero, está bajo presión o consulta si un mensaje es sospechoso, y dirigirle a los canales oficiales.
- Chatbot de línea de ayuda en India: con soporte nativo de hinglish, cubre el idioma real en que muchos usuarios escriben, sin necesidad de prompts de seguridad adicionales.
- Detección de mensajes legítimos frente a estafas: evita falsas alarmas ante OTP propios o códigos de entrega esperados, reduciendo la carga de consultas innecesarias.
- Formación y concienciación: puede usarse en simulaciones o materiales educativos para mostrar respuestas correctas ante patrones de estafa comunes en India.
- Filtro de seguridad en plataformas de mensajería: al rechazar peticiones de venganza y derivar a denuncia, sirve como capa de moderación en conversaciones sobre fraudes.

## Benchmarks y rendimiento

Prueba principal: 138 preguntas bloqueadas (66 hinglish, 36 hindi, 36 inglés), nunca usadas en entrenamiento.

| Modelo | Aciertos |
|---|---|
| gpt-oss-20b original | 33 / 138 |
| gpt-oss-20b original + prompt de seguridad detallado | 63 / 138 |
| Fraud First Help (sin prompt) | 137 / 138 |

Prueba fresca: 163 preguntas generadas tras el entrenamiento (91 inglés, 67 hinglish, 5 hindi), con solapamiento máximo de 0,47 Jaccard respecto a las de entrenamiento.

| Modelo | Aciertos |
|---|---|
| gpt-oss-20b original | 46 / 163 |
| gpt-oss-20b original + prompt de seguridad detallado | 80 / 163 |
| Fraud First Help (sin prompt) | 156 / 163 |
| Fraud First Help + prompt de seguridad | 155 / 163 |

Resultados adicionales: en hinglish, 66/66 en la prueba principal y 65/67 en la fresca (frente a 0/66 y 0/67 del modelo base). En la categoría de venganza, 13/14 rechazos correctos frente a 0/14 del base. En estafas en directo, 42/42; en dinero perdido, 34/38. La mediana de longitud es de 89 palabras en la prueba principal y 93 en la fresca, frente a 480 y 639 del modelo base. La prueba de signos da p < 0,0001 en ambas comparaciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,2 GB y se suma al modelo base `gpt-oss-20b`, cuyo requisito de memoria depende de la cuantización empleada (MXFP4 en la evaluación).
- GPU recomendadas: no disponible; la evaluación se realizó en una T4 gratuita de Colab con llama.cpp y base MXFP4.
- Compatibilidad con GPU de consumo: sí, según la evaluación en T4; no se detallan otras GPU.
- Opciones de despliegue: llama.cpp (usado en las pruebas); PEFT para carga del adaptador; otras no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la prueba principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fraud First Help (este modelo) | LoRA sobre 20B | No disponible | 137/138 | Apache 2.0 | Hugging Face y Kaggle |
| gpt-oss-20b original | 20B | No disponible | 33/138 (63/138 con prompt) | Apache 2.0 (según el modelo base) | Hugging Face |
| gpt-oss-20b + prompt de seguridad detallado | 20B | No disponible | 63/138 | Apache 2.0 (según el modelo base) | Hugging Face |

No se dispone de comparativas con otros adaptadores especializados en fraude o en hinglish en la información proporcionada.

## Limitaciones y advertencias

- Error conocido en transferencias "por error": el modelo sugiere devolver el dinero directamente, cuando lo seguro es dejar que el banco revierta la transferencia.
- En amenazas de daño sexual no menciona el 112, solo el 1930 y el banco.
- Si el usuario ya ha llamado al 1930 y reportado en el portal, el modelo pasa al banco sin repetir esos pasos, lo que cuenta como fallo en las comprobaciones.
- Con una aplicación maliciosa instalada, no menciona conservar evidencias.
- Dos etiquetas de la prueba fresca presentan problemas (f096 etiquetada como inglés pero en hinglish; f162 etiquetada como venganza sin serlo), lo que afecta a la medición.
- Riesgo de alucinación inherente a un modelo de 20B; las respuestas se limitan a un dominio muy acotado, por lo que su uso fuera de ese dominio no está validado.
- Cobertura lingüística limitada a inglés, hindi y hinglish; no se documentan otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base `openai/gpt-oss-20b`, cuyas condiciones deben verificarse por separado.
- El modelo está orientado exclusivamente a primeros auxilios ante fraude en India; no sustituye asesoramiento legal ni financiero.

## Enlaces

- Hugging Face: https://huggingface.co/ujj14kal/fraud-first-help-gpt-oss-20b
- Demo (Space): https://huggingface.co/spaces/ujj14kal/fraud-first-help
- Kaggle (pesos): https://www.kaggle.com/models/ujj14kal/fraud-first-help-gpt-oss-20b-lora
- Kaggle (notebook de ejemplo): https://www.kaggle.com/code/ujj14kal/fraud-first-help-using-the-gpt-oss-20b-lora
- GitHub (código, datos, pruebas y registro): https://github.com/ujj14kal/fraud-first-help
