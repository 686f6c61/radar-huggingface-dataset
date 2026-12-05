# prithivMLmods/satellitedown-Qwen4-35B-A3B-NVFP4-Abliterated-GGUF

## Resumen

satellitedown-Qwen4-35B-A3B-NVFP4-Abliterated-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba (etiqueta qwen4) y publicado en versión NVFP4 por satellitedown. Esta variante concreta la ha generado prithivMLmods usando llama.cpp, empaquetando los pesos NVFP4 en un único fichero GGUF de 46 GB junto con los proyectores multimodales en BF16 y Q8_0.

El modelo base es una versión "abliterated" (descensurada) del cuantizado NVFP4 calibrado con Hessian de Integral-Inference sobre Qwen4-35B-A3B. La intervención de abliteración ortogonaliza únicamente 6 matrices BF16 `linear_attn.out_proj` (capas 24-26 y 36-38) contra direcciones de rechazo; el resto de pesos, incluidos los 30.720 matrices de expertos en NVFP4, la capa borrador MTP en FP8 y los fragmentos PLE, son idénticos byte a byte al modelo base.

La relevancia de esta ficha radica en que combina tres tendencias actuales: cuantización de precisión ultra-baja (FP4) específica para hardware Blackwell, arquitectura MoE con decodificación especulativa mediante multi-token prediction, y modificación de comportamiento (abliteración) manteniendo divergencia baja respecto al original (KLD 0.0289 en respuestas inofensivas). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con atención dispersa Qwen (QSA), capa MTP y proyector de visión |
| Parametros totales | 56.376.752.001 (dato safetensors del repo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos principales), mmproj-bf16, mmproj-q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en NVFP4 con MTP en FP8 y PLE shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con enrutamiento de expertos, atención dispersa Qwen (QSA) y una capa de multi-token prediction (MTP) que actúa como borrador para decodificación especulativa. Incorpora además un codificador de visión y proyector multimodal para tareas image-text-to-text. El cuantizado NVFP4 del que deriva esta versión fue calibrado con Hessian por Integral-Inference, manteniendo los 30.720 matrices de expertos en FP4 y la capa MTP en FP8.

La intervención de abliteración, de estilo Heretic, edita solo 6 matrices BF16 `linear_attn.out_proj` (capas 24-26 y 36-38), ortogonalizándolas contra direcciones de rechazo. No se aplican hooks en tiempo de ejecución. Según la model card, la divergencia respecto al base es baja: KLD 0.0289 en respuestas inofensivas y 0.0048 en texto general; la tasa de rechazo en `harmful_behaviors` cae del ~98% al 6,7% con el razonamiento desactivado, mientras que las puntuaciones de matemáticas, código y conocimiento se mantienen sin cambios. No se dispone de datos sobre número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante proyector multimodal.
- Razonamiento y matemáticas (según la model card, sin degradación respecto al base).
- Generación de código.
- Decodificación especulativa mediante capa MTP (multi-token prediction).
- Comportamiento descensurado: tasa de rechazo reducida (~6,7% en `harmful_behaviors`).
- Soporte de inferencia en SGLang (con DFlash2), vLLM, TensorRT-LLM y qwengine sobre GPUs Blackwell.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede mantener diálogos multi-turno en estaciones de trabajo con GPU Blackwell, usando el GGUF NVFP4 con llama-server y el proyector mmproj para entradas de imagen.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o páginas escaneadas combinando el codificador de visión con el LLM.
- Generación de código en pipelines: puede integrarse vía vLLM o TensorRT-LLM para autocompletado y revisión de código, aprovechando la capa MTP para reducir latencia en decodificación.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar direcciones de rechazo y comportamiento del modelo sin censura, con divergencia medida respecto al base (KLD 0.0289).
- Despliegue en hardware de consumo de gama alta: el formato NVFP4 está pensado para RTX 50-series y RTX Pro 6000, lo que facilita ejecución local con llama.cpp.
- Evaluación de cuantización FP4: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de matemáticas, código y conocimiento.
- Prototipado multimodal sin hooks: al no requerir hooks en runtime, simplifica el despliegue en SGLang o vLLM para demos de visión-lenguaje.

## Benchmarks y rendimiento

La model card no incluye tablas de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo se reportan métricas de divergencia y tasa de rechazo:

| Metrica | Valor |
|---|---|
| KLD en respuestas inofensivas | 0.0289 |
| KLD en texto general | 0.0048 |
| Tasa de rechazo en `harmful_behaviors` (razonamiento off) | 6,7% (base ~98%) |
| Matemáticas, código y conocimiento | sin cambios respecto al base (sin cifras) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF principal ocupa 46 GB; se recomienda al menos 48 GB de VRAM para cargarlo completo, más el proyector (903 MB en BF16 o 614 MB en Q8_0).
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX Pro 6000, RTX 50-series, B200 y B300 (según la model card). El formato NVFP4 requiere soporte de FP4 en el motor de inferencia.
- GPU de consumo: cabe en RTX 5090 (32 GB) solo con offloading parcial o cuantizaciones adicionales no incluidas en este repo; en RTX Pro 6000 (96 GB) cabe holgadamente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), SGLang con DFlash2, vLLM, TensorRT-LLM y qwengine.
- Latencia y throughput: no disponibles; la capa MTP está pensada para decodificación especulativa y reducción de latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| satellitedown-Qwen4-35B-A3B-NVFP4-Abliterated-GGUF (este) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated (base) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 en HF |
| Qwen4-35B-A3B (original, sin abliterar) | 56,4B totales / 3B activos | no disponible | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de divergencia y rechazo indicadas.

## Limitaciones y advertencias

- El modelo está descensurado (abliterated): la tasa de rechazo baja al 6,7%, por lo que puede generar contenido dañino; no es adecuado para despliegues sin filtros de seguridad externos.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los LLM; no se han publicado evaluaciones de factualidad.
- La cuantización NVFP4 requiere hardware Blackwell y motores compatibles; en GPUs anteriores puede no funcionar o degradar el rendimiento.
- El tamaño del fichero (46 GB) limita el despliegue a GPUs de gama alta o configuraciones con offloading.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- No se dispone de información sobre sesgos específicos ni sobre la longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/satellitedown-Qwen4-35B-A3B-NVFP4-Abliterated-GGUF
- Modelo base: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
