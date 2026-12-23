# rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE

## Resumen

Ergo-EXL3-3.08bpw-v2-HYPERFLARE es un paquete de ejecución (runtime package) preparado para Hyperflare 0.7.8 que empaqueta la cuantización mixta EXL3 `ergoq-2` a 3,08 bits por peso del modelo Ergo de Amazon-FMR, junto con un cabezal de borrador (draft head) DSpark de 4 bits y 152.064 tokens para decodificación especulativa. El paquete está optimizado para servir el modelo en cuatro nodos NVIDIA DGX Spark (GB10, `sm_121`) con paralelismo tensorial TP4 sobre RoCE y caché KV paginada en NVFP4 (`nvfp4_4o6k`).

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) publicado por Amazon-FMR bajo la licencia `amazon-ergo-open-weight-license`. Este repositorio no distribuye pesos nuevos: empaqueta y publica trabajo upstream (Ergo, Ergo DSpark, las cuantizaciones EXL3 de HawkBearPig y varios PR abiertos en Hyperflare, FlashInfer y hyperflare-blackwell-recipes) en una rama `gb10` de 420,6 GiB con 277 ficheros núcleo.

Su relevancia radica en que demuestra un flujo completo de despliegue de un MoE cuantizado a ~3 bits por peso con decodificación especulativa MTP y caché KV en FP4 sobre hardware Blackwell de consumo/prosumer (DGX Spark), algo poco habitual en el ecosistema open weight.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); cuantización EXL3 `ergoq-2` con layout `exact_exponents_v1` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el draft head DSpark cubre 152.064 tokens) |
| Tipos de cuantización | EXL3 mixta a 3,08 bits por peso (base); EXL3 4 bits (draft head DSpark); caché KV NVFP4 (`nvfp4_4o6k`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `amazon-ergo-open-weight-license` (etiqueta `other`) |
| Formato de pesos | Paquete de runtime Hyperflare (`flare-runtime-package`), rama `gb10`, 420,6 GiB en 277 ficheros núcleo / 282 con metadatos |

## Arquitectura y entrenamiento

El modelo base Ergo de Amazon-FMR es un transformer MoE. Este paquete no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card upstream de `Amazon-FMR/Ergo`, no incluida aquí.

La innovación técnica del paquete es de despliegue, no de entrenamiento: combina (1) cuantización EXL3 mixta a 3,08 bpw con el layout `ergoq-2`/`exact_exponents_v1` de HawkBearPig, (2) un draft head DSpark cuantizado a 4 bits con vocabulario podado de 152.064 tokens para decodificación especulativa MTP, (3) caché KV paginada en NVFP4, y (4) paralelismo tensorial TP4 en anillo RoCE sobre cuatro DGX Spark con optimizaciones de all-reduce (`_RingAllReduce`) para prefill. Requiere kernels específicos de SM121 (`trellis_linear`, W4A16 full-rotation, EXL3 MUL1 mixed-width) que provienen de PR abiertos en FlashInfer/`b12x` y hyperflare-blackwell-recipes.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`).
- Razonamiento y generación de código: el draft head DSpark está específicamente podado para inglés y código, lo que sugiere uso intensivo en tareas de programación.
- Decodificación especulativa multi-token (MTP) mediante el draft head DSpark de 4 bits.
- Servido con caché KV en NVFP4 paginada, lo que reduce el consumo de memoria en contextos largos.
- Paralelismo tensorial TP4 sobre cuatro nodos GB10 con comunicación RoCE en anillo.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido (thinking).

## Casos de uso

- Inferencia de código en producción sobre clúster DGX Spark: el draft head DSpark podado a inglés y código acelera la generación especulativa en tareas de autocompletado y generación de funciones, y TP4 reparte el modelo entre cuatro nodos.
- Despliegue de un MoE grande en hardware Blackwell de gama prosumer: la cuantización a 3,08 bpw permite cargar un MoE que en BF16 no cabría en cuatro DGX Spark, con caché KV en NVFP4 para contextos largos.
- Evaluación de recetas de cuantización EXL3: el paquete sirve como referencia reproducible (`ignition export`) para comparar `ergoq-2` frente a otras cuantizaciones del mismo modelo base.
- Servicio de chat en inglés con latencia reducida: la decodificación especulativa MTP con DSpark reduce el coste por token en generación autoregresiva.
- Prototipado de pipelines de inferencia distribuida: el paquete incluye artefactos de benchmark (`bench/`) y configuración TP4 RoCE, útil para validar stacks Hyperflare/FlashInfer en SM121.
- Investigación en kernels W4A16 y EXL3 MUL1: los PR referenciados y los ficheros de créditos documentan qué kernels hacen falta para servir este tipo de cuantización, lo que sirve de guía para reproducir el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona artefactos de benchmark en el directorio `bench/`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/ memoria unificada: el paquete ocupa 420,6 GiB en disco (277 ficheros núcleo) y está pensado para repartirse en TP4 sobre cuatro DGX Spark (GB10, `sm_121`), es decir, del orden de 105 GiB por nodo, más la caché KV NVFP4 y el espacio de trabajo.
- GPU recomendadas: NVIDIA DGX Spark (GB10 / `sm_121`) en configuración de cuatro nodos con RoCE. No hay datos de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU consumer convencional; el propio paquete asume cuatro nodos GB10.
- Opciones de despliegue: Hyperflare 0.7.8 (`flare-linux-arm64`) sin parchear para servir; `ignition export` para reproducir el paquete (requiere PR abiertos en Hyperflare, FlashInfer/`b12x` y hyperflare-blackwell-recipes). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-3.08bpw-v2-HYPERFLARE (este) | no disponible (MoE) | no disponible | EXL3 3,08 bpw + KV NVFP4 | amazon-ergo-open-weight-license | Paquete Hyperflare en rama `gb10` |
| HawkBearPig/Ergo-EXL3-3.08bpw-v2 | no disponible (MoE) | no disponible | EXL3 3,08 bpw | amazon-ergo-open-weight-license (heredada) | Pesos EXL3 en Hugging Face |
| Amazon-FMR/Ergo-bf16 | no disponible (MoE) | no disponible | BF16 | amazon-ergo-open-weight-license | Pesos BF16 en Hugging Face |
| Amazon-FMR/Ergo-dspark | no disponible | 152.064 tokens (draft head) | BF16/4-bit EXL3 | amazon-ergo-open-weight-license | Pesos y draft head en Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de parámetros, contexto ni rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Idioma: solo inglés (`en`); no se declara soporte multilingüe.
- Licencia: `amazon-ergo-open-weight-license` con etiqueta `other`; es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- Dependencia de PR abiertos: la exportación reproducible depende de dos PR de `@abliter8-ai` y cinco Draft PR del autor del paquete; el paquete `gb10-tp4-202612222040` se exportó antes de la limpieza final del PR `#1353`, por lo que puede haber diferencias menores respecto al flujo actual.
- Hardware muy específico: solo está validado para DGX Spark (GB10, `sm_121`) con TP4 RoCE; no hay evidencia de funcionamiento en otras GPU.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo de texto en inglés, cabe esperar los sesgos típicos de los datos de entrenamiento, pero no se aportan detalles.
- Tamaño del paquete: 420,6 GiB en disco y 282 ficheros; el despliegue exige infraestructura de cuatro nodos y configuración de red RoCE.
- Proyecto personal: el propio autor declara que no está afiliado a Amazon, NVIDIA ni HawkBearPig, y que las opiniones son propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE
- Modelo base EXL3: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Draft head DSpark: https://huggingface.co/HawkBearPig/Ergo-dspark-EXL3-4bit-english-code
- Ergo (Amazon-FMR): https://huggingface.co/Amazon-FMR/Ergo
- Ergo BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Ergo DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Hyperflare inference: https://github.com/NVIDIA/hyperflare-inference
- PR Hyperflare #1345: https://github.com/NVIDIA/hyperflare-inference/pull/1345
- PR Hyperflare #1353: https://github.com/NVIDIA/hyperflare-inference/pull/1353
- PR FlashInfer #644: https://github.com/local-inference-lab/flashinfer/pull/644
- PR FlashInfer #698: https://github.com/local-inference-lab/flashinfer/pull/698
- PR hyperflare-blackwell-recipes #596: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/596
- PR hyperflare-blackwell-recipes #637: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/637
- PR hyperflare-blackwell-recipes #649: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/649
- Créditos: https://huggingface.co/rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE/blob/main/CREDITS.md
- Licencia: https://huggingface.co/rickybrent/Ergo-EXL3-3.08bpw-v2-HYPERFLARE/blob/main/LICENSE.md
