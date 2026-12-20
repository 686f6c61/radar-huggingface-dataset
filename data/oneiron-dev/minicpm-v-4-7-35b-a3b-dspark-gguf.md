# oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-DSpark-GGUF es un modelo borrador (draft model) cuantizado en formato GGUF, publicado por oneiron-dev, diseñado para acelerar la inferencia del modelo objetivo `openbmb/MiniCPM-V-4.7-35B-A3B` mediante decodificación especulativa (speculative decoding) en `llama.cpp`. No es un modelo generativo completo por sí mismo: es un drafter de 5 capas con `block_size=15` que propone tokens que el modelo objetivo verifica en una sola pasada, reduciendo la latencia de generación sin cambiar la distribución de salida.

La versión v2 introduce dos optimizaciones sobre el drafter oficial de openbmb: la cuantización de la proyección Markov de salida (`markov_w2.weight`, 248.144 filas) a `Q4_0`/`Q4_K`/`Q8_0` manteniendo en `F16` la entrada `markov_w1.weight` y la cabeza de confianza, y cabezas reducidas VocaTrim `d2t` (65K/98K/131K) que recortan `output.weight` y `markov_w2.weight` preservando los tokens especiales de control, chat y visión/vídeo. Según los datos del autor, la variante `Q4_K_M_DS2 + VocaTrim d2t-98K Q4_0` alcanza 376,84 tok/s en RTX 4090 sobre MT-Bench, un 1,604x respecto al objetivo sin drafter y un 1,062x respecto al DSpark oficial `Q4_K_M` de openbmb.

Su relevancia actual radica en que permite acelerar un MoE de ~35B parámetros totales con ~3B activos en hardware de consumo (una única RTX 4090) sin parches de motor ni cambios en el cliente, usando únicamente los flags `-md` y `--spec-type draft-dspark` de `llama.cpp` upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DSpark para decodificacion especulativa (5 capas, `block_size=15`), con proyeccion Markov secuencial y cabeza de confianza; el modelo objetivo es un MoE MiniCPM-V-4.7-35B-A3B |
| Parametros totales | 401.228.545 (metadatos del Hub para los pesos del drafter) |
| Parametros activos | No disponible (el drafter no es MoE; el objetivo asociado es A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_0`, `Q4_K`/`Q4_K_M`, `Q8_0` (para `markov_w2.weight` y pesos del drafter); `F16` para `markov_w1.weight` y `conf_proj*`; variantes con VocaTrim `d2t` de 65K, 98K y 131K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de tipo DSpark, derivado directamente de `openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf` (a su vez derivado de `openbmb/MiniCPM-V-4.7-35B-A3B-DSpark` en `F16`). Consta de 5 capas y opera con `block_size=15`, proponiendo bloques de tokens que el modelo objetivo `MiniCPM-V-4.7-35B-A3B` (un MoE de ~35B totales y ~3B activos) verifica en una única pasada de forward. La arquitectura incluye una proyección Markov secuencial (`markov_w1.weight` de entrada y `markov_w2.weight` de salida, esta última con 248.144 filas) y una cabeza de confianza (`conf_proj*`) que estima la probabilidad de aceptación de cada token propuesto.

Los cambios de la versión v2 respecto al drafter oficial son tres: (1) cuantización de `markov_w2.weight` a `Q4_0`/`Q4_K`/`Q8_0` para reducir el ancho de banda de la GEMV Markov en cada paso de draft, manteniendo `markov_w1.weight` y `conf_proj*` en `F16`; (2) ampliación del barrido de `n_max` en desarrollo hacia el régimen rápido de verificación MoE (`3..9`), fijándose `--spec-draft-n-max 5 --spec-draft-p-min 0`; y (3) cabezas reducidas VocaTrim `d2t` (65K/98K/131K) que recortan tanto `output.weight` como `markov_w2.weight` conservando todos los tokens especiales de control, chat y visión/vídeo. No se dispone de información sobre el dataset de entrenamiento del drafter ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre el objetivo `MiniCPM-V-4.7-35B-A3B` en `llama.cpp`.
- Verificación en una sola pasada contra el vocabulario completo de 248.144 tokens del modelo objetivo.
- Soporte de modo no-greedy: validado con `T=1.0`, `top_p=0.95`, `top_k=20` (371,12 tok/s, 1,578x, longitud de aceptación 3,19).
- Compatibilidad con entradas de imagen y vídeo del objetivo mediante `--mmproj mmproj-model-f16.gguf` (el drafter en sí es de texto).
- Integración directa con `llama-server` y `llama.cpp` upstream con soporte de `qwen35moe` y `--spec-type draft-dspark`, sin parches de motor ni cambios en el cliente.
- Idiomas: inglés y chino (heredados del objetivo).
- No es un modelo conversacional autónomo: no genera respuestas finales por sí mismo, solo propuestas que el objetivo acepta o rechaza.

## Casos de uso

- Aceleración de inferencia local en una RTX 4090: cargar el drafter junto a `MiniCPM-V-4_7-35B-A3B-IQ4_XS.gguf` con `-md` y `--spec-type draft-dspark` para pasar de 234,88 a 376,84 tok/s en MT-Bench, con un sobrecoste de VRAM de 1.476 MiB (18.338 MiB en solitario frente a 19.814 MiB con drafter y KV cache `q8_0`).
- Servicio de chat multi-turno con `llama-server`: el drafter reduce la latencia por token en producción sin modificar el cliente ni el prompt, manteniendo la distribución de salida del objetivo.
- Generación de código en pipelines de CI/CD: en la categoría `coding` el drafter alcanza 463,25 tok/s (1,980x) con longitud de aceptación de 4,04, adecuado para tareas de autocompletado y generación de parches.
- Extracción estructurada de datos: la categoría `extraction` logra 522,68 tok/s (2,225x) con aceptación de 4,67, útil para parseo de documentos y salidas JSON.
- Razonamiento matemático y STEM: `math` alcanza 550,90 tok/s (2,340x) y `stem` 398,49 tok/s (1,697x), apropiado para asistentes técnicos con verificación paso a paso.
- Despliegue con entradas multimodales: añadiendo `--mmproj mmproj-model-f16.gguf` el objetivo procesa imagen y vídeo mientras el drafter acelera la parte textual de la respuesta.
- Evaluación comparativa de motores de inferencia: el repositorio incluye un banco reproducible (`NE-471-minicpmv47-35b-a3b-dspark-v2-eval-r1`) con orden A/B/B/A y dos líneas base en frío (dispersión A/A del 0,54%), útil para validar configuraciones de speculative decoding.

## Benchmarks y rendimiento

Datos del autor en RTX 4090 con `llama.cpp` upstream, `question.jsonl` (80 prompts de MT-Bench, greedy, usuario único, KV cache `q8_0`, objetivo root non-thinking):

| Arm | Weighted tok/s | vs Plain | vs Best Official | Live acc. len | Peak VRAM (MiB) | Draft-spec. div |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 234,88 | baseline | — | — | — | — |
| `ngram-mod` | 234,85 | 1,000x | — | — | — | — |
| Official DSpark `F16` (openbmb) | 318,85 | 1,357x | — | 3,27 | 20.176 | — |
| Official DSpark `Q8_0` (openbmb) | 339,28 | 1,444x | — | 3,27 | 19.820 | — |
| Official DSpark `Q4_K_M` (openbmb) | 355,00 | 1,511x | — | 3,26 | 19.640 | — |
| DSpark Q4_0_DS2 (vocab completo) | 359,08 | 1,529x [1,431; 1,637] | 1,012x | 3,24 | 19.720 | 0 |
| DSpark Q4_K_M_DS2 (vocab completo) | 355,58 | 1,514x [1,417; 1,621] | 1,002x | 3,26 | 19.728 | 0 |
| DSpark Q4_0_MW2Q8 (vocab completo) | 357,66 | 1,523x [1,426; 1,629] | 1,008x | 3,24 | 19.752 | 0 |
| DSpark Q4_0_DS2 + VocaTrim d2t-65K Q4_0 | 369,20 | 1,572x [1,473; 1,678] | 1,040x | 3,13 | 19.766 | 0 |
| DSpark Q4_0_DS2 + VocaTrim d2t-98K Q4_0 | 372,84 | 1,587x [1,486; 1,698] | 1,050x | 3,20 | 19.808 | 0 |
| DSpark Q4_0_DS2 + VocaTrim d2t-131K Q4_0 | 371,63 | 1,582x [1,481; 1,693] | 1,047x | 3,20 | 19.848 | 0 |
| **DSpark Q4_K_M_DS2 + VocaTrim d2t-98K Q4_0** | **376,84** | **1,604x [1,502; 1,716]** | **1,062x** | **3,23** | **19.814** | **0** |
| DSpark Q4_0_MW2Q8 + VocaTrim d2t-98K Q4_0 | 374,07 | 1,593x [1,491; 1,703] | 1,054x | 3,20 | 19.820 | 0 |
| DSpark Q8_0_DS2 + VocaTrim d2t-98K Q8_0 | 369,19 | 1,572x [1,473; 1,679] | 1,040x | 3,25 | 20.040 | 0 |

Desglose por categoría de la variante ganadora (`Q4_K_M_DS2 + VocaTrim d2t-98K Q4_0`):

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 463,25 | 1,980x | 4,04 |
| extraction | 522,68 | 2,225x | 4,67 |
| humanities | 305,70 | 1,304x | 2,58 |
| math | 550,90 | 2,340x | 4,99 |
| reasoning | 416,65 | 1,776x | 3,62 |
| roleplay | 279,67 | 1,188x | 2,34 |
| stem | 398,49 | 1,697x | 3,42 |
| writing | 275,18 | 1,167x | 2,29 |

Muestreo no-greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo plano 235,23 tok/s; drafter ganador 371,12 tok/s (1,578x, aceptación 3,19). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, solo métricas de velocidad.

## Requisitos de hardware

- VRAM estimada: el drafter añade 1.476 MiB sobre el objetivo (`MiniCPM-V-4_7-35B-A3B-IQ4_XS` en solitario: 18.338 MiB; con drafter ganador y KV cache `q8_0`: 19.814 MiB).
- GPU recomendada: RTX 4090 (24 GB) es la plataforma medida y validada por el autor; no se han publicado mediciones en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en una RTX 4090 con el objetivo en `IQ4_XS`; el margen de VRAM es estrecho (≈19,8 GB de 24 GB con KV `q8_0`).
- Despliegue: `llama.cpp` upstream con soporte de `qwen35moe` y `--spec-type draft-dspark`; flags `-md` para el drafter y `--mmproj mmproj-model-f16.gguf` para imagen/vídeo. No se indica compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 376,84 tok/s (greedy, MT-Bench 80) y 371,12 tok/s (no-greedy) en RTX 4090; objetivo plano 234,88 tok/s; aceptación media 3,23 tokens por paso.
- Configuración del draft: `--spec-draft-n-max 5 --spec-draft-p-min 0`, seleccionada sobre un conjunto de desarrollo sintético de 8 prompts disjunto de `question.jsonl`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (RTX 4090, MT-Bench 80) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev DSpark v2 Q4_K_M_DS2 + d2t-98K | Draft DSpark GGUF | 401,2 M (drafter) | No disponible | 376,84 tok/s (1,604x vs plain) | apache-2.0 | Hugging Face |
| openbmb DSpark `Q4_K_M` | Draft DSpark GGUF oficial | No disponible | No disponible | 355,00 tok/s (1,511x) | apache-2.0 | Hugging Face |
| openbmb DSpark `F16` | Draft DSpark GGUF oficial | No disponible | No disponible | 318,85 tok/s (1,357x) | apache-2.0 | Hugging Face |
| `ngram-mod` (llama.cpp) | Draft basado en n-gramas | — | — | 234,85 tok/s (1,000x) | — | Integrado en llama.cpp |

El drafter v2 supera al oficial `Q4_K_M` en un 1,062x y al `F16` en un 1,182x, con un sobrecoste de VRAM ligeramente superior (19.814 MiB frente a 19.640 MiB del oficial `Q4_K_M`) y cero divergencias greedy específicas del draft.

## Limitaciones y advertencias

- No es un modelo autónomo: solo propone tokens; la calidad final depende íntegramente del objetivo `openbmb/MiniCPM-V-4.7-35B-A3B`.
- Requiere `llama.cpp` upstream con soporte de `qwen35moe` y `--spec-type draft-dspark`; versiones antiguas o forks sin ese soporte no cargarán el drafter.
- El margen de VRAM en RTX 4090 con objetivo `IQ4_XS` y KV `q8_0` es de aproximadamente 4 GB; aumentar el contexto o usar cuantizaciones mayores del objetivo puede provocar OOM.
- Las cabezas VocaTrim `d2t` recortan el vocabulario de salida del drafter (65K/98K/131K); el autor indica que preservan tokens especiales, pero no se detalla el impacto en dominios con vocabulario técnico muy específico.
- Los benchmarks publicados son exclusivamente de velocidad; no hay evaluación de calidad, sesgos ni alucinación del drafter (por diseño, la verificación contra el objetivo debería preservar la distribución, pero no se aportan métricas de divergencia más allá de las greedy).
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está medido.
- La licencia apache-2.0 permite uso comercial, pero el modelo base `openbmb/MiniCPM-V-4.7-35B-A3B` tiene su propia licencia que debe verificarse por separado.
- Los datos de rendimiento provienen de un único entorno (RTX 4090, `llama.cpp` upstream, KV `q8_0`) y de un conjunto de 80 prompts; la generalización a otras GPU, contextos largos o cargas multimodales no está validada en la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Drafter oficial GGUF: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf
- Drafter oficial (repo fuente): https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark
- Repositorio de `llama.cpp`: no se proporciona URL en la información disponible.
