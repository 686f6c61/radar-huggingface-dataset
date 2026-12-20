# oneiron-dev/Qwen3-14B-DFlash2-GGUF

## Resumen

Qwen3-14B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por oneiron-dev y publicado en formato GGUF para su uso con llama.cpp. No es un modelo generativo autonomo: es un drafter de 5 capas disenado especificamente para acelerar la inferencia de Qwen/Qwen3-14B mediante el mecanismo DFlash2, con un tamano de bloque de 16 tokens y 5 taps del modelo objetivo en las posiciones [1, 10, 19, 28, 37].

El modelo se construye a partir de chutesai/Qwen3-32B-FP8-DFLASH como inicializacion (warm-start) y se adapta sobre trayectorias on-policy en BF16 completo de Qwen3-14B, cubriendo tanto turnos de razonamiento como turnos sin razonamiento. Segun las mediciones del autor en una RTX 4090, alcanza 143,20 tok/s (1,597x respecto a los 89,69 tok/s del objetivo sin drafter) con el cuantizado Q4_K_M, anadiendo solo 1624 MiB de VRAM sobre el modelo objetivo.

Su relevancia radica en que permite acelerar la inferencia de Qwen3-14B en hardware de consumo sin modificar el motor ni el cliente: basta cargar el drafter con `-md` y activar `--spec-type draft-dflash2` en una version reciente de llama.cpp. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 de 5 capas con 5 taps del modelo objetivo y selector de candidatos pairwise de bajo rango con pesos atados |
| Parametros totales | 2.210.665.728 (aproximadamente 2,21 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; en las pruebas se uso `-c 4096` con cache KV `q8_0` |
| Tipos de cuantizacion | Q4_K_M, Q4_0_D2 (selector y conv_proj en F16), Q8_0; variantes VocaTrim d2t-65K y d2t-98K con cabeza Q4_0 |
| Idiomas soportados | Ingles (segun la model card; el modelo objetivo Qwen3-14B soporta mas idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con `block_size=16` que consume representaciones intermedias del modelo objetivo en 5 puntos concretos (taps en las capas 1, 10, 19, 28 y 37 de Qwen3-14B). Emplea un selector de candidatos pairwise de bajo rango con pesos atados y se entrena con enmascaramiento puro `[MASK]`, alineacion causal estricta del contexto y destilacion KL dispersa top-64. El proceso parte de chutesai/Qwen3-32B-FP8-DFLASH como inicializacion y se adapta sobre trayectorias on-policy generadas por Qwen3-14B en BF16 completo, incluyendo tanto turnos con razonamiento como sin el.

La innovacion principal es el mecanismo DFlash2, integrado en llama.cpp upstream: el modelo objetivo verifica en una sola pasada un burst paralelo de hasta 15 tokens propuestos por el drafter (`--spec-draft-n-max 15`), aceptando los que coinciden y corrigiendo el resto sin divergencias de gran margen (0 divergencias por encima de 0,50 en 80 prompts). El drafter admite tanto muestreo greedy como probabilistico (`--spec-draft-sampling probabilistic`), lo que permite usarlo con temperaturas no nulas.

## Capacidades

- Generacion acelerada de texto para Qwen3-14B mediante decodificacion especulativa en llama.cpp.
- Compatible con turnos de razonamiento (thinking) y sin razonamiento del modelo objetivo.
- Soporte de muestreo greedy y probabilistico para el drafter.
- Integracion directa con `llama-server` mediante `-md` y `--spec-type draft-dflash2`, sin parches al motor ni cambios en el cliente.
- Funciona con cualquier GGUF Q4, Q6 o Q8 de Qwen/Qwen3-14B como modelo objetivo.
- Variantes con vocabulario reducido (VocaTrim d2t-65K y d2t-98K) para ajustar el equilibrio entre velocidad y huella de memoria.
- No es un modelo autonomo: no genera respuestas por si mismo, solo propone tokens candidatos que el modelo objetivo verifica.

## Casos de uso

- Servidores de chat de baja latencia en GPU de consumo: cargando el drafter Q4_K_M junto a Qwen3-14B-Q4_K_M en una RTX 4090 se obtienen 143,20 tok/s frente a 89,69 tok/s sin drafter, con un sobrecoste de 1624 MiB de VRAM, lo que mejora la experiencia interactiva en asistentes conversacionales.
- Generacion de codigo en produccion: la categoria coding alcanza 158,55 tok/s (1,774x) con longitud de aceptacion media de 2,73 tokens, adecuado para autocompletado y generacion de parches en pipelines de CI/CD.
- Razonamiento matematico y STEM: las categorias math (198,39 tok/s, 2,225x) y stem (148,18 tok/s, 1,643x) son las que mas se benefician, utiles en herramientas de resolucion de problemas y tutoria tecnica.
- Extraccion estructurada de informacion: la categoria extraction rinde 151,55 tok/s (1,706x) con longitud de aceptacion 3,00, apropiada para pipelines de parsing de documentos y generacion de JSON.
- Despliegue en estaciones de trabajo con una sola GPU: el pico de VRAM con objetivo Q4_K_M, drafter Q4_K_M y cache KV q8_0 es de 10762 MiB, por lo que cabe en GPUs de 12 GB o superiores sin necesidad de infraestructura de datacenter.
- Evaluacion e investigacion de decodificacion especulativa: el repositorio incluye cinco variantes de cuantizacion y configuraciones VocaTrim, lo que permite comparar estrategias de drafter en un mismo entorno llama.cpp.
- Servicios con muestreo no greedy: con `T=0.6`, `top_p=0.95` y `top_k=20`, el drafter probabilistico alcanza 126,72 tok/s (1,383x), util en aplicaciones creativas o de roleplay donde no se usa decodificacion greedy.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream sobre `question.jsonl` (80 prompts de MT-Bench, decodificacion greedy, un solo usuario, cache KV `q8_0`, orden simetrico A/B/B/A):

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | Long. aceptacion | VRAM pico (MiB) | Div. gran margen |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 89,69 | baseline | — | — | 9138 | — |
| `ngram-mod` | 88,11 | 0,982x | baseline | — | — | — |
| DFlash2 Q8_0 (152K completo) | 129,28 | 1,442x [1,378; 1,514] | 1,467x | 2,63 | 11610 | 0 |
| DFlash2 Q4_K_M (152K completo) | 143,20 | 1,597x [1,527; 1,674] | 1,625x | 2,62 | 10762 | 0 |
| DFlash2 Q4_0_D2 (152K completo) | 137,43 | 1,532x [1,459; 1,615] | 1,560x | 2,60 | 10918 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 136,97 | 1,527x [1,462; 1,598] | 1,555x | 2,36 | 11236 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 133,97 | 1,494x [1,429; 1,564] | 1,520x | 2,39 | 11376 | 0 |

Desglose por categoria para DFlash2 Q4_K_M (152K completo):

| Categoria | tok/s ponderados | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 158,55 | 1,774x | 2,73 |
| extraction | 151,55 | 1,706x | 3,00 |
| humanities | 128,76 | 1,421x | 2,21 |
| math | 198,39 | 2,225x | 3,79 |
| reasoning | 161,31 | 1,783x | 2,77 |
| roleplay | 113,01 | 1,258x | 2,17 |
| stem | 148,18 | 1,643x | 2,54 |
| writing | 119,68 | 1,345x | 2,37 |

Muestreo no greedy (`T=0.6`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo sin drafter 91,62 tok/s; drafter greedy 122,02 tok/s (1,332x, long. aceptacion 2,46); drafter probabilistico 126,72 tok/s (1,383x, long. aceptacion 2,54).

## Requisitos de hardware

- VRAM estimada: el pico medido con Qwen3-14B-Q4_K_M, drafter Q4_K_M y cache KV `q8_0` es de 10762 MiB (objetivo solo: 9138 MiB; sobrecoste del drafter: 1624 MiB). Con Q8_0 el pico sube a 11610 MiB y con VocaTrim d2t-98K a 11376 MiB.
- GPU recomendadas: RTX 4090 (plataforma de las mediciones); cualquier GPU con al menos 12 GB de VRAM puede alojar la configuracion Q4_K_M con cache `q8_0`. Para Q8_0 conviene disponer de 16 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080/4070 Ti Super (16 GB) y modelos de 12 GB como RTX 3060 12 GB o RTX 4070 con margen ajustado.
- Opciones de despliegue: llama.cpp upstream con `llama-server` y las flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 15`, `--spec-draft-p-min 0` y `-ngl 99 -ngld 99`; requiere una version de llama.cpp que incluya el tipo de especulacion `draft-dflash2`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 143,20 tok/s ponderados con Q4_K_M greedy en RTX 4090, frente a 89,69 tok/s del objetivo sin drafter; 126,72 tok/s con muestreo probabilistico a `T=0.6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-DFlash2-GGUF (este) | 2,21 B (drafter) | No disponible (pruebas a 4096) | 143,20 tok/s en RTX 4090 con Qwen3-14B-Q4_K_M (1,597x) | Apache 2.0 | GGUF en Hugging Face |
| `ngram-mod` (decodificacion especulativa n-grama en llama.cpp) | No aplica | No disponible | 88,11 tok/s en el mismo banco (0,982x) | No disponible | Integrado en llama.cpp |
| chutesai/Qwen3-32B-FP8-DFLASH | No disponible | No disponible | No disponible | No disponible | Hugging Face (origen del warm-start) |
| Qwen/Qwen3-14B sin drafter | 14 B | No disponible en esta ficha | 89,69 tok/s en RTX 4090 con Q4_K_M | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros drafters especificos de Qwen3-14B distintos de `ngram-mod`.

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona como drafter de Qwen/Qwen3-14B en llama.cpp con soporte de `--spec-type draft-dflash2`; no puede usarse como generador independiente.
- Requiere una version de llama.cpp upstream que incluya el tipo de especulacion `draft-dflash2`; versiones antiguas no lo cargaran correctamente.
- La model card declara solo ingles como idioma soportado para el drafter; el comportamiento en otros idiomas del modelo objetivo no esta documentado.
- El rendimiento depende de la categoria: las ganancias van de 1,258x en roleplay a 2,225x en math, por lo que en tareas creativas o de escritura el beneficio es menor.
- El sobrecoste de VRAM es de 1624 MiB con Q4_K_M y cache `q8_0`; en GPUs de 12 GB el margen puede ser ajustado si se aumenta la longitud de contexto o el tamano de cache.
- No se han documentado sesgos especificos del drafter; al heredar el comportamiento del modelo objetivo, los sesgos de Qwen3-14B pueden reflejarse en las propuestas de tokens.
- Riesgo de alucinacion: el drafter propone tokens que el modelo objetivo verifica, por lo que el riesgo de alucinacion recae en Qwen3-14B y no en el drafter; aun asi, el autor reporta 0 divergencias de gran margen en 80 prompts, sin garantia fuera de ese conjunto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia de Qwen/Qwen3-14B y de chutesai/Qwen3-32B-FP8-DFLASH, ya que el drafter deriva de este ultimo.
- La model card esta truncada en la seccion de limites ("concurrency, and near-t..."), por lo que pueden existir advertencias adicionales sobre concurrencia y comportamiento en contextos cercanos al limite no recogidas aqui.
- El numero de descargas (828) y likes (0) indica un modelo reciente y poco validado por la comunidad; conviene realizar pruebas propias antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GGUF del modelo objetivo: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Origen del warm-start: https://huggingface.co/chutesai/Qwen3-32B-FP8-DFLASH
- llama.cpp (motor requerido con soporte `draft-dflash2`): no se proporciona URL en la informacion disponible.
