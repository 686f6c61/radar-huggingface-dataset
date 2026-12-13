# Tamarillo/prompt-complexity-router-tiny-en

## Resumen

Tamarillo/prompt-complexity-router-tiny-en es un clasificador de complejidad de prompts disenado para enrutamiento de costes en pipelines de LLM. Lo desarrolla Tamarillo y se presenta como sustituto directo de una linea de `routellm/bert_gpt4_augmented` (el `BERTRouter` de `lm-sys/RouteLLM`) y como alternativa a `nvidia/prompt-task-and-complexity-classifier`. La idea es decidir, antes de invocar un modelo grande, si un prompt requiere un modelo frontier o si basta con uno rapido y barato, reduciendo el coste de inferencia sin degradar la calidad percibida.

Se trata de un encoder ModernBERT (Ettin) de 32,0 millones de parametros, entrenado con 2.048 tokens de contexto (RoPE nativo hasta 8.192), que emite tres clases: modelo fuerte necesario, empate/moderado y modelo debil suficiente. Su interes actual esta en que ofrece una puntuacion de complejidad continua y una puntuacion compatible con RouteLLM en un modelo 8,7 veces mas pequeno que el router BERT de referencia (278,1 M), con inferencia en CPU de 8,73 ms a 64 tokens en INT8 y ejecucion en navegador via transformers.js.

La version v2 incorpora destilacion cross-tokenizer y mejora el rendimiento fuera de distribucion en prompts ingleses con longitud invertida hasta 0,873 ROC-AUC y 0,845 F1, manteniendo licencia Apache-2.0 y sin requerir `trust_remote_code`. Es, por tanto, una pieza de infraestructura para gateways de LLM y sistemas de observabilidad de agentes, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/Ettin), clasificacion de secuencias |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (ONNX); variantes q8 para navegador |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT basado en `jhu-clsp/ettin-encoder-32m`, con cabeza de clasificacion de tres clases (`AutoModelForSequenceClassification`). La salida `softmax[0]` corresponde a la probabilidad de que se necesite un modelo fuerte, `softmax[1]` a empate y `softmax[2]` a que baste un modelo debil; la puntuacion compatible con RouteLLM se calcula como `1 - (softmax[1] + softmax[2])`, y la puntuacion continua de complejidad como `softmax[0] + 0,5 * softmax[1]`. El checkpoint fija `tokenizer.model_max_length` en 2.048, lo que amplia el contexto de enrutamiento multirronda dentro del `BERTRouter` sin modificarlo.

El entrenamiento combina un corpus propio (`Tamarillo/prompt-routing-complexity-2026`, con 3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts OOD de Phi-4-mini-instruct en ocho idiomas y cinco estratos ortogonales de longitud) con datos de preferencia y evaluacion: `lmarena-ai/arena-human-preference-140k`, `arena-human-preference-55k`, `routellm/gpt4_judge_battles`, `qwedsacf/competition_math`, `google-research-datasets/mbpp` y `FiscalNote/billsum`. La innovacion principal es la destilacion cross-tokenizer desde routers de mayor tamano, que permite reducir el backbone a 32 M manteniendo una senal de enrutamiento util, ademas de exportacion ONNX con paridad del 100 % en INT8.

## Capacidades

- Clasificacion de complejidad de prompts en tres clases y puntuacion continua en [0, 1].
- Enrutamiento coste-calidad: decision binaria FRONTIER/FAST con umbral configurable (0,30 por defecto en el ejemplo de la model card).
- Compatibilidad directa con `BERTRouter` de `lm-sys/RouteLLM` como sustituto de una linea.
- Salida alternativa como `AutoModelForSequenceClassification` frente a `nvidia/prompt-task-and-complexity-classifier`.
- Inferencia en CPU de baja latencia (8,73 ms a 64 tokens en INT8) y en navegador mediante transformers.js/WASM.
- Exportacion ONNX (FP16 de 61,3 MB; Gather-INT8 de 67,2 MB) para despliegue en gateways.
- Soporte de lotes con padding y truncacion hasta 2.048 tokens.
- No soporta tool calling, agentes, vision ni audio: es un clasificador, no un generador.

## Casos de uso

- Gateway de enrutamiento de LLM: el modelo puntua cada prompt entrante y decide si se envia a un modelo frontier o a uno rapido, reduciendo coste por token en produccion con una latencia de milisegundos en CPU.
- Observabilidad de agentes: clasificar las peticiones de un agente multietapa para detectar que pasos realmente requieren razonamiento complejo y cuales pueden resolverse con modelos ligeros.
- Control de presupuesto en aplicaciones de chat: aplicar el umbral FRONTIER/FAST de forma dinamica segun el coste acumulado del usuario, usando la puntuacion continua como senal de prioridad.
- Enrutamiento en el navegador: con la variante q8/FP16 via transformers.js, decidir localmente el modelo a invocar en asistentes web sin enviar el prompt a un servidor de clasificacion.
- Evaluacion de calidad de prompts: usar la puntuacion de complejidad para auditar si los prompts de un producto estan calibrados o si sistematicamente se esta sobrepagando por modelos grandes.
- Integracion en CI/CD de pipelines de IA: ejecutar el clasificador ONNX en tests para verificar que los cambios en plantillas de prompt no disparan innecesariamente el enrutamiento a modelos caros.
- Filtrado previo en sistemas de atencion al cliente: separar consultas simples (FAQ, saludos) de consultas que requieren razonamiento, derivando solo estas ultimas a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card para la version v2 (suite OOD publica):

| Metrica | Valor |
|---|---|
| Length-Inverted OOD ROC-AUC (n=1.200) | 0,873 |
| Length-Inverted OOD F1 | 0,845 |
| Length-Inverted OOD TPR@5%FPR | 0,742 |
| Multilingual OOD ROC-AUC | 0,667 |
| Multilingual OOD TPR@5%FPR | 0,080 |
| Public OOD-2 Mean | 0,770 |
| Latencia A100 @ 64 tokens | 12,6 ms |
| Latencia CPU @ 64 tokens (INT8) | 8,73 ms |
| Paridad INT8 | 100,0 % |

Comparativa con routers de referencia segun la model card:

| Modelo | Parametros | Length-Inv OOD (AUC / T5) | Multilingual OOD (AUC / T5) | Latencia CPU @ 64 tok |
|---|---|---|---|---|
| tiny-en (este) | 32,0 M | 0,873 / 0,742 | 0,667 / 0,080 | 8,73 ms (INT8) |
| prompt-complexity-router-small | 140,6 M | 0,855 / 0,728 | 0,973 / 0,875 | 25,90 ms (INT8) |
| prompt-complexity-router-base | 307,5 M | 0,874 / 0,768 | 0,980 / 0,905 | 53,04 ms (FP32) |
| routellm/bert_gpt4_augmented | 278,1 M | no disponible | no disponible | no disponible |
| nvidia/prompt-task-and-complexity-classifier | 183,9 M | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16; el modelo cabe holgadamente en cualquier GPU consumer, e incluso en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en A100/H100 para lotes grandes (12,6 ms a 64 tokens en A100) y en RTX 4090 o inferiores sin problema.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de memoria libre; tambien en Raspberry Pi y entornos edge.
- Opciones de despliegue: PyTorch con `transformers>=4.48,<5`, ONNX Runtime, transformers.js/WASM en navegador, Text Embeddings Inference (tag `text-embeddings-inference`), y como router dentro de `lm-sys/RouteLLM`.
- Latencia y throughput: 8,73 ms por prompt de 64 tokens en CPU con Gather-INT8; 12,6 ms en A100; el modelo FP16 ONNX ocupa 61,3 MB y el INT8 67,2 MB, lo que permite alto throughput en un solo nucleo.
- Nota de dependencias: ModernBERT/Ettin exigen `transformers>=4.48,<5`; con lotes con padding superiores a 512 tokens en PyTorch 2.4.x + CUDA conviene cargar con `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-tiny-en | 32,0 M | 2.048 (8.192 nativo) | Ingles | Apache-2.0 | Clasificador de complejidad, edge/CPU |
| Tamarillo/prompt-complexity-router-small | 140,6 M | no disponible | Multilingue | Apache-2.0 | Clasificador multilingue, mejor OOD multilingue |
| Tamarillo/prompt-complexity-router-base | 307,5 M | no disponible | Multilingue | Apache-2.0 | Clasificador multilingue de mayor calidad |
| routellm/bert_gpt4_augmented | 278,1 M | no disponible | Ingles | no disponible | Router BERT de referencia de RouteLLM |
| nvidia/prompt-task-and-complexity-classifier | 183,9 M | no disponible | Ingles | no disponible | Clasificador de tarea y complejidad |

## Limitaciones y advertencias

- Solo soporta ingles: el rendimiento multilingue OOD cae a 0,667 ROC-AUC y 0,080 TPR@5%FPR, por lo que no es adecuado para prompts en castellano sin un modelo de la familia `small` o `base`.
- Es un clasificador, no un generador: no produce texto, codigo ni respuestas; su unica salida es la distribucion de tres clases.
- El umbral FRONTIER/FAST (0,30) es una recomendacion de la model card y debe calibrarse con datos propios antes de usarlo en produccion.
- Riesgo de sesgo heredado de los datasets de preferencia (LMArena, GPT-4 judge battles) y del corpus sintetico generado con Qwen3-8B; puede infraestimar o sobreestimar la complejidad en dominios alejados de esos datos.
- El contexto de entrenamiento es de 2.048 tokens; aunque RoPE nativo llegue a 8.192, no hay garantia de calidad mas alla de la longitud entrenada.
- Dependencia de versiones: requiere `transformers>=4.48,<5` y puede entrar en conflicto con el pin de `routellm`; hay que instalar `routellm` primero y actualizar despues.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias ni soporte; el modelo tiene 144 descargas y 0 likes, por lo que su adopcion en produccion es aun limitada.
- No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K, ya que no son tareas de este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Dataset companero: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Suite de guardrails de agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- RouteLLM: https://github.com/lm-sys/RouteLLM
- Modelo base Ettin: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Router de referencia: https://huggingface.co/routellm/bert_gpt4_augmented
- Clasificador de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
