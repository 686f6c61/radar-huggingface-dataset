# shardiolabs/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) cuantizado en FP8, con 35.000 millones de parámetros nominales en la nomenclatura del modelo (A3B indica 3.000 millones de parámetros activos por token) y un total real de pesos de 56.823.261.843 parámetros según los metadatos del Hub. El modelo original pertenece a la familia Qwen4, desarrollada por Alibaba Cloud (Qwen Team), y esta ficha corresponde a una redistribución hecha por el usuario `shardiolabs` (el README interno referencia `capyctl/Qwen4-35B-A3B-FP8`) que empaqueta el modelo base `Qwen/Qwen4-35B-A3B-FP8` en una revisión fijada (`96ea0a8503cae69ab63ba4710bce595e50d2998e`) para que funcione con `vLLM 0.35.0` y `SGLang 1.0.0` estándar sin necesidad de `trust_remote_code`.

La relevancia de este repositorio es fundamentalmente de compatibilidad de despliegue: los pesos son copias byte a byte idénticas a los del modelo original (33 shards `.safetensors`), pero se renombran los `model_type` y `architectures` en `config.json` (`qwen4_moe` → `qwen4_exp`, `Qwen4MoeForConditionalGeneration` → `Qwen4ExpForConditionalGeneration`) para que coincidan con el registro nativo de los motores de inferencia, y se promocionan los ficheros de tokenizer compatibles a la raíz del repositorio eliminando código Python personalizado.

El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 60,2 GB, y está orientado a despliegues de inferencia de alto rendimiento en entornos que requieran ejecución sin código remoto. El repositorio tiene 31 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con componente de texto y componente de visión; `model_type` renombrado a `qwen4_exp`, `qwen4_exp_text` y `qwen4_exp_vision` |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nomenclatura comercial 35B |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato nativo del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards `.safetensors` + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts con dos torres declaradas en la configuración: una torre de texto (`text_config`) y una torre de visión (`vision_config`), lo que implica capacidades multimodales de entrada de imagen. El sufijo A3B indica que, de los 56.823.261.843 parámetros totales, aproximadamente 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. El modelo se distribuye en formato FP8, una cuantización de 8 bits de punto flotante que reduce a la mitad el espacio de pesos respecto a BF16/FP16 y suele aprovecharse con kernels nativos en GPUs Hopper (H100/H200) y Blackwell.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron etapas de RLHF, DPO o similar. Tampoco se documentan innovaciones técnicas concretas de entrenamiento en la información proporcionada. La única modificación respecto al modelo original es de empaquetado: renombrado de `model_type`/`architectures` para compatibilidad con `vLLM 0.35.0` y `SGLang 1.0.0`, y promoción de los ficheros de tokenizer compatibles (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.jinja`) a la raíz, omitiendo ficheros `.py` personalizados para evitar ejecución de código remoto.

## Capacidades

- Generación de texto en un modelo MoE con 3B parámetros activos por token.
- Capacidad multimodal de visión, inferida de la presencia de `vision_config` en la configuración del modelo.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible, pero esperable en un modelo de la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.
- Compatibilidad de despliegue con `vLLM 0.35.0` y `SGLang 1.0.0` sin `trust_remote_code`.

## Casos de uso

- Despliegue de inferencia en producción con vLLM: el repositorio está específicamente empaquetado para `vLLM 0.35.0` con `trust_remote_code=False`, lo que permite levantar un servidor OpenAI-compatible sin ejecutar código Python remoto del repositorio, un requisito habitual en entornos corporativos con políticas de seguridad estrictas.
- Servicio de chat multimodal: la presencia de torre de visión permite atender consultas con imagen y texto en un único modelo, útil en aplicaciones de análisis documental o asistencia visual.
- Inferencia de alto rendimiento con SGLang: la compatibilidad nativa con `SGLang 1.0.0` permite usar técnicas de serving optimizadas (como prefix caching y batching estructurado) sin adaptadores personalizados.
- Evaluación comparativa de cuantización FP8: al ser una copia byte a byte de los pesos originales con solo cambios de configuración, sirve como referencia para medir el impacto de FP8 frente a BF16 en tareas de razonamiento y generación.
- Procesamiento de grandes volúmenes de texto con coste reducido: los 3B parámetros activos por token permiten throughput elevado en GPUs de gama alta, adecuado para pipelines de clasificación, resumen o extracción de información a escala.
- Integración en flujos de agentes con tool calling: si el modelo base Qwen4 soporta function calling (no confirmado en esta ficha), el despliegue vía vLLM/SGLang facilita exponerlo como backend de agentes mediante la API compatible con OpenAI.
- Reproducibilidad de despliegues: la revisión fijada del modelo base (`96ea0a85...`) permite reconstruir entornos deterministas en CI/CD o entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en safetensors FP8, por lo que se necesita al menos ~60 GB de VRAM para cargar los pesos completos sin cuantización adicional; con cuantizaciones posteriores (por ejemplo, 4 bits) podría reducirse a ~30-35 GB, aunque no se documentan dichos formatos en el repositorio.
- GPU recomendadas: GPUs con soporte nativo de FP8 y al menos 80 GB de VRAM, como NVIDIA H100, H200 o B200. Una A100 de 80 GB podría cargar los pesos, pero carece de kernels FP8 nativos y requeriría de-cuantización a BF16 (lo que duplicaría el uso de memoria a ~113 GB, inviable en una sola A100 80 GB).
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB, RTX 5090 con 32 GB) en FP8 sin cuantización adicional agresiva; no se proporcionan pesos GGUF en este repositorio.
- Opciones de despliegue: `vLLM 0.35.0` y `SGLang 1.0.0` (compatibilidad explícita documentada); `llama.cpp`, Ollama o TGI no están confirmados para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shardiolabs/Qwen4-35B-A3B-FP8 | 56.823.261.843 | ~3B (sufijo A3B) | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56.823.261.843 | ~3B (sufijo A3B) | no disponible | apache-2.0 | Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al modelo base `Qwen/Qwen4-35B-A3B-FP8`, del que este repositorio es una copia con cambios de configuración para compatibilidad con vLLM y SGLang. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, presenta riesgo de alucinación, pero no hay evaluación publicada en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; el repositorio es una redistribución modificada de un modelo de Alibaba Cloud, por lo que conviene conservar los avisos de copyright del modelo base.
- Caveat de producción: el repositorio es una redistribución de terceros (`shardiolabs`, README interno de `capyctl`) con 0 likes y 31 descargas; no es el repositorio oficial de Qwen. Aunque el README afirma que los pesos son byte a byte idénticos, en producción conviene verificar los hashes frente al repositorio oficial `Qwen/Qwen4-35B-A3B-FP8` en la revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`.
- Compatibilidad: solo se declara compatibilidad con `vLLM 0.35.0` y `SGLang 1.0.0`; otras versiones o motores pueden requerir ajustes de configuración.
- Requisito de hardware: el formato FP8 exige GPUs con soporte nativo (Hopper o superior) para un rendimiento razonable; en GPUs Ampere o anteriores el modelo puede no cargar o degradar su rendimiento.
- Dependencia de `trust_remote_code=False`: el repositorio elimina ficheros `.py` personalizados, por lo que no se puede usar con motores que dependan de código remoto del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shardiolabs/Qwen4-35B-A3B-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión fijada del modelo base: `96ea0a8503cae69ab63ba4710bce595e50d2998e`
- Repositorio referenciado en el README: `capyctl/Qwen4-35B-A3B-FP8` (no se proporciona URL directa en la información disponible)
