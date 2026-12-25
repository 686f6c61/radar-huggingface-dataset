# qwegnai/DeepSeek-V4.1-Flash-1214-QWP-Mixed

## Resumen

DeepSeek-V4.1-Flash-1214-QWP-Mixed es un paquete de pesos cuantizados de forma mixta y autocontenida del modelo multimodal DeepSeek-V4.1-Flash-1214, original de DeepSeek, publicado por el usuario qwegnai. No es un checkpoint en safetensors ni GGUF, sino un contenedor propietario QWP1 + QNGRAM v3 disenado para cargarse unicamente en el motor de inferencia Qwegn, un runtime en Swift y Metal 4 para Apple Silicon.

El modelo base tiene 763.200 millones de parametros totales (566.600 millones sin las tablas Engram), 15.500 millones activos y una arquitectura MoE de 40 capas con atencion HCA comprimida, mHC de 4 flujos, 384 expertos enrutados con top-6 mas un experto compartido, un codificador visual ViT de 32 capas y un modo de pensamiento. El paquete integra ademas un drafters especulativo DSpark de 3 capas y tablas Engram N-gram cuantizadas a 2 bits, todo con 1.048.576 tokens de contexto nativo.

Es relevante porque permite ejecutar un modelo de 763.000 millones de parametros en un Mac con memoria unificada de 128 GB, a un coste de 1,65 bits por peso y con decodificacion especulativa que alcanza alrededor de 48 tokens por segundo. El repositorio ocupa 234,4 GB, con licencia MIT y soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE de 40 capas con HCA comprimida, indice disperso/aprendido, mHC de 4 flujos y Sinkhorn-20, mas ViT de 32 capas y Aligner |
| Parametros totales | 763,2B (566,6B sin Engram) |
| Parametros activos | 15,5B |
| Longitud de contexto | 1.048.576 tokens (1M, YaRN) |
| Tipos de cuantizacion | Backbone a 1,65 bpw: HQ4A8_G256, SHVQ4_G32, SHVQ15_G128, HQ8_G32, BF16 y F32; DSpark: HQ4A8_G256, SWAR_W3_G64, SHVQ2_G64, HQ8_G32; Engram: QNGRAM v3 VQ2_G32 (2 bits) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | QWP1 (model.qwp, dspark.qwp), QNGRAM v3 (engram_l1.bin, engram_l14.bin), JSON de configuracion y tokenizer |

## Arquitectura y entrenamiento

La arquitectura base es un MoE multimodal de 40 capas con atencion HCA de clave/valor comprimida y comparticion de KV en las capas [2, 8, 14, 20], un indice disperso/aprendido de dos niveles con capa candidata 20, y cuatro flujos con desplazamiento mHC y normalizacion Sinkhorn-20. Cada capa enruta hacia 384 expertos con seleccion top-6 mas un experto compartido, funcion de activacion sqrtsoftplus y swiglu_limit 10.0. Se anaden dos capas Engram en las capas [1, 14] y un codificador visual ViT de 32 capas con desplegado 3x3 y un Aligner GELU de 2 capas. Por encima se incluye un drafters especulativo DSpark de 3 capas MoE (128 expertos, top-3 mas uno compartido, SWA-128, block_size=5, markov_rank=256 y cabeza de confianza).

En el paquete cuantizado, model.qwp ocupa 109,31 GiB e incluye 250 tensores en HQ4A8_G256, 40 en SHVQ4_G32, 80 en SHVQ15_G128, un lm_head en HQ8_G32, 488 tensores en BF16 y 282 en F32. dspark.qwp ocupa 4,35 GiB y las dos tablas Engram VQ2_G32 suman 104,63 GiB con 384.006.168 y 384.016.682 filas de 256 dimensiones, con 144 bytes por fila y 28 filas por sector. El inventario no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion destacable del paquete es la combinacion de cuantizacion mixta Hadamard/Tile16, streaming de n-gramas en NVMe con F_NOCACHE y decodificacion especulativa nativa DSpark.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal imagen-texto con modo de pensamiento opcional (desactivable con la bandera --no-thinking; las etiquetas think del modelo base no se muestran aqui).
- Contexto de 1.048.576 tokens, adecuado para documentos extensos o repositorios completos.
- Decodificacion especulativa DSpark con tasa de aceptacion del 72,0 % y 3,15 tokens por ronda.
- Compresion de KV en modos q4 y q8 para reducir memoria a contexto largo.
- Tablas Engram N-gram cuantizadas a 2 bits con enrutado por capa y tokenizacion comprimida de 129.280 a 99.092 entradas.
- Soporte de tool calling y de agentes: no disponible de forma explicita en la model card.
- Capacidades de audio o de generacion de codigo especializada: no disponibles de forma explicita.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el paquete autocontenido de 218,30 GiB de artefactos runtime se carga en un Apple M5 Max de 128 GB con reserva de sistema de 20 GiB, permitiendo inferencia sin GPU dedicada ni dependencias de Python.
- Procesamiento de documentos muy largos: con 1.048.576 tokens de contexto y KV en q4, se pueden analizar informes, contratos o manuales completos en una sola pasada, reduciendo la perdida de informacion frente a un enfoque fragmentado con recuperacion.
- Indexacion y resumen de repositorios de codigo: el contexto de un millon de tokens permite cargar varios ficheros de un proyecto y obtener resumenes o busquedas semanticas sin troceado agresivo.
- Atencion al cliente bilingue ingles-chino: el soporte nativo de ambos idiomas y el modo conversacional permiten gestionar turnos multi-idioma sin traduccion intermedia.
- Generacion asistida de codigo en local para desarrolladores: el modelo puede usarse dentro de un entorno aislado en un Mac, sin enviar codigo a servicios externos, con la latencia medida de 35,98 a 48,12 tokens por segundo.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text y el ViT de 32 capas permiten describir o extraer informacion de capturas, diagramas o documentos escaneados, aunque el paquete permite desactivar la vision (--no-load-vision) si no se necesita.
- Prototipado de investigacion sobre cuantizacion y drafters: la combinacion HQ4A8 con SHVQ y el drafters DSpark permiten reproducir experimentos de decodificacion especulativa y streaming de n-gramas en NVMe.

## Benchmarks y rendimiento

Las unicas mediciones publicadas corresponden a rendimiento en Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 Metal 4 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM, 950 GB/s de SLC, macOS 26.2 o superior), con --kv-mode q4, --stream-ngrams, --no-load-vision, --no-thinking, temperatura 0, semilla 42, --no-profile y --os-reserve 20 (108,00 GiB disponibles, dos rondas alternas):

| Modo | Prefill / GPU (tok/s) | Decode (tok/s) | Tasa de aceptacion | Tokens por ronda | Notas |
|---|---:|---:|---:|---:|---|
| Serial (d=0) | No disponible | 35,98 | No disponible | 1,00 | w=105,79 GiB, RSS=107,83 GiB, 0 asignaciones |
| DSpark B=3 | No disponible | 48,12 | 72,0 % | 3,15 | w=100,20 GiB, fs=7,04 GiB, 0 PSO misses |

La informacion proporcionada no incluye resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) para el modelo base ni para este paquete.

## Requisitos de hardware

- Memoria: el inventario en disco suma 218,30 GiB (109,31 GiB de model.qwp, 4,35 GiB de dspark.qwp y 104,63 GiB de tablas Engram). Con reserva de sistema de 20 GiB, el paquete cabe en un Apple M5 Max de 128 GB con 108,00 GiB disponibles; en la medicion serial la residencia alcanzo 105,79 GiB y un RSS de 107,83 GiB.
- GPU: disenado para Apple Silicon (M1 a M6) con Metal 4 NAX y Metal 3.2. No se documentan requisitos en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no se indica soporte para GPU de consumo de NVIDIA o AMD; el caso de uso objetivo es Apple Silicon con memoria unificada de 128 GB.
- Despliegue: exclusivamente el motor Qwegn v0.57.0 o superior. El paquete no es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX. Las tablas Engram se leen mediante streaming NVMe con F_NOCACHE, por lo que se recomienda almacenamiento NVMe de al menos 218 GB para los artefactos.
- Latencia y throughput: en M5 Max, 35,98 tok/s en serial y 48,12 tok/s con DSpark en B=3 a temperatura 0. No se publican cifras de prefill ni de latencia por token en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad de pesos | Comentario |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-QWP-Mixed | 763,2B / 15,5B (566,6B sin Engram) | 1.048.576 | MIT | QWP1 y QNGRAM v3, solo motor Qwegn | Paquete de 218,30 GiB con drafters DSpark y Engram integrados |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Checkpoint original de DeepSeek | Referencia @ 1589ebaad349c28fa53ee02584ff0b48c1728522 |
| Otros modelos MoE de mas de 700B | No disponible | No disponible | No disponible | Safetensors/GGUF tipicos, no verificados en esta busqueda | No se proporcionan datos comparables de rendimiento o licencia |

No se dispone de mas alternativas verificadas en la informacion proporcionada; los datos ausentes se marcan como no disponibles.

## Limitaciones y advertencias

- El paquete solo carga en el motor Qwegn v0.57.0 o superior: no es un checkpoint safetensors, GGUF ni MLX, y no es portable a otros runtimes sin conversion.
- Requiere al menos 218,30 GiB de almacenamiento NVMe y acceso NVMe con streaming F_NOCACHE para las tablas Engram de 104,63 GiB; sin ese disco el rendimiento puede degradarse.
- Los benchmarks de calidad (conocimiento, codigo, matematicas) no se han publicado en la informacion disponible; las cifras existentes son solo de throughput y residencia en M5 Max.
- Riesgo de alucinacion: como en cualquier modelo generativo de este tamano, no hay evidencia de validacion externa en la informacion proporcionada, por lo que el uso en produccion requiere evaluacion propia.
- Solo se declaran soporte de ingles y chino; el comportamiento en castellano no esta documentado.
- Las cifras de rendimiento corresponden a una configuracion especifica (temperatura 0, KV q4, sin vision, sin modo de pensamiento) y no deben extrapolarse a otros ajustes.
- La licencia MIT permite uso comercial, pero no hay garantias ni documentacion de seguridad, filtrado de contenido ni evaluaciones de sesgos en la informacion disponible.
- Las tablas Engram de 2 bits introducen una posible perdida de fidelidad en n-gramas frecuentes; no hay comparaciones publicadas frente al modelo base para cuantificarla.
- Este paquete procede de un autor tercero (qwegnai) sobre el modelo de DeepSeek; la trazabilidad de la cuantizacion y ensamblado depende de los hashes SHA-256 del inventario.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/DeepSeek-V4.1-Flash-1214-QWP-Mixed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
- Revision del modelo base: 1589ebaad349c28fa53ee02584ff0b48c1728522
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
