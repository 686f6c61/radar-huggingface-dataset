# Tamarillo/injection-span-guard-base

## Resumen

`Tamarillo/injection-span-guard-base` es un modelo de clasificación de tokens (token classification) de 307,5 millones de parámetros, publicado por Tamarillo bajo licencia Apache-2.0, diseñado para detectar y localizar inyecciones de prompt en texto recuperado, respuestas de herramientas y contenido de contexto. A diferencia de los clasificadores binarios que bloquean o descartan pasajes completos, este modelo marca los tramos exactos de caracteres con las etiquetas `B-INJECTION` e `I-INJECTION`, de modo que un agente puede redactar quirúrgicamente el ataque y conservar el contexto benigno circundante.

Se construye sobre el backbone `jhu-clsp/mmBERT-base` (arquitectura ModernBERT con embeddings posicionales de hasta 8.192 tokens), se entrenó con ventanas de hasta 2.560 tokens y se evaluó hasta 3.200. La versión v3 que nos ocupa mejora en 20,6 puntos el AUC cero-shot sobre BIPIA respecto a v2 (0,638 a 0,844), reduce el falso positivo en NotInject del 14,2 % al 7,4 % y alcanza 0,993 de ROC-AUC en deepset y 0,939 en salidas de herramienta concisas.

Su relevancia actual radica en que la inyección indirecta de prompt es uno de los vectores de ataque dominantes en pipelines RAG y agentes con acceso a herramientas. El modelo se distribuye también en ONNX con paridad verificada (611,4 MB, INT8 con Gather, 51,8 ms en CPU a 64 tokens) y es compatible con Transformers.js, lo que permite desplegarlo tanto en servidor como en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForTokenClassification` (ModernBERT, backbone `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.532.547 (307,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens maximos de arquitectura; entrenado hasta 2.560 tok; evaluado hasta 3.200 tok; paridad ONNX verificada hasta 2.048 tok |
| Tipos de cuantizacion | ONNX Gather-INT8 (611,4 MB, paridad 100 %); safetensors en precision completa |
| Idiomas soportados | Ingles como idioma principal, con transferencia multilingue heredada de mmBERT (evaluado en deepset EN+DE y en el conjunto multilingue rikka-snow) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Etiquetas de salida | 0: O, 1: B-INJECTION, 2: I-INJECTION (sin `trust_remote_code`) |
| Tamano del repositorio | 11,2 GB |
| Libreria | transformers (>= 4.48.0), ONNX Runtime, Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT adaptado a clasificación de tokens con tres etiquetas BIO (fuera de inyección, inicio y continuación de inyección). El backbone `mmBERT-base` aporta atención bidireccional con RoPE y embeddings posicionales de hasta 8.192 posiciones, lo que permite procesar pasajes largos de contexto recuperado sin truncar. La cabeza de clasificación predice una etiqueta por token, y los tramos se agregan posteriormente a nivel de caracter con un pooling documental `Top-4 LME` y una fusión de huecos de 8 caracteres descrita en las tablas de evaluación.

El entrenamiento combina 20 conjuntos de datos orientados a seguridad y dominio: corpus agénticos de inyección indirecta (`nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `rgeada/tool-response-injections`, `3nesdeniz/agentic-prompt-injection-5k` y sus pares de frontera), conjuntos de jailbreak (`jackhhao/jailbreak-classification`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailBreakV-28k`), datos multilingües de inyección y jailbreak, y corpus generales de texto (`fineweb-edu`, `oasst2`, `aya_dataset`, `billsum`, `PubMedQA`, `amazon_massive_intent`) usados como negativos para reducir el sobrebloqueo. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; el nombre de los datasets de NVIDIA sugiere datos generados con refuerzo, pero no se especifica el procedimiento.

La innovación técnica principal es la localización de tramos a nivel de carácter en lugar de la clasificación binaria de documento, junto con la paridad numérica entre PyTorch y ONNX Runtime (verificada hasta 2.048 tokens) y la compatibilidad con Transformers.js para ejecución en navegador.

## Capacidades

- Detección de inyección de prompt directa e indirecta en texto recuperado, respuestas de herramientas y contenido de contexto.
- Localización exacta de tramos mediante etiquetas BIO (`B-INJECTION` / `I-INJECTION`) para redacción quirúrgica del ataque conservando el contexto benigno.
- Puntuación documental agregada mediante pooling `Top-4 LME`, útil como señal de bloqueo a nivel de pasaje.
- Evaluación cero-shot en dominios no vistos (BIPIA, NotInject, deepset, multilingüe, salidas de herramienta concisas).
- Transferencia multilingüe derivada de mmBERT, con evaluación en inglés y alemán y en un conjunto multilingüe adicional.
- Integración con pipelines de agentes y MCP mediante los wrappers `InjectionSpanGuard` y `MCPGuardrailPipeline` del SDK `tamarillo-guardrails`.
- Ejecución sin PyTorch mediante ONNX Runtime y en navegador o Node mediante Transformers.js.
- No es un modelo generativo: no produce texto, no razona ni soporta tool calling propio; su función es exclusivamente de guardrail.

## Casos de uso

- Saneamiento de contexto en pipelines RAG: antes de insertar pasajes recuperados en el prompt del LLM, el modelo marca los tramos maliciosos y el sistema los sustituye por `[REDACTED_INJECTION]`, manteniendo el resto del documento. Es adecuado porque la localización por tramos evita descartar pasajes completos y reduce la pérdida de información útil.
- Protección de salidas de herramientas en agentes MCP: las respuestas de APIs, resultados de búsqueda o contenidos de ficheros se pasan por el modelo antes de incorporarse al historial del agente; con 0,939 de ROC-AUC en salidas de herramienta concisas, detecta inyecciones incrustadas en JSON o texto breve.
- Filtrado de correos y documentos entrantes en asistentes de productividad: el modelo analiza el cuerpo del mensaje con ventanas de hasta 2.560 tokens y señala instrucciones ocultas dirigidas al asistente, permitiendo al sistema neutralizarlas antes de que el LLM las procese.
- Guardrail en navegador para extensiones o asistentes web: la versión ONNX con Transformers.js permite ejecutar la detección en cliente sin enviar el contenido a un servidor, con latencia de decenas de milisegundos en CPU.
- Auditoría y etiquetado de datasets de seguridad: el modelo sirve para preetiquetar tramos de inyección en corpus nuevos y acelerar la revisión humana, gracias a su capacidad cero-shot en dominios no vistos.
- Monitorización en producción de tráfico de agentes: integrado como paso previo al LLM, registra la tasa de detección y los tramos marcados para construir métricas de seguridad y alertas ante intentos de ataque.
- Evaluación de robustez de sistemas propios: se usa como referencia para medir cuántas inyecciones indirectas superan las defensas de un pipeline antes de desplegarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,844 |
| OOD BIPIA Positive Char-Span IoU (@0,50) | 0,258 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,074 |
| OOD deepset Doc ROC-AUC | 0,993 |
| OOD Multilingual Doc ROC-AUC | 0,936 |
| OOD Terse Tool-Output Doc ROC-AUC | 0,939 |
| Held-Out rgeada JSON Tool-Response Test Doc ROC-AUC | 0,9997 |
| Held-Out rgeada JSON Test Char-Span IoU (@0,50) | 0,833 |

La model card reporta además, para BIPIA en v3, `Rec@0.50 = 0,352`, `Clean FPR = 3,3 %` y un 98,7 % de caracteres benignos conservados tras la redacción quirúrgica. Frente a v2, el AUC de BIPIA sube de 0,638 a 0,844 (+20,6 puntos) y el FPR de NotInject baja del 14,2 % al 7,4 %.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, 307,5 M de parámetros): aproximadamente 1,2-1,5 GB, más el coste de activaciones según la longitud de secuencia.
- En ONNX Gather-INT8 el artefacto ocupa 611,4 MB y puede ejecutarse en CPU; el autor reporta 51,8 ms por pasada a 64 tokens en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp32/fp16; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100. Para lotes grandes con secuencias de 2.048-3.200 tokens conviene disponer de 8 GB o más.
- Cabe en GPU de consumo (RTX 3060 y superiores) y también en CPU para cargas moderadas gracias a la versión ONNX.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, ONNX Runtime, Transformers.js (navegador y Node) y los wrappers del SDK `tamarillo-guardrails` con integraciones NeMo y MCP. No se mencionan en la información disponible despliegues con vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo, por lo que estos motores no aplican directamente).
- Latencia y throughput: 51,8 ms en CPU a 64 tokens con el ONNX INT8; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-base | 307,5 M | 8.192 (entrenado a 2.560) | Clasificacion de tokens con localizacion de tramos | Apache-2.0 | Hugging Face (safetensors + ONNX) |
| Tamarillo/injection-span-guard-small | 140,6 M | no disponible | Igual, version reducida v3 | Apache-2.0 | Hugging Face |
| Tamarillo/injection-span-guard-tiny-en | 32,0 M | no disponible | Igual, version minima en ingles | Apache-2.0 | Hugging Face |
| Clasificadores binarios de inyeccion de prompt (familia generica) | variable | variable | Bloqueo a nivel de documento | variable | Hugging Face |

La comparativa se limita a los modelos hermanos de la misma familia y a clasificadores binarios genéricos, ya que la información disponible no incluye resultados de benchmarks de terceros comparables en la misma tarea de localizacion de tramos.

## Limitaciones y advertencias

- El rendimiento en BIPIA cero-shot es moderado en localizacion de tramos: Span IoU de 0,258 y `Rec@0.50` de 0,352, lo que implica que en dominios muy alejados de los datos de entrenamiento puede fallar en marcar el tramo exacto aunque detecte el documento.
- El FPR de sobredefensa en NotInject es del 7,4 % a umbral 0,50: en producción conviene calibrar el umbral según el coste relativo de falsos positivos y falsos negativos.
- El idioma principal es el ingles; el soporte multilingue es por transferencia de mmBERT y no está validado de forma exhaustiva en todos los idiomas.
- La arquitectura admite 8.192 tokens, pero el entrenamiento se realizó hasta 2.560 y la paridad ONNX solo se verificó hasta 2.048; el comportamiento más allá de esos rangos no está garantizado.
- No es un modelo generativo y no sustituye a otras defensas: debe combinarse con filtros de entrada, permisos de herramientas y revisión humana en flujos críticos.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos o con instrucciones legítimas parecidas a inyecciones.
- La licencia Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft, aunque conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano tiny: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
- Demo interactiva: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
