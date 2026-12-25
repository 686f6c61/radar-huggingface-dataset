# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.200 millones de parametros totales y 6.700 millones activos por token. Utiliza 512 expertos enrutados (10 activos por token) y combina capas de atencion DSA con capas recurrentes GDP, lo que le permite mantener un coste de inferencia cercano al de un modelo de 7B pese a su tamano total.

La ficha corresponde a una cuantizacion pre-empaquetada en formato MLX realizada por el usuario sh0wie para Apple Silicon (chonkmetal / oMLX / mlx-lm). La particularidad de este build es que conserva intactos los expertos MoE nativos en MXFP4 (el 90 % del peso del modelo) y los routers en precision completa, y solo cuantiza el tronco denso a 4 bits afines con `group_size=64`. El resultado son 48,96 GiB en disco y una reduccion del 63 % en bytes activos leidos por token frente al BF16 original, lo que permite ejecutar el modelo en Macs de 64 GB de memoria unificada.

Incluye una capa MTP (multi-token prediction) nativa que habilita decodificacion especulativa sin perdidas, con velocidades medidas de 122,6 a 181,7 tok/s en decodificacion de un solo flujo sobre un M4 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 32 capas recurrentes GDP + 8 capas de atencion DSA + 4 capas FFN densas + capa MTP nativa |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B (512 expertos enrutados, 10 activos por token) |
| Longitud de contexto | No disponible de forma explicita; se han verificado pruebas de recuperacion multi-aguja exactas hasta 523.321 tokens reales |
| Tipos de cuantizacion | Tronco denso en 4-bit affine (`group_size=64`); expertos MoE en MXFP4 nativo; routers en precision completa |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | MLX safetensors (10 shards, 48,96 GiB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 512 expertos enrutados de los que se activan 10 por token, junto con expertos compartidos. El tronco combina 32 capas recurrentes GDP, 8 capas de atencion DSA y 4 capas FFN densas, mas una cabeza `lm_head` de 262.000 entradas. Los expertos MoE representan el 90 % del tamano del archivo (47,92 GB) pero solo el 17 % del ancho de banda activo por token (0,94 GB/token), mientras que el tronco denso, con apenas el 10 % del peso, concentra el 80 % de los bytes leidos en cada paso de decodificacion.

Esta distribucion justifica la estrategia de cuantizacion del build: al reducir solo el tronco denso a 4 bits se evita la doble cuantizacion de los expertos MXFP4 y se recorta el ancho de banda activo un 63 % (de 9,61 GB/token en BF16 a 3,59 GB/token). La capa MTP nativa (`mtp.layer`) se mantiene en MXFP4 y permite decodificacion especulativa exacta sin perdidas. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y codigo: el autor reporta pruebas de coding canary y tareas de edicion de codigo con ratios de aceleracion de hasta 8,86x sobre autoregresivo.
- Decodificacion especulativa nativa mediante MTP (multi-token prediction) con 3 tokens de borrador, sin perdidas.
- Contexto largo verificado: recuperacion multi-aguja exacta 12/12 desde 64K hasta 523.321 tokens reales.
- Cache de prefijo en disco con restauracion en 75-100 ms y forks de prefijo en GPU de 0,32 ms para multiples carriles paralelos.
- Soporte de `reasoning_effort` configurable (se menciona `reasoning_effort=low` en las pruebas).
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local para Apple Silicon: con 48,96 GiB de pesos y decodificacion de 122-181 tok/s en un M4 Max, el modelo puede ejecutar tareas de generacion y edicion de codigo en un Mac de 64 GB sin depender de la nube.
- Analisis de repositorios completos: la recuperacion multi-aguja exacta hasta 523.321 tokens permite cargar codebases enteras en contexto y responder preguntas sobre ellas sin trocear.
- Edicion de codigo asistida con prefijo cacheado: la restauracion de prefijo en 75-100 ms y los hits de cache multi-turno del 99,4-99,7 % hacen viable iterar sobre el mismo contexto de proyecto en sesiones largas.
- Servicio multi-usuario en estacion de trabajo: con 4 u 8 carriles paralelos (173,5 y 290,4 tok/s agregados respectivamente) se pueden atender varias sesiones concurrentes en un unico Mac de 128 GB.
- Procesamiento de documentos largos multilingues: los 10 idiomas soportados y el contexto extendido permiten resumir o extraer informacion de contratos, informes o articulos extensos en varios idiomas.
- Prototipado de agentes con razonamiento: el modo `reasoning_effort` y la decodificacion especulativa permiten iterar rapido en pipelines de razonamiento multi-paso antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si reporta metricas de rendimiento de inferencia medidas en un Apple M4 Max de 128 GB y 546 GB/s:

| Metrica | Este build (Q4 MLX) | BF16 stock (MLX) |
|---|---:|---:|
| Pesos en disco | 48,96 GiB | 59,0 GiB |
| Pesos activos en RAM | 48,96 GiB | 55,68 GiB |
| Pico de memoria MLX (`mtp=3`) | 52,0-52,9 GiB | 58,79 GiB |
| Bytes activos leidos / token | 3,59 GB (-63 %) | 9,61 GB |
| Decodificacion un flujo (`chonkmetal` + DFlash2-Code) | 151,5-181,7 tok/s | 49,27 tok/s |
| Prefill en frio (`chonkmetal`) | 1.075-1.201 tok/s | no disponible |

Comparativa entre runtimes sobre el mismo checkpoint Q4 (M4 Max, 128 GB):

| Runtime | Coding solo | Edicion de codigo | 4 carriles | 8 carriles | Prefill en frio (5K-31K) |
|---|---:|---:|---:|---:|---:|
| chonkmetal + DFlash2-Code | 151,5-181,7 tok/s | 205,9 tok/s | 173,5 tok/s | 290,4 tok/s | 1.075-1.201 tok/s |
| chonkmetal (MTP-3 nativo) | 122,6 tok/s | 205,9 tok/s | 259,3 tok/s | 290,4 tok/s | 1.075-1.201 tok/s |
| chonkmetal (--turbo) | 138,8 tok/s | 210,9 tok/s | 246,7 tok/s | 308,4 tok/s | 1.075-1.201 tok/s |
| oMLX v0.8.8 (Q4 MLX + Lightning MTP) | 100,7 tok/s | 129,7 tok/s | 118,6 tok/s | 171,2 tok/s | 622-683 tok/s |
| llama.cpp (Q8_0 GGUF + MTP-3) | 57,4 tok/s | no disponible | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

## Requisitos de hardware

- Memoria: el build ocupa 48,96 GiB en disco y alcanza un pico medido de 52,0-52,9 GiB en MLX con `mtp=3`. Cabe en Macs Apple Silicon de 64 GB con unos 12 GB de margen para sistema y contexto; va holgado en 96 GB y 128 GB.
- GPU: disenado para Apple Silicon (M-series). No se proporcionan requisitos para GPUs NVIDIA o AMD.
- Despliegue: chonkmetal, oMLX v0.8.8 y mlx-lm. El autor tambien compara con llama.cpp sobre una conversion GGUF Q8_0, pero el checkpoint publicado es MLX.
- Latencia y throughput: 151,5-181,7 tok/s en decodificacion de un flujo, 87,6 tok/s a 16,7K de contexto y 66,2 tok/s a 31,0K; prefill en frio de 1.075-1.201 tok/s; restauracion de prefijo desde disco en 75-100 ms.
- Contexto extremo: 523.321 tokens verificados con 63,0 GB de RAM total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B Q4 MLX (este) | 95,2 B / 6,7 B activos | hasta 523K verificados | 122,6-181,7 tok/s (M4 Max) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B Q8 MLX | 95,2 B / 6,7 B activos | no disponible | 68,27 tok/s mediana, 77,14 pico | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B Q6 MLX | 95,2 B / 6,7 B activos | no disponible | 76,8-79,0 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B REAP-384-Flex Q4 MLX | 37,8 GiB en disco | no disponible | 94,82 % de coincidencia, 4/4 coding | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con condiciones propias; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- Solo compatible con el ecosistema MLX y Apple Silicon; no es un checkpoint portable a CUDA sin conversion.
- El modo `--turbo` de chonkmetal introduce una aproximacion leve en el borrador especulativo (no es 100 % sin perdidas, a diferencia del modo por defecto).
- El modelo es una cuantizacion de terceros (sh0wie), no una publicacion oficial de Mistral AI; la fidelidad respecto al BF16 original depende de las pruebas del autor (coding canary 4/5 en el Q4).
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El recuento de parametros del repositorio no esta verificado por Hugging Face; las cifras de 95,2 B / 6,7 B provienen de la model card del autor.
- El contexto maximo de entrenamiento no se documenta; las pruebas de 523K tokens son de recuperacion en inferencia, no garantizan calidad general a esa longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Q8: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8-MXFP4-MTP-MLX
- Variante Q6: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6-MXFP4-MTP-MLX
- Variante REAP-384-Flex: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Coleccion Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- DFlash2-Code: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
