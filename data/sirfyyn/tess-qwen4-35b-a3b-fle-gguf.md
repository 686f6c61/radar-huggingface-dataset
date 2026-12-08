# sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF

## Resumen
Tess-Qwen4-35B-A3B-FLE-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sirfyyn bajo licencia Apache-2.0. Se distribuye en dos variantes de pesos (una para tarjetas de 32 GB y otra para 24/16 GB) y anade un cabezal de decodificacion especulativa propio (MTP v2) entrenado sobre las salidas del propio modelo, ademas de una tabla n-gram (PLE) mantenida en BF16 y leida desde disco mediante mmap. El modelo base es un MoE de unos 35.900 millones de parametros totales con vision (pipeline image-text-to-text) y capacidad de razonamiento.

La particularidad del modelo es que esta "abliterated": la direccion de rechazo se ha eliminado de los pesos antes de cuantizar, de modo que el modelo ya no rechaza peticiones que el original rechazaria por motivos de seguridad. Esto lo convierte en una opcion orientada a entornos controlados y de investigacion, no a despliegues comerciales sensibles sin filtros adicionales. El autor publica tablas de divergencia KL y benchmarks comparativos frente a cuantizaciones de unsloth y ggml-org, lo que permite evaluar la perdida de calidad de forma cuantitativa.

El interes practico esta en el rendimiento: el autor reporta 239,5 tok/s en una tarjeta de 32 GB, 244,0 tok/s en una configuracion equivalente a 24 GB y 76,1 tok/s en 16 GB sobre tareas de agente. La combinacion de decodificacion especulativa con MTP propio, tabla PLE en BF16 fuera de la tarjeta y cuantizacion mixta busca acercarse al BF16 original manteniendo el modelo en una sola GPU de consumo o workstation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con vision y MTP; cuantizacion GGUF para llama.cpp/FLE |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (modelo base A3B, dato no confirmado en la informacion) |
| Longitud de contexto | 64k en configuracion de 32 GB y 24 GB; 40k en la de 16 GB (segun recetas del autor) |
| Tipos de cuantizacion | `mix-ramp-g23-hc16` (32 GB), `mix-iq4xs-hc16` (24/16 GB), MTP en Q8_0, PLE y proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / FLE) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de aproximadamente 35.900 millones de parametros totales, con capacidad multimodal de imagen a texto y un cabezal MTP (multi-token prediction) para decodificacion especulativa. El soporte de Qwen4 en llama.cpp proviene de los PR #33380 y #33626; las rutas optimizadas estan implementadas en FLE (FastLocalExperts), el motor del autor, version v1.5.0 o superior.

Sobre el base, el autor aplica abliteration (eliminacion de la direccion de rechazo en los pesos) y despues cuantiza con recetas mixtas. Anade un cabezal MTP v2 propio, entrenado sobre las salidas de Tess, que segun el autor es entre un 15 % y un 26 % mas rapido que el MTP original de Qwen. La tabla n-gram (PLE) se mantiene en BF16 (38,1 GiB) y se lee desde disco por mmap con `--ple`, lo que reduce la perdida de calidad sin ocupar VRAM. No se detallan en la informacion disponible el numero de tokens de entrenamiento del base ni la composicion del dataset.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento matematico (evaluado con GSM8K en la model card).
- Generacion de codigo (evaluado con LiveCodeBench sin modo thinking).
- Vision: pipeline image-text-to-text con proyector BF16, funcional en todas las variantes de tamano.
- Modo thinking y decodificacion especulativa mediante cabezal MTP v2 propio.
- Soporte de tareas de agente con prompts largos (8k a 33k tokens en las pruebas del autor).
- Comportamiento sin rechazo por seguridad (abliterated): no aplica las negativas del modelo original.
- Soporte multilingue: no disponible en la informacion.

## Casos de uso
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin la direccion de rechazo y comparar con el original, util para analisis de sesgos y robustez en laboratorio.
- Despliegue local en una sola GPU de 32 GB: con 239,5 tok/s de decodificacion en tareas de agente, es viable como asistente interactivo de baja latencia sin infraestructura en nube.
- Estaciones de trabajo con 24 GB (por ejemplo RTX 4090): la variante de 19,6 GiB y 244,0 tok/s permite ejecutar un MoE de 35B con vision en una GPU de consumo alta.
- Equipos con 16 GB: la receta con expertos en memoria del sistema y cache de 9,5 GB en la tarjeta ofrece 76,1 tok/s, suficiente para generacion de codigo y tareas de agente no interactivas.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o PDFs renderizados.
- Generacion de codigo en pipelines internos: el rendimiento en LiveCodeBench (37 sobre 100 sin thinking) y el soporte de contexto de 64k lo hacen apto para autocompletado y refactorizacion en entornos controlados.
- Evaluacion comparativa de cuantizaciones: las tablas de KL divergence y benchmarks permiten usar el modelo como referencia para medir el impacto de tecnicas de cuantizacion en produccion.

## Benchmarks y rendimiento
Resultados reportados por el autor (mismo harness, emparejados con McNemar exacto):

| Benchmark | Tess 32 GB | unsloth UD-Q4_K_XL | Tess 24/16 GB | unsloth UD-IQ4_XS |
|---|---|---|---|---|
| GSM8K (250) | 242 | 247 (p 0,13) | 240 | 244 (p 0,34) |
| LiveCodeBench (100), sin thinking | 37 | 39 (p 0,77) | no disponible | no disponible |

Divergencia KL frente a Qwen4-35B-A3B en BF16 (menor es mejor):

| Cuantizacion | Pesos en tarjeta | Tabla n-gram | KL divergence |
|---|---|---|---|
| Tess 32 GB, tal cual | 22,9 GiB | BF16, 38 GiB | 0,0370 |
| Tess 32 GB con tabla de unsloth | 22,9 GiB | ~4-bit, 10,7 GiB | 0,0433 |
| unsloth UD-Q4_K_XL | 23,0 GiB | ~4-bit, 10,7 GiB | 0,0439 |
| Tess 24/16 GB, tal cual | 19,6 GiB | BF16, 38 GiB | 0,0576 |
| Tess 24/16 GB con tabla de unsloth | 19,6 GiB | ~4-bit, 10,7 GiB | 0,0628 |
| unsloth UD-IQ4_XS | 19,1 GiB | ~4-bit, 10,7 GiB | 0,0643 |
| ggml-org Q4_K_M | ~20,5 GiB | integrada | 0,0885 |

Velocidad de decodificacion en tareas de agente (24 tareas reales, prompts de 8k a 33k tokens, temperatura 1,0):

| Tarjeta | Decodificacion | Frente al MTP de Qwen |
|---|---|---|
| 32 GB (RTX PRO 4500, 64k contexto) | 239,5 tok/s | +26,4 % |
| 24 GB (simulada, 64k) | 244,0 tok/s | +25,4 % |
| 16 GB (RTX PRO 2000, 40k) | 76,1 tok/s | +15,4 % |

## Requisitos de hardware
- VRAM para la variante de 32 GB: 22,9 GiB de pesos en tarjeta, mas overhead de contexto; recomendada GPU de 32 GB.
- VRAM para la variante de 24/16 GB: 19,6 GiB de pesos; en 16 GB los expertos enrutados van a memoria del sistema con cache de 9,5 GB en tarjeta.
- La tabla PLE (38,1 GiB) no ocupa VRAM: se lee desde disco por mmap, por lo que requiere NVMe rapido.
- GPU probadas por el autor: RTX PRO 4500 (32 GB), RTX PRO 2000 (16 GB); la configuracion de 24 GB se simulo limitando una de 32 GB y alcanzo un pico de 23,7 GB, por lo que una RTX 4090 es compatible.
- Despliegue: llama.cpp con soporte Qwen4 (PR #33380, #33626) y FLE v1.5.0 o superior; el autor ofrece `flelink run` para instalacion y arranque.
- Throughput reportado: 239,5 tok/s (32 GB), 244,0 tok/s (24 GB), 76,1 tok/s (16 GB) en decodificacion sobre tareas de agente.
- Cuatro tokens de borrador en lugar de tres fueron un 1,4 % mas rapidos en 32 GB, sin significacion estadistica, por lo que las recetas usan tres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Calidad (KL) | Disponibilidad |
|---|---|---|---|---|---|
| Tess-Qwen4-35B-A3B-FLE | 35,9B totales | 64k / 40k | Apache-2.0 | 0,0370 (32 GB) / 0,0576 (24/16 GB) | GGUF en HF |
| unsloth UD-Q4_K_XL | mismo base | no disponible | Apache-2.0 | 0,0439 | GGUF en HF |
| unsloth UD-IQ4_XS | mismo base | no disponible | Apache-2.0 | 0,0643 | GGUF en HF |
| ggml-org Q4_K_M | mismo base | no disponible | Apache-2.0 | 0,0885 | GGUF en HF |

Frente a las cuantizaciones publicas del mismo modelo base, Tess obtiene menor divergencia KL a igual espacio en tarjeta, principalmente por mantener la tabla PLE en BF16. Con la misma tabla de 4 bits, la calidad es practicamente equivalente. La diferencia clave es el caracter abliterated y el MTP propio, que no ofrecen las alternativas.

## Limitaciones y advertencias
- Es una cuantizacion con perdida de un modelo abliterated: no es el BF16 original y la direccion de rechazo se ha eliminado de los pesos.
- El modelo no rechaza peticiones que el original rechazaria por seguridad; la responsabilidad de uso recae en el desplegador.
- La tabla PLE de 38,1 GiB exige espacio en disco y un NVMe rapido; sin ella el rendimiento y la calidad cambian.
- El rendimiento de 24 GB se midio en una tarjeta de 32 GB simulada, no en una RTX 4090 real.
- Las cifras de velocidad y benchmarks provienen del propio autor, sin verificacion independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion.
- Idiomas soportados no disponibles; la evaluacion de calidad incluye textos en aleman e ingles, pero no se detalla cobertura multilingue.
- Proyecto privado publicado tal cual: soporte y mantenimiento no garantizados.
- Licencia Apache-2.0 permite uso comercial, pero el caracter abliterated puede incumplir politicas de proveedores o normativas sectoriales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyector de vision (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Motor FLE: https://github.com/sirfyyn/FastLocalExperts
- FLE Link: https://flelink.run
- Video de comparacion con unsloth: https://youtu.be/ebNRToIBq8o
- PR de llama.cpp para Qwen4: #33380 y #33626
