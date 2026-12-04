# Synchopate/Qwen4-35B-A3B-MaxQ-GGUF

## Resumen

Synchopate Qwen4-35B-A3B-MaxQ-GGUF es una familia de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Synchopate. El repositorio no distribuye un modelo nuevo entrenado desde cero, sino un conjunto de pesos reempaquetados y optimizados para inferencia en CPU sobre estaciones de trabajo convencionales de 24, 32 y 64 GB de RAM, sin necesidad de GPU. La propuesta central es reducir el consumo de memoria y acelerar la decodificación mediante técnicas propietarias empaquetadas en el runtime llama-modchip v3.3.0.

El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 35B parámetros totales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B), con atención dispersa del tipo QSA y una tabla PLE (probabilistic lookup embeddings) de 160M entradas por 128 dimensiones. Sobre esa base, el autor aplica tres innovaciones: la integración del cabezal NextN MTP en el bloque 40 para eliminar el fichero separado de decodificación especulativa, shards modulares de embeddings PLE (engrams) que evitan la limitación QK_K=256 de los K-quants estándar, y un esquema de compresión de caché KV denominado SealKV.

La relevancia del repositorio es doble. Por un lado, demuestra que un MoE de 35B puede ejecutarse de forma usable en CPU pura con ventanas de 32K tokens, algo poco habitual. Por otro, introduce un ecosistema de herramientas (llama-modchip, RouteCrack 2.0, SealKV) que no forman parte del llama.cpp upstream, lo que condiciona su adopción en producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención dispersa QSA y tabla PLE; base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en los comandos de lanzamiento recomendados (`-c 32768`); validado con Needle-in-a-Haystack de 10.477 tokens |
| Tipos de cuantizacion | Q8-Smart, MaxQ-32GB, MaxQ-24GB (tronco); engrams PLE en MXFP4, VQ3_64 y SignedQ2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con shards PLE separados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales de los que se activan aproximadamente 3B por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad del modelo completo. Incorpora atención dispersa QSA (sparse attention) y una tabla PLE de 160M entradas por 128 dimensiones que actúa como mecanismo de embeddings probabilísticos. El bloque 40 contiene el cabezal NextN MTP (multi-token prediction) que el autor ha integrado directamente en el GGUF, eliminando el fichero `-md` separado de 2,01 GB y los tensores duplicados `token_embd`/`output.weight`, con un ahorro de 0,8–1,1 GB de RAM.

El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada. La contribución técnica del autor se centra en la cuantización y el runtime: los shards PLE modulares rompen la limitación QK_K=256 que impedía cuantizar la tabla PLE con K-quants estándar, y el esquema SealKV comprime la caché KV de la atención dispersa entre 3x y 4x respecto a Q8_0 y entre 6x y 8x respecto a F16. RouteCrack 2.0 es el mecanismo de decodificación especulativa que aprovecha el cabezal MTP integrado.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), según el comportamiento del modelo base.
- Inferencia en CPU pura sobre estaciones de trabajo de 24, 32 y 64 GB de RAM, sin GPU.
- Decodificación especulativa nativa mediante RouteCrack 2.0 sobre el cabezal MTP integrado.
- Compresión de caché KV con SealKV (`--sealkv k4v2|k2v2`) para ventanas largas.
- Soporte de contexto largo validado con Needle-in-a-Haystack de 10.477 tokens.
- Compatibilidad parcial con llama.cpp upstream: los shards MXFP4 y SignedQ2_0 funcionan en llama.cpp estándar; VQ3_64 requiere llama-modchip v3.3.0 o superior.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en CPU para desarrolladores sin GPU: el tier MaxQ-24GB ocupa 22,06 GB en disco y 18,52 GiB de RAM pico, por lo que cabe en un portátil o torre con 24 GB de RAM y permite ejecutar un MoE de 35B con contexto de 32K tokens.
- Procesamiento de documentos largos en local: la ventana de 32.768 tokens y el paso de NIAH de 10.477 tokens permiten resumir o extraer información de contratos, informes o expedientes sin enviar datos a la nube.
- Servidor de inferencia en estación de trabajo de 64 GB: el tier Q8-Smart con engram MXFP4 ofrece 85,33% en MMLU-300 y 6,0275 de perplejidad, adecuado para tareas de razonamiento donde la calidad prima sobre la velocidad.
- Prototipado y evaluación de modelos MoE sin infraestructura GPU: útil en entornos académicos o de investigación con presupuesto limitado, gracias a la licencia Apache 2.0 y a la compatibilidad con llama.cpp estándar en los shards MXFP4 y SignedQ2_0.
- Despliegue en entornos air-gapped: al ser pesos GGUF y runtime local, el modelo puede operar en máquinas aisladas sin conexión, con checksums SHA-256 publicados para verificar la integridad de cada fichero.
- Generación de código y asistencia técnica en local: el modelo base Qwen4 está orientado a tareas de código y razonamiento; el tier MaxQ-24GB alcanza 28,25–31,52 tok/s en CPU, suficiente para autocompletado y chat interactivo.
- Experimentación con decodificación especulativa: RouteCrack 2.0 y el cabezal MTP integrado permiten medir el impacto de la decodificación especulativa en CPU, con mejoras de hasta el 63,2% en throughput frente a configuraciones de referencia.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en AMD Ryzen 9 9955HX de 16 núcleos, 0 GPU, 15 hilos, mismo harness:

| Edicion (tronco + engram PLE) | Disco total (con MTP) | Pico VmHWM (10K ctx) | Perplejidad WT2 (15.360 tok) | MMLU-300 (Blind-250) | 3x256 en vivo (RC2 + SealKV) | NIAH 10.477 tok (pp / tg) |
|---|---:|---:|---:|---:|---:|---:|
| Q8-Smart + MXFP4 | 49,11 GB (vs 62,00 Q8) | 38,49 GiB | 6,0275 | 256/300 (85,33%); 213/250 Blind | 17,06 t/s | PASS 164,2 / 20,03 |
| MaxQ-32GB + VQ3_64 | 28,81 GB (-9,44 GB) | 22,53 GiB (-5,27 GiB) | 6,1048 | 250/300 (83,33%) | 23,83 t/s (+37,7%) | PASS 199,4 / 26,78 |
| MaxQ-32GB + Signed-Q2_0 | 26,89 GB (-11,36 GB) | no disponible | 6,1797 | 249/300 (83,00%) | no disponible | no disponible |
| MaxQ-24GB + Signed-Q2_0 | 22,06 GB (-10,83 GB) | 18,52 GiB (-9,28 GiB) | 6,2977 | 246/300 (82,00%) | 28,25 t/s (+63,2%) | PASS 169,6 / 31,52 |
| Referencia: Unsloth UD-Q4_K_XL + MTP separado | 38,25 GB | 27,82 GiB | 6,0507 | 252/300 (84,00%); 209/250 Blind | 13,66 base / 17,31 RC2 | PASS 141,9 / 18,37–20,94 |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU sin GPU.
- RAM estimada: 18,52 GiB pico para MaxQ-24GB, 22,53 GiB pico para MaxQ-32GB y 38,49 GiB pico para Q8-Smart, todos con contexto de 10K tokens.
- Almacenamiento: 22,06 GB (MaxQ-24GB), 26,89–28,81 GB (MaxQ-32GB) y 49,11 GB (Q8-Smart), incluyendo el engram PLE correspondiente.
- CPU recomendada: AMD Ryzen 9 9955HX (16 núcleos) es la plataforma de referencia; se requieren instrucciones AVX-512 para el binario `llama-server-modchip-linux-x86_64-avx512`.
- GPU: no necesaria. No se documenta soporte de offload a GPU en la información disponible.
- Opciones de despliegue: llama-modchip v3.3.0 (recomendado, necesario para VQ3_64 y SealKV); llama.cpp upstream funciona con los shards MXFP4 y SignedQ2_0.
- Throughput medido: 17,06 tok/s (Q8-Smart), 23,83 tok/s (MaxQ-32GB con VQ3_64), 28,25 tok/s (MaxQ-24GB) y hasta 31,52 tok/s en generación con NIAH de 10.477 tokens.
- Latencia de prefill: 164,2 tok/s (Q8-Smart), 199,4 tok/s (MaxQ-32GB) y 169,6 tok/s (MaxQ-24GB) en el test NIAH.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-300 | Perplejidad WT2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B MaxQ-24GB | 35B totales / ~3B activos | 32.768 | 82,00% | 6,2977 | Apache 2.0 | GGUF en HF, requiere llama-modchip |
| Synchopate Qwen4-35B-A3B Q8-Smart | 35B totales / ~3B activos | 32.768 | 85,33% | 6,0275 | Apache 2.0 | GGUF en HF, llama.cpp stock + modchip |
| Unsloth UD-Q4_K_XL (referencia del autor) | 35B totales / ~3B activos | no disponible | 84,00% | 6,0507 | Apache 2.0 (base) | GGUF en HF, llama.cpp stock |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Apache 2.0 | Pesos originales en HF |

La comparativa se limita al ecosistema Qwen4-35B-A3B porque el autor solo publica referencias frente a Unsloth UD-Q4_K_XL. No se dispone de datos de benchmarks frente a otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo día de su actualización; no hay evidencia de uso en producción ni validación independiente de los benchmarks.
- Los benchmarks los publica el propio autor con su propio harness y runtime; no han sido replicados de forma independiente.
- El tier MaxQ-24GB y el shard VQ3_64 requieren llama-modchip v3.3.0 o superior, un runtime de terceros no integrado en llama.cpp upstream; esto añade dependencia de mantenimiento y riesgo de abandono del proyecto.
- SealKV y RouteCrack 2.0 son mecanismos propietarios del runtime; su comportamiento fuera de las condiciones medidas (Ryzen 9 9955HX, AVX-512, 15 hilos) no está documentado.
- El binario de referencia requiere AVX-512; en CPUs sin ese conjunto de instrucciones el rendimiento puede degradarse de forma significativa.
- Los datos de entrenamiento del modelo base, los idiomas soportados y los sesgos conocidos no están disponibles en la información proporcionada; se desconoce el comportamiento multilingüe real.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad ni de seguridad.
- Aunque la licencia es Apache 2.0, la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado antes de uso comercial; el autor la declara como Apache 2.0 pero no aporta la cadena de atribución completa.
- El contexto máximo validado experimentalmente es de 10.477 tokens en NIAH; el límite de 32.768 tokens de los comandos de lanzamiento no está respaldado por pruebas de recuperación a esa longitud.
- No se documentan capacidades de tool calling, agentes, visión o audio; no deben asumirse en producción sin verificación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime llama-modchip v3.3.0: https://github.com/synchopate/llama-modchip
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
