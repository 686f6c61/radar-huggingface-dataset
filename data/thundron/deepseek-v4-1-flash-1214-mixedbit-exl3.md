# thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-MixedBit-EXL3 es una cuantización mixta en formato EXL3 del checkpoint oficial DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 543B parámetros totales, 384 expertos enrutados más un experto compartido y 6 expertos activos por token, distribuido bajo licencia MIT por deepseek-ai. Esta variante reduce el núcleo FP8/MXFP4 original de aproximadamente 245 GB a 94,2 GB (87,8 GiB) mediante cuantización EXL3 de precisión mixta, manteniendo los sidecars de memoria Engram en un formato propietario `.hple` de 72 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 543B parámetros en hardware de consumo de gama alta, como un Apple M4 Max con 128 GB de memoria unificada, gracias a la combinación de cuantización agresiva de los expertos enrutados (media de 1,22 bits por peso) y un motor de inferencia especializado (`zord-engine`) con despacho Metal de expertos activos de copia cero. El coste de esta compresión es notable: la perplejidad en WikiText-2 sube un 115,56 % respecto al checkpoint nativo y la divergencia KL media es de 0,9116 nats, con una coincidencia top-1 del 68,4 % frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos enrutados + 1 compartido, 6 activos por token) con memoria Engram y draft multi-token DSpark |
| Parametros totales | 543B (modelo base) |
| Parametros activos | 6 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixta: 5,0 bpw en 40 shards densos (`mul1`), 1,0/1,5/2,0 bpw en 40 shards enrutados (media 1,22 bpw); sidecars Engram a 3,0 bpw en `.hple` |
| Idiomas soportados | no disponible (la model card reporta 4/4 en suite multilingüe sin detallar idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3) + `.hple` (Engram) + `engram-token-map.u32` + `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos con 543B parámetros totales, 384 expertos enrutados por capa más un experto compartido, y 6 expertos activos por token. Incorpora dos componentes diferenciales: una memoria condicional escalable denominada Engram, documentada en el paper arXiv:2601.07372, y pesos de draft multi-token DSpark, presumiblemente para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Esta cuantización concreta se generó directamente desde el checkpoint oficial FP8/MXFP4 sin adaptadores, sin abliteración y sin cuantización cruzada. El layout separa 40 shards densos a 5,0 bpw de 40 shards enrutados con precisión variable entre 1,0 y 2,0 bpw, lo que da una media de 1,22 bpw en los 384 expertos por capa. La cabeza de vocabulario (`dense-40.safetensors`) y los pesos DSpark son ficheros independientes. Los sidecars Engram se ofrecen en dos formatos: `.hple` propietario (72 GB, solo legible por `zord-engine`) y `engram-upstream-*.safetensors` en FP8 (unos 203 GB, compatible con ExLlamaV3). Las variantes Megazord y Megazord-Abliterated reutilizan byte a byte los 40 shards enrutados de esta versión.

## Capacidades

- Generación de texto conversacional y de un solo turno, con pipeline `text-generation`.
- Razonamiento matemático y generación de código: la model card reporta 10/10 (100 %) en una suite retenida de Math/Code/Factual bajo decodificación greedy.
- Capacidades multilingües: 4/4 (100 %) en la suite multilingüe de evaluación del autor, sin detalle de idiomas concretos.
- Memoria condicional Engram para recuperación de n-gramas y contexto extendido mediante lookup escalable.
- Decodificación especulativa mediante pesos draft DSpark multi-token.
- Servidor compatible con la API de OpenAI a través de `zord-engine serve`.
- Baja tasa de falsos rechazos: 0 % en sondas benignas de seguridad y creatividad según el autor.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso explícito en la información disponible.

## Casos de uso

- Inferencia local de un modelo de 543B en estación de trabajo Apple Silicon: con 94,2 GB de pesos más 72 GB de sidecars Engram en disco y unos 11,7 GB de RSS activo en Metal, un M4 Max de 128 GB puede ejecutar el modelo sin swap, algo inviable con el checkpoint FP8 original de 245 GB.
- Evaluación de fidelidad de cuantización: investigadores que comparan variantes EXL3 (MixedBit, Megazord, Abliterated) pueden medir perplejidad, KL y coincidencia top-1 frente al nativo usando el mismo motor y el mismo conjunto WikiText-2.
- Despliegue de servidor OpenAI-compatible en GPUs Vulkan: `zord-engine serve --backend vulkan` expone el modelo como endpoint HTTP para integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Investigación sobre memoria Engram: el formato `.hple` y el `engram-token-map.u32` permiten estudiar el impacto de la memoria condicional por lookup en tareas de recuperación de n-gramas y contexto largo.
- Prototipado de decodificación especulativa con DSpark: los pesos draft separados permiten experimentar con decodificación multi-token especulativa sobre un MoE grande cuantizado.
- Benchmarking de motores de inferencia: la ficha proporciona cifras de referencia (3,30 tok/s de media, 3,42 tok/s de pico en M4 Max) útiles para comparar `zord-engine` frente a ExLlamaV3 u otros backends.
- Educación y experimentación con MoE a gran escala: permite a desarrolladores sin clúster inspeccionar el comportamiento de un MoE de 384 expertos y 6 activos por token en hardware personal.

## Benchmarks y rendimiento

Evaluación del autor en Apple M4 Max (128 GB de memoria unificada) con `zord-engine` v1.27.2, backend Metal, despacho de expertos activos de copia cero, 11,7 GB de RSS activo y cero swap. Perplejidad y KL exacta sobre WikiText-2-raw-v1 test (4 × 512 = 2.044 posiciones) frente al checkpoint nativo FP8/MXFP4.

| Variante | Huella (pesos + Engram) | zord-engine Metal (media / pico) | WikiText-2 PPL | ΔPPL | KL media (nats) | Top-1 / Top-5 vs nativo | Math·Code / Multilingüe |
|---|---|---|---|---|---|---|---|
| Nativo FP8/MXFP4 (referencia) | ~245 GB + 203 GB Engram | — | 3,2385 | — | 0,0000 | 100 % / 100 % | — |
| MixedBit-EXL3 | 94,2 GB + 72 GB `.hple` | 3,30 / 3,42 tok/s | 6,9809 | +115,56 % | 0,9116 ± 0,0299 | 68,4 % / 91,4 % | 100 % / 100 % |
| Megazord-EXL3 | 94,2 GB + 72 GB `.hple` | 3,13 / 3,40 tok/s | 6,9612 | +114,95 % | 0,9090 ± 0,0301 | 68,9 % / 91,3 % | 100 % / 100 % |
| Megazord-Abliterated-EXL3 | 94,2 GB + 72 GB `.hple` | 3,13 / 3,42 tok/s | 7,0597 | +117,99 % | 0,9216 ± 0,0305 | 68,1 % / 90,9 % | 100 % / 100 % |

Las tres variantes EXL3 obtuvieron 10/10 (100 %) en la suite retenida de Math/Code/Factual, 4/4 (100 %) en multilingüe y 0 % de falsos rechazos en sondas benignas de seguridad y creatividad bajo decodificación greedy. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: 94,2 GB de pesos EXL3 más 72 GB de sidecars Engram en `.hple` (transmitidos desde disco). El autor reporta 11,7 GB de RSS activo en Metal con despacho de expertos de copia cero.
- Para la ruta upstream ExLlamaV3 se necesitan además los sidecars FP8 `engram-upstream-*` (~203 GB), lo que eleva el almacenamiento total muy por encima de los 373,9 GB del repo.
- GPU recomendadas: el autor solo documenta Apple M4 Max de 128 GB de memoria unificada con backend Metal. Para GPUs Vulkan se indica `--backend vulkan` en `zord-engine`, sin modelo de GPU ni VRAM mínima especificados.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 128 GB (M4 Max) según la evaluación del autor. No hay datos para RTX 4090 (24 GB), A100 (80 GB) ni H100 (80 GB); por el tamaño de pesos (94,2 GB) no cabría en una sola GPU de 80 GB sin descarga a disco o sharding.
- Opciones de despliegue: `zord-engine` v1.27.1+ (backend Metal en Apple Silicon o Vulkan en GPUs Vulkan), con modo `run` y servidor OpenAI-compatible `serve`. ExLlamaV3 con soporte `DeepseekV41ForCausalLM` para la ruta upstream (no lee `.hple`, requiere los sidecars FP8).
- Latencia y throughput: 3,30 tok/s de media y 3,42 tok/s de pico en M4 Max con `zord-engine` Metal para MixedBit-EXL3; 3,13/3,40 tok/s para Megazord-EXL3 y 3,13/3,42 tok/s para Megazord-Abliterated-EXL3.
- Descarga: usar `hf download` excluyendo `engram-upstream-*.safetensors` (ruta `zord-engine`) o excluyendo `*.hple` (ruta ExLlamaV3), y verificar `SHA256SUMS` tras la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MixedBit-EXL3 (esta ficha) | 543B totales, 6 activos/token | no disponible | WikiText-2 PPL 6,9809; KL 0,9116; 3,30 tok/s en M4 Max | MIT | Hugging Face, 737 descargas, 1 like |
| DeepSeek-V4.1-Flash-1214-Megazord-EXL3 | 543B totales, 6 activos/token | no disponible | WikiText-2 PPL 6,9612; KL 0,9090; 3,13 tok/s en M4 Max | MIT | Hugging Face (mismo autor) |
| DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3 | 543B totales, 6 activos/token | no disponible | WikiText-2 PPL 7,0597; KL 0,9216; 3,13 tok/s en M4 Max | MIT | Hugging Face (mismo autor) |
| DeepSeek-V4.1-Flash-1214 nativo FP8/MXFP4 | 543B totales, 6 activos/token | no disponible | WikiText-2 PPL 3,2385 (referencia); ~245 GB + 203 GB Engram | MIT | Hugging Face (deepseek-ai) |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~500B cuantizados) en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad significativa: la perplejidad sube un 115,56 % respecto al nativo y la coincidencia top-1 cae al 68,4 %; la KL media de 0,9116 nats indica divergencia sustancial en la distribución de salida.
- Los expertos enrutados están cuantizados a 1,0–2,0 bpw (media 1,22 bpw), precisión muy agresiva que puede degradar tareas sensibles a matices.
- El formato `.hple` de los sidecars Engram es propietario de `zord-engine`; ExLlamaV3 no lo lee y exige descargar los sidecars FP8 (~203 GB adicionales).
- Requiere `zord-engine` v1.27.1+ o ExLlamaV3 con soporte `DeepseekV41ForCausalLM`; no hay soporte documentado en llama.cpp, vLLM, TGI ni Ollama.
- El throughput de 3,30 tok/s en M4 Max es bajo para aplicaciones interactivas en tiempo real.
- El repositorio ocupa 373,9 GB por incluir ambas rutas de sidecars Engram; hay que excluir explícitamente los ficheros no necesarios al descargar.
- Riesgo de alucinación no cuantificado en la información disponible; la evaluación se limita a 2.044 posiciones de WikiText-2 y suites reducidas (10 ítems Math/Code/Factual, 4 multilingüe).
- El autor no documenta sesgos conocidos, idiomas soportados ni longitud de contexto.
- Licencia MIT del modelo base y de la cuantización: permite uso comercial, pero el modelo base es de terceros (deepseek-ai) y conviene verificar sus términos.
- La model card incluye un aviso de que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-MixedBit-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Megazord-EXL3: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-EXL3
- Variante Megazord-Abliterated-EXL3: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-EXL3
- Motor zord-engine: https://github.com/thundron/zord-engine
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Paper Engram (arXiv:2601.07372): https://arxiv.org/abs/2601.07372
