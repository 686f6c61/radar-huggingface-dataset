# oomlout/lego-brick-identification-dinov3-by-oomp

## Resumen

LEGO Brick Identification with DINOv3 by OOMP es un clasificador de imagen que identifica piezas LEGO concretas a partir de un recorte de una sola pieza. Lo desarrolla oomlout, un proyecto que combina datos sintéticos generados con Blender a partir de CAD con el backbone Meta DINOv3 ViT-H+/16. El modelo resuelve un problema de clasificación de grano fino: distinguir entre 797 objetivos visuales aprendidos de imágenes sintéticas de 885 piezas de catálogo, agrupando diseños visualmente parecidos en 140 grupos aprobados.

El modelo se apoya en el checkpoint preentrenado `facebook/dinov3-vith16plus-pretrain-lvd1689m` y añade una cabeza lineal de 797 clases que clasifica el token de clase agrupado del backbone. La entrada se normaliza a 384 × 384 píxeles con relleno blanco centrado y remuestreo bicúbico. El paquete, de 3,4 GB en pesos FP32 Safetensors, se distribuye diseñado para integrarse en flujos asistidos por asistentes de código, con un contrato de campos documentado en AGENTS.md.

Su relevancia práctica está en el inventariado automatizado de colecciones LEGO: permite pasar de una foto recortada de una pieza a un número de parte de catálogo y a un ID OOMP, con una salida que indica cuándo la identificación requiere revisión humana por ambigüedad visual entre diseños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv3 ViT-H+/16) con cabeza lineal de clasificación sobre el token de clase agrupado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384 × 384) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 sin pérdida) |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | dinov3-license (license: other) |
| Formato de pesos | Safetensors (FP32): backbone en `backbone/`, capa lineal en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer de visión DINOv3 ViT-H+/16 preentrenado por Meta, sobre el que se ha entrenado una cabeza lineal de 797 vías. La ejecución `000011` refinó los pesos seleccionados de la ejecución `000009`, incluyendo encoder y cabeza. El entrenamiento registró 12 épocas y seleccionó la época 11 según el top-1 de validación sintética sobre clases soportadas (85,39%). La entrada es RGB orientada por EXIF, centrada con relleno blanco a 384 × 384, remuestreada bicúbicamente, escalada a [0, 1] y normalizada por canal; la cabeza clasifica el token de clase agrupado del backbone.

Los datos de entrenamiento son sintéticos: Blender renderizó las piezas etiquetadas desde CAD y los registros de catálogo aportaron sus identidades. El manifiesto histórico de la ejecución contiene 21.395 recortes de entrenamiento, 4.911 de validación y 4.918 de test, procedentes de las fuentes de render originales y dirigidas del proyecto. La colección posterior en el Hub cubre 119.547 recortes con familias de render, piezas y decisiones de calidad adicionales. Para reproducir la población del modelo hay que usar los IDs de fila, hashes y asignaciones de split del manifiesto junto con el mapeo fijado de grupos visuales. No se documenta uso de RLHF ni DPO; el ajuste es supervisado por clasificación.

## Capacidades

- Clasificación de imagen de grano fino: identifica una pieza LEGO recortada entre 797 objetivos visuales.
- Salida estructurada: índice de clase ordenado, `training_class_id`, probabilidad softmax, `requires_human_identification` e identidades de los miembros del grupo.
- Agrupación de diseños visualmente parecidos: devuelve el grupo aprobado para identificación humana cuando hay ambigüedad (140 grupos en el vocabulario completo).
- Correspondencia con catálogo: incluye número de parte como cadena e ID OOMP cuando la ejecución aporta el cruce.
- Indicador de cobertura: el campo `present_in_run_manifest` señala si la pieza exacta apareció en la ejecución.
- Inferencia por CLI con salida JSON y soporte de `--top-k` y `--device cuda`.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o vídeo.

## Casos de uso

- Inventariado de colecciones LEGO: el usuario fotografía y recorta cada pieza por separado y el modelo devuelve el número de parte y el ID OOMP, lo que permite construir un listado de inventario de forma semiautomática.
- Verificación de pedidos y lotes de segunda mano: dado un conjunto de recortes de un lote comprado, el clasificador propone la identidad de cada pieza y marca con `requires_human_identification` las que deben revisarse a mano.
- Asistencia a la catalogación en tiendas o mercadillos: con una captura rápida por pieza, el operador obtiene candidatos ordenados con probabilidad y grupo visual, lo que acelera la búsqueda en catálogo.
- Construcción de datasets etiquetados: el modelo puede preetiquetar recortes nuevos y usar el flag de grupo para dirigir la revisión humana, reduciendo el coste de anotación.
- Control de calidad en pipelines de render sintético: al clasificar recortes generados desde CAD, permite detectar discrepancias entre la identidad declarada y la apariencia renderizada.
- Integración en herramientas de asistente de código: el paquete incluye AGENTS.md y un CLI con contrato de campos JSON, pensado para que un asistente lo invoque desde scripts de automatización.
- Clasificación por lotes en servidor: con pesos FP32 en Safetensors y soporte de `--device cuda`, se puede ejecutar sobre GPU para procesar colecciones grandes de recortes.

## Benchmarks y rendimiento

| Evaluación | Imágenes | Objetivos soportados | Macro top-1 | Top-1 ponderado por imagen | Top-5 |
|---|---:|---:|---:|---:|---:|
| Test sintético, pesos seleccionados | 4.918 | 775 | 80,92% | 82,88% | 96,20% |
| Diagnóstico con fotos reales, época 11 | 960 | 192 | 63,96% | 63,96% | 91,04% |

El top-1 macro da el mismo peso a cada objetivo con soporte de evaluación y el crédito de grupo cuenta como acierto cuando se predice el grupo visual correcto. El conjunto de fotos reales se inspeccionó repetidamente durante el desarrollo y su puntuación no seleccionó el checkpoint; su cobertura es más estrecha que la del test sintético. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por no ser aplicables a un clasificador de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos FP32 de un ViT-H+/16 y repo de 3,4 GB, se requiere al menos una GPU con varios GB libres, aunque la cifra exacta no está documentada.
- GPU recomendadas: no disponibles en la documentación; el CLI soporta `--device cuda` con una build de PyTorch compatible con CUDA.
- Cabe en GPU de consumo: no confirmado; el camino probado por el autor es CPU con Python 3.12 y las dependencias listadas.
- Opciones de despliegue: script `predict.py` incluido en el paquete, con salida JSON; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases / objetivo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oomlout/lego-brick-identification-dinov3-by-oomp | Clasificador de imagen (DINOv3 ViT-H+/16 + cabeza lineal) | 797 objetivos, 140 grupos | 384 × 384 | dinov3-license | Hugging Face, repo de 3,4 GB |
| facebook/dinov3-vith16plus-pretrain-lvd1689m | Backbone ViT preentrenado | representaciones generales | variable | dinov3-license | Hugging Face |
| Clasificadores genéricos de imagen (p. ej. ResNet/EfficientNet) | CNN de clasificación general | miles de clases genéricas | 224–384 | variable | Hugging Face, torchvision |

La comparación con clasificadores genéricos es solo orientativa: ninguno de ellos está entrenado para distinguir piezas LEGO concretas ni ofrece agrupación por similitud visual. No se dispone de datos de rendimiento de alternativas específicas para identificación de piezas LEGO en la información proporcionada.

## Limitaciones y advertencias

- El modelo siempre ordena su vocabulario fijo: una pieza desconocida puede recibir una etiqueta conocida con alta confianza.
- Las probabilidades softmax no están calibradas, por lo que no deben interpretarse como confianza fiable.
- Cuando se activa el flag de grupo, hay que conservar el grupo candidato y su lista completa de miembros, ya que diferencias de molde pequeñas pueden ser invisibles desde una sola vista.
- El recorte y la detección de la pieza son pasos previos externos al clasificador; la calidad de estos afecta directamente al resultado.
- El rendimiento en cámaras, fondos o colecciones de piezas físicas nuevas requiere una evaluación separada; el diagnóstico con fotos reales solo cubre 192 objetivos.
- El entrenamiento es mayoritariamente sintético, lo que puede introducir una brecha de dominio frente a fotografías reales.
- La licencia dinov3-license impone condiciones específicas; hay que revisar LICENSE.md antes de cualquier uso comercial.
- La documentación y las etiquetas están en inglés; no se declara soporte multilingüe.
- El proyecto se apoya intensivamente en asistentes de código de IA para construir los flujos de render, entrenamiento y publicación, lo que conviene tener en cuenta al auditar el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oomlout/lego-brick-identification-dinov3-by-oomp
- Demo en Spaces: https://huggingface.co/spaces/oomlout/lego-brick-identification-demo
- Dataset de recortes sintéticos de 96 mm: https://huggingface.co/datasets/oomlout/lego-brick-identification-96mm-synthetic-crops-by-oomp
- Dataset de recortes sintéticos de primera generación: https://huggingface.co/datasets/oomlout/lego-brick-identification-synthetic-part-crops-by-oomp
- Modelo base: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Contrato de campos para asistentes: AGENTS.md (dentro del repo del modelo)
- Manifiesto de la ejecución: run-manifest.csv.gz (dentro del repo del modelo)
- Verificación de inferencia: inference-check.json (dentro del repo del modelo)
- Procedencia del modelo: model-provenance.json (dentro del repo del modelo)
- Licencia: LICENSE.md (dentro del repo del modelo)
