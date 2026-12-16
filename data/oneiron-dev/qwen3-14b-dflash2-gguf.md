# oneiron-dev/Qwen3-14B-DFlash2-GGUF

## Resumen

Qwen3-14B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev y disenado para acelerar la inferencia de Qwen/Qwen3-14B en llama.cpp. No es un modelo generativo autonomo: se carga junto al modelo objetivo y propone bloques de hasta 15 tokens que el modelo objetivo verifica en una sola pasada, reduciendo el numero de pasos de decodificacion necesarios.

El borrador tiene 5 capas, un tamano de bloque de 16 y 5 taps de atencion sobre el modelo objetivo en las posiciones [1, 10, 19, 28, 37]. Deriva de chutesai/Qwen3-32B-FP8-DFLASH mediante warm-start y ajuste sobre trayectorias on-policy en BF16 de Qwen3-14B (turnos con y sin modo thinking). En una RTX 4090 con el objetivo Qwen3-14B-Q4_K_M y cache KV q8_0 alcanza 143,20 tok/s frente a 89,69 tok/s del objetivo en solitario, es decir, 1,597x, con un sobrecoste de 1624 MiB de VRAM.

Su relevancia practica es directa: permite mejorar el throughput de un modelo de 14B en una GPU de consumo sin cambiar de motor ni reentrenar el objetivo, simplemente anadiendo el flag `--spec-type draft-dflash2` en llama.cpp. La licencia apache-2.0 y la disponibilidad en GGUF facilitan su integracion en despliegues existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft de 5 capas con 5 taps sobre el modelo objetivo, tamano de bloque 16 (DFlash2) |
| Parametros totales | 2.210.665.728 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; hereda la del objetivo Qwen3-14B (hasta 152K en las pruebas) |
| Tipos de cuantizacion | Q4_K_M, Q4_0_D2, Q4_0_D2 con VocaTrim d2t-65K y d2t-98K, Q8_0 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El borrador sigue el esquema DFlash2: un transformer ligero de 5 capas que consume la representacion del modelo objetivo en cinco taps intermedios (capas 1, 10, 19, 28 y 37 de Qwen3-14B) y genera predicciones en paralelo para un bloque de 16 posiciones. El entrenamiento parte de un warm-start desde chutesai/Qwen3-32B-FP8-DFLASH y se adapta sobre trayectorias on-policy en BF16 completo generadas por Qwen3-14B, cubriendo tanto turnos con modo thinking como sin el.

Las tecnicas de entrenamiento citadas en la model card incluyen entrenamiento con mascara pura `[MASK]`, alineacion causal estricta del contexto, destilacion KL dispersa con top-64 y un selector de candidatos pairwise de bajo rango con pesos atados. El resultado es un borrador que propone tokens con alta tasa de aceptacion y que el objetivo verifica en una sola pasada, sin requerir parches al motor ni cambios en el cliente.

## Capacidades

- Generacion especulativa de tokens en bloques de hasta 15 posiciones por paso (`--spec-draft-n-max 15`).
- Funciona junto a Qwen3-14B en cuantizaciones Q4, Q6 y Q8 de GGUF.
- Soporta muestreo greedy y probabilistico del borrador (`--spec-draft-sampling probabilistic`) para decodificacion no greedy.
- Compatible con turnos con modo thinking y sin el del modelo objetivo.
- Variantes con VocaTrim (d2t-65K y d2t-98K) que reducen el vocabulario efectivo del borrador.
- Integracion directa en llama.cpp mediante `-md` y `--spec-type draft-dflash2`.
- No es un modelo de chat ni de generacion autonoma: no debe usarse sin el modelo objetivo.

## Casos de uso

- Servidor de inferencia local en RTX 4090: cargar el borrador Q4_K_M junto a Qwen3-14B-Q4_K_M para pasar de 89,69 a 143,20 tok/s en decodificacion greedy, con un sobrecoste de 1624 MiB de VRAM.
- Aplicaciones de codigo asistido: la categoria coding alcanza 158,55 tok/s (1,774x) y una longitud de aceptacion de 2,73, lo que reduce la latencia percibida en autocompletado y generacion de parches.
- Razonamiento matematico interactivo: la categoria math llega a 198,39 tok/s (2,225x) con aceptacion de 3,79, adecuado para asistentes que resuelven problemas paso a paso.
- Extraccion estructurada de datos: la categoria extraction rinde 151,55 tok/s (1,706x) y aceptacion de 3,00, util en pipelines de parseo de documentos con formato fijo.
- Despliegue en produccion con muestreo no greedy: con T=0,6, top_p=0,95 y top_k=20 se obtienen 126,72 tok/s (1,383x) usando muestreo probabilistico del borrador, apto para chatbots con temperatura.
- Evaluacion comparativa de motores: sirve como referencia para medir el impacto de la decodificacion especulativa DFlash2 frente a `ngram-mod` (88,11 tok/s) en el mismo hardware.
- Servidores multi-cliente con contexto largo: las pruebas se hicieron con contexto de 152K y cache KV q8_0, por lo que el borrador es valido en escenarios de conversaciones largas.

## Benchmarks y rendimiento

Resultados en RTX 4090 con llama.cpp upstream, 80 prompts de MT-Bench (`question.jsonl`), decodificacion greedy, un usuario y cache KV q8_0:

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs ngram-mod | Long. aceptacion | VRAM pico (MiB) | Divergencias |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones) | 89,69 | baseline | — | — | 9138 | — |
| `ngram-mod` | 88,11 | 0,982x | baseline | — | — | — |
| DFlash2 Q8_0 (152K full) | 129,28 | 1,442x [1,378; 1,514] | 1,467x | 2,63 | 11610 | 0 |
| DFlash2 Q4_K_M (152K full) | 143,20 | 1,597x [1,527; 1,674] | 1,625x | 2,62 | 10762 | 0 |
| DFlash2 Q4_0_D2 (152K full) | 137,43 | 1,532x [1,459; 1,615] | 1,560x | 2,60 | 10918 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K | 136,97 | 1,527x [1,462; 1,598] | 1,555x | 2,36 | 11236 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K | 133,97 | 1,494x [1,429; 1,564] | 1,520x | 2,39 | 11376 | 0 |

Desglose por categoria para DFlash2 Q4_K_M (152K full):

| Categoria | Weighted tok/s | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 158,55 | 1,774x | 2,73 |
| extraction | 151,55 | 1,706x | 3,00 |
| humanities | 128,76 | 1,421x | 2,21 |
| math | 198,39 | 2,225x | 3,79 |
| reasoning | 161,31 | 1,783x | 2,77 |
| roleplay | 113,01 | 1,258x | 2,17 |
| stem | 148,18 | 1,643x | 2,54 |
| writing | 119,68 | 1,345x | 2,37 |

Muestreo no greedy (T=0,6, top_p=0,95, top_k=20, 16 prompts):

| Configuracion | tok/s | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| Objetivo solo | 91,62 | baseline | — |
| Borrador greedy | 122,02 | 1,332x | 2,46 |
| Borrador probabilistico | 126,72 | 1,383x | 2,54 |

## Requisitos de hardware

- VRAM del borrador: entre 1,06 GB (Q4_K_M, 1.110.237.248 bytes) y 1,86 GB (Q8_0, 1.998.970.944 bytes) en disco; el sobrecoste medido en VRAM con cache KV q8_0 es de 1624 MiB.
- VRAM total con objetivo Qwen3-14B-Q4_K_M y borrador Q4_K_M: 10762 MiB pico (objetivo solo: 9138 MiB).
- GPU recomendada: RTX 4090 (medido). Cualquier GPU con al menos 12 GB de VRAM efectiva puede ejecutar el par objetivo Q4_K_M + borrador Q4_K_M.
- En GPU de consumo: si cabe en RTX 4090 (24 GB) y en tarjetas de 12 GB o mas con cuantizacion Q4_K_M del objetivo. No cabe en GPUs de 8 GB con el objetivo Q4_K_M.
- Opciones de despliegue: llama.cpp upstream con `llama-server`, `-md`, `-ngl 99`, `-ngld 99`, `-fa on`, `--cache-type-k q8_0 --cache-type-v q8_0`, `--spec-type draft-dflash2`, `--spec-draft-n-max 15`. No requiere parches al motor.
- Throughput estimado: 143,20 tok/s en RTX 4090 con Q4_K_M greedy; 126,72 tok/s con muestreo probabilistico.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en RTX 4090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-14B-DFlash2-GGUF (Q4_K_M) | Borrador especulativo DFlash2 | 2,21B | Hereda 152K del objetivo | 143,20 tok/s (1,597x) | apache-2.0 | GGUF en HF |
| `ngram-mod` (llama.cpp) | Borrador n-grama | no aplica | no aplica | 88,11 tok/s (0,982x) | MIT (llama.cpp) | Incluido en llama.cpp |
| chutesai/Qwen3-32B-FP8-DFLASH | Borrador DFlash de origen | no disponible | no disponible | no disponible en esta ficha | no disponible | HF |
| Objetivo Qwen3-14B solo | Modelo generativo | 14B | 152K | 89,69 tok/s | apache-2.0 | GGUF en HF |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen3-14B cargado no genera texto util.
- Requiere una version de llama.cpp upstream que soporte `--spec-type draft-dflash2`; versiones antiguas no lo reconocen.
- Los benchmarks se midieron en una unica RTX 4090 con un conjunto de 80 prompts; no hay datos publicados de concurrencia, latencia p99 ni escalado multi-GPU.
- El sobrecoste de VRAM (1624 MiB) puede impedir el despliegue en GPUs con menos de 12 GB junto al objetivo Q4_K_M.
- El muestreo no greedy reduce la ganancia a 1,332x-1,383x frente a 1,597x en greedy.
- Las variantes VocaTrim (d2t-65K y d2t-98K) rinden ligeramente peor que Q4_K_M y consumen mas VRAM en las pruebas.
- La model card solo declara ingles (`en`) como idioma; el comportamiento en otros idiomas no esta documentado.
- Las etiquetas think del modelo objetivo estan cubiertas en el entrenamiento, pero no hay evaluacion especifica de calidad de razonamiento del borrador.
- Licencia apache-2.0: uso comercial permitido con atribucion y aviso de cambios, segun los terminos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo de origen del warm-start: https://huggingface.co/chutesai/Qwen3-32B-FP8-DFLASH
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- llama.cpp (motor requerido): https://github.com/ggml-org/llama.cpp
