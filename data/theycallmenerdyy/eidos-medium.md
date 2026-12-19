# theycallmenerdyy/Eidos-Medium

## Resumen

Eidos-Medium es una edicion estructural en BF16 puro del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, desarrollada por el usuario `theycallmenerdyy` mediante un proceso propio denominado Project Eidos. El modelo conserva la arquitectura, el tokenizador, el tower de vision y los adaptadores del modelo base, pero sustituye las matrices de embedding y de `lm_head` por una representacion por niveles (hot, mid y cold) con bases de rango reducido y aplica compresion estructural en el cuerpo del transformer, reduciendo el total de parametros de 29.777 B a 28.470 B (un ratio de 1,0459x) y el tamano del checkpoint de 59,55 GB a 56,95 GB.

La propuesta es relevante porque demuestra una via de compresion sin cuantizacion: todos los pesos almacenados siguen siendo BF16, se eliminan las capas de cuantizacion INT4/INT8/EXL3 y el distillation global de 100B tokens presente en otros derivados, y se mantiene un rendimiento cercano al nativo (30/32 frente a 31/32 en el gate de QA publicado, con 0 bucles de repeticion en 32 prompts). El checkpoint ocupa 57 GB en el Hub, con 28,47 B de parametros, y utiliza codigo de modelado propio (`custom_code`) cargado via `auto_map`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo Muse-Glimmer (atencion GQA 16:1 con SDPA con puerta, qk-norm, patron RoPE/NoPE, RMSNorm centrado, tower de vision + adaptador + proyector) |
| Parametros totales | 28.470.393.664 (28,47 B) en tensores float; 28.471.496.704 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo BF16 nativo; el autor indica explicitamente que no hay INT4/INT8/EXL3 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en BF16 puro + buffers de indices enteros; requiere `modeling_eidos_medium.py` (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un transformer multimodal con 52 capas, atencion GQA 16:1 con SDPA con puerta, qk-norm, un patron mixto RoPE/NoPE, RMSNorm centrado y un tower de vision con adaptador y proyector. Project Eidos no reentrena el modelo: aplica una transformacion estructural post-hoc sobre los pesos en BF16. En la parte de vocabulario (embed y `lm_head`) se divide el espacio de tokens en tres niveles: un nivel hot de 81.920 tokens en BF16 exacto (tokens especiales, plantilla de chat, ASCII basico, tokens mas frecuentes y filas rescatadas por outliers), un nivel mid de 32.768 tokens modelado con 8 clusters esfericos y bases afines de rango r (r = 768 en embed, r = 896 en `lm_head`) blanqueadas con la Fisher de entrada o la covarianza centrada de la hidden state, y un nivel cold de 87.360 tokens con un Residual-ClusterK de dos niveles 64x64 (r = 64 en embed, r = 80 en `lm_head`). El `lm_head` calcula ademas un termino unigrama exacto en FP32 (`b_i = μ_h · w_i`) y aplica una temperatura inversa calibrada β = 1,25205 (τ = 0,7987) antes del `output_multiplier` y del softcap tanh.

En el cuerpo del transformer se mantienen 18 de las 52 capas en BF16 nativo (las 3 primeras, las 3 ultimas, las 10 con mayor puntuacion combinada de Fisher y rango espectral de activacion, y capas con outliers de alta Fisher: 0 a 14, 49, 50 y 51). El pruning de neuronas MLP es 0 (fraccion de retencion 1,00), por lo que no se eliminan columnas de `down_proj`; en su lugar se ajusta una correccion ridge en forma cerrada sobre 1024 activaciones post-SiLU con `prior_frac = 0,05` para compensar la contribucion de las neuronas no retenidas. La atencion, qk-norm, RoPE/NoPE, RMSNorm, norm final, tower de vision, adaptador y proyector permanecen en BF16 nativo sin cambios. El autor no documenta el dataset de entrenamiento original del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas factuales: el scorecard reporta 12/12 en el conjunto Factual con `reasoning_effort="low"`.
- Razonamiento matematico de tipo GSM8K: 8/10 en el conjunto Math del gate de QA.
- Ejecucion y generacion de codigo Python: 10/10 en el conjunto Python exec.
- Modo de razonamiento configurable mediante `reasoning_effort` en la plantilla de chat (el ejemplo de uso emplea `low`).
- Capacidades multimodales: el modelo conserva tower de vision, adaptador y proyector del base, aunque el scorecard publicado no reporta benchmarks de vision.
- Soporte de plantilla de chat via `chat_template.jinja` y `processor_config.json`.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de compresion sin cuantizacion: el modelo sirve como referencia reproducible para medir el impacto de la compresion estructural BF16 (vocabulario por clusters y correccion ridge) frente al modelo base, con scorecard incluido (`eidos_scorecard.json`).
- Generacion de codigo Python en pipelines internos: con 10/10 en el conjunto Python exec y 3,87 de PPL en Code+Math, es adecuado para tareas de generacion y ejecucion de codigo en entornos controlados donde se requiera BF16 puro.
- Razonamiento matematico asistido: con 8/10 en GSM8K y modo `reasoning_effort`, puede emplearse en tutoria o resolucion de problemas paso a paso, aceptando una ligera perdida frente al base (9/10).
- Atencion factual y QA de dominio general: 12/12 en el conjunto Factual lo hace util para respuestas de alta precision en dominios cerrados, siempre que se valide el riesgo de alucinacion.
- Investigacion sobre representaciones de vocabulario: la implementacion `EidosVocab3TEmbed` y `EidosVocab3TLMHead` es un caso de estudio para tecnicas de factorizacion por clusters con bases de rango reducido y temperatura inversa calibrada.
- Despliegue en entornos con memoria limitada frente al base: al reducir el checkpoint de 59,55 GB a 56,95 GB y el vocabulario de 2,69 B a 1,38 B de parametros, permite cargar el modelo en configuraciones de GPU donde el base no entra, manteniendo BF16.
- Comparativa de derivados del mismo base: util para equipos que evaluan distintos derivados de Muse-Glimmer-1.5-30B y necesitan una variante sin cuantizacion ni distillation global.

## Benchmarks y rendimiento

Datos publicados en la model card (PPL pre-tau y post-tau, y gate de QA con `reasoning_effort="low"`, caps de 128, 224 y 320 tokens):

| Modelo | Parametros | Tamano BF16 | Cosmo PPL pre-tau | Code+Math PPL pre-tau | Chat-Val PPL pre-tau | Cosmo PPL post-tau | Code+Math PPL post-tau | Chat-Val PPL post-tau | τ | Factual /12 | Python /10 | Math /10 | Total /32 | Loops /32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Native Muse-Glimmer-1.5-30B | 29,777 B | 59,55 GB | 7,75 | 3,80 | 14,31 | 7,75 | 3,80 | 14,31 | 1,0000 | 12/12 | 10/10 | 9/10 | 31/32 | 0/32 |
| Eidos-Medium | 28,470 B | 56,94 GB | 8,32 | 3,87 | 14,57 | 8,18 | 3,96 | 15,33 | 0,7987 | 12/12 | 10/10 | 8/10 | 30/32 | 0/32 |

El autor declara un gate de QA en estado PASS: bucles de Eidos <= 1, total dentro de 2 puntos del nativo y ninguna categoria mas de 1 punto por debajo del nativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 56,95 GB de tensores, por lo que la carga completa en GPU requiere al menos ~57 GB de memoria mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo no cabe en una RTX 4090 (24 GB) en BF16 y requiere GPUs de 80 GB (A100/H100) o reparto multi-GPU.
- Cabe en consumer GPU: no en BF16; el autor no documenta cuantizaciones alternativas (explicitamente no hay INT4/INT8/EXL3).
- Opciones de despliegue: carga via `transformers` con `device_map="auto"` y el modulo `modeling_eidos_medium.py` (custom_code). El autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (gate QA) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 29,777 B | No disponible | 31/32, 0/32 loops | No disponible | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) |
| Eidos-Medium | 28,470 B | No disponible | 30/32, 0/32 loops | No disponible | Hugging Face (`theycallmenerdyy/Eidos-Medium`) |
| Otros derivados de Muse-Glimmer-1.5-30B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la model card; el gate de QA solo mide correccion y bucles de repeticion en 32 prompts.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse en el repositorio del modelo base antes de produccion.
- Dependencia de codigo personalizado: requiere `modeling_eidos_medium.py` y `auto_map`; no es compatible directamente con runners que no ejecuten `custom_code` (vLLM, llama.cpp, Ollama no documentados).
- Perdida de rendimiento frente al base: PPL pre-tau empeora en las tres categorias (Cosmo 8,32 vs 7,75; Code+Math 3,87 vs 3,80; Chat-Val 14,57 vs 14,31) y el gate de QA baja de 31/32 a 30/32 (Math 8/10 vs 9/10).
- Temperatura inversa calibrada: el `lm_head` aplica β = 1,25205 (τ = 0,7987); usar el modelo sin esta calibracion cambia la distribucion de salida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- El checkpoint es de 57 GB, lo que dificulta su despliegue en entornos sin GPU de 80 GB o multi-GPU.

## Enlaces

- Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-Medium
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
