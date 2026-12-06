# TensorFold/Inkling-2-Mini-TFQ-2.50

## Resumen

Inkling-2-Mini-TFQ-2.50 es un checkpoint cuantizado del modelo thinkingmachines/Inkling-2-Mini, publicado por TensorFold mediante su pipeline de cuantización TFQ (TensorFold Quantization) en formato TFP6. El modelo base es un Mixture-of-Experts de 26.400 millones de parámetros con núcleo "looped": 24 capas físicas que ejecutan 48 visitas de transformer por token, con las capas L06..L17 repetidas tres veces, 128 expertos enrutados por capa, dimensión oculta H = 2304, dimensión intermedia I = 1152 y un vocabulario activo de 200.058 tokens. Incluye torre de visión y cabeza nativa de decodificación especulativa MTP.

La relevancia de esta versión radica en el compromiso entre calidad y huella de memoria: el checkpoint ocupa 10,79 GiB en su núcleo (11,38 GiB con la cabeza MTP opcional), lo que permite ejecutar un modelo de 26,4B en GPUs de 12-16 GB y en Macs con 16 GB de memoria unificada. La cuantización se aplica únicamente a las 9.216 matrices MoE enrutadas (24 capas × 128 expertos × {gate, up, down}), mientras que atención, DeltaNet con compuerta, attn_res, torre de visión, embeddings y lm_head permanecen intactos desde el checkpoint original.

El resultado declarado por el autor es una divergencia KL de 0,024393 frente al modelo de referencia en log-probabilidades FP64 sobre el vocabulario completo, con un Top-1 del 95,44% y Top-5 del 99,922%, y sin paradas prematuras detectadas en 46.262 tokens de texto generado. Es un modelo orientado a codificación y conversación, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo looped (24 capas físicas, 48 visitas lógicas; L06..L17 repetidas 3×), torre de visión y cabeza MTP |
| Parametros totales | 1.927.460.352 (según safetensors del repo cuantizado); el modelo base se describe como 26.4B |
| Parametros activos | 128 expertos enrutados por capa (número de activos por token no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 (2,50 bpw) con activaciones int8 (tfp6_a8, Hadamard 128×128) o BF16 (tfp6_a16); escala de 2,0 a 4,5 bpw en la familia TFQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (TFQ TFP6, 24 shards MoE verificados XXH64) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y un diseño de núcleo recurrente: 24 capas físicas ejecutan 48 visitas de transformer por token, repitiendo las capas L06 a L17 tres veces. Cada capa contiene 128 expertos enrutados, con H = 2304 e I = 1152. El vocabulario activo es de 200.058 tokens y la salida aplica `final_logit_softcapping = 30.0`. Incorpora atención con DeltaNet con compuerta, `attn_res`, torre de visión y una cabeza MTP para decodificación especulativa. Las capas L00..L19 del checkpoint original usan NVFP4 nativo y L20..L23 MXFP8 nativo.

El proceso de cuantización de TensorFold ejecuta la pasada forward looped completa de 48 visitas (diferencia máxima absoluta de 0,00000000 frente a la implementación oficial `Inkling2LoopForCausalLM`) y acumula hessianos aditivos ponderados por w², tanto en `H_up` como en `H_down` tras la cuantización, junto con sensibilidades jacobianas del SwiGLU con softcapping, a lo largo de las tres pasadas de L06..L17. Eso permite asignar automáticamente más bits al núcleo recurrente (+0,10 a +0,24 bpw por encima de preámbulo y cola). La asignación global usa un MCKP templado exacto a 2,50 bpw sobre las 9.216 matrices MoE, con LDLQ-H en dos etapas y pulido por coordenadas en dos pasadas (`--polish --polish-su --polish-sv --share-su-groups --a8`). El formato TFP6 decodifica directamente a int8 con cero LUTs (ALU pura) y admite ejecución de activaciones con Hadamard int8 o BF16. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Codificación: el modelo base está etiquetado como orientado a coding y la evaluación cubre dominios de código.
- Razonamiento matemático: dominio evaluado explícitamente en el conjunto held-out.
- Tool calling y llamadas a funciones: dominio de tool calls incluido en la evaluación.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión.
- Decodificación especulativa nativa mediante cabeza MTP opcional.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local: con 10,79 GiB de núcleo cabe en una RTX 4070 o 3060 de 12 GB, lo que permite autocompletado y generación de código en estaciones de trabajo sin GPU de datacenter, manteniendo el 95,44% de Top-1 respecto al modelo de referencia.
- Desarrollo en Mac con memoria unificada: en un Mac de 16 GB el checkpoint completo (11,38 GiB con MTP) reside íntegramente en memoria unificada, adecuado para prototipado y pruebas de agentes de código sin conexión.
- Atención al cliente automatizada: el modelo base soporta conversación multi-turno y tool calling, de modo que puede integrarse en flujos de soporte que consulten APIs internas; la longitud de contexto debe confirmarse en la model card del modelo base.
- Enrutamiento y ejecución de herramientas en agentes: la evaluación incluye tool calls y el modelo conserva la cabeza MTP para decodificación especulativa, lo que reduce latencia en pipelines de agentes de varios pasos.
- Análisis de documentos con imagen: la torre de visión se mantiene intacta desde el checkpoint original, por lo que se pueden procesar capturas, diagramas o formularios junto con texto.
- Evaluación comparativa de cuantizaciones: al existir cinco niveles TFQ (2,00 a 4,50 bpw) con métricas KL y Top-1 publicadas, sirve para medir el impacto de la compresión en tareas concretas antes de fijar un nivel para producción.
- Despliegue en entornos con VRAM limitada: para equipos con GPUs de 16 GB (RTX 5080, 4080, 5060 Ti 16 GB) el núcleo deja 4,6-5,2 GiB de margen para KV cache, lo que permite servir varias sesiones concurrentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL modelo-texto (FP64, vocabulario 200.058) | 0,024393 |
| Top-1 | 95,44% |
| Top-5 | 99,922% |
| Delta de perplejidad | +1,205% |
| Paradas prematuras | 0 de 46.262 (0,000%) |
| Integridad de shards | 24/24 verificados XXH64 |

La evaluación se realizó sobre 50 × 2.048 predicciones (102.350 en total, incluidas 46.262 de texto de asistente) en cinco dominios estrictamente held-out: chat, código, matemáticas, prosa y tool calls, comparando log-probabilidades FP64 sobre el vocabulario completo con softcapping 30,0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,79 GiB para el núcleo sin MTP; 11,38 GiB con `mtp.safetensors` (0,59 GiB).
- GPU de 12 GB (RTX 4070, RTX 3060 12 GB): el núcleo cabe, con KV cache ajustada y sin MTP.
- GPU de 16 GB (RTX 5080, 4080, 5060 Ti 16 GB): cabe con 4,6-5,2 GiB de margen para KV cache; admite MTP.
- Apple Silicon de 16 GB o 24 GB: residente al 100% en memoria unificada.
- GPU de datacenter (A100, H100): no son necesarias para el núcleo; útiles si se quiere servir con gran concurrencia o contexto largo.
- Opciones de despliegue: el repo declara `inference: false`; requiere el runtime TFQ (github.com/ashhart/TFQ) y TensorFold (github.com/ashhart/TensorFold). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Huella / notas |
|---|---|---|---|---|
| Inkling-2-Mini-TFQ-2.50 (este) | 26,4B base (1,93B en safetensors cuantizados) | no disponible | Apache 2.0 | 10,79 GiB núcleo; KL 0,0244; Top-1 95,44% |
| Inkling-2-Mini-TFQ-4.50 | 26,4B base | no disponible | Apache 2.0 | 16,48 GiB núcleo; KL 0,0026; Top-1 98,56%; requiere 24 GB |
| Inkling-2-Mini-TFQ-2.00 | 26,4B base | no disponible | Apache 2.0 | 9,37 GiB núcleo; KL 0,0703; Top-1 92,62% |
| Inkling-2-Small (587B) | 587B | no disponible | no disponible | Referenciado por el autor; no disponible en detalle |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está marcado con `inference: false`: no funciona con runtimes estándar de Hugging Face sin el stack TFQ; verificar compatibilidad antes de integrarlo.
- La cuantización a 2,50 bpw introduce una divergencia medible (KL 0,0244, Top-1 95,44%), por lo que no es equivalente al modelo base; para tareas sensibles a la precisión conviene evaluar los niveles 4,00 o 4,50.
- El número de parámetros reportado en safetensors (1.927.460.352) no coincide con la cifra de 26,4B del modelo base; probablemente refleja solo los tensores cuantizados y conviene no usarlo como referencia de tamaño real.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- No hay datos publicados de benchmarks estándar ni de latencia; el rendimiento en producción debe medirse.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- La longitud de contexto no está indicada, lo que limita la planificación de despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.50
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-2.32
- Nivel TFQ 2.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-2.00
- Nivel TFQ 3.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-3.00
- Nivel TFQ 4.00: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.00
- Nivel TFQ 4.50: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-4.50
