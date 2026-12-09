# rohanarun/gemma4-e4b-sam3-seg-sft

## Resumen

Gemma 4 E4B-it Open-Vocabulary Polygon Segmentation (Stage-1 SFT) es un adaptador LoRA sobre el modelo multimodal `google/gemma-4-E4B-it`, desarrollado por `rohanarun` para la competición WhiteCircle Halo (pista `ft-gemma`). El adaptador especializa al modelo base en segmentación de instancias de vocabulario abierto: dado un concepto en lenguaje natural (por ejemplo, "gato"), el modelo devuelve una lista JSON de instancias con etiqueta, caja delimitadora y polígono de coordenadas enteras normalizadas al rango [0, 1000], o `[]` si el concepto no aparece.

La relevancia de esta ficha radica en que demuestra un enfoque token-nativo para segmentación: en lugar de depender de cabeceras densas o de un decodificador externo, el modelo emite los polígonos como texto estructurado dentro de su ventana de contexto. Esto simplifica el despliegue (un único modelo `image-text-to-text` con salida JSON) y permite integrar la segmentación en pipelines conversacionales.

El adaptador se publica como checkpoint intermedio (Stage-1 SFT); el autor recomienda para producción el modelo fusionado de Stage-2 SMPO (`rohanarun/gemma4-e4b-sam3-seg-smpo`), que mejora las métricas de segmentación. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal decoder-only (Gemma 4 E4B-it); salida token-nativa de polígonos JSON |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es `google/gemma-4-E4B-it`) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length=4096`) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantización estándar de transformers) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con el framework Halo VLM SFT (`scripts/training/sft.py`) sobre el modelo base `google/gemma-4-E4B-it`. La configuración LoRA usa `r=32`, `lora_alpha=64` y aplica adaptadores a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se extiende 3 épocas (1.335 pasos de optimizador) con `learning_rate=2e-4`, decaimiento coseno del LR, 30 pasos de warmup, `per_device_train_batch_size=1`, `gradient_accumulation_steps=8`, `max_length=4096`, `packing=false`, `attn_implementation=eager` y `seed=42`. Todo el entrenamiento se ejecutó en una única NVIDIA H200 (141 GB) en Modal.

Los datos de entrenamiento provienen del dataset `rohanarun/gemma4-sam3-seg-sft` (4.173 filas: 2.533 positivas y 1.640 negativas duras) y la validación de `rohanarun/gemma4-sam3-seg-val` (189 filas: 129 positivas y 60 negativas duras). Los polígonos sintéticos se generaron con SAM 3 (`unsloth/sam3.1` / `facebook/sam3`) sobre imágenes de OpenImages V7 con etiquetas verificadas por humanos. La innovación técnica principal es la representación de la segmentación como secuencia de tokens JSON con coordenadas enteras normalizadas a [0, 1000], lo que permite al modelo generar máscaras poligonales sin cabecera de segmentación dedicada.

## Capacidades

- Segmentación de instancias de vocabulario abierto: genera polígonos para cualquier concepto descrito en el prompt.
- Salida estructurada JSON con claves `label`, `box_2d` ([ymin, xmin, ymax, xmax]) y `polygon` ([[y, x], ...]) en coordenadas enteras [0, 1000].
- Manejo explícito de conceptos ausentes: devuelve `[]` cuando el concepto no está en la imagen (negativas duras).
- Conteo de instancias: la métrica `count_exact_acc` mide la exactitud del número de instancias devueltas.
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`).
- Conversacional: usa plantilla de chat con mensajes de sistema, usuario y turnos múltiples.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Anotación automática de datasets de visión: el modelo genera polígonos por instancia listos para revisión humana, reduciendo el coste de etiquetado en proyectos de detección y segmentación.
- Búsqueda visual por concepto: dado un catálogo de imágenes, consultar "segmenta todas las bicicletas" y recuperar las regiones correspondientes para indexación o filtrado.
- Edición de imágenes asistida: obtener máscaras poligonales de objetos concretos para tareas de borrado, recoloreado o sustitución de fondo en herramientas de edición.
- Robótica y manipulación: localizar instancias de un objeto concreto (por ejemplo, "taza") y devolver su caja y polígono para planificación de agarre.
- Moderación de contenido visual: detectar y delimitar conceptos sensibles o prohibidos en imágenes subidas por usuarios, con salida estructurada consumible por servicios posteriores.
- Control de calidad en líneas de producción: segmentar piezas o defectos descritos en lenguaje natural y comparar el polígono con plantillas de referencia.
- Asistentes multimodales: integrar la segmentación como una capacidad más dentro de un chat que ya responde preguntas sobre la imagen, gracias a que la salida es texto JSON.

## Benchmarks y rendimiento

Evaluación determinista (`seed=42`, decodificación greedy `temperature=0.0`, rejilla ráster de 256×256) sobre los primeros 50 ejemplos retenidos de `rohanarun/gemma4-sam3-seg-val` (37 positivos, 13 negativas duras):

| Metrica | Base (`google/gemma-4-E4B-it`) | Stage-1 SFT (este adaptador) | Stage-2 SMPO (`gemma4-e4b-sam3-seg-smpo`) |
|---|---:|---:|---:|
| `mIoU` (union-mask) | 0,0563 | 0,2911 (+0,2348) | **0,3023** (+0,2460, 5,37×) |
| `cIoU` (cumulative) | 0,0844 | 0,3324 (+0,2479) | **0,3741** (+0,2897, 4,43×) |
| `hungarian_mIoU` (instance) | 0,0427 | 0,2656 (+0,2229) | **0,2721** (+0,2294, 6,38×) |
| `neg_fpr` (menor es mejor) | 0,2308 | **0,0000** | **0,0000** |
| `neg_tnr` | 0,7692 | **1,0000** | **1,0000** |
| `format_valid_rate` | 0,2200 | **0,9400** | 0,9200 |
| `count_exact_acc` | 0,2400 | 0,5400 | **0,5600** |
| `mean_reward` | 0,2489 | **0,6058** | 0,6057 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,1 GB), pero requiere cargar el modelo base `google/gemma-4-E4B-it` en memoria.
- El entrenamiento se realizó en 1× NVIDIA H200 (141 GB) con `bfloat16` y `attn_implementation=eager`; la generación de polígonos sintéticos con SAM 3 usó H100 (80 GB).
- VRAM estimada para inferencia: no disponible de forma explícita; depende del tamaño del modelo base y de la cuantización elegida. En `bfloat16` conviene planificar GPUs de gama alta (A100/H100/H200) o cuantización para GPUs de consumo.
- Despliegue: la model card muestra código con `transformers` (`AutoModelForImageTextToText` + `PeftModel`) y `attn_implementation="eager"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (mIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rohanarun/gemma4-e4b-sam3-seg-sft` (este) | LoRA sobre Gemma 4 E4B-it | No disponible | No disponible | 0,2911 (mIoU) | Gemma | Hugging Face |
| `rohanarun/gemma4-e4b-sam3-seg-smpo` | Modelo fusionado Stage-2 SMPO | No disponible | No disponible | 0,3023 (mIoU) | Gemma | Hugging Face |
| `google/gemma-4-E4B-it` | Modelo base multimodal | No disponible | No disponible | 0,0563 (mIoU) | Gemma | Hugging Face |

No se dispone de datos de otros modelos comparables de segmentación de vocabulario abierto en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de Stage-1 SFT; el propio autor recomienda el modelo de Stage-2 SMPO para el mejor rendimiento.
- Las métricas de segmentación son modestas en términos absolutos (mIoU ≈ 0,29; cIoU ≈ 0,33), adecuadas para prototipos pero no para producción de alta precisión sin revisión.
- `format_valid_rate` de 0,94 implica que aproximadamente un 6% de las salidas pueden no ser JSON válido y requieren validación y reintento en el pipeline.
- Coordenadas normalizadas a [0, 1000] y rejilla ráster de 256×256: la precisión de los polígonos está limitada por esta resolución.
- Riesgo de alucinación: el modelo puede devolver instancias inexistentes para conceptos ambiguos; las negativas duras del entrenamiento mitigan este problema pero no lo eliminan.
- Idiomas soportados no documentados; el prompt de sistema de ejemplo está en inglés.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribución.
- Sin datos publicados sobre sesgos, comportamiento multilingüe ni robustez fuera del dominio de OpenImages V7.
- Dependencia de `attn_implementation="eager"` en el ejemplo de uso; no se documenta compatibilidad con atención optimizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/gemma4-e4b-sam3-seg-sft
- Modelo Stage-2 SMPO recomendado: https://huggingface.co/rohanarun/gemma4-e4b-sam3-seg-smpo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/rohanarun/gemma4-sam3-seg-sft
- Dataset de validación: https://huggingface.co/datasets/rohanarun/gemma4-sam3-seg-val
- Framework Halo: https://github.com/whitecircle/halo
- SAM 3 (unsloth): https://huggingface.co/unsloth/sam3.1
- SAM 3 (facebook): https://huggingface.co/facebook/sam3
