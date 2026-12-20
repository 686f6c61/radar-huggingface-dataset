# Rohinijrd/dlp-26t3-w11-depth-anything

## Resumen

`Rohinijrd/dlp-26t3-w11-depth-anything` es un modelo de estimación de profundidad monocular obtenido mediante ajuste fino completo (*full fine-tuning*) del modelo base `depth-anything/Depth-Anything-V2-Base-hf`, desarrollado por el usuario Rohinijrd en el contexto de una asignatura de Kaggle (DLP 26T3 Week 11). El modelo resuelve la tarea de estimar un mapa de profundidad relativa a partir de una única imagen RGB de 256×256, orientada específicamente a escenas de conducción nocturna, con la convención de que los píxeles más cercanos aparecen más brillantes.

La relevancia de este modelo es acotada: se trata de un artefacto de competición docente, no de un modelo de propósito general. Su interés técnico radica en que demuestra un flujo de trabajo completo de ajuste fino sobre Depth Anything V2 Base (codificador DINOv2 ViT-B + cabecera DPT) con una pérdida específica para el espacio de evaluación de la competición, y en que documenta una mejora sustancial de RMSE respecto al modelo base en modo *zero-shot* (de 33,96 a 13,50 en validación). No se dispone de información sobre parámetros totales, longitud de contexto (no aplica en un modelo de visión) ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 Base: codificador DINOv2 ViT-B + cabecera DPT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con la librería `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Depth Anything V2 Base: un codificador de visión DINOv2 ViT-B que extrae características y una cabecera DPT que las decodifica en un mapa de profundidad relativa. Se realizó ajuste fino completo de todos los pesos sobre 6.686 imágenes de entrenamiento, con 836 imágenes de validación para selección de modelo y 836 de test. Las entradas se redimensionan a 364×364 (múltiplo de 14, coherente con el tamaño de parche del ViT) con normalización ImageNet. El objetivo de profundidad se redimensiona a 128×128 y se normaliza min-max siguiendo exactamente el script `imgs2csv.py` de la competición, de modo que el espacio de entrenamiento coincide con el de puntuación.

La función de pérdida combina L1 + 2·MSE sobre la predicción normalizada min-max por imagen, más 0,5·L1 y 0,5 de pérdida de gradiente sobre la predicción alineada en escala y desplazamiento. Como aumento de datos se usan volteo horizontal y jitter de brillo/contraste. La optimización utiliza AdamW con learning rate de 5e-6 para el backbone y 5e-5 para la cabecera, weight decay de 1e-2, 200 pasos de calentamiento seguidos de decaimiento coseno, tamaño de lote 8, precisión mixta y recorte de gradiente a 1,0, sobre GPU Kaggle T4. En inferencia se aplica *test-time augmentation* con volteo horizontal y la salida se reescala a 128×128 y se normaliza min-max a uint8.

## Capacidades

- Estimación de profundidad monocular relativa a partir de una imagen RGB (salida en la que valores más altos indican mayor cercanía).
- Especialización en escenas de conducción nocturna, dominio de los datos de ajuste fino.
- Compatible con el pipeline `depth-estimation` de `transformers` mediante `AutoImageProcessor` y `AutoModelForDepthEstimation`.
- *Test-time augmentation* con volteo horizontal integrado en el flujo de inferencia descrito.
- No dispone de capacidades de generación de texto, razonamiento, código, *tool calling*, agentes ni multilingüismo: es exclusivamente un modelo de visión.

## Casos de uso

- Estimación de profundidad en conducción nocturna: el modelo se ajustó específicamente sobre escenas nocturnas de 256×256, por lo que es adecuado para prototipos de percepción monocular en vehículos con condiciones de baja iluminación.
- *Benchmarking* docente y de competición: sirve como referencia reproducible para comparar estrategias de ajuste fino (pérdidas, aumentos de datos, épocas) frente al modelo base *zero-shot*.
- Generación de mapas de profundidad para *datasets* sintéticos: puede usarse para anotar automáticamente imágenes RGB con profundidad relativa y construir datos de entrenamiento para tareas posteriores (segmentación, *SLAM* monoculo).
- Efectos de desenfoque de fondo (*bokeh*) y reenfoque: la profundidad relativa permite separar primer plano y fondo en post-procesado de imagen, aunque con precisión limitada al dominio nocturno.
- Integración en *pipelines* de visión con `transformers`: al seguir la API estándar (`AutoImageProcessor`, `AutoModelForDepthEstimation`), se puede insertar en *notebooks* y servicios de inferencia sin código personalizado.
- Reconstrucción 3D aproximada en *hobbies* y robótica educativa: la profundidad relativa sirve como entrada a técnicas de *point cloud* o *mesh* cuando no se requiere escala métrica absoluta.

## Benchmarks y rendimiento

| Configuración | RMSE en validación (0–255) | Kaggle public LB |
|---|---|---|
| Depth Anything V2 Base *zero-shot* | 33,96 | – |
| Ajuste fino, 8 épocas | 13,50 | 13,239 |
| Ajuste fino, 5 épocas (checkpoint subido; reentrenamiento en curso) | – | – |

RMSE menor es mejor. La métrica se calcula en el espacio 0–255 tras normalización min-max. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del backbone ViT-B y la entrada de 364×364, cabe holgadamente en GPU de consumo, aunque no se ha publicado una cifra concreta.
- GPU recomendadas: el entrenamiento se realizó en una Kaggle T4; para inferencia son suficientes GPU de consumo como RTX 3060 o superiores, y también CPU (más lenta).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4–6 GB de VRAM, aunque no se proporciona medición exacta.
- Opciones de despliegue: `transformers` (flujo documentado), y en principio cualquier runtime que soporte el formato safetensors exportado; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Rohinijrd/dlp-26t3-w11-depth-anything` | no disponible | no aplica | RMSE validación 13,50; LB 13,239 | Apache 2.0 | Hugging Face |
| `depth-anything/Depth-Anything-V2-Base-hf` | no disponible | no aplica | RMSE validación 33,96 (*zero-shot* en el mismo conjunto) | Apache 2.0 | Hugging Face |
| Depth Anything V2 Small / Large | no disponible | no aplica | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparación directa con el modelo base muestra una reducción del RMSE de validación de 33,96 a 13,50 tras el ajuste fino, lo que indica una especialización fuerte en el dominio de escenas nocturnas. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de competición docente: no es un modelo de propósito general ni ha sido validado fuera del dominio de escenas nocturnas de 256×256.
- Sesgo de dominio: el ajuste fino se realizó sobre 6.686 imágenes de un conjunto concreto; el rendimiento fuera de ese dominio (escenas diurnas, interiores, otras cámaras) no está medido y puede degradarse.
- Profundidad relativa, no métrica: la salida está normalizada min-max por imagen, por lo que no proporciona distancias absolutas en metros.
- Riesgo de artefactos y alucinación visual: como todo modelo de profundidad monocular, puede inventar geometría plausible en regiones ocluidas o con poca textura, especialmente en condiciones de baja luz.
- Resolución de trabajo limitada: entrada de 364×364 y salida de 128×128; no apta para aplicaciones que requieran mapas de alta resolución sin un posprocesado adicional.
- Checkpoint correspondiente a 5 épocas: la model card indica que el checkpoint subido es el de 5 épocas y que el reentrenamiento está en curso; el rendimiento reportado en la tabla (13,50 / 13,239) corresponde a 8 épocas, por lo que puede no coincidir exactamente con el artefacto publicado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no obstante, el modelo base y los datos de la competición pueden tener condiciones propias que conviene revisar.
- Sin soporte de texto ni multilingüismo: no es aplicable a tareas de NLP.
- Descargas y *likes* en cero en el momento de la consulta: no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohinijrd/dlp-26t3-w11-depth-anything
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Base-hf
- Repositorio de Depth Anything V2 (referencia del modelo base): no disponible en la información proporcionada
- Artículo o *paper* asociado: no disponible en la información proporcionada
- *Demo* o *Space*: no disponible en la información proporcionada
