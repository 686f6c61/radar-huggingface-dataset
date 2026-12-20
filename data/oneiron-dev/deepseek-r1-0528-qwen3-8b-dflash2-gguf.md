# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF

## Resumen

DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF es un modelo borrador (draft model) de decodificación especulativa en formato GGUF, publicado por oneiron-dev, diseñado específicamente para acelerar la inferencia de `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` en `llama.cpp`. No es un modelo de chat independiente: es un drafter de 5 capas que propone secuencias de tokens que el modelo objetivo (un Qwen3-8B destilado con trazas de razonamiento de DeepSeek-R1) verifica en paralelo, reduciendo el coste por token generado.

La arquitectura DFlash2 utiliza bloques de 16 tokens (`block_size=16`), cinco taps del modelo objetivo en las capas `[1, 9, 17, 25, 33]` y un token de máscara con id `151655`. Se entrenó partiendo de `arbora-anon/arbora-qwen3-8b-dflash2-drafter` (Apache-2.0) y se adaptó en BF16 completo sobre trayectorias on-policy del modelo objetivo, incluidas las trazas de razonamiento con etiquetas think, mediante un selector de candidatos residual tied-delta y destilación KL dispersa top-64.

Su relevancia práctica es inmediata: según la model card, en una RTX 4090 con el objetivo en Q4_K_M y caché KV `q8_0` a `-c 4096`, el par alcanza 276,98 tok/s frente a 156,25 tok/s del objetivo solo (1,773x), con un pico de VRAM de 6986 MiB (1628 MiB de sobrecoste del drafter). Se distribuye bajo licencia Apache-2.0 y requiere `llama.cpp` b12377 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter (5 capas, `block_size=16`, 5 target taps `[1, 9, 17, 25, 33]`, `mask_token_id=151655`) |
| Parametros totales | 1.572.324.608 (pesos del drafter, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma aislada; evaluado con `-c 4096` junto al objetivo |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2; variantes VocaTrim d2t-65K, d2t-98K, d2t-114K y d2t-131K |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa de tipo DFlash2 con 5 capas, pensado para ejecutarse junto al objetivo `DeepSeek-R1-0528-Qwen3-8B` dentro de `llama.cpp` con `--spec-type draft-dflash2`. Propone bloques de hasta 16 tokens (`--spec-draft-n-max 15` en la evaluación) que el modelo objetivo valida en una sola pasada. Incorpora cinco taps de las capas 1, 9, 17, 25 y 33 del objetivo, un token de máscara con id 151655 y un selector de candidatos residual tied-delta.

El entrenamiento partió de `arbora-anon/arbora-qwen3-8b-dflash2-drafter` (Apache-2.0) y se adaptó en BF16 completo sobre trayectorias on-policy del modelo objetivo, incluyendo trazas de razonamiento con etiquetas think. La destilación utiliza KL dispersa top-64. Las variantes VocaTrim (d2t-65K, d2t-98K, d2t-114K, d2t-131K) recortan el vocabulario del drafter para reducir el coste de la cabeza de salida; la variante d2t-98K es la que obtiene el mejor rendimiento medido.

## Capacidades

- Decodificación especulativa para el objetivo `DeepSeek-R1-0528-Qwen3-8B` en `llama.cpp` (requiere b12377 o superior).
- Aceleración de generación de texto en modo greedy y en muestreo no greedy (`--spec-draft-sampling probabilistic` con `T=0.6`, `top_p=0.95`).
- Soporte de razonamiento del objetivo: el drafter se adaptó sobre trazas con etiquetas think, por lo que acompaña la generación de cadenas de razonamiento.
- Integración con `llama-server` mediante `-md` y `--spec-type draft-dflash2`, sin parches al motor ni cambios en el cliente.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multilingüe limitada: el modelo declara únicamente `en`.
- No es un modelo de propósito general: no debe usarse como modelo de chat autónomo.

## Casos de uso

- Servicio de chat con DeepSeek-R1-0528-Qwen3-8B en producción: desplegar el par objetivo + drafter en `llama-server` con `-md` y `--spec-type draft-dflash2` para reducir la latencia por token en un factor de 1,7x a 3x según la categoría, manteniendo la calidad del objetivo.
- Razonamiento matemático de baja latencia: en la categoría `math` la model card reporta 480,82 tok/s (3,083x frente a plain) con longitud de aceptación 5,45, lo que hace viable la generación de cadenas de razonamiento largas en tiempo interactivo.
- Extracción estructurada de datos: en `extraction` se miden 353,70 tok/s (2,269x) y aceptación 3,99, adecuado para pipelines de extracción de campos sobre documentos con salida JSON.
- Asistencia de código en IDE o CLI: en `coding` se obtienen 330,22 tok/s (2,112x) con aceptación 3,69; útil para autocompletado y generación de parches con el objetivo en Q4_K_M.
- Evaluación de agentes multi-paso: la categoría `reasoning` alcanza 303,46 tok/s (1,942x) con aceptación 3,39, suficiente para bucles de tool calling donde cada paso requiere una generación corta.
- Despliegue en una única GPU de consumo: el par completo cabe en 6986 MiB de VRAM con `-c 4096` y caché KV `q8_0` en una RTX 4090, lo que permite servir el objetivo en una estación de trabajo sin GPU de datacenter.
- Benchmarking y ajuste de parámetros de decodificación especulativa: el repositorio publica resultados por categoría y por cuantización, útil para calibrar `--spec-draft-n-max` y `--spec-draft-p-min` en un entorno propio.

## Benchmarks y rendimiento

Evaluación held-out en RTX 4090 con `llama.cpp` upstream, run `NE-475-ds-r1-8b-v2-colab-eval-r3`, sobre `question.jsonl` (80 prompts MT-Bench sin tocar, 8 categorías balanceadas, decodificación greedy, un usuario, `-c 4096`, caché KV `q8_0`). Orden simétrico `A/B/B/A` por categoría; dispersión entre dos baselines en frío: 0,16%.

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs `ngram-mod` | Live acc. len | Large-margin div |
|---|---:|---:|---:|---:|---:|
| Plain target (dos runs en frío) | 156,25 | baseline | — | — | — |
| `ngram-mod` | 156,73 | 1,003x | baseline | — | — |
| 5L DFlash2 Q8_0 (152K full) | 265,49 | 1,699x [1,593; 1,822] | 1,694x | 3,13 | 0 |
| 5L DFlash2 Q4_K_M (152K full) | 274,36 | 1,756x [1,646; 1,883] | 1,750x | 3,11 | 0 |
| 5L DFlash2 Q4_0-mix (152K full, Q8_0 selector+conv) | 272,21 | 1,742x [1,634; 1,866] | 1,737x | 3,12 | 0 |
| 5L DFlash2 Q4_0_D2 (152K full, F16 selector+conv) | 271,54 | 1,738x [1,629; 1,863] | 1,732x | 3,12 | 0 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-65K Q4_0 | 274,00 | 1,754x [1,644; 1,880] | 1,748x | 3,02 | 0 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-98K Q4_0 | 276,98 | 1,773x [1,661; 1,902] | 1,767x | 3,08 | 0 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-114K Q4_0 | 276,35 | 1,769x [1,658; 1,897] | 1,763x | 3,09 | 0 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-131K Q4_0 | 275,19 | 1,761x [1,651; 1,889] | 1,756x | 3,09 | 0 |
| 5L DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 275,74 | 1,765x [1,653; 1,894] | 1,759x | 3,08 | 0 |

Desglose por categoría para `5L DFlash2 Q4_0-mix + VocaTrim d2t-98K Q4_0`:

| Category | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 330,22 | 2,112x | 3,69 |
| extraction | 353,70 | 2,269x | 3,99 |
| humanities | 226,22 | 1,445x | 2,50 |
| math | 480,82 | 3,083x | 5,45 |
| reasoning | 303,46 | 1,942x | 3,39 |
| roleplay | 224,21 | 1,437x | 2,48 |
| stem | 263,17 | 1,681x | 2,93 |
| writing | 201,11 | 1,286x | 2,22 |

Comprobación de servicio no greedy (`T=0.6`, `top_p=0.95`, 16 prompts):

| Configuración | tok/s | vs Plain | acc. len |
|---|---:|---:|---:|
| Plain target | 156,00 | baseline | — |
| Draft ganador (muestreo greedy del draft) | 269,99 | 1,731x | 3,02 |
| Draft ganador (`--spec-draft-sampling probabilistic`) | 281,63 | 1,805x | 3,15 |

## Requisitos de hardware

- VRAM estimada: 6986 MiB de pico con el objetivo `DeepSeek-R1-0528-Qwen3-8B-Q4_K_M`, el drafter ganador y caché KV `q8_0` a `-c 4096`. El objetivo solo consume 5358 MiB; el sobrecoste del drafter es de 1628 MiB.
- GPU recomendadas: RTX 4090 (configuración medida). No se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, la configuración de referencia cabe en una RTX 4090 con 24 GB de VRAM.
- Opciones de despliegue: `llama.cpp` b12377 o superior, mediante `llama-server` con `-md` y `--spec-type draft-dflash2`; compatible con `-ngl 99 -ngld 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`. No se documentan opciones para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 276,98 tok/s con decodificación greedy (1,773x sobre el objetivo solo) y 281,63 tok/s con muestreo probabilístico del draft (1,805x) en la configuración de referencia.
- Tamaño de los ficheros: el GGUF d2t-98K ocupa 952.231.072 bytes; el d2t-131K, 1.027.990.688 bytes; el d2t-114K, 990.110.880 bytes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF (este) | Drafter especulativo DFlash2 (5 capas) | 1.572.324.608 | no disponible | 276,98 tok/s (1,773x) en RTX 4090 | apache-2.0 | GGUF en Hugging Face |
| `ngram-mod` (línea base de `llama.cpp`) | Decodificación especulativa por n-gramas | no aplica | no disponible | 156,73 tok/s (1,003x) | incluida en `llama.cpp` | integrada en `llama.cpp` |
| `arbora-anon/arbora-qwen3-8b-dflash2-drafter` | Drafter DFlash2 base | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` | Modelo objetivo (sin drafter) | no disponible en la información proporcionada | no disponible | 156,25 tok/s (baseline) | no disponible en la información proporcionada | Hugging Face |

La comparativa con otros drafters de la misma categoría (por ejemplo, drafters tipo EAGLE o MTP para Qwen3-8B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter, no un modelo de chat: no debe servirse como modelo principal ni usarse sin el objetivo `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` emparejado.
- Requiere `llama.cpp` b12377 o superior; versiones anteriores no reconocen `--spec-type draft-dflash2`.
- Idioma declarado únicamente `en`: no hay evidencia de comportamiento en otros idiomas.
- Los resultados de rendimiento se han medido exclusivamente en RTX 4090 con el objetivo en Q4_K_M, `-c 4096` y caché KV `q8_0`; el factor de aceleración en otras GPU, cuantizaciones o longitudes de contexto no está documentado.
- El rendimiento depende de la categoría: en `writing` la aceleración cae a 1,286x y en `roleplay` a 1,437x, frente a 3,083x en `math`.
- No se han publicado mediciones de divergencias de calidad más allá del indicador `Large-margin div = 0` en la evaluación greedy; el impacto en tareas sensibles a la fidelidad del muestreo no está cuantificado fuera de ese conjunto.
- La licencia Apache-2.0 del drafter no cubre automáticamente el modelo objetivo; deben revisarse por separado los términos de `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`.
- El repositorio ocupa 13,9 GB por incluir múltiples variantes de cuantización; conviene descargar solo el fichero GGUF necesario.
- No se documentan sesgos específicos del drafter en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF
- Modelo base (objetivo): https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Drafter de partida: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- GGUF del objetivo en Q4_K_M (referencia usada en la evaluación): https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF
