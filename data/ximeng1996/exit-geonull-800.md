# ximeng1996/Exit-GeoNull-800

## Resumen

Exit-GeoNull-800 es un modelo de grounding visual multimodal RGB-T (RGB más infrarrojo térmico) desarrollado por Ximeng Cheng y colaboradores, presentado junto al benchmark GeoNull y al artículo "GeoNull: Magnitude-Direction Decoupling in Cross-Modal Attention for RGB-T Visual Grounding". Se trata de un ajuste fino del modelo base LocateAnything-3B, que combina un backbone de texto Qwen2.5-3B-Instruct con un backbone visual MoonViT-SO-400M bajo la arquitectura `LocateAnythingForConditionalGeneration`.

El modelo resuelve la tarea de referring expression comprehension (REC) en escenarios multimodal RGB-T, es decir, localizar un objeto descrito en lenguaje natural combinando información de una imagen visible y su correspondiente imagen térmica. Su relevancia radica en que aborda la fusión cross-modal entre dos modalidades visuales heterogéneas mediante una innovación de atención denominada desacoplamiento magnitud-dirección, orientada a mejorar la precisión del grounding cuando una de las modalidades es degradada (baja iluminación, oclusión, condiciones adversas).

Con 3.593.760.446 parámetros totales y pesos en bfloat16 divididos en dos ficheros safetensors, el modelo se distribuye con código personalizado (`configuration_locateanything.py`, `modeling_locateanything.py`, `processing_locateanything.py`) y bajo licencia NVIDIA de uso exclusivamente no comercial para investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LocateAnythingForConditionalGeneration` (transformer multimodal con backbone de texto Qwen2ForCausalLM y vision MoonViT-SO-400M) |
| Parametros totales | 3.593.760.446 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (uso no comercial, solo investigación y evaluación) |
| Formato de pesos | safetensors (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`), bfloat16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de dos torres: un codificador visual MoonViT-SO-400M que procesa las imágenes RGB y térmicas, y un backbone de lenguaje Qwen2.5-3B-Instruct que recibe las representaciones visuales y genera la salida de grounding. La clase de modelo es `LocateAnythingForConditionalGeneration`, con código personalizado incluido en el repositorio, y el ajuste fino activa una salida single-stream (`single_stream_exit: true`), lo que implica que el modelo produce la localización en una única pasada de decodificación.

La innovación técnica central, descrita en el artículo asociado, es el desacoplamiento magnitud-dirección en la atención cross-modal, un mecanismo diseñado para separar la magnitud y la dirección de las representaciones al fusionar las modalidades RGB y térmica. El modelo se ajustó sobre el dataset RGB-T-REC (`ximeng1996/RGB-T-REC`). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Grounding visual RGB-T: localización de objetos descritos en lenguaje natural combinando imagen visible e infrarrojo térmico.
- Referring expression comprehension (REC): identificación de la región o caja delimitadora correspondiente a una expresión referencial.
- Fusión cross-modal RGB-térmica mediante atención con desacoplamiento magnitud-dirección.
- Procesamiento de imagen visible y térmica de forma conjunta (entrada multimodal de dos flujos visuales).
- Generación condicionada de localizaciones en una única pasada (single-stream exit).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: solo visión RGB-T según la documentación; otras capacidades no disponibles.

## Casos de uso

- Vigilancia nocturna y en baja iluminación: el modelo puede localizar objetos descritos en lenguaje natural combinando la imagen visible con la térmica, lo que resulta adecuado en escenarios donde la cámara RGB pierde información por falta de luz.
- Búsqueda y rescate: localización de personas u objetos descritos verbalmente en entornos con humo, niebla u oscuridad, aprovechando la modalidad térmica para mantener la precisión del grounding.
- Inspección industrial con cámaras duales: identificación de componentes o anomalías térmicas descritas por el operario, usando la imagen térmica como señal complementaria a la visible.
- Robótica de percepción multimodal: integración del modelo como módulo de grounding para que un robot localice objetos referidos por un humano en condiciones de iluminación variables.
- Evaluación de benchmarks RGB-T: uso del modelo como referencia o baseline en la evaluación del benchmark GeoNull y en comparaciones de investigación sobre grounding cross-modal.
- Automoción y sistemas ADAS en investigación: localización de peatones o vehículos descritos en lenguaje natural combinando cámaras visible y térmica en condiciones adversas.
- Investigación en fusión multimodal: análisis del efecto del desacoplamiento magnitud-dirección en la atención cross-modal mediante experimentos controlados sobre el dataset RGB-T-REC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 16 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en modelos con 16 GB o más de VRAM (RTX 4080, 4090, 3090); en GPUs de 8-12 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: al incluir código personalizado (`modeling_locateanything.py`, `processing_locateanything.py`), requiere cargarse con `trust_remote_code=True`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la documentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Exit-GeoNull-800 | 3.593.760.446 | no disponible | RGB-T (visible + térmico) | NVIDIA License (no comercial) | Hugging Face |
| LocateAnything-3B (modelo base) | ~3B (no confirmado) | no disponible | Visual grounding | no disponible | no disponible |
| Qwen2.5-3B-Instruct (backbone de texto) | ~3B | no disponible | Solo texto | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos ni de otros modelos RGB-T de grounding con los que contrastar rendimiento en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia NVIDIA de uso exclusivamente no comercial para investigación y evaluación; queda prohibido el uso comercial sin autorización expresa.
- El modelo está especializado en grounding visual RGB-T; no es un modelo de propósito general y carece de capacidades de tool calling o agentes.
- Requiere código personalizado (`trust_remote_code=True`), lo que implica revisar y confiar en el código del repositorio antes de ejecutarlo.
- No se documentan idiomas soportados ni comportamiento multilingüe; el backbone Qwen2.5-3B-Instruct sugiere capacidad multilingüe, pero no está confirmado para esta tarea.
- No se dispone de información sobre sesgos, tasas de alucinación ni robustez fuera de las condiciones del dataset RGB-T-REC.
- El artículo asociado está en revisión (2026), por lo que los resultados y el benchmark GeoNull aún no están validados por revisión por pares.
- Riesgo de sobreajuste al dominio del dataset de ajuste fino; el rendimiento en escenarios RGB-T fuera de distribución no está documentado.
- Alucinación de cajas delimitadoras o localizaciones incorrectas en expresiones ambiguas o con múltiples objetos similares; requiere validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ximeng1996/Exit-GeoNull-800
- Dataset RGB-T-REC: https://huggingface.co/datasets/ximeng1996/RGB-T-REC
- Licencia: https://github.com/chengximeng67/GeoNull/blob/main/LICENSE
- Repositorio del proyecto GeoNull: https://github.com/chengximeng67/GeoNull
