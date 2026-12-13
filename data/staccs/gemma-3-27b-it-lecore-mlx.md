# staccs/gemma-3-27b-it-lecore-mlx

## Resumen

`staccs/gemma-3-27b-it-lecore-mlx` es una cuantizacion no oficial de `google/gemma-3-27b-it` realizada por el usuario staccs, empaquetada en formato MLX safetensors para su ejecucion en Apple Silicon mediante `mlx-lm`. No es un modelo nuevo: es una version comprimida a aproximadamente 3,49 bits por peso (bpw) del Gemma 3 de 27.000 millones de parametros de Google, con asignacion de bits por capa optimizada mediante un criterio de dano medido en perplejidad.

El interes tecnico del artefacto reside en su metodo de cuantizacion: en lugar de aplicar un 3-bit uniforme, el autor cuantiza cada tensor lineal por separado a 2, 3 y 4 bits, mide la divergencia KL respecto a fp16 sobre una mezcla de calibracion (WikiText-2, codigo Python y sondas estructuradas) y asigna bits de forma codiciosa hasta ajustar el presupuesto de tamano. El resultado es un histograma de bits muy heterogeneo (57 tensores a 2 bits, 271 a 3 bits, 106 a 4 bits, embeddings a 4 bits y `lm_head` a 6 bits) que, segun las mediciones del autor, supera al 3-bit uniforme de MLX en perplejidad y en GSM8K.

La relevancia practica es acotada pero clara: permite ejecutar un modelo de 27B en equipos Apple Silicon de 24 GB o 36 GB de memoria unificada, algo inviable con los pesos en bf16 (unos 54 GB). Conviene senalar que la model card contiene afirmaciones retiradas por el propio autor (referencias a "circuitos" y a un "gate" de validacion pendiente por errores 403 al acceder al repo base restringido de Google), por lo que debe tratarse como un experimento de cuantizacion, no como un modelo con garantias de procedencia verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `gemma3_text`) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `--max-kv-size 8192`) |
| Tipos de cuantizacion | MLX affine 3-bit ponderado por capa (2/3/4 bits en tensores lineales, 4 bits en embeddings, 6 bits en `lm_head`), grupo 64; ~3,491 bpw efectivos |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors MLX (3 archivos: 5,36 GB + 5,36 GB + 1,06 GB; 10,98 GiB de pesos, 14,85 GiB totales) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 27B instruct, un transformer decoder-only de Google. Esta ficha no dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, ni las etapas de alineacion (RLHF/DPO) del modelo base; esos datos corresponden a la model card oficial de `google/gemma-3-27b-it`, que no forma parte de la informacion proporcionada.

La innovacion de este repositorio es exclusivamente el esquema de cuantizacion post-entrenamiento. El procedimiento descrito: (1) cuantizar cada tensor lineal de forma aislada a 2, 3 y 4 bits con MLX affine y grupo 64, midiendo el dano como KL(fp16 || cuantizado) sobre 3.066 tokens de entrenamiento de WikiText-2, 1.022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown); (2) partir de 4 bits en todas las capas y aplicar iterativamente la degradacion con menor dano por byte ahorrado hasta encajar el presupuesto; (3) convertir con `mlx_lm.convert` usando un `quant_predicate` por capa. No se aplico abliteration: los pesos derivan del modelo base sin modificar su comportamiento de alineacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas de Gemma 3 27B instruct.
- Razonamiento y matematicas de varios pasos (los benchmarks reportados incluyen GSM8K).
- Generacion de codigo, con perplejidad medida sobre un slice de codigo Python.
- Respuesta a instrucciones mediante plantilla de chat (`chat_template.jinja` incluida).
- Capacidades multimodales (vision) del Gemma 3 original: no confirmadas en este repo; la arquitectura declarada es `gemma3_text` y no se documenta el procesador de imagen.
- Tool calling y uso como agente: no documentado en la informacion proporcionada.
- Multilingue: los metadatos solo declaran `en`; el soporte multilingue del modelo base no se confirma aqui.

## Casos de uso

- Inferencia local en Mac de 24 GB o 36 GB de memoria unificada: cargar los 11,79 GB de pesos con `mlx-lm` permite disponer de un modelo de 27B en hardware de consumo Apple, algo imposible con bf16.
- Prototipado de asistentes conversacionales en local: la plantilla de chat incluida y el pipeline `text-generation` permiten levantar un chatbot sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion mixta: el histograma de bits y las mediciones de perplejidad publicadas sirven como referencia reproducible para comparar esquemas de asignacion de bits por capa.
- Generacion de codigo en flujos de desarrollo offline: la perplejidad en codigo Python (5,47 frente a 4,98 en bf16) sugiere una degradacion moderada, adecuada para autocompletado y borradores en un IDE local.
- Razonamiento matematico asistido en estaciones de trabajo Apple: los resultados de GSM8K reportados (89,0% strict) permiten usar el modelo para resolver problemas aritmeticos de varios pasos en local.
- Docencia e investigacion sobre compresion de modelos: el repositorio documenta el criterio de seleccion de bits y los scripts de medicion, lo que facilita replicar el experimento con otros modelos.
- Procesamiento de documentacion tecnica en ingles: dado que los metadatos solo declaran ingles, es apropiado para resumen y extraccion sobre corpus en esa lengua.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre los pesos enviados desquantizados a bf16 en GPU. MMLU es 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K es 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1% | 89,0% | 89,0% |
| 3-bit affine uniforme, grupo 64 (simulado) | 75,3% | 68,0% | 74,0% |

Perplejidad en held-out (WikiText-2 test, 32.704 tokens; codigo Python, 8.176 tokens; secuencia 512):

| Modelo | Tamano pesos (GB) | bpw | WikiText-2 ppl | Codigo Python ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 10,7867 | 4,9757 |
| Este repo (leCore Unicron mix) | 11,79 | 3,491 | 12,5122 | 5,4731 |
| MLX 3-bit uniforme, grupo 64 | 11,82 | 3,500 | 13,1617 | 5,5558 |

No se ejecutaron otros benchmarks de tareas downstream.

## Requisitos de hardware

- VRAM/memoria unificada: 11,79 GB de pesos; el repo completo ocupa 14,85 GB. La model card confirma funcionamiento en equipos de 24 GB, 36 GB y 128 GB (Strix Halo).
- En un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU: `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas de memoria unificada. No hay soporte documentado para CUDA ni ROCm en este commit; los loaders de TensorFold para ROCm, MLX y MPS estan en PR abiertos y, segun el autor, todavia no se ha generado ningun token desde esos checkpoints.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 24 GB o superior. No se documenta su ejecucion en RTX 4090 u otras GPU discretas.
- Despliegue: `mlx-lm` (unica via confirmada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| staccs/gemma-3-27b-it-lecore-mlx | 27B | no disponible | MLX 3-bit mixto (~3,49 bpw) | gemma | Solo Apple Silicon; 127 descargas; gate de validacion pendiente |
| google/gemma-3-27b-it (base) | 27B | no disponible | bf16/fp16 | gemma | Repo restringido (gated); requiere aceptar terminos |
| MLX 3-bit uniforme del mismo modelo | 27B | no disponible | 3-bit affine grupo 64 | gemma | Referencia de comparacion del autor; peor perplejidad y GSM8K |

No se dispone de datos de otros modelos comparables (por ejemplo, cuantizaciones GGUF de Gemma 3 27B para llama.cpp) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card retira explicitamente afirmaciones de versiones anteriores (libro mayor de flota, secciones de circuitos generadas, presencia de un circuito SHA-256/QWork/1 o Leanify/1 en los pesos). No deben considerarse validas.
- El "gate" de validacion figura como `pending`: el autor no pudo verificar la identidad del modelo base porque el repo de Google devuelve 403 (repositorio restringido). La procedencia de los pesos no esta contrastada de forma independiente.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre; su funcion no esta documentada.
- La cuantizacion a 2 bits en 57 tensores lineales introduce degradacion no uniforme; la perplejidad en codigo sube de 4,98 a 5,47 y en WikiText-2 de 10,79 a 12,51. Los benchmarks son subconjuntos pequenos, con ruido de ±2 a 4 puntos.
- Riesgo de alucinacion y sesgos: no evaluados en este repositorio; se heredan los del modelo base, sin analisis propio.
- Idiomas: los metadatos solo declaran ingles; el rendimiento en castellano no esta verificado.
- Licencia: se rige por los Gemma Terms of Use, que imponen restricciones de uso (incluidas clausulas de uso aceptable y obligaciones de atribucion). Verificar su compatibilidad antes de un uso comercial.
- Solo funciona en Apple Silicon con `mlx-lm`; no hay soporte confirmado para CUDA, ROCm ni otros runtimes.
- La model card advierte que la perplejidad de contexto corto no predice la calidad global: conviene validar las salidas en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-mlx
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Pull requests de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
