# visheratin/gemma4-26b-a4b-scene4d-v2b

## Resumen

`gemma4-26b-a4b-scene4d-v2b` es un ajuste fino (SFT) del modelo multimodal `google/gemma-4-26B-A4B-it`, desarrollado por el usuario visheratin en el marco de la competición White Circle Halo (pista `ft-gemma`). El modelo está especializado en comprensión de escenas 4D: a partir de imágenes y texto genera representaciones estructuradas de escenas (instrucciones de compilación, edición y cobertura de cámara en formato `compile_4d`, `edit_4d` y `coverage_4d`).

Se trata del checkpoint intermedio de la etapa 1 (LoRA fusionado, torre de visión congelada), concebido como inicialización exacta para la etapa 2 de optimización SMPO. Con 25.805.936.206 parámetros reales (un modelo de mezcla de expertos con unos 4B activos, según la nomenclatura A4B del modelo base), el ajuste se realizó con White Circle Halo 1.3.0 sobre 14.899 filas de entrenamiento y una longitud máxima de 16.384 tokens.

Su relevancia es doble: por un lado, demuestra una mejora sustancial sobre el modelo base en tareas de escenas 4D (de 0,2477 a 0,6045 en la métrica agregada `eval_v2`) manteniendo prácticamente intacto el rendimiento general (0,926 frente a 0,932); por otro, sirve como referencia reproducible de un pipeline SFT + SMPO sobre un VLM de gran tamaño con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4, con mezcla de expertos (MoE) según nomenclatura A4B |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | aproximadamente 4B (según denominación A4B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | 16.384 tokens (longitud máxima de entrenamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un VLM de tipo image-text-to-text con arquitectura de mezcla de expertos. El ajuste se realizó mediante LoRA con rango 64, alpha 128 y dropout 0,05, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, manteniendo congelados la torre de visión y el módulo `embed_vision`. Los adaptadores se fusionaron posteriormente en el checkpoint publicado.

El entrenamiento usó el dataset `visheratin/halo-scene4d-v2` (14.899 filas de entrenamiento y 120 de test) junto con los fragmentos de imagen de `visheratin/halo-scene4d-sft`. La programación fue de 3 épocas (2.793 pasos) con scheduler coseno, learning rate 1e-4, tamaño de lote efectivo 16, longitud máxima 16.384 y semilla 42, con un coste aproximado de 7,1 horas en una H200. Se aplicó una corrección de pérdida promediada por token restringida a la completación (completion-only loss) mediante un hook de entrenamiento (`accepts_loss_kwargs = True`). El checkpoint sirve como inicialización exacta de la etapa 2 SMPO, publicada como `visheratin/gemma4-26b-a4b-scene4d-v2b-smpo`.

## Capacidades

- Comprensión de escenas 4D a partir de imágenes y texto: generación de representaciones estructuradas en los formatos `compile_4d`, `edit_4d` y `coverage_4d`.
- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Edición de escenas 4D: el modelo obtiene 0,8759 en la métrica `edit_4d`, la tarea en la que rinde mejor.
- Dirección de cámara y cobertura (`coverage_4d`): capacidad mejorada respecto al base (0,4316 frente a 0,1523), aunque es la tarea más débil.
- Razonamiento general y matemáticas preservados: 0,980 en GSM8K, 0,860 en MMLU y 0,950 en AI2D en la evaluación general.
- Salida con esquema validado: el 100 % de las 328 respuestas de `eval_v2` cumplieron el esquema esperado.
- Soporte de tool calling, agentes, modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Reconstrucción estructurada de escenas 4D: dado un conjunto de imágenes de una escena, el modelo genera la especificación `compile_4d` correspondiente, útil en pipelines de creación de contenido 3D/4D y previsualización.
- Edición asistida de escenas: con una imagen y una instrucción en lenguaje natural, produce la edición `edit_4d`; su métrica de 0,8759 en `edit_4d` lo hace adecuado para herramientas de postproducción semiautomática.
- Planificación de cobertura de cámara: genera instrucciones `coverage_4d` para recorridos de cámara, aplicable en previsualización virtual y storyboarding, aunque con rendimiento más limitado (0,4316).
- Generación de storyboards y guiones visuales: el estudio interactivo publicado (Scene Take Story Studio) demuestra su uso para convertir tomas en narrativas estructuradas.
- Anotación y aumento de datasets 4D: el modelo puede etiquetar escenas de forma automática con esquema validado, reduciendo el trabajo manual en la construcción de corpus de investigación.
- Investigación en ajuste fino de VLMs: al ser un checkpoint SFT intermedio con receta reproducible (LoRA, hiperparámetros y dataset públicos), sirve como base para experimentos de SMPO u otras optimizaciones de preferencia.
- Evaluación comparativa de modelos multimodales: su conjunto de evaluación `eval_v2` (328 ítems) y la separación entre tareas 4D y generales permiten medir la degradación por especialización.

## Benchmarks y rendimiento

Evaluación retenida `eval_v2` (328 ítems, máximo 16k tokens), según la model card:

| Split | Base (media de 3 semillas) | Stage 1 SFT v2b (semilla 0) | Stage 2 v2b-smpo (media de 3 semillas) |
|---|---:|---:|---:|
| ALL `eval_v2` (328) | 0,2477 | 0,6045 (328/328 esquema válido) | 0,6092 |
| `compile_4d` (228) | 0,2271 | 0,5829 | 0,5820 |
| `edit_4d` (50) | 0,4373 | 0,8759 | 0,8734 |
| `coverage_4d` (50) | 0,1523 | 0,4316 | 0,4692 |
| General (500: GSM8K/MMLU/AI2D) | 0,932 | 0,926 (0,980 / 0,860 / 0,950) | 0,924 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 25,8B parámetros totales, los pesos en safetensors ocupan aproximadamente 51,6 GB en el repositorio; en bf16 se necesitarían del orden de 52 GB solo para pesos, más caché KV y memoria para visión.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia en precisión completa se requieren GPU de数据中心 con 80 GB o más (H100, H200, A100 80 GB). No hay datos de despliegue en GPU de consumo.
- ¿Cabe en GPU de consumo? No disponible; con cuantización agresiva podría ser posible en GPUs de 24 GB, pero no se ha verificado en la información proporcionada.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints. Soporte de vLLM, llama.cpp, Ollama o TGI no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento `eval_v2` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `visheratin/gemma4-26b-a4b-scene4d-v2b` (este) | 25,8B totales (≈4B activos) | 16.384 (entrenamiento) | 0,6045 | Apache 2.0 | Hugging Face |
| `visheratin/gemma4-26b-a4b-scene4d-v2b-smpo` | 25,8B totales (≈4B activos) | 16.384 (entrenamiento) | 0,6092 | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 25,8B totales (≈4B activos) | no disponible | 0,2477 | licencia Gemma 4 | Hugging Face |

No se dispone de datos de otros VLMs comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para escenas 4D; fuera de ese dominio su comportamiento no está caracterizado más allá de las métricas generales reportadas.
- Solo inglés declarado; no se garantiza un rendimiento multilingüe.
- Riesgo de alucinación en la generación de especificaciones estructuradas: aunque el 100 % de las salidas de `eval_v2` cumplieron el esquema, la corrección semántica de los valores no está garantizada.
- `coverage_4d` es la tarea más débil (0,4316), por lo que no se recomienda su uso autónomo en producción para planificación de cámara sin revisión humana.
- Es un checkpoint intermedio: la model card recomienda usar la versión final SMPO para el mejor rendimiento global.
- Licencia Apache 2.0 según los metadatos, pero con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base para uso comercial.
- El modelo base usa mezcla de expertos; el número exacto de parámetros activos no se confirma en la información disponible.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM, lo que dificulta la planificación de despliegue.
- Solo 35 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b
- Modelo final Stage 2 SMPO: https://huggingface.co/visheratin/gemma4-26b-a4b-scene4d-v2b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/visheratin/halo-scene4d-v2
- Dataset de imágenes SFT: https://huggingface.co/datasets/visheratin/halo-scene4d-sft
- Writeup técnico: https://huggingface.co/spaces/visheratin/scene4d-writeup
- Estudio interactivo (Lovable): https://scene-take-story-studio.lovable.app/
- Espejo estático en HF Spaces: https://huggingface.co/spaces/visheratin/scene4d-studio
- Repositorio de White Circle Halo: https://github.com/whitecircle/halo
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
