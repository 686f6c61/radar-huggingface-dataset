# sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF

## Resumen

Tess-Qwen4-35B-A3B-FLE-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario sirfyyn bajo licencia Apache-2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parametros totales, disenado para generacion de texto e imagen-texto (pipeline image-text-to-text), e incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa. La aportacion principal de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: el autor ha eliminado la direccion de rechazo (abliteration) de los pesos y ha anadido una cabeza MTP propia entrenada sobre las salidas del propio modelo.

La relevancia de esta ficha reside en que el autor publica mediciones cuantitativas detalladas de velocidad y divergencia KL frente a cuantizaciones publicas comparables (unsloth, ggml-org), con intervalos de confianza y metodologia A-B-B-A. El modelo esta pensado para ejecutarse en una sola GPU de 32, 24 o 16 GB, con un rendimiento declarado de hasta 239,5 tok/s en una tarjeta de 32 GB y 76,1 tok/s en una de 16 GB. La tabla n-gram (PLE) se distribuye en BF16 completa (38 GiB) y se lee desde disco mediante mmap, lo que reduce la divergencia KL respecto al original a costa de espacio en disco.

La publicacion es un proyecto privado publicado tal cual, segun indica el autor, y depende de una engine propia (FLE, FastLocalExperts) para las rutas rapidas, ademas del soporte upstream de llama.cpp para Qwen4. El modelo es abliterated, es decir, se ha eliminado la direccion de rechazo por motivos de seguridad, lo que tiene implicaciones eticas y de uso que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (multi-token prediction) y tabla n-gram (PLE); soporte de vision |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | 64k (32 GB y 24 GB); 40k (16 GB) |
| Tipos de cuantizacion | `mix-ramp-g23-hc16` (32 GB), `mix-iq4xs-hc16` (24/16 GB), MTPv2 en Q8_0, tabla PLE en BF16, proyector vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.896 millones de parametros totales. La publicacion Tess anade una cabeza MTP propia (MTPv2) entrenada sobre las salidas del propio modelo, que sustituye a la cabeza MTP original de Qwen y que, segun el autor, ofrece entre un 15 % y un 26 % mas de velocidad de decodificacion. Ademas, el modelo incorpora una tabla n-gram (PLE) de gran tamano que se mantiene fuera de la GPU: se distribuye en BF16 completa (38 GiB) y se lee desde disco mediante mmap, lo que segun las mediciones reduce la divergencia KL frente al modelo original en comparacion con tablas cuantizadas a ~4 bits.

El proceso de cuantizacion incluye abliteration: se elimina la direccion de rechazo de los pesos antes de cuantizar. El autor indica que cuantizar el modelo abliterated cuesta lo mismo que cuantizar el original (KL de 0,0373 frente a 0,0370 en el tamano de 32 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. Las rutas rapidas de inferencia dependen de la engine FLE v1.5.0 o superior, mientras que el soporte de Qwen4 en llama.cpp proviene de los PRs upstream #33380 y #33626.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y tareas de agente multi-paso (el autor mide sobre 24 tareas de agente reales con prompts de 8k a 33k tokens).
- Vision: pipeline image-text-to-text con proyector BF16, funcional en todos los tamanos de cuantizacion.
- Decodificacion especulativa mediante cabeza MTP propia (MTPv2) con tres tokens de borrador.
- Modo abliterated: no rechaza peticiones que el original rechazaria por motivos de seguridad.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de 32 GB: el modelo cabe completo en la tarjeta con contexto de 64k y ofrece 239,5 tok/s de decodificacion en tareas de agente, adecuado para asistentes interactivos de baja latencia.
- Despliegue en GPU de consumo de 24 GB (por ejemplo, RTX 4090): la variante de 19,6 GiB permite ejecutar el modelo con 64k de contexto y 244,0 tok/s, util para prototipado local de agentes.
- Despliegue en GPU de 16 GB con cache de expertos en memoria del sistema: la variante de 16 GB mantiene 76,1 tok/s con contexto de 40k, viable para estaciones de trabajo modestas.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual en flujos de digitalizacion y analisis documental.
- Tareas de agente con prompts largos: el contexto de 64k y la decodificacion especulativa lo hacen adecuado para pipelines de agentes que acumulan historial y resultados de herramientas.
- Investigacion sobre cuantizacion y abliteration: la publicacion incluye mediciones de divergencia KL y velocidad reproducibles, util para estudiar el impacto de la cuantizacion y de la eliminacion de la direccion de rechazo.
- Evaluacion comparativa de engines de inferencia: las recetas de FLE y las mediciones frente a llama.cpp permiten comparar rendimiento entre motores en hardware acotado.

## Benchmarks y rendimiento

Divergencia KL frente a Qwen4-35B-A3B en BF16 (menor es mejor), media sobre cuatro tipos de texto:

| Cuantizacion | Pesos en tarjeta | Tabla n-gram | Divergencia KL |
|---|---|---|---|
| Tess 32 GB (`mix-ramp-g23-hc16`) | 22,9 GiB | BF16, 38 GiB | 0,0370 |
| Tess 32 GB con tabla de unsloth | 22,9 GiB | ~4-bit, 10,7 GiB | 0,0433 |
| unsloth UD-Q4_K_XL | 23,0 GiB | ~4-bit, 10,7 GiB | 0,0439 |
| Tess 24/16 GB (`mix-iq4xs-hc16`) | 19,6 GiB | BF16, 38 GiB | 0,0576 |
| Tess 24/16 GB con tabla de unsloth | 19,6 GiB | ~4-bit, 10,7 GiB | 0,0628 |
| unsloth UD-IQ4_XS | 19,1 GiB | ~4-bit, 10,7 GiB | 0,0643 |
| ggml-org Q4_K_M | ~20,5 GiB | integrada | 0,0885 |

Velocidad de decodificacion en tareas de agente (temperatura 1.0, ejecuciones pareadas A-B-B-A, FLE v1.5.0):

| Tarjeta | Decodificacion | Frente a cabeza MTP de Qwen |
|---|---|---|
| 32 GB, RTX PRO 4500, todo en tarjeta, 64k contexto | 239,5 tok/s | 189,5 → 239,5, +26,4 % (IC 95 %: +20,1 a +32,2) |
| 24 GB (simulado en la de 32 GB), 64k, proyector vision en CPU | 244,0 tok/s | 194,5 → 244,0, +25,4 % (+19,0 a +33,0) |
| 16 GB, RTX PRO 2000, expertos en memoria del sistema, cache de 9,5 GB, 40k | 76,1 tok/s | 66,0 → 76,1, +15,4 % (+10,5 a +20,2) |

El autor indica que la tabla de benchmarks del model card queda truncada en la informacion disponible; no se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: 22,9 GiB para la variante de 32 GB; 19,6 GiB para la variante de 24/16 GB; la tabla PLE (38 GiB) se lee desde disco, no ocupa VRAM.
- GPU recomendadas: RTX PRO 4500 (32 GB) para la variante completa; RTX 4090 (24 GB) para la variante de 24 GB; RTX PRO 2000 (16 GB) para la variante de 16 GB con expertos en memoria del sistema.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas de 16 GB con cache de expertos; en 16 GB se requiere almacenar parte de los expertos en RAM del sistema.
- Opciones de despliegue: engine FLE v1.5.0 o superior (recomendada por el autor, mediante `flelink run`), llama.cpp con soporte Qwen4 upstream (#33380, #33626).
- Almacenamiento: se recomienda NVMe rapido para la tabla PLE de 38 GiB leida por mmap.
- Latencia y throughput: 239,5 tok/s (32 GB), 244,0 tok/s (24 GB), 76,1 tok/s (16 GB) en tareas de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Divergencia KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess 32 GB | 35,9B | 64k | 0,0370 | apache-2.0 | GGUF en HF |
| Tess 24/16 GB | 35,9B | 64k / 40k | 0,0576 | apache-2.0 | GGUF en HF |
| unsloth UD-Q4_K_XL | 35,9B (base) | no disponible | 0,0439 | no disponible | GGUF en HF |
| unsloth UD-IQ4_XS | 35,9B (base) | no disponible | 0,0643 | no disponible | GGUF en HF |
| ggml-org Q4_K_M | 35,9B (base) | no disponible | 0,0885 | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Es una cuantizacion con perdida: no es el BF16 original, y la divergencia KL frente al original es de 0,0370 (32 GB) y 0,0576 (24/16 GB).
- Modelo abliterated: se ha eliminado la direccion de rechazo por motivos de seguridad; no rechaza peticiones que el original rechazaria, y el usuario es responsable del uso.
- La calidad depende de la tabla PLE: con la tabla BF16 completa (38 GiB en disco) es mas fiel, pero requiere almacenamiento NVMe rapido; con tablas de ~4 bits la ventaja desaparece.
- Las rutas rapidas dependen de la engine FLE, un proyecto privado publicado tal cual; el rendimiento puede variar en otras engines.
- La medicion de 24 GB es simulada sobre una tarjeta de 32 GB, no sobre una RTX 4090 real.
- No se especifican idiomas soportados ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede implicar obligaciones eticas y legales adicionales segun la jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Engine FLE: https://github.com/sirfyyn/FastLocalExperts
- FLE Link: https://flelink.run
- Video explicativo: https://youtu.be/ebNRToIBq8o
- Proyector vision (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- PRs upstream llama.cpp: #33380, #33626
