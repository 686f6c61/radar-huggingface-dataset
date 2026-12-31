# onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF es una recopilacion de cuantizaciones GGUF de un derivado "abliterated" del modelo ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, publicado por el usuario onemunanoyo en Hugging Face. El modelo pertenece a la familia Qwen4, con arquitectura MoE (mixture of experts) de 35B parametros totales y 3B activos segun la nomenclatura A3B, y esta orientado a generacion de texto y tareas imagen-texto. La edicion consiste exclusivamente en modificar peso de 90 tensores en la variante Q4_K_S, sin entrenamiento, fine-tuning ni destilacion adicionales.

La relevancia de esta ficha reside en que ofrece variantes GGUF desde IQ2_S (13,39 GB) hasta Q4_K_S (20,92 GB), mas un shard compartido de n-gramas Q8_0 de 21,76 GB, lo que permite ejecutar un modelo MoE de 35B en hardware consumer con llama.cpp. El proceso de "abliteration" suele aplicarse para reducir los rechazos del modelo ante solicitudes consideradas sensibles, lo que afecta a los filtros de seguridad del modelo base.

La licencia es Apache-2.0 y el repositorio acumula 25.848 descargas y 4 likes en el momento de la consulta, con actualizacion el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), etiquetada como Qwen4 |
| Parametros totales | 20.480.458.752 segun metadatos del Hub (la nomenclatura del nombre indica 35B) |
| Parametros activos | 3B segun la nomenclatura A3B (no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q4_K_S, mas shard n-gram Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos divididos en dos shards, mas shard n-gram independiente) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia Qwen4, segun las etiquetas del repositorio (`moe`, `qwen4`). Incluye tensores MTP (multi-token prediction), que en el Q4_K_S son 30 tensores que permanecen identicos byte a byte respecto al modelo base. Tambien incorpora una tabla de n-gramas compartida en formato Q8_0 que se carga como shard independiente via el parametro `--ple` de llama.cpp.

La edicion realizada por el autor es solo de pesos: no hay entrenamiento, fine-tuning ni destilacion. En la variante Q4_K_S se cambiaron 90 tensores (los nombres y recuentos de las demas variantes no estan registrados). Los 821 tensores restantes, la cabecera GGUF, las escalas de cuantizacion y 33.908 bloques con delta de edicion cero coinciden con el archivo original. No se documenta el metodo exacto de abliteration ni los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible).

## Capacidades

- Generacion de texto en general, con soporte de tareas imagen-texto segun las etiquetas del repositorio.
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Prediccion multi-token (MTP) mediante los tensores MTP incluidos y el parche del 7 de diciembre de 2026.
- Uso de tabla de n-gramas Q8_0 compartida para decodificacion asistida en llama.cpp.
- Capacidades multilingues: no disponibles.
- Tool calling y agentes: no documentados.
- La edicion "abliterated" reduce los rechazos ante solicitudes sensibles, aunque este comportamiento no se cuantifica en la model card.

## Casos de uso

- Ejecucion local en un unico equipo consumer: la variante IQ2_S (13,39 GB) o IQ3_XXS (15,54 GB) permite cargar el modelo en GPUs de 24 GB o en configuraciones CPU+GPU con llama.cpp, algo inviable con el modelo completo en FP16.
- Prototipado de un MoE de 35B en estaciones de trabajo: la variante Q4_K_S (20,92 GB) cabe en una GPU de 24 GB junto con el shard n-gram Q8_0, facilitando pruebas de calidad antes de escalar a infraestructura mayor.
- Investigacion sobre abliteration: el repositorio permite comparar los pesos editados con el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF para medir el efecto de la modificacion sobre rechazos y calidad.
- Despliegue offline y privacidad: al tratarse de GGUF y ejecutarse con llama.cpp, es adecuado para entornos sin conexion donde no se pueden enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: disponer de IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S y Q4_K_S permite medir la perdida de calidad frente al tamano de archivo en un mismo modelo.
- Tareas de prediccion multi-token: los tensores MTP y el parche asociado permiten probar decodificacion especulativa en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo EVALUATION.md interno del repositorio, pero sus cifras no aparecen en los datos proporcionados.

## Requisitos de hardware

- Tamano de los archivos (no requisitos de VRAM): IQ2_S 13,39 GB, Q2_K_XL 14,46 GB, IQ3_XXS 15,54 GB, IQ3_S 16,61 GB, Q4_K_S 20,92 GB, mas el shard n-gram Q8_0 compartido de 21,76 GB que debe cargarse siempre.
- VRAM estimada: no disponible. Como referencia, el modelo Q4_K_S mas el shard Q8_0 suma aproximadamente 42,68 GB de archivos, de los cuales una parte puede residir en RAM/VRAM segun la configuracion de llama.cpp.
- GPU consumer: la variante IQ2_S mas el shard de 21,76 GB supera los 24 GB de una RTX 4090, por lo que se requiere descarga en RAM o una GPU con mas memoria; no hay mediciones publicadas.
- GPU de datacenter (A100, H100, etc.): compatibles a nivel de formato GGUF, sin datos de rendimiento verificados.
- Despliegue: llama.cpp (evaluado con build b12977 con soporte Qwen4, pasando el shard via `--ple`). La compatibilidad con vLLM, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF (este) | 20.480.458.752 segun Hub, MoE A3B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, GGUF en 5 variantes |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | mismo base | no disponible | no disponible | Apache-2.0 (segun model card) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La edicion "abliterated" reduce los filtros del modelo base; en produccion puede devolver contenido sensible o inapropiado y no deberia exponerse sin una capa de moderacion adicional.
- La edicion solo afecta a pesos y no hay validacion publicada de su efecto sobre calidad, seguridad o alucinacion.
- Riesgo de alucinacion: presente en todo modelo generativo; no hay evaluaciones disponibles.
- Idiomas y contexto: no documentados, lo que impide garantizar cobertura multilingue ni ventanas largas.
- La carga requiere el shard n-gram Q8_0 (21,76 GB) junto al modelo, duplicando practicamente el espacio en disco.
- Algunas variantes estan divididas en dos archivos (shards 00001-of-00002); el proceso de descarga y carga debe gestionar ambos.
- Los tensores MTP requieren aplicar el parche publicado el 7 de diciembre de 2026 para actualizar un GGUF existente.
- Licencia Apache-2.0: uso comercial permitido con atribucion, pero la responsabilidad del comportamiento del modelo abliterado recae en el desplegador.
- Metricas de descarga y likes modestas (25.848 y 4); no hay comunidad ni soporte formal documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Shard n-gram Q8_0: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Variante Q4_K_S: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/Qwen4-35B-A3B-GSQ-RCO-Abliterated-Q4_K_S-00001-of-00002.gguf
- Parche MTP: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/mtp-patch/20261207/README.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Pagina de apoyo del autor: https://ko-fi.com/onemunanoyo
