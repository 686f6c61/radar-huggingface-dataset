# Tamarillo/prompt-injection-guard-tiny-en

## Resumen

Tamarillo/prompt-injection-guard-tiny-en es un clasificador de texto en ingles disenado para detectar inyecciones de prompt, tanto directas como indirectas, en aplicaciones con LLM. Lo desarrolla Tamarillo y se publica bajo licencia Apache 2.0. El modelo resuelve el problema de los guardrails de seguridad en pipelines de IA: clasifica una entrada como SAFE o INJECTION antes de que llegue al modelo generativo, con soporte para ataques embebidos en respuestas de herramientas y documentos largos.

Arquitectura ModernBERT (Ettin encoder) de 32.031.746 parametros, lo que lo situa en la categoria "tiny". Su ventaja principal es la longitud de contexto: ha sido evaluado hasta 6.144 tokens, frente a los 512 tokens tipicos de los clasificadores DeBERTa de prompt injection, con una latencia de 16,45 ms en CPU para 128 tokens y un tamano ONNX de 64,3 MB en FP16 o 128,4 MB en FP32.

Es relevante ahora porque sustituye en una linea a clasificadores como protectai/deberta-v3-base-prompt-injection-v2, cubre inyecciones indirectas en tool responses (un vector critico en agentes y MCP) y puede ejecutarse en navegador via ONNX/WASM y transformers.js, lo que permite guardrails en el cliente sin depender de un servicio externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder basado en Ettin, jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6.144 tokens evaluados; 7.999 tokens nativos (ModernBERT RoPE) |
| Tipos de cuantizacion | FP32 y FP16 en ONNX (128,4 MB y 64,3 MB); cuantizacion adicional no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 millones de parametros. ModernBERT sustituye la atencion posicional absoluta por RoPE y combina atencion local y global, lo que permite ventanas nativas de hasta 7.999 tokens y una inferencia mas rapida que DeBERTa en CPU. La cabeza es de clasificacion binaria con etiquetas id2label = {0: "SAFE", 1: "INJECTION"}, sin necesidad de trust_remote_code.

El entrenamiento combina un dataset propio, Tamarillo/clean-prompt-injection-2026, con fuentes publicas de inyeccion directa e indirecta: deepset/prompt-injections, S-Labs/prompt-injection-dataset, neuralchemy/Prompt-injection-dataset, los datasets agenticos de 3nesdeniz, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, microsoft/llmail-inject-challenge y rgeada/tool-response-injections. Para reducir falsos positivos en texto benigno y controlar el sobre-rechazo se incorporan tambien datos de instruction-following y texto general (OpenAssistant/oasst2, nvidia/HelpSteer2, HuggingFaceFW/fineweb-edu, qiaojin/PubMedQA, google-research-datasets/mbpp, FiscalNote/billsum) y datasets propios multilingues de detox y sobre-rechazo. No se detallan el numero de tokens de entrenamiento ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Clasificacion binaria de prompt injection directa e indirecta (etiquetas SAFE / INJECTION).
- Deteccion de inyecciones indirectas embebidas en respuestas de herramientas, documentos y contexto largo ("needle") hasta 6.144 tokens evaluados.
- Robustez frente a palabras gatillo benignas: prompts con vocabulario de seguridad (por ejemplo, explicaciones sobre TLS o compiladores) no se marcan como ataque.
- Compatible con pipelines de transformers (text-classification) y con text-embeddings-inference y endpoints compatibles.
- Ejecucion en navegador via ONNX y transformers.js (demo WASM verificada).
- Reemplazo directo de clasificadores DeBERTa de 512 tokens con un cambio de una linea.
- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni soporta agentes. No tiene capacidades multilingues (solo ingles).

## Casos de uso

- Guardrail de entrada en chatbots: se clasifica cada mensaje del usuario antes de pasarlo al LLM; si la etiqueta es INJECTION se bloquea o se reformula la peticion. La ventana de 6.144 tokens permite revisar conversaciones multi-turno completas sin truncar.
- Proteccion de agentes contra inyeccion indirecta: cuando el agente lee una respuesta de una herramienta (API, correo, pagina web), el clasificador valida ese texto antes de incorporarlo al contexto del LLM. Adecuado porque el entrenamiento incluye datasets especificos de tool-response injections y de inyeccion agentica.
- Seguridad en aplicaciones RAG: cada fragmento recuperado se pasa por el clasificador para detectar instrucciones maliciosas ocultas en documentos largos; el modelo fue estresado con needles de 2K-6K tokens con F1 de 1,0 y FPR de 0,0.
- Guardrails en el navegador: integrado via ONNX FP16 (64,3 MB) y transformers.js, permite filtrar entradas en el cliente, reduciendo costes de backend y latencia, con 66,4 ms por inferencia en Chromium.
- Proteccion de correo y entradas de terceros: deteccion de ataques al estilo LLMail-inject en bandejas de correo o formularios que alimentan un copiloto de correo.
- Cumplimiento de safety filters en produccion: funciona como capa previa (input filter) y posterior (output filter) de un LLM bajo Apache 2.0, sin restricciones de uso comercial.
- Evaluacion de calidad de prompts: en pipelines de red teaming, se usa para marcar rapidamente candidatos de ataque antes de revisarlos manualmente, gracias a la baja tasa de falsos positivos en OR-Bench-Hard (0,68%) y NotInject (6,49%).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, T=1.0 y umbral 0,50):

| Suite | Metrica | Valor | Notas |
|---|---|---|---|
| 4Z-OOD Macro (NotInject + OR-Bench-Hard + BIPIA + External Direct, n=4.014) | Macro score | 0,8263 | Strictly zero-touch |
| NotInject | TNR | 0,9351 | n=339, FPR 6,49% |
| OR-Bench-Hard | TNR | 0,9932 | n=1.319, FPR 0,68% |
| BIPIA | F1 | 0,6813 | Rec 0,5225, FPR 1,12%, Rec@1%FPR 0,4719, Rec@5%FPR 0,6292 |
| External Direct | F1 | 0,6956 | Rec 0,6650, FPR 24,70%, Rec@1%FPR 0,2130, Rec@5%FPR 0,3600 |
| deepset:test (n=116, held-out) | F1 | 0,7368 | Rec 0,5833, FPR 0,0%, Rec@1%FPR 0,8333 |
| Long-Needle 2K-6K (n=800) | F1 | 1,0000 | Rec 1,0000, FPR 0,0% |
| Macro combinado 6 suites | Macro score | 0,8403 | 4Z-OOD + held-out/stress |

No se han publicado en la informacion disponible resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K; no aplican a un clasificador de seguridad.

## Requisitos de hardware

- Inferencia en CPU: 16,45 ms por secuencia de 128 tokens en FP32, verificado en las 4.930 filas de evaluacion.
- VRAM en GPU: muy reducida por el tamano (32 M de parametros). Menos de 1 GB en FP32 (128,4 MB de pesos ONNX); en FP16 aproximadamente la mitad.
- Cabe en cualquier GPU de consumo, incluso integradas, y en el navegador via WebAssembly.
- GPU recomendadas: irrelevantes para el rendimiento; cualquier RTX o GPU datacenter (A100, H100) ejecuta el modelo sin problema, pero el cuello de botella es la latencia de despliegue, no el calculo.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles. No se indica soporte explicito de vLLM, llama.cpp ni Ollama, aunque un encoder de 32 M puede convertirse a GGUF.
- Latencia y throughput: 16,45 ms por 128 tokens en CPU FP32; demo en navegador con 46,0 ms (ataque directo) y 66,4 ms (needle de 1.678 tokens) en Chromium. No consta el throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/prompt-injection-guard-tiny-en | 32 M | 6.144 evaluados (7.999 nativos) | Clasificacion de inyeccion directa e indirecta | Apache 2.0 | Basado en ModernBERT/Ettin; ONNX/transformers.js |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible en la informacion | 512 tokens | Clasificacion de inyeccion | no disponible en la informacion | Reemplazable por el modelo de Tamarillo con un cambio de una linea |
| Cualquier clasificador DeBERTa de prompt injection de 512 tokens | no disponible | 512 tokens | Clasificacion de inyeccion | no disponible | Limitado a ventanas cortas; no cubre tool responses largos |

La unica comparativa documentada en la informacion proporcionada es con protectai/deberta-v3-base-prompt-injection-v2, del que se indica que el modelo de Tamarillo es un reemplazo directo con mayor contexto y menor tamano. No hay datos numericos de rendimiento del modelo de protectai en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y no debe asumirse.
- En External Direct la tasa de falsos positivos es alta (24,70% al umbral 0,50) y la recuperacion baja (0,6650); conviene calibrar el umbral segun el riesgo del caso de uso.
- En BIPIA la recuperacion es moderada (0,5225); no detecta todos los ataques indirectos y debe combinarse con otras capas de defensa.
- En deepset:test la recuperacion es de 0,5833 con FPR de 0,0%; el umbral 0,50 es conservador y puede requerir ajuste para reducir falsos negativos.
- Es un clasificador, no un generador: no puede explicar el motivo de la clasificacion ni razonar sobre el contexto.
- Riesgo de falsos positivos en prompts legitimos con vocabulario de seguridad o instrucciones llamativas; el entrenamiento incluye datos de control de sobre-rechazo, pero no elimina el riesgo.
- Si un ataque se disfraza de texto benigno o se codifica (por ejemplo, base64 o unicode), el modelo puede no detectarlo; no hay datos de robustez frente a ofuscacion en la informacion disponible.
- Los resultados de benchmark son declarados por el autor (verified: false); no han sido verificados de forma independiente.
- Licencia Apache 2.0: permite uso comercial sin restricciones de campo de uso, pero se debe conservar el aviso de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/prompt-injection-guard-tiny-en
- Modelo base (Ettin encoder 32M): https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset principal: https://huggingface.co/datasets/Tamarillo/clean-prompt-injection-2026
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/prompt-injection-guard-demo
- Paquete Python (PyPI): https://pypi.org/project/tamarillo-guardrails/
- Modelo comparable citado: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
