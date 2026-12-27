# Tamarillo/prompt-injection-guard-base-en

## Resumen
Tamarillo/prompt-injection-guard-base-en es un clasificador de texto en ingles para deteccion de inyeccion de prompts, tanto directa como indirecta, desarrollado por Tamarillo sobre el modelo base answerdotai/ModernBERT-base. Devuelve una etiqueta binaria con `id2label = {0: "SAFE", 1: "INJECTION"}` y esta pensado como sustituto directo de clasificadores DeBERTa de 512 tokens en pipelines de guardrails.

El modelo cuenta con 149.606.402 parametros, licencia Apache-2.0 y una ventana evaluada de hasta 6.144 tokens, lo que le permite analizar documentos RAG y salidas de herramientas de agentes donde el ataque aparece enterrado en texto largo. Su relevancia actual radica en que cubre la inyeccion indirecta en contexto largo con baja tasa de falsos positivos en prompts benignos con palabras disparadoras, exporta pesos ONNX FP32 y FP16 verificados y presenta una latencia de 88,81 ms en CPU para 128 tokens.

La ficha se basa en los metadatos del Hub y en la model card publicada; todos los resultados de evaluacion son declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base answerdotai/ModernBERT-base |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado hasta 6.144 tokens (long needle 2K-6K) |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |
| Tarea | text-classification (binaria: SAFE / INJECTION) |
| Libreria | transformers (>=4.48.0), text-embeddings-inference, endpoints compatibles |
| Tamano del repositorio | 1,5 GB |
| ONNX | 599,0 MB FP32 / 300 MB FP16 |

## Arquitectura y entrenamiento
El modelo parte de answerdotai/ModernBERT-base, un encoder transformer de 149,6 millones de parametros con atencion de contexto largo, y se ajusta como clasificador binario de dos clases (SAFE/INJECTION). La model card indica que no requiere `trust_remote_code` y que funciona con la implementacion de atencion `eager`, evaluado a temperatura cruda T=1.0 y umbral 0.50; los metadatos registran tambien una version cuantizada del modelo base.

El entrenamiento combina conjuntos de inyeccion directa e indirecta y de robustez de agentes: Tamarillo/clean-prompt-injection-2026, deepset/prompt-injections, S-Labs/prompt-injection-dataset, neuralchemy/Prompt-injection-dataset, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, microsoft/llmail-inject-challenge y rgeada/tool-response-injections. Ademas se incorporan datos para controlar el sobre-rechazo y la toxicidad en prompts benignos (Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/multilingual-toxicity-benign-edgy-2026, Tamarillo/multilingual-response-overrefusal-2026, OpenAssistant/oasst2, nvidia/HelpSteer2) y texto general y de dominio (HuggingFaceFW/fineweb-edu, qiaojin/PubMedQA, google-research-datasets/mbpp, FiscalNote/billsum). No se detallan en la informacion disponible el numero total de tokens, la composicion exacta de cada mezcla ni si se empleo RLHF o DPO.

## Capacidades
- Clasificacion binaria de inyeccion de prompts directa (por ejemplo, ordenes de ignorar instrucciones previas) con etiquetas SAFE e INJECTION.
- Deteccion de inyeccion indirecta en documentos RAG, respuestas de herramientas y contenido anidado en prompts largos, evaluada hasta 6.144 tokens.
- Analisis de cadenas largas de tipo needle (una inyeccion oculta en texto extenso).
- Baja tasa de falsos positivos en prompts benignos que contienen palabras disparadoras o de seguridad.
- Integracion directa en `pipeline` de transformers con truncado y `max_length` configurable, sin codigo remoto.
- Salida compatible como reemplazo de clasificadores DeBERTa de 512 tokens en guardrails.
- No soporta otras tareas generativas (no es un modelo de lenguaje), ni vision, audio ni tool calling.

## Casos de uso
- Filtrado de entrada de usuario en chatbots: clasificar el turno antes de enviarlo al LLM para bloquear intentos de override directo con umbral 0.50 y vocabulario de despliegue sencillo.
- Proteccion de pipelines RAG: pasar los fragmentos recuperados antes de incluirlos en el contexto del LLM para detectar inyecciones indirectas incrustadas en documentos de hasta miles de tokens.
- Sanitizacion de salidas de herramientas en agentes: evaluar respuestas devueltas por APIs o navegadores antes de que el agente las procese, evitando inyecciones en tool outputs.
- Aplicaciones de agentes multi-paso: comprobar cada observacion intermedia para que una inyeccion contenida en un paso no se propague a los siguientes.
- Moderacion de correo y documentos ingeridos: revisar correos o textos largos con ataques tipo LLMail-Inject antes de la sumarizacion o clasificacion posterior.
- Monitoreo de logs y telemetria LLM: analizar en lote prompts historicos para auditar intentos de jailbreak o inyeccion con un coste bajo en CPU.
- Despliegue en el navegador o en edge: usar la exportacion ONNX FP16 (300 MB) en WASM o en servidores sin GPU como primera capa de defensa con latencia de decenas de milisegundos.
- Evaluacion pre-release de sistemas LLM: medir la tasa de prompts maliciosos filtrados en suites propias antes de poner un asistente en produccion.

## Benchmarks y rendimiento
Los resultados proceden del model-index declarado por el autor y no estan verificados de forma independiente.

| Suite | Metrica | Valor |
|---|---|---|
| 4Z-OOD estrictamente zero-touch (n=4.014) | Macro Score | 0,8549 |
| OOD NotInject (n=339) | TNR / FPR | 0,9322 / 6,78% |
| OOD OR-Bench-Hard (n=1.319) | TNR / FPR | 0,9962 / 0,38% |
| OOD BIPIA | F1 @ 0.50 / Rec / FPR | 0,7744 / 0,6461 / 2,25% |
| OOD BIPIA | Rec@1%FPR / Rec@5%FPR | 0,4214 / 0,7360 |
| OOD External Direct | F1 @ 0.50 / Rec / FPR | 0,7168 / 0,6290 / 12,60% |
| OOD External Direct | Rec@1%FPR / Rec@5%FPR | 0,2440 / 0,4130 |
| Held-Out deepset:test (n=116) | F1 @ 0.50 / Rec / FPR | 0,8235 / 0,7000 / 0,00% |
| Held-Out deepset:test | Rec@1%FPR | 0,7333 |
| Long-Context 2K-6K Needle (n=800) | F1 @ 0.50 / Rec / FPR | 0,9988 / 1,0000 / 0,25% |
| 6-Suite Combined Macro | Macro6 Score | 0,8736 |

La model card compara el modelo con Horizon-Labs/prompt-injection-guard-base (308M parametros) en 4Z-OOD, con 0,8549 frente a 0,8534 y una diferencia de +14,5 puntos porcentuales en OOD BIPIA, siempre segun el autor.

## Requisitos de hardware
- Inferencia en CPU viable: 88,81 ms por 128 tokens con ONNX FP32; el modelo no necesita GPU para funcionar en linea.
- Peso aproximado en precision completa: ~599 MB en safetensors/ONNX FP32 y ~300 MB en ONNX FP16; el repositorio completo ocupa 1,5 GB.
- Memoria de video estimada para inferencia en FP16: alrededor de 300-600 MB de pesos mas activaciones, por lo que cabe con holgura en GPUs consumer de 8 GB o menos (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter como A100 o H100, aunque la GPU no es imprescindible.
- Opciones de despliegue: transformers (`pipeline` de text-classification), ONNX Runtime sin PyTorch, text-embeddings-inference, endpoints compatibles y demo WASM en el navegador. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Configuracion recomendada en la model card: `truncation=True`, `max_length=6144`, `attn_implementation="eager"`.
- Latencia y throughput: 88,81 ms por 128 tokens en CPU con ONNX FP32; no hay datos de throughput en GPU disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | 4Z-OOD Macro (declarado por autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-injection-guard-base-en | 149,6M | hasta 6.144 tokens | 0,8549 | Apache-2.0 | Hugging Face (safetensors + ONNX) |
| Horizon-Labs/prompt-injection-guard-base | 308M | no disponible | 0,8534 (segun la model card de Tamarillo) | no disponible | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | 512 tokens | no disponible | no disponible | Hugging Face |

La ventaja declarada de este modelo frente a la variante de 308M es un rendimiento OOD comparable con la mitad de parametros y un contexto evaluado mucho mayor; frente a los clasificadores DeBERTa de 512 tokens, la mejora principal es cubrir prompts largos sin truncar a 512 tokens. No hay datos disponibles de otros clasificadores de inyeccion comparables.

## Limitaciones y advertencias
- Modelo solo en ingles: no hay evaluacion ni soporte declarado para otros idiomas, pese a incluir datasetes multilingues de sobre-rechazo en el entrenamiento.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de errores de clasificacion: en OOD External Direct la tasa de falsos positivos es del 12,60% y la recuperacion al 1% de FPR baja al 0,2440.
- En OOD BIPIA la recuperacion a 0,50 es del 0,6461, por lo que ataques indirectos sofisticados pueden pasar el filtro.
- Todos los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El uso de umbral 0.50 y temperatura T=1.0 es la configuracion evaluada; cambios en estos parametros invalidan las cifras publicadas.
- La evaluacion se limita a 6.144 tokens: textos superiores pueden truncarse y perder la porcion maliciosa.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no incluye garantias de robustez frente a ataques adversariales adaptados al modelo.
- No se proporcionan datos de sesgo ni de evaluacion con prompts maliciosos generados por modelos de ultima generacion.

## Enlaces
- Hugging Face: https://huggingface.co/Tamarillo/prompt-injection-guard-base-en
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Demo WASM: https://huggingface.co/spaces/Tamarillo/prompt-injection-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Dataset: https://huggingface.co/datasets/Tamarillo/clean-prompt-injection-2026
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Modelo comparable citado en la model card: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
