# oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-DSpark-GGUF es un modelo borrador (draft model) cuantizado en formato GGUF, publicado por oneiron-dev, diseñado para acelerar la inferencia de `openbmb/MiniCPM-V-4.7-35B-A3B` mediante decodificacion especulativa (speculative decoding) en la implementacion upstream de `llama.cpp`. El modelo deriva del borrador oficial `openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf` en F16 y aplica dos optimizaciones propias: cuantizacion selectiva de la proyeccion de salida Markov (`markov_w2.weight`, 248.144 filas) manteniendo en F16 la lookup de entrada y la cabeza de confianza, y un recorte de vocabulario ("VocaTrim d2t") que reduce las cabezas a 65K, 98K o 131K tokens.

El modelo base es un Mixture-of-Experts (MoE) de 35B parametros totales con aproximadamente 3B activos, orientado a generacion de texto y modalidades visuales (imagen y video), con soporte para ingles y chino. La relevancia de este release es practica: en una unica RTX 4090, el borrador cuantizado y recortado eleva el throughput de decodificacion de 234,88 tok/s (objetivo plano) a 376,84 tok/s, un 1,604x, con una longitud de aceptacion en vivo de 3,23 tokens por paso y sin divergencias greedy relevantes frente al modelo objetivo.

La licencia es Apache 2.0 y el modelo se integra sin parches al motor: basta cargar el archivo GGUF junto al modelo objetivo con `-md` y `--spec-type draft-dspark`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DSpark (block_size=15, 5 capas) sobre backbone MoE del modelo base MiniCPM-V-4.7-35B-A3B |
| Parametros totales | 401.228.545 (pesos del borrador; el modelo objetivo tiene 35B totales) |
| Parametros activos | Aproximadamente 3B en el modelo objetivo (MoE); no disponible para el borrador |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0, Q4_K, Q4_K_M, Q8_0 (aplicados a `markov_w2.weight` y a las cabezas recortadas) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El borrador DSpark es un modelo auxiliar de 5 capas con `block_size=15` que propone hasta 5 tokens por paso para que el modelo objetivo los verifique en una sola pasada. Su estructura incluye una lookup de entrada Markov (`markov_w1.weight`), una proyeccion de salida Markov secuencial (`markov_w2.weight`, 248.144 filas) y una cabeza de confianza (`conf_proj*`). La version v2 mantiene `markov_w1.weight` y `conf_proj*` en F16 para preservar la calidad de las propuestas, mientras cuantiza `markov_w2.weight` a Q4_0, Q4_K o Q8_0 para reducir el ancho de banda de la GEMV Markov en cada paso de borrador.

El release incorpora ademas VocaTrim d2t, un mecanismo que recorta tanto `output.weight` como `markov_w2.weight` a cabezas reducidas de 65K, 98K o 131K tokens, conservando todos los tokens especiales de control, chat y vision/video. El barrido de `n_max` se amplio hacia el regimen rapido de verificacion MoE (3..9). No se dispone de informacion sobre el dataset de entrenamiento del borrador ni sobre el proceso de destilacion desde el modelo objetivo; el modelo base MiniCPM-V-4.7-35B-A3B es un MoE de 35B con unos 3B activos y capacidades multimodales.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Aceleracion de decodificacion especulativa del modelo objetivo `MiniCPM-V-4.7-35B-A3B` en `llama.cpp`.
- Compatibilidad con el modelo objetivo en cuantizaciones IQ4_XS, Q4_K_M y otras, con o sin `--mmproj`.
- Soporte de entradas de imagen y video cuando se carga el proyector multimodal `mmproj-model-f16.gguf` junto al modelo objetivo.
- Funcionamiento en modo greedy y en muestreo no greedy (T=1.0, top_p=0.95, top_k=20) con ganancias de throughput similares.
- Integracion sin parches en `llama-server` mediante `-md` y `--spec-type draft-dspark`.
- No es un modelo autonomo: no genera respuestas por si mismo, solo propone tokens para verificacion.

## Casos de uso

- Servicio de chat de baja latencia en una unica RTX 4090: cargando el borrador Q4_K_M_DS2 con VocaTrim d2t-98K junto al objetivo IQ4_XS, el servidor alcanza 376,84 tok/s en MT-Bench, un 1,604x sobre el objetivo plano, lo que reduce el tiempo de respuesta percibido en conversaciones multi-turno.
- Generacion de codigo en produccion: en la categoria coding el borrador logra 463,25 tok/s (1,980x) con longitud de aceptacion de 4,04 tokens, adecuado para asistentes de autocompletado o generacion de parches en pipelines de CI/CD.
- Extraccion estructurada de datos: la categoria extraction alcanza 522,68 tok/s (2,225x) con aceptacion de 4,67 tokens, util para pipelines de parsing de documentos y extraccion de campos.
- Razonamiento matematico asistido: la categoria math llega a 550,90 tok/s (2,340x) con aceptacion de 4,99 tokens, el mejor regimen del borrador, apropiado para tutores o verificadores de pasos.
- Despliegue multimodal en produccion: con `--mmproj mmproj-model-f16.gguf` el borrador acelera tambien consultas sobre imagen y video del modelo objetivo, manteniendo los tokens especiales de vision intactos tras el recorte VocaTrim.
- Evaluacion comparativa de motores de inferencia: el borrador sirve como referencia reproducible para medir el impacto de la decodificacion especulativa en `llama.cpp` sobre hardware consumer, con metricas de aceptacion y VRAM pico documentadas.
- Despliegue con presupuesto de VRAM ajustado: el borrador anade solo 1.476 MiB sobre el objetivo (18.338 MiB plano frente a 19.814 MiB con borrador y KV cache q8_0), lo que permite acelerar dentro de los 24 GB de una RTX 4090.

## Benchmarks y rendimiento

Resultados en MT-Bench (80 prompts, greedy, KV cache q8_0, RTX 4090, `llama.cpp` upstream):

| Brazo | tok/s ponderado | vs plano | vs mejor oficial | Long. aceptacion | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Objetivo plano | 234,88 | baseline | — | — | — |
| `ngram-mod` | 234,85 | 1,000x | — | — | — |
| DSpark F16 oficial | 318,85 | 1,357x | — | 3,27 | 20.176 |
| DSpark Q8_0 oficial | 339,28 | 1,444x | — | 3,27 | 19.820 |
| DSpark Q4_K_M oficial | 355,00 | 1,511x | — | 3,26 | 19.640 |
| DSpark Q4_0_DS2 (vocab completo) | 359,08 | 1,529x | 1,012x | 3,24 | 19.720 |
| DSpark Q4_K_M_DS2 (vocab completo) | 355,58 | 1,514x | 1,002x | 3,26 | 19.728 |
| DSpark Q4_0_DS2 + VocaTrim d2t-98K | 372,84 | 1,587x | 1,050x | 3,20 | 19.808 |
| **DSpark Q4_K_M_DS2 + VocaTrim d2t-98K** | **376,84** | **1,604x** | **1,062x** | **3,23** | **19.814** |
| DSpark Q8_0_DS2 + VocaTrim d2t-98K | 369,19 | 1,572x | 1,040x | 3,25 | 20.040 |

Desglose por categoria del brazo ganador:

| Categoria | tok/s ponderado | vs plano | Long. aceptacion |
|---|---:|---:|---:|
| coding | 463,25 | 1,980x | 4,04 |
| extraction | 522,68 | 2,225x | 4,67 |
| humanities | 305,70 | 1,304x | 2,58 |
| math | 550,90 | 2,340x | 4,99 |
| reasoning | 416,65 | 1,776x | 3,62 |
| roleplay | 279,67 | 1,188x | 2,34 |
| stem | 398,49 | 1,697x | 3,42 |
| writing | 275,18 | 1,167x | 2,29 |

En muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo plano 235,23 tok/s frente a 371,12 tok/s con el borrador ganador (1,578x, aceptacion 3,19). No se han publicado resultados de benchmarks de calidad tipo MMLU o HumanEval para el borrador en la informacion disponible.

## Requisitos de hardware

- VRAM pico con objetivo IQ4_XS, borrador ganador y KV cache q8_0: 19.814 MiB (objetivo solo: 18.338 MiB; sobrecoste del borrador: 1.476 MiB).
- GPU validada en las mediciones: una unica NVIDIA RTX 4090 (24 GB). Cabe en GPU consumer de 24 GB o superiores.
- GPU de centro de datos (A100, H100) son compatibles por VRAM pero no hay mediciones publicadas en la informacion disponible.
- Despliegue mediante `llama.cpp` upstream con soporte `qwen35moe` y `--spec-type draft-dspark`; el ejemplo oficial usa `llama-server` con `-md` para cargar el borrador y `--mmproj mmproj-model-f16.gguf` para imagen y video.
- Throughput medido: 376,84 tok/s en greedy y 371,12 tok/s en muestreo no greedy sobre RTX 4090. Latencia por token no se reporta de forma explicita.
- La cuantizacion Q4_K_M_DS2 con VocaTrim d2t-98K es la configuracion recomendada por el autor para el mejor equilibrio entre velocidad y VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (tok/s en RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev DSpark Q4_K_M_DS2 + d2t-98K | Borrador especulativo GGUF | 401M (borrador) | No disponible | 376,84 (1,604x sobre plano) | Apache 2.0 | Hugging Face, llama.cpp |
| openbmb DSpark Q4_K_M oficial | Borrador especulativo GGUF | No disponible | No disponible | 355,00 (1,511x) | Apache 2.0 | Hugging Face, llama.cpp |
| openbmb DSpark F16 oficial | Borrador especulativo GGUF | No disponible | No disponible | 318,85 (1,357x) | Apache 2.0 | Hugging Face, llama.cpp |
| `ngram-mod` (baseline de llama.cpp) | Borrador n-grama | No aplica | No aplica | 234,85 (1,000x) | Incluido en llama.cpp | llama.cpp |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `MiniCPM-V-4.7-35B-A3B` en GGUF y una version de `llama.cpp` con soporte `qwen35moe` y `--spec-type draft-dspark`; versiones sin ese soporte no lo cargaran.
- El recorte VocaTrim d2t reduce el vocabulario de las cabezas del borrador a 65K, 98K o 131K; el autor reporta que se preservan los tokens especiales de control, chat y vision/video, pero no hay evaluacion publicada de impacto en calidad fuera del conjunto MT-Bench.
- Las ganancias de throughput dependen de la categoria: en writing (1,167x) y roleplay (1,188x) el beneficio es mucho menor que en math (2,340x) o extraction (2,225x).
- Los datos de rendimiento provienen de un unico entorno (RTX 4090, llama.cpp upstream, KV cache q8_0) y de 80 prompts de MT-Bench; no hay mediciones en otras GPU ni en cargas de trabajo largas.
- Solo se declaran idiomas ingles y chino; el comportamiento en castellano no esta documentado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del borrador; al ser un modelo auxiliar, la calidad final de la respuesta depende del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y el proyector multimodal tienen sus propias condiciones que deben verificarse por separado.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del Hub; conviene comprobar la compatibilidad con la version de `llama.cpp` en uso antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Borrador oficial de referencia: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- GGUF oficial del borrador: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf
- GGUF del modelo objetivo: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-gguf
