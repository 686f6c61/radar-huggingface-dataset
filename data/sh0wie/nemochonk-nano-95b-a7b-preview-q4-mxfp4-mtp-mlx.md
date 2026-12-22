# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX es una build pre-cuantizada en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer de mezcla de expertos (MoE) de 95,2B parametros totales y 6,7B activos por token, con 512 expertos enrutados y 10 activos por token. La publica el usuario sh0wie como cuantizacion comunitaria orientada a Apple Silicon, compatible con chonkmetal, oMLX y mlx-lm.

La build mantiene intactos al 100% los expertos MoE nativos en MXFP4 (las 28 capas MoE del tronco y la capa MTP nativa) y los routers en precision completa, y solo cuantiza a 4 bits afines (group_size=64) el tronco denso. El resultado son 48,96 GiB en disco y una reduccion del 63% en bytes activos leidos por token de decodificacion (3,59 GB/tok frente a 9,61 GB/tok en BF16), lo que permite ejecutar un modelo de 95B en Macs de 64 GB de memoria unificada.

Es relevante porque demuestra una estrategia de cuantizacion selectiva: los 512 expertos MXFP4 ocupan el 90% del peso pero solo el 17% del ancho de banda activo, mientras que el tronco denso (10% del peso) consume el 80% de los bytes activos. Ademas incorpora decodificacion especulativa nativa mediante Multi-Token Prediction (MTP) y soporta contexto largo verificado hasta 512K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 31 capas recurrentes GDP, 9 capas de atencion DSA, expertos compartidos, 4 capas FFN densas, 512 expertos enrutados (10 activos por token) y capa MTP nativa |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | Hasta 512K tokens verificados en pruebas de recuperacion multi-aguja (523.321 tokens reales); ventana nominal no disponible |
| Tipos de cuantizacion | Tronco denso en 4 bits afines (group_size=64); expertos MoE nativos MXFP4 sin recuantizar; routers en precision completa; versiones Q8 y Q6 disponibles en la misma coleccion |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors MLX (10 shards, 48,96 GiB); existen builds GGUF complementarias en la coleccion |

## Arquitectura y entrenamiento

El modelo base combina capas recurrentes GDP y capas de atencion DSA dentro de un diseno MoE con 512 expertos enrutados y activacion de 10 por token, mas expertos compartidos y cuatro capas FFN densas. La capa MTP (Multi-Token Prediction) permite decodificacion especulativa nativa, con `mtp=3` como configuracion de referencia en las mediciones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de esta build es la cuantizacion selectiva del tronco: los expertos enrutados ya estaban en MXFP4 de origen y representan el 90% del tamano del fichero (47,92 GB) pero solo 0,94 GB/token (17%) de ancho de banda activo, mientras que el tronco denso (10% del fichero) consume el 80% de los bytes activos en cada paso de decodificacion. Cuantizar solo el tronco evita la doble cuantizacion de expertos y reduce el ancho de banda activo un 63%. Se descarto una variante hibrida Q4/Q6 por ser mas lenta y fallar la prueba `utf8`.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` en las mediciones).
- Generacion y edicion de codigo: la build supera 4 de 5 sondas de codigo deterministas, incluida la prueba `utf8`.
- Decodificacion especulativa nativa via MTP (`mtp=3`), con ganancias de hasta 2,47x sobre autoregresivo puro.
- Contexto largo con recuperacion exacta multi-aguja: 12/12 aciertos entre 64K y 512K tokens reales.
- Servido paralelo multi-lane: hasta 8 lanes concurrentes con fork de prefijo GPU zero-copy de 0,32 ms y 99,4% a 99,7% de aciertos de cache de prefijo multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo local en Mac: con 81,44 tok/s de mediana en decodificacion single-stream y 122,6 tok/s en sondas de coding con chonkmetal, es adecuado para autocompletado y edicion de codigo en un Mac de 64 GB sin GPU dedicada.
- Edicion de codigo sobre repositorios grandes: el contexto verificado de 512K tokens permite cargar ficheros y arboles de proyecto completos; en las pruebas, la edicion de codigo alcanza 205,9 tok/s con chonkmetal.
- Servido paralelo de agentes: el fork de prefijo GPU zero-copy de 0,32 ms y los 99,4% a 99,7% de aciertos de cache permiten atender 4 a 8 lanes concurrentes (259,3 a 290,4 tok/s agregados) compartiendo prefijo, util para pipelines de agentes con system prompt comun.
- Analisis de documentos largos en local: la recuperacion exacta 12/12 entre 64K y 512K tokens lo hace apto para Q&A sobre contratos, informes o bases de codigo sin salir del equipo.
- Inferencia privada en portatil: al caber en Macs de 64 GB con unos 12 GB de margen para el sistema operativo y el contexto, permite procesar datos sensibles sin enviarlos a la nube.
- Evaluacion de modelos MoE de gran tamano en investigacion: la build permite experimentar con un MoE de 95B en hardware de consumo Apple Silicon, con variantes Q8, Q6 y REAP-384-Flex para comparar precision y rendimiento.
- Prellenado de prompts largos: el prellenado frio de 3,6K a 28K tokens a 1.038-1.087 tok/s con chonkmetal acelera flujos donde se reinyectan documentos extensos.

## Benchmarks y rendimiento

Mediciones en Apple M4 Max (128 GB, 546 GB/s) con `mtp=3`, `temperature=0` y `reasoning_effort=low`:

| Metrica | Esta build Q4 MLX | BF16 safetensors (MLX) |
|---|---|---|
| Pesos en disco | 48,96 GiB | 59,0 GiB |
| Pesos activos en RAM | 48,96 GiB | 55,68 GiB |
| Memoria pico MLX | 52,0-52,9 GiB | 58,79 GiB |
| Bytes activos leidos por token | 3,59 GB/tok (-63%) | 9,61 GB/tok |
| Decodificacion single-stream (mediana) | 81,44 tok/s | 49,27 tok/s |
| Decodificacion single-stream (pico) | 96,23 tok/s | 56,07 tok/s |

Comparativa de runtimes sobre el mismo checkpoint Q4 MLX:

| Runtime | Coding solo (mediana) | Code edit | 4 lanes | 8 lanes | Prellenado frio (3,6K-28K) |
|---|---|---|---|---|---|
| chonkmetal (lossless) | 122,6 tok/s (pico 135,6) | 205,9 tok/s | 259,3 tok/s | 290,4 tok/s | 1.038-1.087 tok/s |
| chonkmetal --turbo | 138,8 tok/s (pico 153,8) | 210,9 tok/s | 246,7 tok/s | 308,4 tok/s | 1.038-1.087 tok/s |
| oMLX v0.8.8 | 100,7 tok/s | 129,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622-683 tok/s |
| llama.cpp Q8_0 GGUF + MTP-3 | 57,4 tok/s | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 48,96 GiB de pesos activos; pico medido de 52,0-52,9 GiB con `mtp=3`. Cabe en Macs Apple Silicon de 64 GB con unos 12 GB de margen para el sistema operativo y el contexto.
- GPU recomendadas: Apple M4 Max de 128 GB (hardware de las mediciones, 546 GB/s); funciona en Macs de 96 GB y 128 GB; en 64 GB con margen reducido. No hay datos para CUDA; el autor remite a las builds GGUF para llama.cpp/CUDA.
- Consumer GPU: no aplica a GPU NVIDIA/AMD; es una build exclusiva de Apple Silicon (Metal 3.2 y ANE en chonkmetal).
- Despliegue: chonkmetal (el mas rapido, con modo `--turbo` opcional), oMLX v0.8.8 y mlx-lm. Para llama.cpp o CUDA existen builds GGUF complementarias en la misma coleccion.
- Latencia y throughput: 81,44 tok/s de mediana y 96,23 tok/s de pico single-stream con mlx; 122,6 tok/s en coding con chonkmetal; prellenado frio de 1.038-1.087 tok/s; contexto de 523.321 tokens con 63,0 GB de RAM total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Q4 MLX) | 95,2B totales / 6,7B activos | Hasta 512K verificados | 81,44 tok/s mediana en M4 Max | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano Q8 MLX | 95,2B totales / 6,7B activos | No disponible | 68,27 tok/s mediana, 77,14 pico | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano Q6 MLX | 95,2B totales / 6,7B activos | No disponible | 76,8-79,0 tok/s caliente, 85,44 pico | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| NemoChonk-Nano REAP-384-Flex Q4 | No disponible (37,8 GiB en disco) | No disponible | 94,82% de coincidencia, 4/4 coding | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |

## Limitaciones y advertencias

- Licencia "mistral-5-ecosystem-open-weight-license" (etiquetada como "other"): revisar LICENSE.md antes de uso comercial; no es una licencia permisiva estandar.
- Build exclusiva para Apple Silicon: no funciona en CUDA ni en GPU de consumo tradicional; para esos entornos hay que usar las builds GGUF de la coleccion.
- La cuantizacion Q4 del tronco denso puede degradar ligeramente la fidelidad: supera 4 de 5 sondas de coding, una menos que el modelo BF16.
- El modo `--turbo` de chonkmetal introduce aproximacion en el borrador especulativo; el modo por defecto es lossless exacto.
- La longitud de contexto nominal del modelo base no se indica; los 512K son un maximo verificado en pruebas de recuperacion, no una ventana garantizada.
- El recuento de parametros no esta verificado por Hugging Face y no debe usarse para inferir tamano de pesos o VRAM.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card.
- Soporte de tool calling y comportamiento agentico multi-paso: no documentado en la informacion disponible.
- Build comunitaria de terceros (sh0wie), no oficial de Mistral; la trazabilidad de la cuantizacion depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Q8: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Variante Q6: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Variante REAP-384-Flex: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Coleccion Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Repositorio chonkmetal: https://github.com/eyaltoledano/chonkmetal
