# SkyIsNotGreen/Facet-Qwen4-35B-A4B

## Resumen

Facet-Qwen4-35B-A4B es una reedición cuantizada del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por SkyIsNotGreen el 9 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Se distribuye en formato GGUF para su uso con el runtime Strata (fork `strata-facet`, recomendado) y con llama.cpp/Loom (runtime de respaldo). El modelo conserva la arquitectura MoE de Qwen4 con el bloque PLE de n-gramas y el torre de visión multimodal, pero redistribuye la cuantización por importancia para que un paquete de entre 24,31 GB y 26,46 GB quepa en tarjetas gráficas de consumo de 12 GB de VRAM.

La propuesta diferencial no es solo el tamaño, sino la estructura del paquete: dos «puntos» de calidad (cuerpo pequeño de 12,85 GB y cuerpo de calidad de 15,00 GB) que comparten una tabla PLE de 10,56 GB en `Q4_0_G128` y un proyector de visión F16 de 0,90 GB. Además, la cabecera MTP oficial (decodificación especulativa multi-token) va incrustada en el propio archivo de destino, sin fichero draft separado.

Es relevante ahora porque demuestra que un MoE de 35,9B de parámetros con 4B activos (configuración A4B, 12 expertos por token) puede ejecutarse con contexto de hasta 1M tokens en una sola tarjeta RX 7900 XT, con tasas de decodificación de 176-192 tok/s en modo estándar y 92,6-110 tok/s en perfiles de largo contexto o VRAM reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque PLE (n-gramas), cabeza MTP y torre de visión multimodal |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | Aproximadamente 4B (A4B, 12 expertos por token; +0,503B sobre los top-8 del base) |
| Longitud de contexto | Hasta 1M tokens en una sola tarjeta (según la model card) |
| Tipos de cuantizacion | IQ2_S, IQ2_XS, IQ3_XXS, Q4_0_G128 (tipo 147), Q6_K, Q8_0, F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Loom y Strata) |
| Tamano del repo | 39,3 GB |
| Libreria | llama.cpp |

Distribución de cuantización por componente según la model card: cuerpo Q6_K, expertos IQ2_S/IQ3_XXS (punto de calidad) o IQ2_XS/IQ2_S (punto pequeño), experto compartido Q8_0, router F16, tabla PLE `Q4_0_G128` de 10,56 GB, proyector de visión F16 de 0,90 GB y cabeza MTP F16 (calidad) o Q8_0 (pequeño).

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B-FP8 de Qwen. Mantiene la arquitectura Mixture of Experts original, con 35,9B parámetros totales y una configuración reconfigurada a A4B: 12 expertos activados por token en lugar de los 8 del base, lo que añade 0,503B de parámetros activos. La cabecera MTP (Multi-Token Prediction) oficial va incluida en el archivo de pesos y permite decodificación especulativa sin fichero separado.

La innovación técnica de Facet es la cuantización centinela por grupo: los expertos gate/up y down se codifican con esquemas IQ2/IQ3 distintos según su importancia, el cuerpo compartido va en Q6_K, el experto compartido en Q8_0 y los routers en F16. El bloque PLE (n-gramas) se envía como shard independiente en `Q4_0_G128` y puede residir en host o SSD sin ocupar VRAM. El torre de visión de 27 bloques se distribuye como proyector F16 aparte de 0,90 GB. No se detalla en la información disponible el volumen ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de competición: AIME-30 alcanza 20/30 en el punto pequeño y 23/30 en el punto de calidad con `cap-extended`.
- Análisis de imágenes: Vision150 obtiene 143/150 en el punto pequeño y 142/150 en calidad.
- Recuperación en contexto largo: 80,3% de acierto en HS1000 (pequeño) y 81,7% (calidad), con contexto de hasta 1M tokens.
- Decodificación especulativa mediante cabeza MTP integrada en el archivo.
- Adapter opcional T=2 loop para decodificación en bucle.
- Perfil multimodal con torre de visión F16 separada (lector `strata-vision` en CPU).
- No se especifica en la información disponible soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- **Aprendizaje por imágenes en investigación**: el proyector F16 de 0,90 GB y los resultados de Vision150 (143/150) permiten clasificar y describir imágenes en un equipo con una única GPU de 12 GB, usando el lector `strata-vision` en CPU.
- **Evaluación de tareas matemáticas largas**: con AIME-30 a 20/30 y 23/30 y ventana de 1M tokens, el modelo puede recibir enunciados con mucho contexto previo (transcripciones, problemas encadenados) y resolverlos en una sola pasada sin trocear el prompt.
- **Procesamiento de textos largos en inglés o chino**: con 80,3-81,7% en HS1000, resulta adecuado para búsqueda y resumen en documentos extensos de hasta 1M tokens servidos desde una estación con tarjeta de 12 GB, dejando la tabla PLE en SSD o host.
- **Asistentes conversacionales locales**: el tamaño del paquete (24,31 GB en pequeño, 26,46 GB en calidad) permite ejecutar el modelo en un PC con RX 7900 XT, con 176-192 tok/s en decodificación estándar y sin depender de la nube.
- **Generación especulativa en pipelines de decodificación**: la cabeza MTP Incrustada evita mantener un segundo archivo de draft; en despliegues con latencia crítica, el runtime puede usar el bucle T=2 (110-111 tok/s) o el modo estándar según la restricción de latencia.
- **Pruebas de cuantización reproducible**: el paquete expone dos puntos (pequeño y calidad) que comparten PLE y proyector, lo que permite comparar el impacto del esquema IQ2/IQ3 frente a Q6_K sobre PPL (7,6044 frente a 7,4728 en test PPL 200x512) y sobre benchmarks de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Punto pequeño | Punto de calidad |
|---|---|---|
| Test PPL (200x512) | 7,6044 | 7,4728 |
| HS1000 | 80,3% | 81,7% |
| AIME-30 | 20/30 | 23/30 (cap-extended) |
| Vision150 | 143/150 | 142/150 (cap-extended) |
| AIME-30 en Strata (RX 7900 XT, 32K, stock) | 21/30, 0 caps | no disponible |
| AIME-30 en Strata (RX 7900 XT, 32K, T=2 loop) | 21/30, 0 caps | no disponible |
| AIME-30 en Loom (RX 7900 XT, 32K) | 20/30, 4 caps | no disponible |

Rendimiento de inferencia en RX 7900 XT (Strata, punto pequeño):

| Escenario | Valor |
|---|---|
| Decodificación larga, stock | 176-192 tok/s |
| Decodificación larga, loop T=2 | 110-111 tok/s |
| Perfil 12 GB (`--expert-cache 5376`, KV int8 32K) | 10.650 MiB de VRAM (~1,6 GiB de margen) |
| Prefill 4K en perfil 12 GB | 1.835 tok/s |
| Decodificación en prompt largo (46 tokens) | 92,6 tok/s |
| VmHWM del host con `--mmap-experts` | ~11,3 GiB |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 12,85 GB (cuerpo pequeño) o 15,00 GB (cuerpo de calidad) en VRAM ideal; la tabla PLE de 10,56 GB y el proyector F16 de 0,90 GB pueden residir en host/SSD.
- **Perfil 12 GB**: con `./strata-setup --expert-cache 5376`, 10.650 MiB de VRAM con KV int8 de 32K (margen de ~1,6 GiB) y VmHWM de host ~11,3 GiB con `--mmap-experts`.
- **GPU recomendadas**: RX 7900 XT (gfx1100, verificado en hardware) como referencia; CUDA y macOS se compilan desde el tag de Loom. No hay resultados publicados para A100, H100 ni RTX 4090 en la información disponible.
- **Cabe en GPU de consumo**: sí, en una tarjeta de 12 GB con el perfil `--expert-cache 5376` (RX 7900 XT verificado).
- **Opciones de despliegue**: Strata (`strata-facet`), con `./strata-setup`; Loom v1.0.1 (llama.cpp) como respaldo, con paquetes precompilados para Linux ROCm gfx1100, Linux CPU y Windows CPU; CUDA y macOS se compilan desde el tag.
- **Latencia y throughput**: 176-192 tok/s de decodificación en stock, 110-111 tok/s con el bucle T=2, 1.835 tok/s de prefill a 4K y 92,6 tok/s en prompt largo con el perfil de 12 GB (todos en RX 7900 XT con Strata).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Facet-Qwen4-35B-A4B (pequeño) | 35,9B totales, ~4B activos | Hasta 1M | AIME-30 20/30, Vision150 143/150, HS1000 80,3% | apache-2.0 | GGUF; Strata y Loom |
| Facet-Qwen4-35B-A4B (calidad) | 35,9B totales, ~4B activos | Hasta 1M | AIME-30 23/30, Vision150 142/150, HS1000 81,7% | apache-2.0 | GGUF; Strata y Loom |
| Qwen4-35B-A3B-FP8 (base) | 35,9B totales, ~3B activos (top-8) | No disponible en la información | No disponible en la información | apache-2.0 | FP8; disponible el modelo base en el Hub |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~35B con 3-4B activos y multimodal) en la información proporcionada.

## Limitaciones y advertencias

- El modelo redistribuye los parámetros activos al alza (12 expertos por token, A4B) frente a los 8 del base: los ficheros publicados tienen `expert_used_count` fijado a 12 y la opción `--override-kv qwen4exp.expert_used_count=int:8` no los modifica.
- El tamaño en disco es de 39,3 GB, muy superior al cuerpo de 12,85-15,00 GB, porque la tabla PLE y el proyector van como shards separados.
- La cuantización agresiva de expertos (IQ2/IQ3) degrada la calidad frente al base FP8; la PPL de prueba empeora (7,60 y 7,47), y el punto pequeño es peor que el de calidad en todas las métricas de calidad.
- En Loom el AIME-30 con el punto pequeño cae a 20/30 con 4 caps frente a 21/30 sin caps en Strata; los resultados de Strata no son trasladables a otros runtimes sin verificación.
- Los idiomas soportados se limitan al inglés y al chino según la model card.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4 y sus condiciones de atribución.
- Los resultados de Vision150 en el punto de calidad usan `cap-extended`; hay que revisar el protocolo documentado antes de comparar con evaluaciones estándar.
- La head MTP integrada reduce el tamaño disponible para otros tensores; su uso con decodificación especulativa especulativa a T=2 conlleva una caída de throughput (110-111 frente a 176-192 tok/s en RX 7900 XT).
- No hay resultados publicados para MMLU, HumanEval ni GSM8K, por lo que la evaluación en código y conocimiento general queda pendiente.
- El proyecto se publica bajo una cuenta personal (SkyIsNotGreen) con 0 likes y 3.282 descargas; no existen resultados de terceros que validen de forma independiente el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B
- Discusiones del modelo: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B/discussions
- Metodo Facet: https://github.com/sky-is-green/Facet/blob/main/docs/method.md
- Evaluaciones: https://github.com/sky-is-green/Facet/blob/main/docs/evals.md
- Protocolo de benchmark y resultados en bruto: https://github.com/sky-is-green/Facet/blob/main/docs/strong-gate.md
- Runtime de 12 GB: https://github.com/sky-is-green/Facet/blob/main/docs/runtime.md
- Strata runtime (fork `strata-facet`): https://github.com/sky-is-green/Strata/tree/strata-facet
- Documentacion de Strata Facet: https://github.com/sky-is-green/Strata/blob/strata-facet/docs/FACET.md
- Loom v1.0.1 (llama.cpp): https://github.com/sky-is-green/loom-llama.cpp/releases/tag/loom-v1.0.1
- Repositorio Facet: https://github.com/sky-is-green/Facet
