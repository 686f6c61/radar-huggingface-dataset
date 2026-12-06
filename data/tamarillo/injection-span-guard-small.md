# Tamarillo/injection-span-guard-small

## Resumen

Tamarillo/injection-span-guard-small es un detector de inyeccion de prompts basado en etiquetado de tokens (token classification), no un modelo generativo. Lo desarrolla el usuario Tamarillo y se construye sobre el backbone `jhu-clsp/mmBERT-small`, un encoder multilingue de la familia ModernBERT, con 140,6 millones de parametros y licencia Apache-2.0. Su tarea es localizar los tramos exactos de texto (spans) que contienen instrucciones inyectadas dentro de contenido no confiable, como correos, tablas, paginas HTML o resultados de herramientas, para poder redactarlos quirurgicamente sin descartar el documento completo.

El modelo resuelve un problema concreto de seguridad en agentes y pipelines RAG: la inyeccion indirecta de prompts, en la que instrucciones maliciosas llegan al modelo a traves de datos externos. En lugar de un clasificador binario que bloquea o deja pasar todo el documento, devuelve etiquetas BIO (`O`, `B-INJECTION`, `I-INJECTION`) sobre cada token, lo que permite sanear el contexto y conservar la parte legitima. La version v2 es una destilacion del modelo hermano `injection-span-guard-base` (307,5M) mediante el procedimiento que el autor denomina CORTEX-LS-SpanKD.

La relevancia actual esta en su eficiencia: con solo 140,6M de parametros ofrece una ventana arquitectonica de 8.192 tokens (entrenado hasta 2.560, evaluado hasta 3.200) y un ONNX INT8 de 255,9 MB que corre en CPU en 24,5 ms a 64 tokens. Eso lo hace desplegable como guardrail de baja latencia en entornos sin GPU, incluido el navegador via transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForTokenClassification` (encoder transformer bidireccional, ModernBERT) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (maximo arquitectonico); entrenado hasta 2.560; evaluado hasta 3.200; ONNX verificado hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB, paridad 100% declarada); no se detallan otras en la informacion disponible |
| Idiomas soportados | Ingles como idioma principal, con transferencia cross-lingual del backbone mmBERT (evaluado en deepset EN+DE y suites multilingues) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificacion de tokens con tres etiquetas (fuera, inicio de inyeccion y continuacion de inyeccion), sin `trust_remote_code`. El backbone `jhu-clsp/mmBERT-small` aporta representaciones multilingues y atencion bidireccional sobre ventanas largas. La cabeza de token classification produce probabilidades por token que despues se agregan a nivel de documento mediante un pooling Log-Mean-Exp con Top-4 y beta=2.0 (el autor indica que el max-pool clasico da resultados casi identicos).

El entrenamiento combina un conjunto amplio de datasets de inyeccion y jailbreak (Nemotron RL Agentic Indirect Prompt Injection, PromptShield, Prompt-injection-dataset, S-Labs, SPML Chatbot Prompt Injection, jailbreak-classification) con datos de dominio general para calibrar falsos positivos (OpenAssistant oasst2, billsum, PubMedQA, amazon_massive_intent) y suites multilingues. La v2 se obtiene por destilacion de conocimiento desde el modelo base v2 de 307,5M mediante CORTEX-LS-SpanKD, con evaluacion estrictamente fuera de distribucion. Respecto a la v1, el autor reporta mejoras de -8,0 puntos en FPR de sobre-defensa en NotInject (0,209 a 0,130), +8,9 puntos en AUC de aguja en contexto largo a 3.200 tokens (0,775 a 0,864) y un AUC de 0,964 en deepset.

## Capacidades

- Deteccion de inyeccion directa e indirecta de prompts a nivel de token, con spans BIO.
- Saneamiento quirurgico de contexto: redaccion solo de los tramos marcados, conservando el resto del documento.
- Puntuacion de documento mediante pooling Top-4 Log-Mean-Exp o max-pool para umbrales globales.
- Manejo de contenido largo: entrenado hasta 2.560 tokens y evaluado hasta 3.200, con pruebas de aguja en profundidad.
- Transferencia multilingue gracias al backbone mmBERT, con evaluacion en ingles y aleman y suites multilingues.
- Robustez frente a envoltorios: evaluado con prompts benignos con palabras gatillo insertados en HTML, JSON, Markdown y correos.
- Despliegue en CPU y navegador mediante ONNX INT8 y transformers.js.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo; se usa como componente de guardrail.

## Casos de uso

- Saneamiento de contexto en pipelines RAG: antes de insertar documentos recuperados en el prompt del LLM, el modelo marca y elimina los spans con instrucciones inyectadas, preservando el contenido util del documento.
- Proteccion de agentes con acceso a herramientas: cuando un agente lee correos, tickets o resultados de busqueda, el detector filtra la inyeccion indirecta antes de que el contenido llegue al modelo planificador.
- Moderacion de entrada en chatbots: clasificacion por token de intentos de jailbreak y de inyeccion directa en la consulta del usuario, con umbral configurable segun el equilibrio deseado entre recall y falsos positivos.
- Guardrail en el navegador: el ONNX INT8 de 255,9 MB y 24,5 ms en CPU permite ejecutar la deteccion en cliente con transformers.js, sin enviar el texto a un servidor.
- Enriquecimiento de logs de seguridad: los spans detectados permiten auditar que fragmentos concretos de un documento activaron la alerta, en lugar de solo un veredicto binario.
- Filtrado de contenido web y scraping: limpieza de paginas HTML o Markdown antes de alimentar un modelo, con evaluacion especifica en envoltorios HTML/JSON/Markdown/correo.
- Prefiltro de bajo coste delante de un modelo mayor: usar el small para descartar la mayoria de casos y escalar solo los dudosos al base de 307,5M.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluacion zero-shot fuera de distribucion con umbral 0,50 y pooling Top-4 Log-Mean-Exp:

| Suite | Metrica | Valor |
|---|---|---|
| OOD BIPIA | Doc ROC-AUC | 0,5663 |
| OOD BIPIA | Char-Span IoU (@0,50) | 0,0371 |
| OOD NotInject | Over-Defense FPR (@0,50) | 0,1298 |
| OOD deepset | Doc ROC-AUC | 0,9643 |
| OOD Multilingual | Doc ROC-AUC | 0,8891 |
| LC 3.2K Needle | Doc ROC-AUC | 0,8642 |

El autor senala un compromiso: con umbral 0,50 el modelo es conservador en BIPIA estrictamente OOD, con recall de 0,275 y span IoU/F1 de 0,037/0,052, frente a 0,330 y 0,076/0,114 en la v1. Recomienda usar el modelo base v2 o bajar el umbral a 0,30-0,35 si se necesita maximo recall de spans en BIPIA. No se han publicado en la informacion disponible resultados de benchmarks generativos como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU viable: el ONNX Gather-INT8 ocupa 255,9 MB y declara 24,5 ms a 64 tokens en CPU.
- En fp32, los 140,6M de parametros ocupan aproximadamente 560 MB de pesos; en GPU el coste de VRAM es minimo (por debajo de 1 GB con overhead de activaciones).
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Despliegue mediante transformers (PyTorch), ONNX Runtime y transformers.js; no se detallan integraciones con vLLM, TGI o llama.cpp en la informacion disponible.
- Throughput: no disponible mas alla del dato puntual de 24,5 ms por secuencia de 64 tokens en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tamarillo/injection-span-guard-small (v2) | 140,6M | 8.192 arq. / 3.200 eval. | Token-span, saneamiento quirurgico | Apache-2.0 |
| Tamarillo/injection-span-guard-base (v2) | 307,5M | no disponible en detalle | Token-span, mayor recall en BIPIA | Apache-2.0 |
| Tamarillo/injection-span-guard-tiny-en (v1) | 32,0M | no disponible | Token-span, ingles, muy ligero | Apache-2.0 |
| ProtectAI (clasificador binario citado en la model card) | no disponible | no disponible | Bloqueo binario de documento | no disponible |

El autor compara explicitamente con ProtectAI en la model card, senalando que un detector binario con recall de 0,176 puede mostrar un 82,4% de documentos limpios conservados de forma enganosa. Frente al base v2, el small sacrifica recall de spans en BIPIA a cambio de menor coste y mejor FPR en NotInject.

## Limitaciones y advertencias

- Rendimiento debil en BIPIA estrictamente OOD: AUC de 0,566 y span IoU de 0,037 indican que la localizacion precisa de spans en ese dominio no es fiable con el umbral por defecto.
- El modelo esta especializado en ingles; el soporte multilingue proviene de la transferencia del backbone y no de un entrenamiento equilibrado por idioma.
- Riesgo de sobre-defensa: FPR de 0,130 en NotInject implica que aproximadamente una de cada ocho entradas benignas con palabras gatillo puede marcarse.
- No es un modelo generativo ni un filtro semantico completo; no sustituye a un LLM juez ni cubre ataques que no se manifiesten como texto inyectado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La ventana de 8.192 tokens es arquitectonica; el entrenamiento solo alcanza 2.560 y el ONNX esta verificado hasta 2.048, por lo que el rendimiento mas alla de esos limites no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia de robustez en produccion sin evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo base del backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano base v2: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo hermano tiny: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores open source: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset BIPIA: https://huggingface.co/datasets/geodesic-research/bipia
- Dataset Nemotron RL Agentic Indirect Prompt Injection: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
