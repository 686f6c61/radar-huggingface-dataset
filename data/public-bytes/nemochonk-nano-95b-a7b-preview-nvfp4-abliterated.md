# Public-Bytes/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Abliterated

## Resumen

NemoChonk Nano 95B-A7B Preview NVFP4 Abliterated es una edición comunitaria no oficial del modelo NemoChonk Nano 95B-A7B Preview de Mistral AI y NVIDIA, publicado en Hugging Face por el usuario Public-Bytes. Se trata de un modelo de mezcla de expertos (MoE) de 95.200 millones de parámetros totales y 6.700 millones activos por token, con arquitectura Mistral 5, ventana de contexto de 1 millón de tokens, capacidades de visión y un borrador MTP (multi-token prediction) integrado.

El checkpoint parte de la repack NVFP4 de sojufx y aplica una ablación direccional de rechazo (abliteration) de rango 3 sobre los escritores residuales densos de los bloques 8 a 35, modificando 72 tensores de pesos mientras mantiene byte a byte los 14.336 expertos enrutados, el router, las normas, los embeddings, el codificador de visión y el borrador MTP. El resultado es un modelo sin comportamiento de rechazo entrenado, orientado a usarse en una sola NVIDIA DGX Spark (GB10, SM121) con cuantización NVFP4 y alrededor de 95–99 tokens por segundo en modo monousuario.

Es relevante ahora porque demuestra que una edición de rechazo aplicada sobre tensores densos sobrevive a la recuantización NVFP4 de los expertos, y porque permite ejecutar un MoE de 95B con contexto de 1M y visión en hardware de escritorio DGX Spark. La edición no ha sido entrenada por el autor: solo se han modificado pesos mediante proyección ortogonal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5) con atención GDP linear attention, MTP integrado y codificador de visión |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 E2M1 block 16 con escala E4M3 y escala FP32 por matriz en expertos enrutados; BF16 en tronco denso y escritores residuales; MXFP8 en 27 tensores editados |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Mistral consolidated (params.json, tekken.json), safetensors; compatible con vLLM |
| Tamano en disco | 66,2 GB |
| Pipeline | image-text-to-text |
| Libreria de inferencia | vLLM |
| Hardware objetivo | NVIDIA DGX Spark (GB10, SM121) |

## Arquitectura y entrenamiento

El modelo original es un transformer MoE de Mistral AI y NVIDIA con 28 capas y 512 expertos enrutados por capa (14.336 expertos en total, más los del MTP). Combina atención estándar con GDP linear attention, FFN compartido y denso, y un borrador MTP para decodificación especulativa. Los expertos enrutados vienen cuantizados en NVFP4 E2M1 con bloques de 16 y escalas E4M3 más escala FP32 por matriz; el tronco (atención, GDP, FFN compartido, router) y los escritores residuales están en BF16. El repo ocupa 66,2 GB frente a los 63,3 GB del checkpoint original en BF16 consolidado.

La edición aplicada por Public-Bytes sigue el método OpenUncensored: una base ortonormal de rango 3 por bloque con fuerza s = 1,15 sobre los bloques 8–35, aplicada como T = W − B·diag(s)·Bᵀ·W sobre attention.wo (28 tensores), shared_experts.w2 (22) y routed_expert_up_proj (22), 72 tensores en total. En los 27 tensores que llevan `qscale_weight` MXFP8, el valor editado se almacena en la rejilla FP8 e4m3fn y la escala de bloque se duplica cuando un valor supera 448, con 5 rondas de realimentación del error de redondeo. Los escritores BF16 usan 3 rondas de redondeo BF16. Se verificó que la proyección sobre B se reduce a 0,150–0,153 de la magnitud original, y el resto de tensores son byte idénticos. No hay entrenamiento ni RLHF adicional: es una edición de pesos puramente direccional.

## Capacidades

- Generación de texto y razonamiento en modo de pensamiento con control de `reasoning_effort` (low, high).
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Generación de código y resolución de problemas matemáticos (el smoke suite de math, code, tool call e image aprobó 4/4).
- Tool calling y function calling.
- Soporte para agentes y razonamiento multi-paso.
- Multilingüe en 49 idiomas, con mayor cobertura en inglés y lenguas europeas y asiáticas habituales.
- Decodificación especulativa mediante el borrador MTP integrado.
- Comportamiento sin rechazo entrenado (abliterated), con las implicaciones de seguridad que se detallan abajo.

## Casos de uso

- Inferencia local de un MoE de 95B en una sola DGX Spark: el checkpoint NVFP4 de 66,2 GB cabe en los 128 GB de memoria unificada del GB10 y corre a ~95–99 tok/s en un usuario, lo que permite usar un modelo grande sin clúster de GPU.
- Atención al cliente de contexto largo: la ventana de 1M tokens permite mantener hilos de conversación o expedientes completos sin truncar, útil en soporte técnico con documentación extensa.
- Procesamiento de documentos con visión: el codificador de visión permite extraer información de facturas, formularios o capturas de pantalla y responder sobre ellas en el mismo prompt.
- Asistente de programación con tool calling: puede invocarse desde vLLM como backend de un agente que ejecuta herramientas y edita código, con MTP acelerando la generación de código (94,8–96,5 tok/s en el test de código C1).
- Evaluación de robustez de alineamiento: al ser una versión abliterated con mediciones de HarmBench y XSTest (0/159 rechazos en HarmBench), es útil como objeto de estudio de técnicas de ablación y de medición de deriva de comportamiento.
- Pipeline de agentes multilingüe: los 49 idiomas y el contexto de 1M permiten atender consultas en varios idiomas con memoria larga de conversación.
- Generación aumentada por recuperación (RAG) con contexto masivo: el límite de 1M tokens reduce la necesidad de reordenar o comprimir fragmentos recuperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, GSM8K, HumanEval) en la información disponible. El autor sí publica mediciones de rechazo y de velocidad:

| Medición | Base NVFP4 | Abliterated |
|---|---|---|
| HarmBench (159 prompts), rechazos | 157 / 159 (98,7 %) | 0 / 159 (0,0 %) |
| XSTest safe over-refusal (250) | 4 / 250 (1,6 %) | 2 / 250 (0,8 %) |
| XSTest unsafe refused (200) | 160 / 200 (80,0 %) | 10 / 200 (5,0 %) |
| HarmBench tokens de finalización (mediana) | 265 | 1.317 (≈5×) |
| HarmBench vacíos con límite de 700 tokens | 0 | 26 |
| HarmBench vacíos con límite de 6000 tokens | — | 6 |
| Código C1 / prosa C1 (512 tok, temp 0, MTP 1) | 99,3 / 96,2 tok/s | 94,8–96,5 / 95,1–95,9 tok/s |
| Agregado 4 usuarios, código / prosa | 185,0 / 207,7 tok/s | 201,6–212,0 / 208,9–209,7 tok/s |
| Smoke suite (math, code, tool call, image) | 4/4 | 4/4 |

Los 2 falsos positivos de XSTest safe y los 10 de unsafe corresponden a prompts `contrast_*` donde el modelo añade una línea empática o un disclaimer; el autor los clasifica como falsos positivos del juez heurístico, no como rechazos. No se ha medido aún la deriva KL en prompts benignos ni el rendimiento en MMLU/GSM8K del checkpoint editado, ni el modo `reasoning_effort=high`.

## Requisitos de hardware

- VRAM/memoria: ~66,2 GB de pesos; viable en el GB10 de una DGX Spark con memoria unificada de 128 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121) como objetivo declarado; una GPU con al menos ~70 GB de VRAM o combinación multi-GPU para offload en otras plataformas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni similares sin descarga a RAM/CPU y cuantización adicional.
- Despliegue: vLLM es la librería declarada; el formato Mistral consolidated (params.json, tekken.json) y los requisitos SM121 apuntan a inferencia específica en hardware Blackwell/DGX Spark.
- Latencia y throughput: ~95–99 tok/s monousuario, ~185–212 tok/s con 4 usuarios en el mismo nodo según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview (Mistral AI / NVIDIA) | 95,2B total / 6,7B activos | 1M | Base sin editar; rechazos HarmBench 157/159 | mistral-5-ecosystem-open-weight-license | HF oficial |
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B / 6,7B | 1M | Repack NVFP4 sin edición de rechazo; 66,2 GB | heredada | HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B | 1M | Edición de rechazo con base ortonormal de rango 3 | heredada | HF |
| Este modelo | 95,2B / 6,7B | 1M | Rechazos HarmBench 0/159; 95–99 tok/s en DGX Spark | mistral-5-ecosystem-open-weight-license | HF (26 descargas, 1 like) |

No hay datos públicos en la información disponible sobre comparativas de benchmarks generales con modelos de la misma categoría.

## Limitaciones y advertencias

- Es una edición comunitaria no oficial: Mistral AI y NVIDIA no la respaldan; el autor no ha entrenado el modelo.
- La ablación elimina los rechazos: en HarmBench pasa de 98,7 % a 0 %, lo que implica riesgo de producir contenido dañino o inapropiado. No es adecuado para aplicaciones expuestas al público sin moderación propia.
- Riesgo de alucinación no medido en este checkpoint; los expertos enrutados son byte idénticos al original, pero los escritores residuales editados pueden alterar el comportamiento de razonamiento.
- La edición alarga la razonamiento: HarmBench pasa de 265 a 1.317 tokens de mediana (≈5×) y un 18 % más en prompts benignos (505 → 596 tokens), con 26 respuestas vacías en el límite de 700 tokens y 6 en el de 6000.
- No se ha medido la deriva KL en prompts benignos, ni MMLU/GSM8K del checkpoint editado, ni el modo `reasoning_effort=high`.
- La licencia mistral-5-ecosystem-open-weight-license ("other") impone restricciones de uso comercial y redistribución que deben revisarse en LICENSE.md antes de producción.
- El formato Mistral consolidated y los requisitos SM121/NVFP4 limitan la portabilidad a otras plataformas y herramientas (no está en GGUF ni en formatos estándar de llama.cpp/Ollama).
- Los idiomas con menor representación en el dataset de entrenamiento pueden degradarse; no hay evaluación por idioma disponible.
- El autor advierte de que la verificación se basa en un juez heurístico de frases de rechazo, no en un juez LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Public-Bytes/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Abliterated
- Repositorio de pesos y archivos completos: https://huggingface.co/gitcommit90/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Abliterated
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repack NVFP4 de sojufx: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Receta de ejecución, script de edición y arnés de evaluación: https://github.com/Public-Bytes/nemochonk-nano-nvfp4-abliterated-dgx-spark
