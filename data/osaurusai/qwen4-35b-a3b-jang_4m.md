# OsaurusAI/Qwen4-35B-A3B-JANG_4M

## Resumen

OsaurusAI/Qwen4-35B-A3B-JANG_4M es una cuantización de precisión mixta JANG v2 (GPTQ afín de Hessiano completo) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por OsaurusAI y orientada específicamente a Apple Silicon. El modelo base es un Mixture-of-Experts híbrido Gated DeltaNet + QSA con 40 capas, 256 expertos enrutados con top-8 más un experto compartido, torre de visión nativa y contexto de 1 millón de tokens. La cuantización reduce el peso del modelo a 5,041 bits por peso (bpw) y separa la tabla n-gram Engram/PLE de 20.500 millones de parámetros en shards residentes en SSD que nunca se cargan en RAM.

La propuesta central es la eficiencia de memoria en Macs con Apple Silicon: el modelo carga 21,31 GiB en RAM unificada (con 32 GB o 36 GB ya es viable) mientras mantiene 11,92 GiB adicionales en SSD con lectura bajo demanda vía `pread`. La fidelidad frente al original en BF16 es de 93,83% de acuerdo top-1 y divergencia KL mediana de 0,00430 sobre 90.600 posiciones de validación estrictamente disjuntas, incluyendo prompts de imagen y contextos largos.

Es relevante ahora porque demuestra que un MoE multimodal de 56.800 millones de parámetros totales y contexto de 1M puede ejecutarse en hardware de consumo Apple con pérdida de calidad medible y acotada, incorporando además decodificación especulativa nativa (Multi-Token Prediction con cabeza de propuesta calibrada a 4 bits) y un drafter DFlash2 empaquetado. La licencia Apache 2.0 y el soporte de tool calling y razonamiento variable lo sitúan como opción práctica para desarrollo local de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido Gated DeltaNet + QSA (block-sparse), 40 capas, 256 expertos enrutados top-8 + experto compartido, torre de visión nativa |
| Parametros totales | 56.823.261.843 (según safetensors); 20.500 millones corresponden a la tabla Engram/PLE |
| Parametros activos | No disponible (MoE top-8 de 256 expertos; el dato exacto de activos no se especifica) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | JANG v2 mixta: 5,041 bpw global, 4,500 bpw en expertos enrutados, 8 bits (group_size=64) en tronco no-experto, 4 bits (q4/g32) en tabla Engram/PLE, BF16 en torre de visión y routers/normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shards alineados a 4 KiB; drafter y cabeza MTP en sidecars separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina bloques de atención Gated DeltaNet con QSA de atención block-sparse, organizados en 40 capas, y una capa MoE con 256 expertos enrutados (top-8) más un experto compartido. Incorpora una tabla Engram/PLE de tipo n-gram de 20.500 millones de parámetros que actúa como memoria léxica y semántica, y una torre de visión nativa que procesa entradas image-text-to-text. El modelo soporta Multi-Token Prediction (MTP) nativo con cabeza de propuesta calibrada. Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo RLHF/DPO no están disponibles en la información proporcionada.

La cuantización JANG v2 aplica GPTQ afín de Hessiano completo con precisión mixta: el tronco no-experto (proyecciones de atención/GDN/QSA, expertos compartidos, proyecciones PLE, `embed_tokens` y `lm_head`) se cuantiza a 8 bits con group_size=64; los expertos enrutados a 4,500 bpw; y la tabla Engram/PLE a 4 bits q4/g32 en shards aislados alineados a 4 KiB que residen en SSD y se leen bajo demanda mediante `pread`. Routers, `in_proj_a`/`in_proj_b`, convoluciones cortas, `A_log`, `dt_bias`, RMSNorms y todos los pesos de visión permanecen intactos en BF16/FP32. La torre de visión se conserva bit-exacta en BF16 (333/333 tensores verificados).

## Capacidades

- Generación de texto y razonamiento con esfuerzo variable: modos `off`, `low`, `high` y `xhigh`, más `preserve_thinking` para conservar el rastro de razonamiento.
- Codificación de software: el dominio `coding` es el de mayor volumen de validación (35.853 posiciones) con 94,51% de acuerdo top-1 frente a BF16.
- Matemáticas y razonamiento abstracto: dominio `reasoning` con 96,18% de acuerdo top-1, el mejor de todos los dominios evaluados.
- Visión multimodal: pipeline image-text-to-text con torre de visión BF16 bit-exacta; dominio `vision` validado con 89,46% de acuerdo top-1.
- Tool calling / function calling: soporte nativo con `tool_parser="qwen"` y XML; verificado en los cuatro niveles de esfuerzo de razonamiento.
- Capacidades agénticas y razonamiento multi-paso: dominio `agentic` con 95,11% de acuerdo top-1.
- Contexto largo: ventana nativa de 1M tokens; dominio `longctx` validado con contextos QSA block-sparse superiores a 2.048 tokens.
- Decodificación especulativa: MTP nativo con aceptación depth-1 del 72,26% (cabeza q8) o 72,12% (sidecar q4 calibrado), más drafter DFlash2 empaquetado (block_size=8, target_layer_ids [19,23,27,31,35]).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: con 94,51% de acuerdo top-1 en el dominio de codificación y soporte de tool calling, el modelo puede integrarse en editores y terminales para autocompletado, refactorización y generación de tests sin salir del equipo, aprovechando los 21,31 GiB en RAM unificada.
- Agentes autónomos multi-paso: el 95,11% de acuerdo en el dominio agéntico y el parser de herramientas XML permiten construir agentes que planifican, invocan APIs y verifican resultados en local, con esfuerzo de razonamiento ajustable según la tarea.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la torre de visión BF16 permiten procesar informes, contratos o manuales técnicos que combinan texto extenso y figuras, manteniendo el contexto completo en una sola pasada.
- Copiloto de razonamiento con coste controlado: el modo `off` ofrece 95,91% de acuerdo top-1 con latencia mínima, útil para tareas de clasificación, extracción y resumen donde no se necesita cadena de pensamiento; el modo `xhigh` se reserva para problemas complejos.
- Desarrollo y depuración de software asistida: el modelo puede razonar sobre trazas de error, sugerir parches y explicar código, con el drafter DFlash2 reduciendo la latencia de generación en producción local.
- Investigación en seguridad y análisis de código: el dominio `cyber` (92,78% de acuerdo) permite usarlo para revisión de vulnerabilidades y análisis estático asistido, siempre con supervisión humana.
- Prototipado de aplicaciones multimodales: al ser image-text-to-text con licencia Apache 2.0, sirve para construir demos de captioning, VQA o extracción de datos de imágenes sin depender de APIs externas.
- Evaluación de cuantizaciones: la ficha de fidelidad por dominio y por esfuerzo de razonamiento lo convierte en referencia para estudiar el impacto de la cuantización mixta en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de fidelidad de cuantización frente al modelo BF16 original:

| Dominio | Posiciones | KL mediana | KL media | Acuerdo top-1 | ΔNLL medio |
|---|---:|---:|---:|---:|---:|
| agentic | 6.587 | 0,00339 | 0,02347 | 95,11% | +0,00637 |
| coding | 35.853 | 0,00520 | 0,02420 | 94,51% | +0,00626 |
| cyber | 11.757 | 0,00765 | 0,06043 | 92,78% | +0,03157 |
| longctx | 15.216 | 0,01299 | 0,18873 | 89,37% | +0,00838 |
| reasoning | 20.855 | 0,00019 | 0,02099 | 96,18% | +0,00545 |
| vision | 332 | 0,00580 | 0,13310 | 89,46% | +0,02620 |
| **Global** | **90.600** | **0,00430** | **0,05614** | **93,83%** | **+0,00980** |

| Esfuerzo de razonamiento | Posiciones | KL mediana | KL media | Acuerdo top-1 | ΔNLL medio |
|---|---:|---:|---:|---:|---:|
| off | 4.306 | 0,00008 | 0,03574 | 95,91% | +0,01373 |
| low | 8.601 | 0,00285 | 0,04225 | 94,06% | +0,01482 |
| high | 18.862 | 0,00446 | 0,11389 | 92,68% | +0,01788 |
| xhigh | 58.831 | 0,00498 | 0,04115 | 94,02% | +0,00618 |

Aceptación de decodificación especulativa: 72,26% (cabeza MTP q8), 72,12% (sidecar q4 calibrado), 71,96% (RTN q4).

## Requisitos de hardware

- RAM unificada para inferencia base: 21,31 GiB (22,05 GiB con drafter DFlash2 activado). Recomendado Mac con 32 GB o 36 GB o más de Apple Silicon.
- Almacenamiento: 34,23 GiB de descarga total, de los cuales 11,92 GiB (tabla Engram/PLE) permanecen en SSD y nunca se cargan en RAM; 1,00 GiB adicionales corresponden a drafters opcionales.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 32 GB o superior.
- Opciones de despliegue: runtime Osaurus v1.0.17 o superior (requerido por `osaurus.json`); la librería es MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa (MTP y DFlash2) está orientada a reducir la latencia de generación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones completas de alternativas en la información proporcionada. Comparativa limitada a datos verificables:

| Modelo | Parámetros totales | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| OsaurusAI/Qwen4-35B-A3B-JANG_4M | 56.823.261.843 | 1M | Apache 2.0 | safetensors MLX (Osaurus) | Cuantización JANG v2 5,041 bpw; 21,31 GiB en RAM + 11,92 GiB en SSD |
| Qwen/Qwen4-35B-A3B (BF16) | No disponible | 1M | No disponible | safetensors | Modelo original; referencia de fidelidad (93,83% top-1) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | BF16 | Drafter de decodificación especulativa empaquetado (block_size=8) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros MoE multimodales cuantizados para Apple Silicon).

## Limitaciones y advertencias

- Pérdida de fidelidad medible: 93,83% de acuerdo top-1 global y KL mediana de 0,00430 frente a BF16; el dominio `longctx` es el más afectado (89,37% de acuerdo, KL media 0,18873) y `vision` presenta solo 332 posiciones de validación, por lo que su estimación es menos robusta.
- Dependencia de runtime propietario: requiere Osaurus v1.0.17 o superior; no es un checkpoint portable a vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en servidores Linux con GPU.
- Dependencia de SSD: la tabla Engram/PLE (11,92 GiB) se lee bajo demanda vía `pread`; el rendimiento depende de la velocidad del NVMe y puede degradarse en discos lentos o con poca caché.
- Exclusivo de Apple Silicon: la librería MLX y el layout de shards a 4 KiB están optimizados para chips M; no hay soporte documentado para otras plataformas.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe fuera del inglés sin evaluación adicional.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones de veracidad ni tasas de alucinación.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente debe verificarse de forma independiente; la model card no detalla condiciones adicionales.
- Fecha de creación futura (2026-12-04) y cero descargas/likes: el artefacto es muy reciente y carece de validación comunitaria independiente.
- El número de parámetros en safetensors (56.823.261.843) incluye la tabla Engram/PLE y no coincide con la denominación "35B-A3B" del modelo base; conviene no confundir parámetros totales con parámetros activos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_4M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Osaurus: https://osaurus.ai
