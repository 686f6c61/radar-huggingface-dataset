# oneiron-dev/Qwen3-1.7B-DFlash2-GGUF

## Resumen

Qwen3-1.7B-DFlash2-GGUF es una coleccion de builds GGUF del modelo borrador (draft model) `rasyosef/Qwen3-1.7B-DFlash2`, disenado para decodificacion especulativa sobre el modelo objetivo `Qwen/Qwen3-1.7B` en `llama.cpp` upstream. Lo publica el usuario `oneiron-dev` bajo licencia Apache 2.0 y esta pensado exclusivamente para acelerar la inferencia del modelo objetivo, no para usarse como modelo de generacion autonomo.

La release v2 introduce un cabezal de borrador `d2t` recortado a 65.536 tokens cuantizado en `Q4_0`, lo que reduce el tamano del fichero a unos 297 MB (frente a los 330 MB de la variante `Q8_0` de vocabulario completo) y mejora el throughput de decodificacion en un 3,6 % adicional respecto a la v1. Segun las mediciones del autor en una RTX 4090 con `llama.cpp`, el borrador `Q4_0-mix` con cabezal `d2t-64K` alcanza 667,61 tok/s frente a los 434,11 tok/s del modelo objetivo en solitario (1,538x), con un pico de VRAM de 2.648 MiB.

Su relevancia actual radica en que permite acelerar modelos pequenos ya rapidos (Qwen3-1.7B decodifica a 434 tok/s en una 4090) sin parches al motor ni cambios en el cliente: basta cargar el fichero con `-md` y `--spec-type draft-dflash2`. El modelo base tiene 304.894.976 parametros en los metadatos del Hub y el repo ocupa 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador de decodificacion especulativa sobre Qwen3-1.7B) |
| Parametros totales | 304.894.976 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | `Q4_0-mix` (cuerpo) + cabezal `d2t` `Q4_0`; `Q4_0` (cuerpo) + cabezal `d2t` `Q4_0`; `Q8_0` de vocabulario completo |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El fichero es un modelo borrador para decodificacion especulativa: propone secuencias de tokens que el modelo objetivo `Qwen3-1.7B` verifica en un solo paso. La variante v2 incorpora un cabezal de borrador `d2t` con tabla de 65.536 tokens recortada y cuantizada en `Q4_0`, en lugar del vocabulario completo. El cuerpo se ofrece en dos variantes: `Q4_0-mix` (la mas rapida) y `Q4_0` puro (el fichero mas pequeno, 253.761.824 bytes).

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del borrador, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base subyacente es `Qwen/Qwen3-1.7B`, y el borrador deriva de `rasyosef/Qwen3-1.7B-DFlash2`. La innovacion tecnica destacable es la combinacion de un cabezal `d2t` de vocabulario reducido con verificacion completa por parte del modelo objetivo: los tokens raros fuera de la tabla caen al camino de verificacion normal, de modo que la distribucion de salida se mantiene exacta. Requiere una version de `llama.cpp` que soporte `--spec-type draft-dflash2`.

## Capacidades

- Generacion de texto como modelo borrador: propone tokens que el modelo objetivo verifica (no es un modelo de generacion autonomo).
- Decodificacion especulativa compatible con `llama.cpp` upstream mediante `-md` y `--spec-type draft-dflash2`, sin parches al motor ni cambios en el cliente.
- Soporte de muestreo greedy (`--spec-draft-sampling greedy`) y probabilistico (`--spec-draft-sampling probabilistic`).
- Verificacion exacta de la distribucion de salida: el modelo objetivo valida cada paso, por lo que el borrador no altera la calidad del resultado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de tool calling, modo thinking, vision ni audio propios.

## Casos de uso

- Aceleracion de servidores de inferencia en produccion: cargar el borrador con `-md` y `--spec-type draft-dflash2` en `llama-server` para aumentar el throughput de Qwen3-1.7B de 434 a 667 tok/s en una RTX 4090, sin modificar el pipeline de cliente.
- Servicios de extraccion estructurada de datos (JSON): es la categoria con mayor ganancia medida (1,878x frente a plano, longitud de aceptacion de 3,92), ideal para pipelines que generan salidas estructuradas.
- Razonamiento matematico y resolucion de problemas: la categoria `math` alcanza 2,170x con longitud de aceptacion de 4,56, adecuada para tareas de calculo con alta predictibilidad de tokens.
- Generacion de codigo asistida: la categoria `coding` rinde 1,627x, util en entornos de autocompletado o generacion de fragmentos de codigo en tiempo real.
- Despliegue en GPU de consumo: el pico de VRAM de 2.648 MiB en RTX 4090 permite servir el modelo objetivo acelerado en tarjetas de gama alta de consumo.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el repo incluye mediciones reproducibles (run `NE-328-qwen3-17b-vocatrim-d2t-r2`, 80 prompts de MT-Bench) que sirven como referencia para comparar borradores.
- Reduccion de huella en disco: la variante `Q4_0` pura ocupa 253.761.824 bytes, adecuada para entornos con espacio limitado manteniendo 664,40 tok/s.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con `llama.cpp` upstream, sobre `question.jsonl` (80 prompts de MT-Bench, decodificacion greedy, un usuario, `--spec-draft-n-max 7`, cache KV `q8_0`):

| Arm | tok/s ponderado | vs plano (IC bootstrap) | vs v1 `Q8_0` | Long. aceptacion | ms/paso | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frio) | 434,11 | baseline | — | — | 2,30 | — |
| `Q8_0` vocabulario completo (v1) | 644,44 | 1,485x [1,422; 1,554] | baseline | 3,21 | 4,98 | 2.552 |
| `Q4_0` + cabezal `d2t-64K` `Q4_0` (v2 compacto) | 664,40 | 1,531x [1,463; 1,605] | 1,031x | 3,11 | 4,68 | 2.608 |
| `Q4_0-mix` + cabezal `d2t-64K` `Q4_0` (v2) | 667,61 | 1,538x [1,472; 1,611] | 1,036x | 3,13 | 4,68 | 2.648 |

Desglose por categoria (`Q4_0-mix` + cabezal `d2t-64K` `Q4_0`):

| Categoria | vs plano | Long. aceptacion | ms/paso |
|---|---:|---:|---:|
| coding | 1,627x | 3,33 | 4,71 |
| extraction | 1,878x | 3,92 | 4,83 |
| humanities | 1,280x | 2,57 | 4,61 |
| math | 2,170x | 4,56 | 4,84 |
| reasoning | 1,638x | 3,34 | 4,69 |
| roleplay | 1,296x | 2,60 | 4,62 |
| stem | 1,367x | 2,75 | 4,63 |
| writing | 1,449x | 2,93 | 4,65 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo plano 433,61 tok/s; borrador greedy 651,39 tok/s (1,502x, longitud de aceptacion 3,06); borrador probabilistico 620,59 tok/s (1,431x, longitud de aceptacion 2,90). La dispersion A/A reportada es del 0,03 % y no se registraron divergencias con margen de logit superior a 0,50.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador anade aproximadamente 300 MB al modelo objetivo; el pico medido con Qwen3-1.7B `Q4_K_M` y el borrador v2 es de 2.648 MiB en RTX 4090.
- GPU recomendadas: RTX 4090 (medicion de referencia). No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con el pico de 2.648 MiB medido en RTX 4090; no se dispone de datos para tarjetas de gama inferior.
- Opciones de despliegue: `llama.cpp` upstream con `llama-server` o `llama-cli`, usando `-md` para el borrador y `--spec-type draft-dflash2`. Se requiere una version de `llama.cpp` que incluya ese tipo de especulacion.
- Latencia y throughput: 667,61 tok/s ponderados con el borrador v2 en RTX 4090 (1,538x sobre 434,11 tok/s en plano); 4,68 ms por paso con longitud de aceptacion de 3,13.
- Parametros de ejecucion de referencia: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 7 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DFlash2-GGUF v2 (`Q4_0-mix`, `d2t-64K`) | 304.894.976 | no disponible | 667,61 tok/s (1,538x vs plano) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B-DFlash2-GGUF v1 (`Q8_0`) | no disponible | no disponible | 644,44 tok/s (1,485x vs plano) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B-Dflash2 (`rasyosef`) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base del borrador) |
| Qwen3-1.7B objetivo en solitario (`Q4_K_M`) | no disponible en la informacion | no disponible | 434,11 tok/s | Apache 2.0 | GGUF en Hugging Face (`unsloth/Qwen3-1.7B-GGUF`) |

No se dispone de datos de otros borradores comparables (por ejemplo, borradores EAGLE o Medusa para Qwen3) en la informacion proporcionada.

## Limitaciones y advertencias

- El cabezal `d2t` de 65.536 tokens solo propone tokens dentro de su tabla; los tokens raros fuera de ella requieren verificacion por parte del modelo objetivo. La distribucion de salida se mantiene exacta, pero la tasa de aceptacion puede caer en dominios con vocabulario poco frecuente.
- La sobrecarga del borrador es significativa cuando el modelo objetivo ya decodifica muy rapido (434,11 tok/s en RTX 4090): las ganancias son menores en prosa de alta entropia (1,280x en humanities, 1,296x en roleplay) que en math (2,170x) o extraction (1,878x).
- Bajo alta concurrencia el rendimiento puede degradarse; la model card menciona esta limitacion, aunque el detalle queda truncado en la informacion disponible.
- El modelo esta etiquetado solo para ingles (`en`); no se garantiza su comportamiento con otros idiomas.
- No es un modelo de generacion autonomo: debe usarse siempre junto a `Qwen/Qwen3-1.7B` y una version de `llama.cpp` que soporte `--spec-type draft-dflash2`.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3-1.7B` y del borrador original `rasyosef/Qwen3-1.7B-DFlash2`.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento fuera de las condiciones de benchmark descritas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Borrador original: https://huggingface.co/rasyosef/Qwen3-1.7B-DFlash2
- GGUF del modelo objetivo (ejemplo de la model card): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- `llama.cpp`: https://github.com/ggerganov/llama.cpp
