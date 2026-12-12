# PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s

## Resumen

Qwen4-35B-A3B-uncensored-cyber-lora-gsq-rco-iq3-s es un archivo GGUF derivado del modelo Qwen4-35B-A3B del Qwen Team, publicado por el usuario PurpleYoba. Combina tres intervenciones sobre el modelo original: la cuantizacion GSQ-RCO de ISTA-DASLab, la eliminacion de las direcciones de rechazo de alesha-pro mediante la receta de merge de WaveCut, y la actualizacion entrenada del LoRA Cyber-Frost-35B de Blackfrost AI, orientada a ciberseguridad, uso de herramientas y razonamiento cientifico y matematico. El resultado es un modelo de 35.000 millones de parametros totales con arquitectura MoE (3.000 millones activos por token) en cuantizacion IQ3_S.

El modelo resuelve el problema de disponer de una variante local, sin censura y con capacidades reforzadas en dominios tecnicos, ejecutable en llama.cpp. Es relevante para investigacion sobre eliminacion de rechazos y combinacion de ediciones de pesos, no para productos publicos sin moderacion. El autor declara explicitamente que el archivo aun no ha sido medido por el y que las pruebas comparativas estan pendientes.

La ficha se basa unicamente en la model card y los metadatos de Hugging Face; no hay resultados de benchmarks publicados ni datos de rendimiento medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y expertos enrutados y compartidos (base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo; el dato safetensors del repo, 395.158.784, corresponde a un tensor, no al total) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (archivo principal); tensores internos en BF16, Q8_0, Q4_K, Q5_K, Q6_K e IQ4_XS segun el tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards divididos y tabla n-gram separada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal en parte de sus capas, expertos enrutados y expertos compartidos, y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Sobre esa base, ISTA-DASLab aplico su cuantizacion GSQ-RCO, que emplea codebooks aprendidos para los expertos enrutados (referencias arXiv 2604.18556 y 2605.00649). El autor de esta ficha reconstruyo la actualizacion de Cyber-Frost como una diferencia de rango 32 sobre 310 matrices de atencion, atencion lineal y expertos compartidos (250 tensores GGUF), sin tocar ningun experto enrutado.

La eliminacion de rechazos usa tres direcciones ortonormales por capa (capas 1 a 39) de alesha-pro, aplicadas con la receta de merge de WaveCut: en las matrices de salida hacia el flujo residual se aplica W - 2,5·DᵀD·(W + Δ); en la proyeccion down del experto compartido, W + (I - DᵀD)·Δ; en el resto, W + Δ. Los tensores modificados se recodificaron a Q8_0 o BF16 para preservar la actualizacion (0,14-0,34 % del peso), y los expertos enrutados, routers, embeddings y cabeza MTP se mantienen byte a byte identicos a los de ISTA. No se especifican datos de entrenamiento adicionales, tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento cientifico y matematico reforzado por el LoRA Cyber-Frost.
- Uso de herramientas (tool use) segun el entrenamiento de Cyber-Frost.
- Conocimiento y asistencia en ciberseguridad.
- Vision, mediante los proyectores mmproj-BF16 o mmproj-F16 de Unsloth.
- Decodificacion especulativa con la cabeza MTP integrada (`--spec-type draft-mtp`) o con los drafters DFlash2 incluidos.
- Respuestas sin rechazos ante solicitudes que el modelo base rechazaria (comportamiento "uncensored").
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre eliminacion de rechazos: comparar este archivo con la variante sin Cyber-Frost y con el original de ISTA para medir el efecto de cada edicion, tal como el autor planea hacer.
- Analisis de seguridad local: el LoRA Cyber-Frost refuerza el conocimiento de ciberseguridad, util para revisar configuraciones y discutir tecnicas en un entorno aislado y con politica de contenido propia.
- Razonamiento matematico y cientifico asistido: el update entrenado mejora el rendimiento en texto cientifico y de seguridad segun las pruebas del autor en otra cuantizacion (UD-Q4_K_XL).
- Despliegue local en llama.cpp: el formato GGUF y la tabla n-gram en disco permiten ejecutar el modelo en una maquina con GPU consumer, leyendo la tabla n-gram desde disco sin ocupar VRAM.
- Procesamiento de documentos con imagenes: con `--mmproj mmproj-BF16.gguf` se habilita la torre de vision para tareas de descripcion o extraccion de informacion.
- Evaluacion de tecnicas de cuantizacion: el archivo documenta tensor a tensor las reglas de recodificacion y la fraccion de actualizacion preservada, lo que sirve para estudiar el impacto de GSQ-RCO y de la recodificacion selectiva.
- Generacion acelerada con drafters: los archivos DFlash2 permiten probar decodificacion especulativa en Gufo, aunque el autor no ha medido cual acepta mas el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el archivo aun no ha sido medido y que las comparaciones contra la variante sin Cyber-Frost y contra el original de ISTA se anadiran a la model card. En otra base (UD-Q4_K_XL) el mismo update conservo la ganancia de Cyber-Frost en texto de seguridad y ciencia sin anadir rechazos, pero no se aportan cifras.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo ocupa 82,3 GB, pero incluye la tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0) y los proyectores de vision, que no residen en VRAM; la tabla n-gram se lee desde disco unas pocas filas por token.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU consumer: no confirmado; la cuantizacion IQ3_S de un MoE de 35B con 3B activos sugiere que podria caber en GPUs de 24 GB o mas, pero no hay medicion del autor.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (PR ggml-org/llama.cpp#33626 o posterior) mediante `llama-server -m <shard 1> -ngl 99 --jinja`; Gufo para los drafters DFlash2. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (IQ3_S) | 35B totales / 3B activos | no disponible | Apache 2.0 | Sin censura, LoRA de ciberseguridad, vision, MTP |
| qwen4-35b-a3b-uncensored-gsq-rco-iq3-s | 35B totales / 3B activos | no disponible | Apache 2.0 | Misma base sin la actualizacion de Cyber-Frost |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 (segun base) | Cuantizacion GSQ-RCO original, con rechazos |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos | no disponible | no disponible | LoRA de ciberseguridad con su propia edicion de rechazos |

No hay datos de rendimiento comparativo publicados para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- El autor no ha medido el modelo; no hay garantia de que la actualizacion de Cyber-Frost se conserve integra en IQ3_S.
- La eliminacion de rechazos implica que el modelo puede responder a solicitudes daninas; no es apto para productos publicos sin moderacion.
- Riesgo de alucinacion inherente al modelo base, agravado en dominios tecnicos donde el LoRA refuerza respuestas sin verificacion.
- La recodificacion selectiva de tensores (Q8_0, BF16) altera bytes respecto al archivo de ISTA a nivel de redondeo de 8 bits en los expertos compartidos.
- La tabla n-gram ocupa 40,96 GB en BF16 o 21,76 GB en Q8_0 de disco; el autor no ha medido cual conviene.
- No se han medido que drafter (MTP o DFlash2) acepta mas el modelo.
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible.
- Licencia Apache 2.0, pero las atribuciones de Qwen Team, ISTA-DASLab, Blackfrost AI, alesha-pro y WaveCut deben respetarse segun el NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante sin Cyber-Frost: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s
- Variante UD-Q4_K_XL: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Direcciones de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Motor Gufo: https://github.com/gufo-org/gufo
