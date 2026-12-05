# qwegnai/Apex-35B-V1.0-QWP_4

## Resumen

Apex-35B-V1.0-QWP_4 es un paquete de pesos cuantizados del modelo Apex-35B-V1.0, publicado por el usuario qwegnai. El modelo base lo desarrolla Apexintelligence-AI y deriva de un post-entrenamiento sobre Qwen3.6-35B-A3B. Se trata de un modelo MoE multimodal (texto e imagen) con 35.950 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que lo situa en la categoria de modelos grandes pero con coste de inferencia contenido.

La particularidad de este paquete es que no emplea formatos estandar como safetensors, GGUF o MLX, sino un contenedor propietario QWP1 disenado para el motor de inferencia Qwegn (v0.27.1+), un runtime escrito en Swift 6.2 sobre Metal 4 para Apple Silicon. Incluye un sidecar de Latent Sparse Attention (LSA) que permite extender el contexto nativo de 262.144 tokens hasta 1.048.576 tokens con cuantizacion q4 de KV.

El interes practico es doble: por un lado, demuestra que es posible servir un MoE de 36.000 millones de parametros en hardware de consumo Apple (M5 Max, 128 GB de memoria unificada) con velocidades de prefill superiores a 6.000 tokens por segundo; por otro, su naturaleza de paquete cerrado lo ata a un unico motor, lo que limita su portabilidad pero ofrece metricas de rendimiento muy detalladas y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida qwen3_5_moe: 40 capas (30 Gated-DeltaNet + 10 de atencion completa), 16Q/2KV GQA, head_dim 256, 256 expertos (8 enrutados + 1 compartido), cabeza MTP nativa, torre de vision de 27 capas |
| Parametros totales | 35.950 millones (1.045 tensores) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 262.144 tokens nativos; cualificado hasta 1.048.576 con YaRN + KV q4 + LSA |
| Tipos de cuantizacion | HQ4_G32_M5 (401 tensores) + BF16 (644 tensores), 5,30 bits por parametro |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario QWP1 (model.qwp) + sidecar LSA (model.qlsa); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de mezcla de expertos con 40 capas: 30 capas Gated-DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion completa con GQA de 16 cabezas de consulta y 2 de clave/valor, con dimension de cabeza 256. El enrutamiento MoE activa 8 expertos de los 256 disponibles mas un experto compartido, lo que explica el bajo numero de parametros activos. Incorpora una cabeza MTP (multi-token prediction) nativa de una capa que habilita decodificacion especulativa, y una torre de vision de 27 capas para el procesamiento de imagenes. El pack anade Latent Sparse Attention mediante un sidecar QLSA0001 generado con SVD sin datos, con index_dim 64, presupuesto 2048 y aplicado en las capas [3, 7, 11, 15, 19, 23, 27, 31, 35, 39].

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni la presencia de RLHF o DPO en la informacion proporcionada. El modelo base fue post-entrenado sobre Qwen3.6-35B-A3B, lo que sugiere una herencia de las tecnicas de alineacion de la familia Qwen, pero el detalle no se especifica. La innovacion tecnica destacable es la combinacion de atencion lineal hibrida con un sidecar de atencion dispersa latente que acelera el prefill y la decodificacion en contextos largos (9,79x y 3,16x respectivamente frente a atencion densa a 256K).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento dinamico (etiquetas think).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con torre de vision integrada.
- Generacion de codigo: 82% en HumanEval y 62% en MBPP segun las pruebas del autor.
- Razonamiento agentico multi-paso: 72,7% en la suite agentic de llmprobe.
- Contexto largo cualificado hasta 1M tokens con recuperacion de aguja en pajar (3/3 en todos los niveles de 64K a 1M).
- Decodificacion especulativa mediante cabeza MTP con aceptacion variacional.
- Soporte bilingue limitado a ingles y chino.
- Conformidad de API completa (295/295) incluyendo endpoints estilo OpenAI y Ollama.

## Casos de uso

- Analisis de documentos extensos: con contexto cualificado de hasta 1M tokens y recuperacion de aguja verificada, el modelo puede procesar contratos, expedientes o bases de codigo completas en una sola pasada sin troceado.
- Asistencia de codigo en local: el 82% en HumanEval y su integracion en el motor Qwegn permiten usarlo como copiloto de programacion en un Mac Studio o MacBook con chip M-series, sin depender de la nube.
- Procesamiento de imagenes con texto: la torre de vision de 27 capas y el pipeline image-text-to-text habilitan tareas de descripcion, extraccion de datos de capturas o analisis de diagramas tecnicos.
- Agentes autonomos multi-paso: el 72,7% en la suite agentic y el soporte de tool calling lo hacen adecuado para orquestar flujos con llamadas a funciones y razonamiento encadenado.
- Analisis de repositorios y revision de codigo: la ventana de 1M tokens y el modo de razonamiento permiten revisar pull requests o auditar modulos completos con contexto suficiente.
- Prototipado de investigación en Apple Silicon: sirve como banco de pruebas para estudiar el rendimiento de MoE hibridos con atencion dispersa latente en hardware de consumo, gracias a las metricas detalladas de prefill, decodificacion y latencia.
- Despliegue de servicio local con API compatible: el 100% de conformidad con 295 pruebas de API permite sustituir endpoints remotos por un servidor local en pruebas de integracion.

## Benchmarks y rendimiento

Mediciones del autor sobre Apple M5 Max (18 nucleos CPU, GPU de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM), con llmprobe v0.6.16 y KV q4:

| Metrica | Resultado |
|---|---|
| Prefill CLI @4K | 6.415,7 tok/s (6.475,7 en GPU) |
| Prefill CLI @16K | 6.261,8 tok/s (6.284,7 en GPU) |
| Prefill servidor (prompt de 10.406 tok) | 5.810,2 tok/s mediana |
| TTFT en frio / cache de prefijo caliente | 89 ms / 28 ms (11,5x) |
| Decodificacion CLI serial | 148,54 tok/s |
| Decodificacion CLI especulativa d=3 | 174,93 tok/s |
| Decodificacion servidor mediana | 178,0 tok/s |
| Decodificacion servidor predecible | 213,8 tok/s |
| Contexto 1M | 5.491,2 tok/s prefill / 100,90 tok/s decodificacion |
| Aceleracion vs atencion densa @256K | 9,79x prefill / 3,16x decodificacion |
| Conformidad API | 295/295 (100%) |
| Fidelidad del motor | 100% (36/36 correctitud) |
| Capacidad general | 34/37 (91,9%) |
| Agentic | 64/88 (72,7%) |
| code-100 | 72/100 (72%); HumanEval 41/50 (82%); MBPP 31/50 (62%) |
| Vision | 3.218,8 tok/s prefill / 134,57 tok/s decodificacion |

No se han publicado resultados en benchmarks academicos estandar (MMLU, GSM8K) en la informacion disponible; las cifras anteriores provienen de la suite propia llmprobe del autor.

## Requisitos de hardware

- Memoria: el pack ocupa 22,18 GiB en disco; en ejecucion con vision alcanza 22,23 GiB de RAM y 28,96 GiB de RSS a contexto de 1M.
- Hardware objetivo: Apple Silicon con Metal 4, especificamente probado en Apple M5 Max con 128 GB de memoria unificada. No se documenta soporte para GPU NVIDIA o AMD.
- GPU de consumo: cabe en equipos Apple con memoria unificada suficiente (se recomienda 32 GB o mas para contexto corto; 64-128 GB para contexto largo).
- Despliegue: exclusivamente mediante el motor Qwegn v0.27.1+ (CLI qwg y servidor qwg serve). No es compatible con vLLM, llama.cpp, Ollama nativo, TGI ni MLX.
- Latencia: TTFT en frio de 89 ms; 28 ms con cache de prefijo caliente. Throughput de decodificacion entre 148 y 214 tok/s segun modo.
- Carga del pack: 3,55 s en frio incluyendo torre de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Apex-35B-V1.0-QWP_4 | 35,95 B | ~3 B | 262K (1M con LSA) | Apache 2.0 | QWP1 (propietario) |
| Qwen3.6-35B-A3B (base upstream) | ~35 B | ~3 B | no disponible | no disponible | safetensors |
| Apex-35B-V1.0 (original) | 35,95 B | ~3 B | 262K | Apache 2.0 | no disponible |

La comparacion con alternativas de codigo abierto en formato estandar no esta disponible en la informacion proporcionada. El modelo base Qwen3.6-35B-A3B es el referente directo, pero no se detallan sus especificaciones completas ni sus resultados de benchmarks en la documentacion consultada.

## Limitaciones y advertencias

- Portabilidad nula: el contenedor QWP1 solo carga en el motor Qwegn v0.27.1+, lo que impide usarlo con vLLM, llama.cpp, Ollama, TGI, MLX o transformers.
- Dependencia de plataforma: requiere Apple Silicon con Metal 4; no hay soporte documentado para CUDA ni ROCm.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas de alucinacion.
- Los benchmarks provienen de la suite propia del autor (llmprobe), no de evaluaciones academicas independientes; deben interpretarse con cautela.
- La decodificacion especulativa puede divergir de la decodificacion greedy serial, segun advierte el propio autor.
- El rendimiento varia con la carga de trabajo y la temperatura del equipo.
- Aunque la licencia es Apache 2.0, el formato propietario y la dependencia de un motor concreto pueden condicionar el uso comercial en la practica.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/Apex-35B-V1.0-QWP_4
- Modelo base: https://huggingface.co/Apexintelligence-AI/Apex-35B-V1.0
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
