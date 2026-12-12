# oneiron-dev/Qwen3.5-9B-DFlash2-GGUF

## Resumen

Qwen3.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa, publicado por oneiron-dev y diseñado específicamente para acelerar la inferencia de Qwen/Qwen3.5-9B en llama.cpp. No es un modelo conversacional autónomo: es un componente auxiliar que propone bloques de tokens candidatos que el modelo objetivo verifica en una sola pasada, reduciendo el coste por token generado. Empaqueta la técnica DFlash2 (block_size=16, 6 capas, 8 target taps, ventana deslizante de 4096) en formato GGUF y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha está en su rendimiento medido: sobre una RTX 4090 y con llama.cpp upstream, la variante Q4_K_M con VocaTrim d2t-131K alcanza 326,21 tok/s frente a los 140,89 tok/s del modelo objetivo sin borrador, un factor de 2,315x con intervalos de confianza bootstrap de [2,171, 2,473]. El pico de VRAM con el objetivo Q4_K_M, el borrador ganador y caché KV q8_0 a contexto 4096 es de 8306 MiB, es decir, 2728 MiB de sobrecoste sobre los 5578 MiB del objetivo solo.

El modelo se apoya en Qwen3.5-9B como objetivo y en z-lab/Qwen3.5-9B-DFlash como punto de partida (warm-start). Los pesos del borrador son ligeros (entre 867 MB y 1,57 GB por fichero) y se cargan junto al objetivo mediante el flag `-md` de llama.cpp, sin necesidad de parchear el motor ni modificar el cliente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2 para decodificación especulativa (6 capas, block_size=16, 8 target taps, ventana deslizante 4096, convoluciones causales agrupadas, selector de candidatos pairwise de bajo rango) |
| Parámetros totales | 2.007.623.168 (dato de safetensors del repo); el borrador en sí es un subconjunto ligero según fichero GGUF |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 4096 en el borrador; contexto de despliegue recomendado `-c 4096` |
| Tipos de cuantización | Q8_0, Q4_K_M, Q4_0-mix (cuerpo Q4_0 con codebooks y proyecciones a Q8_0), cabezas VocaTrim d2t de 98K, 131K y 163K tokens |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El borrador sigue la arquitectura DFlash2: un transformer ligero de 6 capas que genera propuestas en bloques de 16 tokens con 8 target taps y atención de ventana deslizante de 4096. Incorpora convoluciones causales agrupadas injertadas sobre el modelo base y un selector de candidatos pairwise de bajo rango atado (tied), lo que permite proponer varios tokens por paso y que el objetivo los valide en una única pasada. El entrenamiento parte de z-lab/Qwen3.5-9B-DFlash (warm-start) y se realiza con rollouts on-policy en BF16 completo sobre el modelo residente, con alineación causal estricta de contexto y destilación KL dispersa top-64.

Las variantes VocaTrim usan el recorte de vocabulario estándar de llama.cpp (`d2t`) para reducir el tamaño de la cabeza de salida: la de 131K tokens es la que mejores resultados obtiene en el benchmark publicado. Las variantes Q4_0-mix mantienen los codebooks del selector y las proyecciones de las convoluciones causales en Q8_0 mientras cuantizan el cuerpo del borrador a Q4_0, buscando el equilibrio entre tamaño y precisión de las propuestas.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa sobre Qwen3.5-9B en llama.cpp.
- Aceleración de decodificación en modo greedy y, con `--spec-draft-sampling probabilistic`, también con muestreo no greedy.
- Funcionamiento con vocabulario completo o con vocabulario recortado VocaTrim (98K, 131K, 163K tokens).
- Integración directa con llama-server mediante `-md` y `--spec-type draft-dflash2`, sin parches al motor.
- Soporte multi-turno y conversacional heredado del modelo objetivo (etiquetas `conversational` en los tags).
- Idiomas: inglés y japonés, según la model card.
- No es un modelo de razonamiento, código o visión por sí mismo: esas capacidades las aporta el objetivo Qwen3.5-9B, no el borrador.

## Casos de uso

- Servicio de chat de baja latencia en producción: desplegar Qwen3.5-9B-Q4_K_M con este borrador en llama-server reduce el tiempo por token a menos de la mitad en una RTX 4090 (326,21 tok/s frente a 140,89 tok/s), lo que se traduce en respuestas conversacionales más ágiles con el mismo hardware.
- Extracción de datos estructurados: la categoría `extraction` es la que más se beneficia después de matemáticas, con 386,48 tok/s y 2,743x sobre el objetivo solo; útil para pipelines que convierten texto libre en JSON o campos tabulares.
- Generación de código asistida: en la categoría `coding` el borrador logra 312,96 tok/s (2,220x) con longitud de aceptación 4,03, adecuado para autocompletado en IDE o generación de parches en CI/CD.
- Razonamiento matemático y STEM: las categorías `math` (490,57 tok/s, 3,484x) y `reasoning` (349,60 tok/s, 2,480x) muestran que el borrador es especialmente eficaz cuando el objetivo produce secuencias predecibles, como cadenas de cálculo.
- Redacción y roleplay: `writing` (347,27 tok/s, 2,467x) y `roleplay` (286,60 tok/s, 2,033x) permiten mantener sesiones largas con contexto de 4096 tokens sin degradar la experiencia.
- Evaluación comparativa de motores de inferencia: al ser un borrador Apache 2.0 con benchmark reproducible (run NE-341-qwen35-9b-v4-colab-eval-r1), sirve como referencia para medir el impacto de la decodificación especulativa en distintos despliegues.
- Despliegue en estaciones de trabajo con GPU consumer: el pico de 8306 MiB con objetivo Q4_K_M, borrador y KV q8_0 cabe en una RTX 4090 de 24 GB, dejando margen para otros procesos.

## Benchmarks y rendimiento

Resultados del benchmark retenido publicado por el autor (RTX 4090, llama.cpp upstream, `question.jsonl` con 80 prompts MT-Bench, decodificación greedy, `-c 4096`, caché KV q8_0, `--spec-draft-n-max 12`):

| Brazo | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | vs DFlash v1 | Longitud de aceptación | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones en frío) | 140,89 | baseline | — | — | — | — |
| ngram-mod | 141,29 | 1,003x | baseline | — | — | — |
| Anbeeld DFlash v1 Q4_K_M | 321,90 | 2,285x | — | baseline | 4,33 | — |
| DFlash2 Q8_0 (vocab completo) | 305,70 | 2,170x [2,035, 2,321] | 2,164x | 0,950x | 4,30 | 8436 |
| DFlash2 Q4_K_M (vocab completo) | 317,10 | 2,251x [2,109, 2,406] | 2,244x | 0,985x | 4,28 | 7762 |
| DFlash2 Q4_0-mix VocaTrim d2t-131K | 320,08 | 2,272x [2,133, 2,426] | 2,265x | 0,994x | 4,18 | 8364 |
| DFlash2 Q4_K_M VocaTrim d2t-131K | 326,21 | 2,315x [2,171, 2,473] | 2,309x | 1,013x | 4,21 | 8306 |
| DFlash2 Q8_0 VocaTrim d2t-98K | 315,88 | 2,242x [2,105, 2,395] | 2,236x | 0,981x | 4,23 | 8844 |
| DFlash2 Q8_0 VocaTrim d2t-131K | 314,06 | 2,229x [2,092, 2,381] | 2,223x | 0,976x | 4,24 | 8980 |
| DFlash2 Q8_0 VocaTrim d2t-163K | 313,18 | 2,223x [2,084, 2,377] | 2,216x | 0,973x | 4,26 | 9118 |

Desglose por categoría para DFlash2 Q4_K_M VocaTrim d2t-131K:

| Categoría | tok/s ponderados | vs Plain | Longitud de aceptación |
|---|---:|---:|---:|
| coding | 312,96 | 2,220x | 4,03 |
| extraction | 386,48 | 2,743x | 5,05 |
| humanities | 256,69 | 1,822x | 3,28 |
| math | 490,57 | 3,484x | 6,52 |
| reasoning | 349,60 | 2,480x | 4,52 |
| roleplay | 286,60 | 2,033x | 3,67 |
| stem | 283,88 | 2,015x | 3,64 |
| writing | 347,27 | 2,467x | 4,49 |

## Requisitos de hardware

- VRAM estimada: el pico medido con objetivo Qwen3.5-9B-Q4_K_M, borrador ganador y caché KV q8_0 a `-c 4096` es de 8306 MiB; el objetivo solo consume 5578 MiB, por lo que el sobrecoste del borrador es de 2728 MiB.
- GPU recomendadas: RTX 4090 (medida de referencia del autor); por rango de VRAM, cualquier GPU con al menos 12 GB puede alojar el conjunto con contexto reducido, y GPU de datacenter (A100, H100) quedan sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en RTX 4090 y en tarjetas con 12-16 GB ajustando contexto y cuantización del objetivo; no se han publicado medidas para GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (llama-server) versión b12377 o superior, con `--spec-type draft-dflash2`; no se mencionan otros motores compatibles (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: 326,21 tok/s ponderados en el escenario de benchmark; 490,57 tok/s en matemáticas y 256,69 tok/s en humanidades como extremos por categoría. No se publican latencias de primer token.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | tok/s (RTX 4090) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| DFlash2 Q4_K_M VocaTrim d2t-131K (este) | Draft DFlash2 | 2,0 B (repo) | 4096 (ventana) | 326,21 | Apache 2.0 | Hugging Face |
| Anbeeld DFlash v1 Q4_K_M | Draft DFlash v1 | no disponible | no disponible | 321,90 | no disponible en la información | Hugging Face |
| ngram-mod | Draft n-gram | no aplica | no aplica | 141,29 | no disponible en la información | llama.cpp |
| Objetivo solo (Qwen3.5-9B Q4_K_M) | Modelo completo | 9 B (nominal) | no disponible | 140,89 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen3.5-9B como objetivo y llama.cpp b12377 o superior con `--spec-type draft-dflash2`; no funciona en motores que no implementen DFlash2.
- El rendimiento depende de la tasa de aceptación del objetivo; en categorías con baja predictibilidad (humanidades, 1,822x) la ganancia es notablemente menor que en matemáticas (3,484x).
- El benchmark se limita a 80 prompts MT-Bench, un solo usuario, greedy y contexto 4096; no hay datos publicados para cargas concurrentes, contextos largos ni muestreo no greedy más allá de la mención de `--spec-draft-sampling probabilistic`.
- La ventana deslizante del borrador es de 4096 tokens; usarlo con contextos mayores puede degradar la tasa de aceptación, aunque no se han publicado medidas al respecto.
- Idiomas declarados: inglés y japonés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: el borrador no genera contenido final, pero las propuestas rechazadas por el objetivo no deberían filtrarse; el autor reporta 0 divergencias por encima de 0,50 de margen logit en 80 prompts, dato que no cubre todos los dominios.
- Licencia Apache 2.0 permite uso comercial, pero las licencias del objetivo (Qwen/Qwen3.5-9B) y del modelo de partida (z-lab/Qwen3.5-9B-DFlash) deben verificarse por separado.
- El repositorio tiene 0 likes y 1816 descargas en el momento de la consulta; es un artefacto reciente (creado el 2026-12-09) sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida (warm-start): https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- GGUF del objetivo usado en el benchmark: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp (requiere b12377 o superior): no se proporciona URL en la información disponible.
