# Vamsiyyy/Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit

## Resumen

Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit es una version cuantizada a 2 bits del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por el usuario Vamsiyyy. Se trata de un binario pre-cuantizado en formato propietario F3BM (v1) disenado para TileLUT, un motor de inferencia escrito en Swift + Metal para Apple Silicon, sin dependencia de Python en tiempo de ejecucion.

El modelo base es un transformer MoE de Qwen con 30.500 millones de parametros totales, aproximadamente 3.300 millones activos, 48 capas, 128 expertos y enrutamiento top-8. La cuantizacion comprime los 61,04 GB del modelo en BF16 hasta 8,272 GB (2,01 bits por peso lineal), lo que permite ejecutarlo en un MacBook Air de 16 GB de RAM unificada, donde una cuantizacion estandar de 4 bits desbordaria a swap en SSD.

La relevancia de esta publicacion es practica: demuestra que un MoE de 30B puede caber y funcionar a velocidad util (45,5 tokens por segundo en un M4 de 10 nucleos GPU) en hardware de consumo Apple, mediante cuantizacion vectorial con codebooks compartidos entre expertos y decodificacion eficiente en Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3), 48 capas, 128 expertos, enrutamiento top-8 |
| Parametros totales | 30.500 millones (30.5B) |
| Parametros activos | Aproximadamente 3.300 millones (~3.3B) |
| Longitud de contexto | 8.192 tokens en el ejemplo de ejecucion del motor (no se especifica el maximo del modelo base en la informacion disponible) |
| Tipos de cuantizacion | 2 bits por peso lineal (2,01 b/w), codebooks FP16 residuales 2x256, indices uint8, embeddings y lm_head en INT8 con grupo 32 |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | F3BM v1 (binario propietario de TileLUT), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer de mezcla de expertos con 48 capas, 128 expertos y enrutamiento top-8, lo que da 30.500 millones de parametros totales con solo unos 3.300 millones activos por token. Esta relacion de activacion reduce drasticamente el coste computacional por token frente a un modelo denso del mismo tamano.

La cuantizacion se realizo sin backpropagation (0 pasos de gradiente) mediante Reverse-Cholesky LDLQ con streaming desde disco. El formato F3BM v1 usa codebooks residuales FP16 de 2x256, indices uint8 y codebooks compartidos a nivel de capa para gate_proj y up_proj entre los 128 expertos, con codebooks especificos por experto para down_proj. La calibracion empleo 32 x 256 (8.192) tokens extraidos de WikiText-2, la libreria estandar de Python y el conjunto auxiliar de entrenamiento de MMLU. Los embeddings y lm_head se cuantizan a INT8 con grupo 32.

## Capacidades

- Generacion de texto y razonamiento en el idioma principal (ingles) y capacidad multilingue heredada del modelo base.
- Soporte de conversacion multi-turno mediante el modo chat del motor TileLUT con cache KV configurable (8K en el ejemplo).
- Razonamiento de multiples pasos y tareas de conocimiento general, evidenciado por resultados en MMLU, ARC y BoolQ.
- Ejecucion local en Apple Silicon sin runtime de Python, solo con Swift + Metal.
- Carga rapida del modelo mediante mmap de pagina alineada a 16 KB (174 ms en caliente).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles Apple: el modelo cabe en 16 GB de RAM unificada con unos 7,7 GB libres para macOS y cache KV, lo que permite mantener conversaciones multi-turno con contexto de 8K sin recurrir a la nube.
- Evaluacion y prototipado de modelos MoE en hardware de consumo: un investigador puede medir el comportamiento de un MoE de 30B en un MacBook Air sin GPU dedicada, usando el motor TileLUT y los scripts de benchmark incluidos.
- Inferencia en entornos sin conexion o con requisitos de privacidad: al ejecutarse integramente en local con un binario de 8,27 GB, es adecuado para escenarios donde los datos no pueden salir del dispositivo.
- Clasificacion y respuesta a preguntas de conocimiento general: los resultados en MMLU (72,98%), ARC-Challenge (91,13%) y BoolQ (85,40%) lo hacen util para tareas de QA y razonamiento de sentido comun en aplicaciones internas.
- Generacion de texto en lote con bajo coste de memoria: la relacion de 3,3B parametros activos reduce el ancho de banda necesario, permitiendo throughput de 45,5 tokens por segundo en un solo hilo de decodificacion.
- Desarrollo y pruebas de motores de inferencia alternativos: el formato F3BM y el motor TileLUT sirven como referencia para implementar decodificacion cuantizada en Metal y comparar paridad numerica con PyTorch (coseno 0,999856).

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en un Apple M4 MacBook Air (GPU de 10 nucleos, 16 GB de RAM):

| Metrica | Valor | Notas |
|---|---|---|
| Tamano del fichero | 8,272 GB (8.272.084.992 B) | mmap zero-copy alineado a pagina de 16 KB |
| Tiempo de carga | 174 ms (caliente) / 207 ms (KV de 8K) | makeBuffer(bytesNoCopy:) |
| Velocidad de decodificacion (B=1) | 45,5 tok/s real (46,5 GPU) | 54,4 tok/s solo bloques, 37,0 GB/s de ancho de banda LUT activo, 106,2 GB/s en lm_head INT8 |
| Paridad con PyTorch | Coseno 0,999856 (Top-5 5/5) | Error medio 0,05288, Top-1 PASS |
| Perplejidad (10 x 192) | Stdlib 11,56 / WikiText-2 11,79 | Sin backprop (0 pasos de gradiente) |
| ARC-Easy (n=500) | 97,20% (±1,48%) | 486 / 500 |
| ARC-Challenge (n=1.172) | 91,13% (±1,63%) | 1.068 / 1.172 |
| MMLU (10 x 57 asignaturas, n=570) | 72,98% (±3,64%) | 416 / 570 |
| BoolQ (n=500) | 85,40% (±3,10%) | 427 / 500 |
| Media zero-shot en 4 tareas (2.742 preguntas) | 86,68% | Medido directamente en Metal |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 8,27 GB para los pesos mas el espacio de la cache KV; el autor indica que quedan aproximadamente 7,7 GB libres en un equipo de 16 GB.
- Hardware objetivo: Apple Silicon con Metal; el benchmark se realizo en un M4 MacBook Air de 10 nucleos GPU y 16 GB de RAM.
- Cabe en GPU de consumo Apple: si, en equipos con 16 GB o mas de memoria unificada; el autor senala que una cuantizacion de 4 bits estandar desbordaria a swap en SSD en ese mismo equipo.
- No se documenta compatibilidad con GPU NVIDIA ni con CUDA en la informacion disponible.
- Opciones de despliegue: motor TileLUT (Swift + Metal, compilado con swiftc); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato F3BM no es compatible con ellos segun la informacion disponible.
- Latencia y throughput: carga en 174 ms (caliente) o 207 ms con KV de 8K; decodificacion de 45,5 tok/s real (46,5 tok/s en GPU) con lote B=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit | 30,5B totales / ~3,3B activos | 8K en el ejemplo del motor | MMLU 72,98%, ARC-C 91,13%, BoolQ 85,40% | Apache 2.0 | Hugging Face, formato F3BM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (base, BF16) | 30,5B totales / ~3,3B activos | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face, BF16 (61,04 GB) |
| Cuantizacion estandar de 4 bits del mismo base | 30,5B totales / ~3,3B activos | No disponible | No disponible | Apache 2.0 (heredada) | No disponible en esta ficha |

La comparativa se limita al modelo base y a una cuantizacion generica de 4 bits porque no se han proporcionado datos de otros modelos de la misma categoria. La diferencia clave frente al base es el tamano (8,27 GB frente a 61,04 GB) y el motor de ejecucion especifico para Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion a 2,01 bits por peso introduce perdida de precision; el autor reporta perplejidad de 11,56 en stdlib y 11,79 en WikiText-2, valores que deben compararse con el modelo base antes de usarlo en produccion.
- La tokenizacion del motor CLI usa coincidencia de prefijo mas largo contra el vocabulario embebido, no fusiones BPE completas, lo que puede degradar la calidad en textos con tokenizacion compleja.
- El prefill del prompt se realiza con T=1, lo que afecta a la latencia en prompts largos.
- El formato F3BM es propietario de TileLUT y no es compatible con ecosistemas estandar (safetensors, GGUF, vLLM, llama.cpp), lo que limita la portabilidad.
- El modelo solo se ha verificado en Apple Silicon con Metal; no hay datos de rendimiento en otras plataformas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- El modelo base esta orientado principalmente al ingles; el soporte multilingue se hereda pero no se cuantifica en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Vamsiyyy/Qwen3-30B-A3B-Instruct-2507-TileLUT-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio TileLUT: https://github.com/vamsiy78/tile-lut
- Documentacion de formatos: https://github.com/vamsiy78/tile-lut/blob/main/FORMATS.md
- Script de calibracion: https://github.com/vamsiy78/tile-lut/blob/main/lut/training/flash3b_lut_moe_stream30b.py
