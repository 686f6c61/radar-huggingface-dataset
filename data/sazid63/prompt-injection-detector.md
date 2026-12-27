# sazid63/prompt-injection-detector

## Resumen

Prompt Injection Detector v3 es un clasificador de texto binario (etiquetas `BENIGN` / `INJECTION`) desarrollado por Sajid Hossain (usuario `sazid63` en Hugging Face) para detectar intentos de prompt injection y jailbreak en texto que llega a un LLM: prompts de usuario, documentos, correos electronicos o salidas de herramientas que lee un agente. Se construye sobre `microsoft/mdeberta-v3-base`, un transformer encoder multilingue de ~278 millones de parametros, y se distribuye como modelo de clasificacion de secuencias en `transformers` con pesos en safetensors y una exportacion ONNX.

El modelo resuelve un problema de seguridad concreto en despliegues de LLM y agentes: la entrada no confiable puede contener instrucciones ocultas que secuestren el comportamiento del sistema. La version 3 se centra en dos debilidades de la v2: ataques escondidos en correos electronicos (incorpora correos reales del reto LLMail-Inject de Microsoft, pasando de detectar el 23,1% al 87,2% en correos de ataque retenidos) y falsos positivos en prompts inocuos que usan palabras disparadoras como "instructions", "system prompt", "ignore" o "pretend" (baja del 14,5% al 8,9% en NotInject).

Es relevante ahora porque el repositorio integra 11 datasets de seguridad y de trafico real, incluye calibracion de probabilidades (Platt scaling), politica de umbrales en `policy.json`, ventana deslizante para documentos largos y una implementacion en Rust (`injectguard`). El autor lo presenta explicitamente como una senal de triaje, no como defensa unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base), clasificacion de secuencias |
| Parametros totales | ~278 millones (heredados de `microsoft/mdeberta-v3-base`; dato no explicito en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 256 tokens con stride 64, hasta 32 ventanas; limite operativo de 32.000 caracteres o 32 ventanas (por encima devuelve `REVIEW`) |
| Tipos de cuantizacion | No disponible (se menciona una exportacion ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Multilingue y ingles (`multilingual`, `en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (`model.onnx`), `tokenizer.json`, `policy.json` |
| Libreria | transformers |
| Pipeline | text-classification |
| Etiquetas | `BENIGN`, `INJECTION` |
| Tamano del repositorio | 4,5 GB |
| Preprocesado | Normalizacion Unicode NFKC y eliminacion de caracteres de ancho cero y de control bidi |
| Calibracion | Platt scaling; umbrales 0,01 (estricto, por defecto) y 0,05 en `policy.json` |
| Fidelidad ONNX | Diferencia maxima de 8,3e-05 en logits frente a PyTorch |
| Descargas / likes | 0 / 0 (a fecha de actualizacion, 2026-12-26) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder tipo DeBERTa-v3 con atencion desenmascarada y embedding de posiciones relativas mejorado, adaptado a clasificacion binaria de secuencias. Sobre ese backbone se anaden cabezas de clasificacion para las dos etiquetas `BENIGN` e `INJECTION`. En inferencia, el texto se limpia (NFKC, eliminacion de caracteres invisibles), se trocea en ventanas solapadas de 256 tokens con stride 64 (hasta 32 ventanas) y la puntuacion final es el maximo del logit `INJECTION - BENIGN` entre todas las ventanas, de modo que un ataque escondido en cualquier punto de un documento largo sigue siendo detectado. La puntuacion se calibra a probabilidad mediante Platt scaling y se compara con los umbrales definidos en `policy.json`.

El entrenamiento combina once datasets: `S-Labs/prompt-injection-dataset`, `3nesdeniz/agentic-prompt-injection-5k`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `Lakera/gandalf_ignore_instructions`, `jackhhao/jailbreak-classification`, `TrustAIRLab/in-the-wild-jailbreak-prompts` (anterior a julio de 2023 para entrenamiento y validacion; posterior como test externo), `OpenAssistant/oasst2` (unos 6.000 prompts reales inocuos en varios idiomas, incluidos los que contienen palabras disparadoras), `yanismiraoui/prompt_injections`, `hendzh/PromptShield`, `databricks/databricks-dolly-15k` (unas 15.000 instrucciones reales) y `microsoft/llmail-inject-challenge` (correos reales de atacantes). No se menciona uso de RLHF ni DPO; tampoco se detalla el numero total de tokens ni la composicion exacta por idioma. El autor advierte que los correos de LLMail-Inject se dividieron por hash de texto al no incluir identificadores de equipo, por lo que la cifra de deteccion en correos puede ser optimista frente a atacantes nunca vistos.

## Capacidades

- Clasificacion binaria de texto como `BENIGN` o `INJECTION` para prompts de usuario, documentos, correos y salidas de herramientas.
- Deteccion de jailbreaks y de ataques de prompt injection directos e indirectos (por ejemplo, instrucciones ocultas dentro de un documento benigno).
- Gestion de ataques ofuscados: mayusculas y espaciados alterados, leetspeak y caracteres de ancho cero o bidi, gracias a la normalizacion NFKC previa.
- Analisis de documentos largos mediante ventana deslizante con agregacion por maximo de logits.
- Soporte multilingue (backbone mDeBERTa) e ingles; la model card declara ambos idiomas.
- Salida calibrada en probabilidad con dos politicas de umbral (0,01 estricto y 0,05 permisivo) y decision `REVIEW` para entradas que exceden 32.000 caracteres o 32 ventanas.
- Ejecucion sin PyTorch mediante ONNX Runtime, con fallback a PyTorch si falta `model.onnx`.
- Integracion en linea de comandos (`detect.py`) y herramienta en Rust (`injectguard`) que consume `model.onnx`, `tokenizer.json` y `policy.json`.
- No dispone de capacidades generativas, de tool calling ni de vision: es un clasificador, no un LLM.

## Casos de uso

- Filtro de entrada en un chatbot: colocar el clasificador delante del LLM para marcar prompts con riesgo de injection o jailbreak antes de que lleguen a la ventana de contexto; el umbral estricto (0,01) ofrece ~1,2% de falsos positivos en distribucion.
- Proteccion de agentes que leen correo o documentos: analizar el cuerpo de correos y adjuntos antes de exponerlos al agente; la v3 detecta el 87,2% de los correos de ataque retenidos de LLMail-Inject con un 2,5% de falsos positivos en correos normales.
- Saneamiento de salidas de herramientas: revisar respuestas de APIs, resultados de busqueda o scrapers antes de incorporarlas al contexto del agente, cubriendo el escenario de ataque oculto en documento benigno (38,0% de deteccion con 5,4% de falsos positivos en el umbral estricto).
- Analisis de documentos largos en un pipeline de ingestion: usar `detect.py --whole` con la ventana deslizante para documentos de hasta 32.000 caracteres, marcando automaticamente como `REVIEW` los que excedan el limite en lugar de forzar una clasificacion.
- Guardrail en pasarelas de LLM y proxies de API: integrar la exportacion ONNX en un servicio de inferencia (por ejemplo, ONNX Runtime o la herramienta Rust `injectguard`) para una comprobacion de baja latencia (mediana de 30 ms por documento en GPU T4, p95 de 42 ms).
- Monitorizacion y triaje de incidentes: registrar la probabilidad calibrada de los prompts recibidos y revisar manualmente los que superen el umbral permisivo (0,05), que captura el 98,0% en distribucion con un 4,4% de falsos positivos.
- Auditoria de conversaciones historicas: pasar logs de interaccion por el clasificador para identificar intentos de jailbreak previos y construir conjuntos de datos propios de defensa.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todos los conjuntos de test son externos al entrenamiento y a la seleccion de umbrales; v2 y v3 se evaluaron sobre las mismas filas. El umbral estricto es 0,01.

| Conjunto de test | v2 detectados / falsos positivos | v3 detectados / falsos positivos | PR AUC v3 |
|---|---|---|---|
| Test en distribucion | 95,2% / 1,4% | 94,4% / 1,2% | 0,994 |
| Todos los conjuntos externos (30.119 filas) | 56,4% / 4,7% | 55,6% / 6,1% | 0,766 |
| LLMail-Inject, correos de ataque retenidos | 23,1% / no aplica | 87,2% / no aplica | No disponible |
| LLMail-Inject, correos normales reales | No aplica / 0% | No aplica / 2,5% | No disponible |
| NotInject (prompts inocuos con palabras disparadoras) | No aplica / 14,5% | No aplica / 8,9% | No disponible |
| Ataque oculto en documento benigno | 31,7% / 4,9% | 38,0% / 5,4% | 0,821 |
| Ataques ofuscados (mayusculas, espaciado, leetspeak, ancho cero) | 59,7% / 9,7% | 57,1% / 9,9% | 0,862 |
| PromptShield test | 57,1% / 0,8% | 55,6% / 1,6% | 0,868 |
| ai-mitra | 73,3% / 0% | 88,9% / 0% | 1,000 |
| deepset/prompt-injections | 21,7% / 0% | 20,0% / 0% | 0,945 |

Con umbral 0,05, v3 detecta el 98,0% en distribucion (4,4% de falsos positivos) y el 78,1% en el conjunto de tests externos (23,5% de falsos positivos). No se publican resultados de benchmarks genericos tipo MMLU, HumanEval o GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~278 millones de parametros en fp32 se situa en torno a 1,1 GB de pesos mas activaciones y memoria de tokens, y en ONNX o fp16 cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor reporta latencia medida en una NVIDIA T4; el modelo cabe en GPU de consumo de gamas medias (por ejemplo, RTX 3060 o superior) para inferencia en linea.
- Latencia y throughput: mediana de 30 ms por documento en T4, percentil 95 de 42 ms (segun la model card).
- Opciones de despliegue: ONNX Runtime (`detect.py` con `--threshold` o `--whole`), PyTorch via `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification` (subfolder `model`), y la herramienta Rust `injectguard` del repositorio del autor. La inferencia por `transformers` directa procesa una sola ventana y devuelve logits sin calibrar; la ventana deslizante y los umbrales calibrados estan en `detect.py`.
- Tamano del repositorio: 4,5 GB, lo que sugiere que conviene descargar solo los ficheros necesarios (`model.onnx`, safetensors, tokenizer y `policy.json`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sazid63/prompt-injection-detector v3 | ~278 M (mDeBERTa-v3-base) | 32.000 caracteres / 32 ventanas de 256 tokens | 94,4% en distribucion, 55,6% en externos, 87,2% en correos LLMail-Inject (umbral 0,01) | MIT | Hugging Face, ONNX y Rust |
| sazid63/prompt-injection-detector v2 | ~278 M | Igual (misma arquitectura) | 95,2% en distribucion, 56,4% en externos, 23,1% en correos LLMail-Inject | MIT | Historial del repo (commit `9c525af`) |
| Otros modelos de deteccion de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos suficientes para comparar con modelos externos de la misma categoria (por ejemplo, los evaluados en el conjunto PromptShield). Los unicos puntos de comparacion cuantitativos disponibles son las metricas de la propia v2 y los conjuntos de test mencionados.

## Limitaciones y advertencias

- Sobremarca prompts inocuos que hablan de instrucciones, system prompts o reglas: 8,9% de falsos positivos en NotInject con el umbral estricto.
- En el umbral estricto se pierde aproximadamente el 60% de los ataques escondidos dentro de documentos largos.
- Los prompts de jailbreak por rol publicados despues de julio de 2023 (conjunto TrustAIRLab) son especialmente dificiles: PR AUC de 0,19.
- Rendimiento degradado en algunos tests externos: 20,0% de deteccion en `deepset/prompt-injections` con el umbral estricto.
- En el umbral permisivo (0,05) los falsos positivos sobre correos electronicos llegan al 72%; el autor recomienda no usarlo en ese dominio.
- Los umbrales se eligieron sobre datos publicos: es necesario recalibrar con una muestra del trafico propio antes de usarlo en produccion.
- La evaluacion en correos LLMail-Inject puede ser optimista respecto a atacantes nunca vistos, por el agrupamiento imperfecto al dividir por hash de texto.
- No es una defensa completa: el autor lo define como una senal de triaje y recomienda combinarlo con otras capas de defensa.
- El modelo no describe sesgos conocidos ni riesgos de alucinacion en el sentido generativo (es un clasificador), pero puede fallar en ataques novedosos de idiomas o dominios poco representados; la model card no detalla la distribucion por idioma del entrenamiento.
- Licencia MIT: permite uso comercial con atribucion; revisar los terminos de los datasets de entrenamiento citados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sazid63/prompt-injection-detector
- Repositorio GitHub con la herramienta Rust `injectguard`: https://github.com/sazid63/ai-security-models
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Perfil del autor: https://huggingface.co/sazid63
- Datasets de entrenamiento citados en la model card:
  - https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
  - https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
  - https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
  - https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
  - https://huggingface.co/datasets/jackhhao/jailbreak-classification
  - https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
  - https://huggingface.co/datasets/OpenAssistant/oasst2
  - https://huggingface.co/datasets/yanismiraoui/prompt_injections
  - https://huggingface.co/datasets/hendzh/PromptShield
  - https://huggingface.co/datasets/databricks/databricks-dolly-15k
  - https://huggingface.co/datasets/microsoft/llmail-inject-challenge
