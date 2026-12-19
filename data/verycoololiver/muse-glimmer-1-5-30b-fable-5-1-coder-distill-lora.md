# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA es un adaptador LoRA (QLoRA) publicado por el usuario verycoololiver sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, orientado a destilar el estilo de razonamiento y codigo de "Claude Fable 5.1 Max" en un modelo abierto de 30.000 millones de parametros. El adaptador pesa aproximadamente 200 MiB (0,4 GB el repositorio completo) y se aplica sobre el backbone de texto del modelo base, dejando intacto el codificador de vision.

El objetivo es transferir trazas de codigo y depuracion de alta calidad a un modelo de codigo abierto sin necesidad de reentrenar el modelo completo. Segun la model card, el entrenamiento consistio en 36 pasos de optimizacion sobre 768 ejemplos (unos 1,35 millones de tokens) con QLoRA en 4 bits NF4, usando dos NVIDIA Tesla T4 en Kaggle. La evaluacion reportada muestra una reduccion del 34 % en la perdida de trazas held-out (de 0,6053 a 0,4012) y una mejora marginal en HumanEval+ (de 75,0 % a 79,2 % en un subconjunto de 24 tareas), sin cambios en MBPP+.

Es relevante ahora porque demuestra un flujo de destilacion de estilo de razonamiento mediante LoRA de bajo coste computacional, compatible con llama.cpp (--lora) y PEFT, y con licencia Apache-2.0. No obstante, se trata de un checkpoint temprano con evaluacion limitada: los propios autores advierten que las diferencias en benchmarks de codigo estan dentro del ruido estadistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (Muse Glimmer 1.5 30B); 52 capas x 8 proyecciones lineales |
| Parametros totales | No disponible (modelo base de 30B; adaptador de ~200 MiB) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 2560 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; compatible con GGUF Q4_K del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); adaptador GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base cuantizado en 4 bits NF4, afectando solo al backbone de texto (el codificador de vision queda sin modificar). La configuracion LoRA es r=16, alpha=32, dropout 0,05, aplicada a las 8 proyecciones lineales (q, k, v, o, attn_gate y mlp gate/up/down) de las 52 capas. Se uso una tasa de aprendizaje de 1,5e-05, batch efectivo de 16 y longitud maxima de secuencia de 2560 tokens, durante 36 pasos de optimizacion (768 ejemplos, aproximadamente 1,35 millones de tokens), conservando el mejor checkpoint held-out (paso 36). El entrenamiento se ejecuto en 2x NVIDIA Tesla T4 (Kaggle).

Los datos provienen de dos conjuntos: MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x (Apache-2.0), del que se usaron 429 ejemplos de trayectorias agenticas de codigo, y DSFFGFG456/fable-5-coding-and-debugging-traces (CC-BY-4.0), con 339 ejemplos de codigo y depuracion en Python, TypeScript, Go, Java, C#, Rust, C/C++ y shell, entre otros. Los datos se mapearon a la plantilla de chat nativa de Muse Glimmer 1.5 (razonamiento en etiquetas think y llamadas a herramientas nativas). El conjunto de entrenamiento se filtro contra los 164 prompts de HumanEval+ y 378 de MBPP+ para evitar contaminacion.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento previo a la respuesta (etiquetas think), segun la plantilla de chat del modelo base.
- Generacion y depuracion de codigo en multiples lenguajes: Python, TypeScript, Go, Java, C#, Rust, C/C++ y shell, segun los datos de entrenamiento.
- Soporte de llamadas a herramientas nativas (tool calling) heredado de la plantilla de chat del modelo base.
- Razonamiento en multiples pasos orientado a trayectorias agenticas de codigo.
- Capacidades multimodales del modelo base: el adaptador no modifica el codificador de vision, por lo que las entradas de imagen se comportan como en el modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia a la programacion en editor o IDE: el adaptador aplica un estilo de razonamiento y depuracion similar al de trazas de alta calidad, adecuado para autocompletado, explicacion de codigo y propuestas de correccion en proyectos con multiples lenguajes.
- Depuracion automatizada de errores: el modelo razona antes de responder y puede analizar trazas de error y proponer correcciones paso a paso, aprovechando los ejemplos de depuracion del conjunto de datos.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling y plantilla de chat nativa, puede integrarse como paso de revision o generacion de parches en flujos automatizados.
- Agentes de codigo de multiples pasos: las trayectorias agenticas del conjunto de datos lo hacen adecuado para tareas que requieren planificacion, edicion y verificacion iterativa.
- Prototipado rapido en local con llama.cpp: al existir un adaptador GGUF compatible con llama.cpp --lora y con el GGUF Q4_K oficial del modelo base, se puede desplegar en equipos con recursos limitados sin descargar un modelo nuevo.
- Evaluacion comparativa de tecnicas de destilacion: util como referencia para investigar la transferencia de estilo de razonamiento mediante LoRA de bajo coste sobre modelos abiertos de 30B.
- Generacion de documentacion tecnica y explicaciones de codigo: el estilo de razonamiento destilado favorece respuestas estructuradas y justificadas, aunque con las limitaciones de evaluacion descritas.

## Benchmarks y rendimiento

Resultados reportados en la model card (decodificacion greedy, pesos 4-bit NF4, reasoning_effort=medium, presupuesto de generacion de 1024 tokens, pass@1 verificado por ejecucion con EvalPlus en subproceso aislado):

| Metrica | Base Muse Glimmer 1.5 30B | Este LoRA |
|---|---|---|
| Perdida held-out de trazas de codigo Fable 5.1 (64 filas) | 0,6053 | 0,4012 (-0,2041) |
| HumanEval+ pass@1 (subconjunto de 24 tareas) | 18/24 (75,0 %) | 19/24 (79,2 %) |
| MBPP+ pass@1 (subconjunto de 24 tareas) | 17/24 (70,8 %) | 17/24 (70,8 %) |
| pass@1 combinado (48 tareas) | 35/48 (72,9 %) | 36/48 (75,0 %) |

La model card advierte que los subconjuntos de codigo son pequenos (24 tareas cada uno) y que una diferencia de ±1 tarea esta dentro del ruido; el efecto claro es la caida de la perdida held-out. No se han ejecutado HumanEval+/MBPP+ completos ni benchmarks agenticos tipo SWE.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 30B parametros; en BF16 requeriria aproximadamente 60 GB de VRAM, y en cuantizacion 4-bit (NF4 o GGUF Q4_K) alrededor de 15-20 GB, estimacion orientativa no confirmada en la documentacion.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en 2x NVIDIA Tesla T4 (16 GB cada una) con QLoRA 4-bit.
- Compatibilidad con GPU de consumo: plausible en GPUs de 24 GB (por ejemplo RTX 4090) usando cuantizacion 4-bit del modelo base, aunque no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers>=5.27.1 con soporte nativo de muse_glimmer y PEFT; llama.cpp con --lora usando el adaptador GGUF y el GGUF Q4_K oficial de meta-models/Muse-Glimmer-1.5-30B-GGUF.
- Latencia y throughput: no disponibles.
- Nota operativa: se recomienda un presupuesto de al menos 2048 tokens nuevos, ya que el modelo razona antes de responder y presupuestos cortos pueden truncar la respuesta final.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base (meta-models/Muse-Glimmer-1.5-30B) sirve de linea base: mismo tamano (30B), misma licencia Apache-2.0 y mismas capacidades, con la diferencia de que este adaptador anade el estilo de razonamiento destilado y una mejora reportada de +4,2 puntos en HumanEval+ (subconjunto de 24 tareas) y -34 % en perdida held-out. No se conocen en la informacion disponible otros adaptadores LoRA de destilacion de codigo sobre el mismo modelo base para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoint temprano: el entrenamiento se detuvo por limite de tiempo mientras la perdida held-out seguia bajando; hay un entrenamiento mas largo planificado.
- Evaluacion limitada: subconjuntos pequenos de HumanEval+ y MBPP+ (24 tareas cada uno), sin benchmarks completos ni pruebas agenticas tipo SWE; las diferencias en codigo estan dentro del ruido.
- Solo texto: el adaptador no toca el codificador de vision; las entradas de imagen se comportan como en el modelo base.
- Riesgo de alucinacion: no se han publicado analisis especificos; debe asumirse el riesgo habitual de los modelos generativos de codigo y texto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; los datos de entrenamiento son mayoritariamente de codigo y trazas en ingles.
- Licencia: Apache-2.0 para el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base y de los conjuntos de datos empleados (uno de ellos CC-BY-4.0, con atribucion a DSFFGFG456).
- Requisito de version: transformers>=5.27.1 para el soporte nativo de muse_glimmer.
- Presupuesto de generacion: con menos de 2048 tokens nuevos la respuesta final puede quedar truncada por el razonamiento previo.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Adaptador GGUF para llama.cpp: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset DSFFGFG456/fable-5-coding-and-debugging-traces: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
