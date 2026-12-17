# oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF

## Resumen

Qwen3.8-27B-DFlash2-RedHatAI-GGUF es un draft model cuantizado en GGUF construido por oneiron-dev a partir de `RedHatAI/Qwen3.8-27B-speculator.dflash2`, el cabezal especulativo oficial para el modelo objetivo `Qwen/Qwen3.8-27B`. No es un modelo generativo independiente: se carga junto al modelo objetivo en `llama.cpp` para acelerar la decodificación mediante decodificación especulativa de tipo draft-dflash2, con una ventana de atención deslizante acotada de 2048 tokens.

La relevancia de esta ficha está en el rendimiento medido: en una RTX 4090, con decodificación greedy y un prompt set de MT-Bench de 80 entradas, el draft v2 (`Q4_0-mix` con cabeza `d2t` de 98304 tokens en `Q4_0`) eleva el throughput de 50,56 tok/s (objetivo en solitario) a 156,80 tok/s, un factor de 3,101x, con un pico de VRAM de 19126 MiB. El repositorio pesa 6,0 GB y contiene dos variantes GGUF, ambas bajo licencia Apache 2.0 y con soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model especulativo (dflash2) con atención de ventana deslizante de 2048 tokens, derivado de `RedHatAI/Qwen3.8-27B-speculator.dflash2` |
| Parametros totales | 1.976.834.560 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (ventana deslizante del draft); la ventana efectiva la fija el modelo objetivo |
| Tipos de cuantizacion | `Q4_0-mix` (cuerpo con proyecciones selector y convolución causal en `Q8_0`) + cabeza `d2t` en `Q4_0`; variante alternativa en `Q4_K_M` de vocabulario completo |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un draft model para decodificación especulativa, no un transformer generativo completo. Su arquitectura interna emplea atención de ventana deslizante limitada a 2048 tokens, lo que reduce el coste por paso del borrador. La variante v2 introduce un cuerpo `Q4_0-mix` en el que las proyecciones del selector y de la convolución causal se mantienen en `Q8_0` para preservar precisión, mientras que el resto del cuerpo se cuantiza a `Q4_0`. La cabeza de borrador `d2t` está recortada a 98304 tokens y cuantizada en `Q4_0`; esta reducción de vocabulario es la innovación principal de la v2, ya que el modelo objetivo verifica cada paso y garantiza que la distribución de salida final sea exacta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El draft se apoya en el speculator `RedHatAI/Qwen3.8-27B-speculator.dflash2` y en el modelo objetivo `Qwen/Qwen3.8-27B`; los detalles de entrenamiento de ambos no están incluidos en la información proporcionada.

## Capacidades

- Aceleración de decodificación especulativa para `Qwen/Qwen3.8-27B` en `llama.cpp` mediante `--spec-type draft-dflash2`.
- Propuesta de borradores de hasta 7 tokens por paso (`--spec-draft-n-max 7`), verificados por el modelo objetivo.
- Soporte de muestreo greedy y de muestreo no greedy con `--spec-draft-sampling probabilistic` o `greedy`.
- Compatibilidad con caché KV cuantizada (`q8_0` en K y V) y con `--jinja` para plantillas de chat.
- No es un modelo de chat ni de generación autónoma: no tiene capacidades propias de razonamiento, código, visión, tool calling ni agentes. Todas esas capacidades las aporta el modelo objetivo.
- Multilingüe: no; el draft está etiquetado únicamente en inglés.

## Casos de uso

- Servidor de inferencia local en una RTX 4090: cargar el draft junto a `Qwen3.8-27B-UD-Q4_K_M.gguf` con `-md` para pasar de 50,56 a 156,80 tok/s en decodificación greedy de un solo usuario, con un pico de 19126 MiB de VRAM.
- Asistentes conversacionales de un solo usuario con latencia interactiva: el factor de 2,490x en humanidades y 2,533x en roleplay reduce el tiempo por respuesta en cargas de chat multi-turno donde el objetivo en solitario es demasiado lento.
- Extracción estructurada de información: es la categoría con mayor ganancia (4,134x, longitud de aceptación 5,78), adecuada para pipelines que extraen campos de documentos con prompts repetitivos.
- Generación de código asistida: 3,506x de aceleración con longitud de aceptación 4,87, útil en editores y herramientas de autocompletado que requieren baja latencia por token.
- Razonamiento matemático y STEM en local: 4,045x en matemáticas y 3,077x en STEM, para entornos sin GPU de datacenter donde el modelo objetivo en solitario no alcanza velocidad utilizable.
- Despliegue con VRAM ajustada: usar la variante `Q4_K_M` de vocabulario completo, que comparte el `lm_head` del objetivo y reduce el pico a 18616 MiB, para máquinas con menos de 19 GB libres.
- Evaluación comparativa de motores: banco de pruebas para medir el impacto de la cuantización del draft y de la reducción de vocabulario `d2t` sobre la longitud de aceptación en `llama.cpp`.

## Benchmarks y rendimiento

Mediciones en RTX 4090 con `llama.cpp` upstream, run `NE-327-qwen38-27b-redhatai-vocatrim-d2t-r2`, sobre `question.jsonl` (80 prompts de MT-Bench en 8 categorías equilibradas, decodificación greedy, usuario único, `--spec-draft-n-max 7`, caché KV `q8_0`):

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs v1 `Q4_K_M` | Live acc. len | ms / step | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 50,56 | baseline | — | — | 19,78 | — |
| Full-vocab `Q4_K_M` (v1) | 152,39 | 3,014x [2,866; 3,177] | baseline | 4,32 | 28,37 | 18616 |
| `Q4_0-mix` + `d2t-64K` `Q4_0` head | 153,12 | 3,028x [2,876; 3,198] | 1,005x | 4,19 | 27,35 | 18972 |
| `Q4_0-mix` + `d2t-98K` `Q4_0` head (v2) | 156,80 | 3,101x [2,950; 3,269] | 1,029x | 4,30 | 27,40 | 19126 |

Desglose por categoría de la variante v2:

| Category | vs Plain | Live acc. len | ms / step |
|---|---:|---:|---:|
| coding | 3,506x | 4,87 | 27,45 |
| extraction | 4,134x | 5,78 | 27,67 |
| humanities | 2,490x | 3,44 | 27,29 |
| math | 4,045x | 5,63 | 27,51 |
| reasoning | 3,323x | 4,61 | 27,44 |
| roleplay | 2,533x | 3,50 | 27,30 |
| stem | 3,077x | 4,26 | 27,37 |
| writing | 2,609x | 3,61 | 27,33 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo en solitario 50,62 tok/s; draft probabilístico 144,98 tok/s (2,864x, longitud de aceptación 3,97); draft greedy 141,01 tok/s (2,786x, longitud de aceptación 3,85). La dispersión A/A de las dos ejecuciones en frío del objetivo fue del 0,16%.

## Requisitos de hardware

- VRAM estimada: 19126 MiB de pico con la variante v2 (`d2t-98K`) y 18616 MiB con la variante `Q4_K_M` de vocabulario completo, en ambos casos junto a `Qwen3.8-27B-UD-Q4_K_M.gguf` con contexto de 4096 y caché KV `q8_0`.
- GPU recomendadas: RTX 4090 (24 GB) es la plataforma medida; cualquier GPU con al menos ~19,2 GB utilizables debería poder ejecutar la configuración, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 4090; no hay datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: `llama.cpp` upstream con `--spec-type draft-dflash2` (no requiere parches del motor ni cambios en el cliente). El ejemplo de la model card usa `llama-server` con `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Latencia y throughput: 27,40 ms por paso y 156,80 tok/s ponderados en el caso medido; en muestreo no greedy, 144,98 tok/s con draft probabilístico.
- Tamaño de ficheros: 1.504.736.160 bytes (v2 `d2t-98K`) y 1.172.501.312 bytes (v1 `Q4_K_M`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (RTX 4090) | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-RedHatAI v2 (`d2t-98K`) | Draft especulativo GGUF | 1.976.834.560 | Ventana deslizante 2048 | 156,80 tok/s (3,101x) | Apache 2.0 |
| Qwen3.8-27B-DFlash2-RedHatAI v1 (`Q4_K_M`) | Draft especulativo GGUF | no disponible | Ventana deslizante 2048 | 152,39 tok/s (3,014x) | Apache 2.0 |
| RedHatAI/Qwen3.8-27B-speculator.dflash2 | Speculator original (no GGUF) | no disponible | 2048 | no disponible | no disponible |
| Qwen/Qwen3.8-27B (objetivo en solitario, `UD-Q4_K_M`) | Modelo generativo | no disponible | no disponible | 50,56 tok/s | no disponible |

## Limitaciones y advertencias

- Cabeza `d2t` de vocabulario reducido: el draft solo propone tokens dentro de su tabla de 98304 entradas; los tokens raros fuera de la tabla caen a verificación del objetivo. La distribución de salida es exacta, pero la longitud de aceptación puede degradarse en dominios con vocabulario poco frecuente.
- Compromiso de memoria: la cabeza `Q4_0` embebida añade unos 510 MiB de VRAM frente al draft `Q4_K_M` que comparte `lm_head` con el objetivo (19126 MiB frente a 18616 MiB de pico). Con VRAM ajustada, usar la variante `Q4_K_M`.
- Concurrencia alta: bajo batching paralelo intenso, la decodificación batched sin especulación es más rápida que la especulativa; el modelo está optimizado para usuario único (`-np 1`).
- Muestreo no greedy: la aceleración baja de 3,101x a 2,864x (probabilístico) o 2,786x (greedy), con longitudes de aceptación de 3,97 y 3,85 frente a 4,30 en greedy puro.
- Dependencia de versión: requiere una versión de `llama.cpp` que soporte `--spec-type draft-dflash2`; no funciona en motores que no implementen ese tipo de especulación.
- Idioma: el draft está etiquetado solo en inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- No es un modelo autónomo: no debe desplegarse sin el modelo objetivo `Qwen/Qwen3.8-27B`; no genera texto por sí mismo de forma útil.
- Riesgo de alucinación: no aplica directamente al draft (la verificación es del objetivo), pero la calidad final del texto depende íntegramente del modelo objetivo.
- Sesgos: no hay información sobre sesgos en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo `Qwen/Qwen3.8-27B` y del speculator original antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Speculator original: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- GGUF del modelo objetivo usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
