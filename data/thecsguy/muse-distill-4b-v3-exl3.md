# thecsguy/Muse-Distill-4B-V3-EXL3

## Resumen
Muse-Distill-4B-V3-EXL3 es un modelo de razonamiento compacto orientado a ejecucion local, desarrollado por el usuario thecsguy y derivado de Qwen/Qwen3-4B-Thinking-2507. El autor lo describe como una destilacion de Qwen3-30B-A3B-Thinking-2507 mediante GKD con logits dispersos Top-64, seguida de RLVR con Dr.GRPO en cuatro dominios (matematicas, Python verificado por ejecucion, Rust verificado con rustc e instrucciones estrictas) y combinacion de checkpoints (souping). Se distribuye en cuantizacion EXL3 K4 de 4.000 bits por peso con embeddings atados, con un peso en disco de 1.888 GiB, y en un GGUF del drafter especulativo DFlash-2 de 3 capas.

Su relevancia practica reside en el objetivo declarado de inferencia en dispositivo: Apple Silicon e iPhone via Metal 4 NAX con el runtime Loopy, a 105-163 tok/s y paridad exacta en decodificacion greedy. Segun la model card, la variante cuantizada alcanza un compuesto de 73,2% en una suite de 290 prompts con verificacion ejecutable, frente a 62,1% de la version V2 EXL3 del mismo autor. La arquitectura base es la de Qwen3-4B (transformer denso), aunque la informacion disponible no detalla su configuracion interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3-4B-Thinking-2507 (detalles internos no disponibles) |
| Parametros totales | 2.027.597.260 B en la variante EXL3 Tied K4; el Hub informa de 248.918.784 parametros en los pesos completos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 K4 (4.000 bpw, sin K1.5, embeddings atados); el drafter DFlash-2 se distribuye en GGUF Q3_K-MIX |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `4b-1.89g/`) y GGUF (`dflash-muse-v3-4b-3L-Q3_K-MIX.gguf`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-Thinking-2507 y se destila desde Qwen3-30B-A3B-Thinking-2507 con GKD (Generalized Knowledge Distillation) offline y logits dispersos Top-64. Despues se aplica RLVR con Dr.GRPO equilibrado en cuatro dominios: matematicas, Python con verificacion por ejecucion, Rust con verificacion con rustc e instrucciones estrictas con presupuesto de razonamiento acotado (crisp-budget thinking). El autor indica tambien souping de checkpoints entre ejecuciones. La model card menciona etiquetas think como parte del comportamiento de razonamiento del modelo base, sin detallar su manejo.

La variante distribuida usa cuantizacion EXL3 K4 a 4.000 bpw, descarta la paleta K1.5 y ata `embed_tokens` y `lm_head` (`tie_word_embeddings: true`), lo que reduce el peso en disco a 1.888 GiB (2.027.597.260 bytes). Se incluye ademas un drafter especulativo DFlash-2 de 3 capas, entrenado on-policy con KL, de 112,55 MiB, con una aceptacion declarada de 3,11 tok/step en evaluacion apartada.

## Capacidades
- Razonamiento de tipo Chain-of-Thought con presupuesto acotado, orientado a tareas cortas y verificables.
- Matematicas y resolucion de problemas numericos (GSM8K, MATH-500 en la evaluacion del autor).
- Generacion de codigo en Python y Rust con verificacion de ejecucion en el entrenamiento.
- Seguimiento estricto de instrucciones con restricciones de formato o longitud.
- Limpieza de cadena de razonamiento y resistencia a repeticiones, medidas por las metricas CoT Clean y Anti-Rep del autor.
- Decodificacion especulativa con el drafter DFlash-2 incluido y paridad exacta en modo greedy.
- Extraccion de caracteristicas (tag del Hub `feature-extraction`).
- Etiquetas think presentes en el modelo base y en el comportamiento de razonamiento.
- No se documentan soporte de vision, audio, tool calling ni function calling.

## Casos de uso
- Inferencia en iPhone y Apple Silicon: el modelo cabe en 1.888 GiB y el autor reporta 105-163 tok/s con Metal 4 NAX y el runtime Loopy, lo que permite asistentes locales sin conexion.
- Tareas de usuario final con razonamiento acotado en movilidad: resolucion de problemas matematicos y calculos cotidianos, con la variante Tied EXL3 como compromiso entre tamano y calidad.
- Autocompletado y asistencia de programacion en编者 local para Python y Rust: el entrenamiento incluye verificacion de ejecucion y rustc, y la decodificacion especulativa reduce la latencia en entornos interactivos.
- Clasificacion y evaluacion automatizada de instrucciones: el modelo obtiene 90,0% en la metrica de restricciones instrictas (96,7% en el detalle entre parentesis), util para juicios simples en pipelines de datos.
- Prototipado de agentes de un solo paso con presupuesto de razonamiento corto: la metrica CoT Clean (93,5%) y Anti-Rep (93,5%) indican salidas mas predecibles que la version V2.
- Extraccion de caracteristicas y embeddings en pipelines de recuperacion de baja huella: el tag feature-extraction y los embeddings atados permiten reutilizar representaciones sin duplicar matriz.
- Evaluacion comparativa de tecnicas de destilacion y RLVR: el autor publica la comparacion entre V2 y V3 y entre BF16 y EXL3, util como referencia metodologica.

## Benchmarks y rendimiento
Datos aportados por la model card del autor (suite de 290 prompts con verificacion de ejecucion, semilla 202604):

| Modelo | Tamano en disco | GSM8K | MATH-500 | Python (exec) | Rust (rustc) | Instrucciones (Constr.) | CoT Clean / Anti-Rep | Composite |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Muse 4B V2 EXL3 | 1.941 GiB | 78,0% | 65,0% | 64,0% | 10,0% | 80,0% (93,3%) | 91,4% / 87,9% | 62,1% |
| Muse 4B V2 BF16 | 7,6 GiB | 79,0% | 66,0% | 66,0% | 20,0% | 83,3% (86,7%) | 88,6% / 85,5% | 65,2% |
| Muse 4B V3 BF16 (50A/50B Soup) | 7,6 GiB | 91,0% | 75,0% | 78,0% | 50,0% | 86,7% (96,7%) | 95,2% / 93,8% | 77,5% |
| Muse 4B V3 Tied EXL3 K4 | 1.888 GiB | 87,0% | 74,0% | 74,0% | 30,0% | 90,0% (96,7%) | 93,5% / 93,5% | 73,2% |

No se han publicado resultados de benchmarks independientes en la informacion disponible. Esta suite y su agregado Composite son definidos por el autor, por lo que no son directamente comparables con evaluaciones publicas de MMLU o HumanEval.

## Requisitos de hardware
- VRAM estimada: el peso EXL3 K4 ocupa 1.888 GiB en disco; con overhead de contexto y runtime, se espera un uso de memoria en torno a 2,5-3,5 GB, aunque no hay mediciones publicadas en la ficha.
- El drafter DFlash-2 anade 112,55 MiB en Q3_K-MIX.
- GPU recomendadas: no disponibles; el autor reporta ejecucion nativa en Apple Silicon e iPhone con Metal 4 NAX. No se documentan pruebas en A100, H100, RTX 4090 ni otras GPU NVIDIA.
- Cabida en GPU de consumo: el tamano es compatible en teoria con GPUs de 4-8 GB de VRAM, pero no hay confirmacion para CUDA.
- Opciones de despliegue: Loopy en Apple Silicon; el GGUF del drafter sugiere compatibilidad con el ecosistema llama.cpp, aunque no se documenta el formato de pesos del modelo principal para dicho runtime. vLLM, Ollama y TGI no estan confirmados.
- Latencia y throughput: 105-163 tok/s en Apple Silicon e iPhone segun el autor, con aceptacion de 3,11 tok/step del drafter en evaluacion apartada y paridad exacta en modo greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Distill-4B-V3-EXL3 | 2.027.597.260 B en EXL3 K4 | No disponible | Composite 73,2% (suite del autor) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Muse 4B V3 BF16 (50A/50B Soup) | Tamaño BF16 de 7,6 GiB | No disponible | Composite 77,5% (suite del autor) | Apache-2.0 | Repo del mismo autor, segun la model card |
| Qwen/Qwen3-4B-Thinking-2507 | 4B, denso | No disponible en esta ficha | No disponible | Apache-2.0 | Hub de Qwen |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales, MoE | No disponible en esta ficha | No disponible | Apache-2.0 | Hub de Qwen (profesor de destilacion) |

La comparativa con modelos de otros autores (por ejemplo, otras destilaciones de 4B o modelos de razonamiento de tamano similar) no esta disponible: no se han encontrado datos publicados en la informacion proporcionada.

## Limitaciones y advertencias
- El repo muestra 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente (creada y actualizada el 1 de enero de 2027) sin validacion externa.
- Los benchmarks proceden exclusivamente del autor y usan una suite propia de 290 prompts con semilla fija; no son comparables con evaluaciones estandar.
- La caida respecto a la version BF16 es relevante en tareas sensibles a la cuantizacion: Rust pasa de 50,0% a 30,0% y GSM8K de 91,0% a 87,0% en la suite del autor.
- El Hub informa de 248.918.784 parametros en los pesos completos, frente a 2.027.597.260 B declarados para la variante EXL3; esta discrepancia debe verificarse antes de usar el modelo en produccion.
- No se han publicado idiomas soportados; no hay garantia de calidad fuera del ingles o del idioma de entrenamiento del modelo base.
- No hay datos de longitud de contexto; los presupuestos de razonamiento cortos forman parte del entrenamiento, pero los limites reales de ventana no estan documentados.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones heredadas de Qwen3-4B-Thinking-2507.
- Los datos de rendimiento en Apple Silicon e iPhone son del autor y no se han reproducido de forma independiente.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad.
- El despliegue en GPU NVIDIA y en servidores con vLLM o TGI no esta documentado; la integracion en produccion sobre CUDA requeriria validacion propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/thecsguy/Muse-Distill-4B-V3-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Runtime Loopy: https://github.com/itsthecsguy/loopy
