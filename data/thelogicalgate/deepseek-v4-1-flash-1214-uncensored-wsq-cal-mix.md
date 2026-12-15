# thelogicalgate/DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix es una build cuantizada del checkpoint OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, un modelo MoE de 763.000 millones de parametros totales, publicada por el usuario thelogicalgate. No es un modelo entrenado desde cero, sino un empaquetado de inferencia en formato MLX-Serve que combina cuantizacion calibrada WSQ-Cal-Mix para los expertos enrutados con formatos sin perdida (MXFP8, BF16) para atencion, expertos compartidos, embeddings, torre de vision y tablas Engram. El objetivo es ejecutar el modelo completo, sin poda de expertos, en Macs de Apple Silicon de 128 GB mediante un esquema hibrido de cache GPU-LRU y streaming NVMe asincrono.

La relevancia de esta ficha es doble: por un lado muestra una tecnica de despliegue de un MoE de gran escala en hardware de consumo profesional (Apple M5 Max), y por otro documenta una variante "uncensored" (sin filtros de rechazo) del modelo base. Los pesos se distribuyen en safetensors y binarios propietarios de MLX-Serve, con un tamano de repositorio de 222,5 GB en el Hub y aproximadamente 369 GiB en disco segun la model card. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con 40 capas y 384 expertos enrutados por capa, expertos compartidos, torre de vision, tablas Engram y 3 etapas de borrador DSpark (MTP) |
| Parametros totales | 763.000 millones (checkpoint de referencia); 6.785.043.154 parametros reportados en metadatos del Hub para este repo cuantizado |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo; verificaciones de contexto de 512 a 16K y recuperacion Needle-in-a-Haystack exacta a 17K+ tokens |
| Tipos de cuantizacion | WSQ-Cal-Mix calibrada (2,53 bpw de media en expertos enrutados), MXFP8 sin perdida, MXFP4 sin perdida (borradores DSpark), BF16/F32 sin perdida, embeddings en affine de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors, binarios propietarios MLX-Serve (experts.bin, engram-records-v1, engram-token-map.u32) |
| Libreria de inferencia | mlx-serve (requiere MLX-Serve v26.12.4+ y plugin wsq.dylib v1.1.0+, recomendado v1.1.1+) |
| Plataforma | Apple Silicon (macOS arm64) |
| Tamano en disco | ~369 GiB (161,65 GiB expertos enrutados + 188,85 GiB tablas Engram + ~18,4 GiB resto) |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763.000 millones de parametros con 40 capas y 384 expertos enrutados por capa, complementado con expertos compartidos, una torre de vision, tablas de hash Engram (almacenadas en layer-01.bin y layer-14.bin) y tres etapas de borrador DSpark (mtp.0 a mtp.2) que actuan como decodificacion especulativa multi-token. Esta build no reentrena el modelo: aplica cuantizacion calibrada WSQ-Cal sobre los expertos enrutados (2,53 bits por peso de media, con mayor precision asignada a capas sensibles y proyecciones down) y mantiene el resto de componentes en precision sin perdida (MXFP8, BF16, F32). La calibracion se realizo con un conjunto disjunto de los tokens de evaluacion.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de "uncensoring" aplicado por OpenUncensored. La innovacion tecnica destacable de esta build es el esquema de ejecucion hibrida: los expertos enrutados residen parcialmente en VRAM (entre 145 y 200 de 384 filas calientes con 128 GB) y las filas frias se transmiten de forma asincrona desde NVMe con F_NOCACHE, mientras las tablas Engram (188,85 GiB) se consultan por streaming y no ocupan VRAM.

## Capacidades

- Generacion de texto y razonamiento de dominio general, con evaluacion reportada en MMLU dev y GSM8K test.
- Generacion de codigo (evaluada en Python held-out).
- Capacidades de vision mediante torre de vision y aligner en BF16.
- Recuperacion de contexto largo: Needle-in-a-Haystack con 100% de exactitud a 17K+ tokens.
- Decodificacion especulativa multi-token mediante DSpark (3 etapas de borrador), con rondas de verificacion de 6 tokens.
- Memoria externa tipo hash mediante tablas Engram consultadas por streaming.
- Modo "uncensored": el checkpoint base elimina filtros de rechazo, lo que afecta al comportamiento en prompts sensibles.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 763B en un Mac de 128 GB: el empaquetado permite ejecutar el modelo completo sin poda de expertos usando MLX-Serve con wsq.dylib, con ~70-95 GiB de RSS y cero swap, lo que resulta adecuado para laboratorios o desarrolladores que quieren probar modelos de frontera sin infraestructura de centro de datos.
- Evaluacion de tecnicas de cuantizacion: la model card publica KLD y perplejidad frente al checkpoint de 763B, por lo que este repo sirve como referencia reproducible para comparar WSQ-Cal-Mix con otras estrategias de cuantizacion (GPTQ, AWQ, MXFP) sobre el mismo modelo.
- Investigacion sobre decodificacion especulativa: las tres etapas DSpark con rondas de verificacion de 6 tokens permiten medir aceptacion y ganancia de throughput (25-31 tok/s en prompts tecnicos densos, hasta 50+ tok/s en rondas de alta aceptacion) en Apple Silicon.
- Procesamiento de documentos largos con recuperacion: la ventana de 32K tokens y la exactitud del 100% en Needle-in-a-Haystack a 17K+ tokens lo hacen util para tareas de extraccion y resumen sobre corpus extensos en local.
- Analisis de codigo y generacion asistida en Python: la evaluacion held-out en codigo (KLD 0,0567, acuerdo top-1 del 93,31%) respalda su uso para autocompletado, revision y generacion de scripts en entornos sin conexion.
- Experimentacion con modelos sin filtros: al tratarse de una variante uncensored, es relevante para estudios de seguridad, red teaming y analisis de sesgos, siempre con las advertencias legales y eticas correspondientes.
- Prototipado de pipelines multimodales: la torre de vision y el aligner en BF16 permiten tareas de descripcion de imagenes y razonamiento visual en local, aunque no se publican benchmarks especificos de vision.

## Benchmarks y rendimiento

La model card publica evaluacion de fidelidad frente al checkpoint de 763B sobre 9.198 tokens estrictamente held-out (18 x 512, disjuntos de la calibracion):

| Dominio | Tokens | KLD medio | KLD mediano | Acuerdo top-1 | PPL 763B | PPL WSQ-Cal-Mix |
|---|---:|---:|---:|---:|---:|---:|
| Codigo (Python held-out) | 3.066 | 0,0567 | 0,0045 | 93,31% | 6,46 | 6,11 |
| STEM / razonamiento (MMLU dev + GSM8K test) | 3.066 | 0,1403 | 0,0021 | 90,12% | 4,49 | 4,16 |
| Prosa (WikiText-103 test) | 3.066 | 0,1553 | 0,0047 | 90,25% | 2,40 | 2,57 |
| Global | 9.198 | 0,1174 | 0,0037 | 91,23% | 4,12 | 4,03 |

Rendimiento de inferencia reportado en Apple M5 Max (40-GPU, 128 GB, MLX-Serve v26.12.4 + wsq.dylib v1.1.1):

| Metrica | Valor |
|---|---|
| Tiempo de carga | ~24 s en frio, ~5 s en caliente |
| Swap | 0,00 MB (145/384 filas calientes en prompt, 165/384 en decode a 32K) |
| Prefill ~1K tokens | 366 tok/s (TTFT 3,36 s) |
| Prefill ~4,8K tokens | 942 tok/s (TTFT 5,08 s) |
| Prefill ~19K tokens | 1.223 tok/s (TTFT 15,5 s) |
| Decode (DSpark activado) | 25-31+ tok/s en prompts tecnicos densos, hasta 50+ tok/s en picos |
| Ronda de verificacion DSpark | ~123 ms por 6 tokens en las 40 capas |
| Verificaciones de contexto | 6/6 superadas (512 a 16K) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se reportan metricas de fidelidad frente al checkpoint de referencia y metricas de rendimiento de inferencia.

## Requisitos de hardware

- VRAM/RAM: ~70-95 GiB de RSS en un Mac de 128 GB con cero swap; el repositorio ocupa ~369 GiB en disco.
- GPU recomendada: Apple M5 Max con 40 nucleos GPU y 128 GB de memoria unificada (configuracion verificada). No se documentan otras configuraciones.
- GPU de consumo: no aplica; el empaquetado es exclusivo para Apple Silicon mediante MLX-Serve y el plugin wsq.dylib (binario arm64 de macOS). No hay soporte documentado para CUDA ni para GPUs NVIDIA.
- Ajuste recomendado en macOS: elevar el limite Metal con sudo sysctl iogpu.wired_limit_mb=114688 para fijar mas filas de expertos en VRAM y mejorar la tasa de acierto de cache.
- Opciones de despliegue: MLX-Serve v26.12.4+ con wsq.dylib v1.1.0+ (recomendado v1.1.1+) y almacenamiento NVMe para el streaming de expertos frios y tablas Engram. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 366 a 1.223 tok/s segun longitud; decode de 25-31+ tok/s en prompts tecnicos densos y hasta 50+ tok/s en picos con DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix (esta build) | 763B totales (MoE, 40 capas x 384 expertos) | 32K (verificado hasta 17K+) | MLX-Serve + wsq.dylib, Apple Silicon | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (modelo base) | 763B totales | No disponible | Checkpoint sin comprimir, ~369 GiB+ | No disponible | Hugging Face |
| Otras builds cuantizadas del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estandar ni de modelos comparables de la misma categoria (MoE de ~700B) en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a builds alternativas no documentadas.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored": no aplica filtros de rechazo, lo que incrementa el riesgo de generar contenido sensible, ilegal o danino. No es apto para despliegues en produccion orientados al publico sin una capa de moderacion externa.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni de tasas de alucinacion.
- La cuantizacion WSQ-Cal-Mix introduce degradacion medible: KLD medio global de 0,1174 y acuerdo top-1 del 91,23% frente al checkpoint de 763B, con mayor desviacion en prosa (KLD 0,1553) que en codigo (0,0567).
- El plugin wsq.dylib se distribuye como binario compilado arm64 de macOS; el autor recomienda verificar el hash SHA-256 y el informe de VirusTotal, e instalar binarios compilados bajo responsabilidad del usuario.
- Dependencia estricta de MLX-Serve v26.12.4+ y de Apple Silicon: no hay soporte documentado para CUDA, ROCm ni GPUs de consumo NVIDIA.
- El rendimiento depende del almacenamiento NVMe y de la tasa de acierto de la cache GPU-LRU; con menos de 128 GB de memoria unificada el esquema de streaming puede degradarse o requerir swap.
- El repositorio ocupa ~369 GiB en disco, lo que exige almacenamiento NVMe de gran capacidad.
- No se documentan idiomas soportados, sesgos conocidos ni restricciones adicionales de licencia mas alla de MIT.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de su funcionamiento.
- La fecha de creacion del repositorio (2026-12-14) y los identificadores deepseek_v41 y MLX-Serve v26.12.4 no se corresponden con versiones publicas conocidas de DeepSeek ni de MLX-Serve; conviene verificar la procedencia antes de usarlo en entornos reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thelogicalgate/DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio del plugin wsq.dylib: https://github.com/thelogicalgate/wsq-mlx-serve
- Paper, blog o demo adicionales: no disponible
