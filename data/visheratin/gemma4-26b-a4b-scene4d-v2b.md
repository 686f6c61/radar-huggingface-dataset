# visheratin/gemma4-26b-a4b-scene4d-v2b

## Resumen

`gemma4-26b-a4b-scene4d-v2b` es un ajuste fino supervisado (SFT) del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario visheratin en el marco de la competición White Circle Halo (pista `ft-gemma`). El modelo está especializado en comprensión de escenas 4D: a partir de imágenes y texto, genera representaciones estructuradas de escenas con componentes como `compile_4d`, `edit_4d` y `coverage_4d`. Se trata de un checkpoint intermedio de la etapa 1 (LoRA fusionado) que sirve como inicialización para la etapa 2 SMPO del mismo autor.

Arquitectura basada en Gemma 4, con aproximadamente 25.800 millones de parámetros totales según los pesos en safetensors. El nombre "A4B" sugiere una variante con aproximadamente 4.000 millones de parámetros activos (mezcla de expertos), aunque la model card no detalla explícitamente la configuración MoE. El modelo parte del checkpoint instruct de Gemma 4 y hereda sus capacidades generales de razonamiento, matemáticas y conocimiento, que el autor evalúa como prácticamente intactas tras el ajuste (0,926 frente a 0,932 del base en el conjunto general de 500 ítems).

La relevancia de este modelo es doble: por un lado, demuestra que un ajuste LoRA selectivo (torre de visión congelada) sobre un VLM grande puede mejorar drásticamente tareas estructuradas específicas de dominio (de 0,2477 a 0,6045 en la métrica agregada `eval_v2`); por otro, sirve como referencia reproducible de un pipeline completo de SFT más optimización de preferencias (SMPO) para comprensión de escenas 4D, con datasets, configuración de entrenamiento y evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Gemma 4, variante A4B (presumiblemente MoE con ~4B activos; no confirmado en la model card) |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B, sin confirmación oficial) |
| Longitud de contexto | 16.384 tokens (max_length usado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLM `google/gemma-4-26B-A4B-it`. El entrenamiento se realizó con White Circle Halo 1.3.0 sobre el dataset `visheratin/halo-scene4d-v2` (14.899 filas de entrenamiento y 120 de test) más fragmentos de imagen en `visheratin/halo-scene4d-sft`. Se aplicó LoRA con r=64, alpha=128, dropout de 0,05 y objetivos en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; la torre de visión (`vision_tower`) y `embed_vision` permanecieron congeladas. El schedule fue de 3 épocas (2.793 pasos), coseno con lr=1e-4, batch efectivo de 16, `max_length=16384` y semilla 42, con un coste aproximado de 7,1 horas en una H200.

Una innovación técnica destacable es el arreglo de la función de pérdida: se aplicó pérdida promediada por token únicamente sobre la parte de completion mediante un hook (`scene4d/train/halo_hook/sitecustomize.py`, con `accepts_loss_kwargs = True`). El checkpoint resultante es el punto de inicialización exacto de la etapa 2 SMPO (`visheratin/gemma4-26b-a4b-scene4d-v2b-smpo`), que según el autor ofrece el mejor rendimiento global, especialmente en la dirección de cámara `coverage_4d`.

## Capacidades

- Comprensión de escenas 4D a partir de imágenes y texto, generando salidas estructuradas en los esquemas `compile_4d`, `edit_4d` y `coverage_4d`.
- Generación de texto conversacional multimodal (pipeline `image-text-to-text`).
- Razonamiento general, matemáticas y conocimiento preservados del modelo base (evaluado en GSM8K, MMLU y AI2D).
- Capacidad de seguir formatos de salida estrictos: el 100 % de las 328 muestras de `eval_v2` produjeron esquema válido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking o etiquetas think: la model card no las menciona.

## Casos de uso

- Reconstrucción estructurada de escenas 4D: dado un conjunto de imágenes de una escena, el modelo genera una representación `compile_4d` que un pipeline posterior puede parsear y renderizar; adecuado por su métrica de 0,5829 en esa tarea frente a 0,2271 del base.
- Edición de escenas guiada por lenguaje natural: el modelo interpreta instrucciones de edición y produce especificaciones `edit_4d` (0,8759 en evaluación), útil para herramientas de autoría 3D/4D asistida.
- Análisis de cobertura de cámara: evaluación de si las vistas capturadas cubren adecuadamente una escena, con salida `coverage_4d`; relevante en fotogrametría y captura volumétrica.
- Prototipado en estudios interactivos: el autor publica un estudio Lovable y un Space estático que consumen este modelo para generar historias y tomas de escena, lo que sirve como referencia de integración.
- Investigación en ajuste fino de VLMs: al publicarse dataset, configuración LoRA y script de pérdida, el modelo sirve como base reproducible para experimentos de SFT con torre de visión congelada en una sola H200.
- Evaluación comparativa de técnicas de preferencias: el checkpoint es la inicialización exacta de la etapa SMPO, por lo que permite aislar la contribución del SFT frente a la optimización posterior en estudios de ablación.
- Generación de datos sintéticos 4D: las salidas estructuradas validadas pueden usarse para aumentar datasets de entrenamiento de otros modelos de comprensión de escenas.

## Benchmarks y rendimiento

Evaluación held-out `eval_v2` (328 ítems, 16k tokens máximos), según la model card:

| Split | Base (media de 3 semillas) | Stage 1 SFT v2b (semilla 0) | Stage 2 v2b-smpo (media de 3 semillas) |
|---|---:|---:|---:|
| ALL `eval_v2` (328) | 0,2477 | 0,6045 (328/328 esquema válido) | 0,6092 |
| `compile_4d` (228) | 0,2271 | 0,5829 | 0,5820 |
| `edit_4d` (50) | 0,4373 | 0,8759 | 0,8734 |
| `coverage_4d` (50) | 0,1523 | 0,4316 | 0,4692 |
| General (500: GSM8K/MMLU/AI2D) | 0,932 | 0,926 (0,980 / 0,860 / 0,950) | 0,924 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8B parámetros en safetensors, se requiere al menos ~52 GB en precisión de 16 bits solo para pesos, más overhead de activaciones y caché KV para 16k tokens; en la práctica, 80 GB o más para comodidad.
- GPU recomendadas: H100 (80 GB) o H200 (usada en entrenamiento); A100 de 80 GB es viable; A100 de 40 GB requiere cuantización o sharding.
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin cuantización agresiva no publicada; no se ofrecen pesos GGUF en el repo.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponible; el entrenamiento consumió ~7,1 h en 1× H200 para 2.793 pasos con batch efectivo 16 y secuencias de hasta 16k tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento `eval_v2` | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `visheratin/gemma4-26b-a4b-scene4d-v2b` (este) | ~25,8B | 16.384 | 0,6045 | apache-2.0 | Hugging Face |
| `visheratin/gemma4-26b-a4b-scene4d-v2b-smpo` | ~25,8B (mismo base) | 16.384 | 0,6092 | apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | ~25,8B | no disponible | 0,2477 | licencia Gemma 4 | Hugging Face |

No se dispone de datos de otros VLMs comparables en la misma tarea de comprensión de escenas 4D en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para los esquemas `compile_4d`, `edit_4d` y `coverage_4d`; fuera de ese dominio su comportamiento no está caracterizado.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está evaluado.
- Contexto limitado a 16.384 tokens en entrenamiento y evaluación; escenas con muchas imágenes o descripciones largas pueden truncarse.
- Riesgo de alucinación en la generación de geometría o direcciones de cámara no observadas; la métrica `coverage_4d` (0,4316 en etapa 1) es la más baja y el propio autor recomienda la etapa 2 SMPO para esa tarea.
- Licencia: aunque el repo declara apache-2.0, enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial del modelo base antes de producción.
- Es un checkpoint intermedio: el autor indica explícitamente que para mejor rendimiento global debe usarse el modelo final `v2b-smpo`.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware de consumo.
- Sin datos de sesgos, robustez adversarial ni evaluación de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b
- Modelo final etapa 2 SMPO: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset principal: https://huggingface.co/datasets/visheratin/halo-scene4d-v2
- Dataset SFT (fragmentos de imagen): https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Estudio interactivo (Lovable): https://scene-take-story-studio.lovable.app/
- Space estático en Hugging Face: https://huggingface.co/spaces/visheratin/scene4d-studio
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
