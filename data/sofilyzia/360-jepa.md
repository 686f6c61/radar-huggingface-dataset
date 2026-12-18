# Sofilyzia/360-JEPA

## Resumen

360-JEPA es un conjunto de pesos de encoder de visión por computador publicados por Sofilyzia en formato de checkpoint de PyTorch (`.pth`), no un modelo de lenguaje generativo. Se trata de tres variantes de un encoder ViT-L/16 obtenidas mediante adaptación auto-supervisada por predicción de rotación cruzada (JEPA, *Joint Embedding Predictive Architecture*) sobre un corpus de 85.000 panoramas de 360 grados. El objetivo es producir representaciones visuales útiles para tareas de visión en imágenes equirectangulares sin necesidad de etiquetas.

Las tres variantes se diferencian por su inicialización: dos parten de DINOv3-L (`360-jepa-p-dinov3-l.pth` y `360-jepa-c-dinov3-l.pth`) y una parte de MTPano-140k (`360-jepa-c-mtpano-140k.pth`), que se adapta con una tasa de aprendizaje del encoder de 2e-6. Todas comparten la arquitectura de inferencia de DINOv3-L, de modo que el código del repositorio asociado puede cargarlas con `--checkpoint` sin descargar un backbone adicional.

Su relevancia radica en que cubre un nicho poco servido: encoders específicos para panoramas 360 grados, un dominio con distorsiones geométricas severas que degradan los modelos de visión estándar entrenados en imágenes rectangulares. El repositorio ocupa 3,6 GB y no publica pipeline, licencia propia ni idiomas en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (Vision Transformer, parche 16, variante Large) |
| Parametros totales | no disponible (tamano de repo 3,6 GB para tres checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (encoder de vision, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pth`, sin versiones GGUF ni safetensors publicadas) |
| Idiomas soportados | no disponible |
| Licencia | DINOv3 License para las tres variantes; la variante MTPano incorpora ademas pesos MTPano-140k bajo Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

Cada checkpoint contiene un encoder estudiante ViT-L/16 tras una pasada de adaptación sobre 85.000 panoramas. La adaptación se realiza mediante predicción de rotación cruzada no supervisada (*unlabeled cross-rotation prediction*), un objetivo típico de JEPA en el que el modelo aprende a predecir la representación de una vista rotada a partir de otra vista del mismo panorama, sin reconstruir píxeles. Esto modifica los pesos del encoder respecto al backbone original.

Las dos variantes `p` y `c` con inicialización DINOv3-L se distinguen por su configuración de inferencia (`configs/dino_p.yaml` y `configs/dino_c.yaml`), aunque la model card no detalla la diferencia técnica entre ambas. La variante MTPano parte de MTPano-140k y aplica una tasa de aprendizaje de 2e-6 durante la adaptación, manteniendo la misma arquitectura de inferencia que DINOv3-L. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de panoramas, ni si hubo fases adicionales de ajuste.

## Capacidades

- Extracción de características visuales de imágenes panorámicas equirectangulares de 360 grados.
- Representaciones auto-supervisadas entrenadas con predicción de rotación cruzada, orientadas a tareas *downstream* de visión (clasificación, recuperación, segmentación, detección) mediante cabezales o *probes* entrenados aparte.
- Compatibilidad directa con la arquitectura de inferencia de DINOv3-L: la carga con `--checkpoint` no requiere descargar un backbone adicional.
- No es un modelo generativo: no produce texto, código, matemáticas, ni responde a instrucciones.
- No dispone de *tool calling*, soporte de agentes, modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no disponibles (no procesa texto).

## Casos de uso

- Recuperación de imágenes panorámicas: usar los embeddings del encoder para construir un índice vectorial de panoramas y recuperar vistas similares por similitud coseno en aplicaciones de turismo, inmobiliaria o cartografía.
- Segmentación semántica de interiores 360: congelar el encoder y entrenar un cabezal ligero sobre un conjunto etiquetado de panoramas de habitaciones para detectar paredes, suelo, techo y mobiliario.
- Localización visual en robótica móvil: emplear las representaciones como descriptor de escena para reconocimiento de lugar (*place recognition*) con cámaras omnidireccionales, aprovechando que el encoder ha sido adaptado a la geometría equirectangular.
- Detección de objetos en panoramas mediante un *probe* lineal o un detector conectado a las características del ViT-L/16, útil en vigilancia o análisis de espacios públicos.
- Análisis de contenido de realidad virtual: clasificar o agrupar panoramas de experiencias VR por temática o calidad visual sin necesidad de etiquetas durante el preentrenamiento.
- *Baseline* de investigación en visión 360: comparar representaciones JEPA adaptadas a panoramas frente a backbones genéricos como DINOv3-L sin adaptar, para medir la ganancia de la adaptación por rotación cruzada.
- Preprocesado para modelos generativos de panoramas: usar los embeddings como condición o como métrica de evaluación perceptiva en pipelines de síntesis de imágenes 360.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con arquitectura ViT-L/16 y checkpoints de aproximadamente 1,2 GB cada uno (3,6 GB para tres archivos), la inferencia en precisión FP32 requiere del orden de 4-6 GB de VRAM, y en FP16/BF16 alrededor de 2-3 GB, según el tamaño de lote y la resolución de entrada; estas cifras son estimaciones basadas en el tamaño del checkpoint, no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080, y en GPU de datacenter como A100, H100 o L40S.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en FP16.
- Opciones de despliegue: carga mediante PyTorch con el código del repositorio `DeepCybo-PhysAI/360-JEPA` y la opción `--checkpoint`; no se publican conversiones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 360-JEPA (este modelo) | Encoder ViT-L/16 adaptado a panoramas 360 | no disponible (ViT-L) | Imagenes equirectangulares | DINOv3 License (+ Apache 2.0 en variante MTPano) | Hugging Face, `.pth` |
| DINOv3-L | Encoder ViT-L auto-supervisado genérico | ViT-L (no detallado) | Imagenes rectangulares | DINOv3 License | GitHub facebookresearch/dinov3 |
| MTPano-140k | Encoder para panoramas | no disponible | Imagenes panoramicas | Apache 2.0 | Hugging Face jdzhang0929/MTPano |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; cualquier uso conversacional es inválido.
- La licencia DINOv3 License impone restricciones que deben revisarse antes de uso comercial; la variante MTPano añade pesos bajo Apache 2.0, pero el conjunto queda sujeto a ambas condiciones.
- Los pesos se distribuyen como `.pth` de PyTorch, lo que implica confiar en el código de carga del repositorio; no hay versiones safetensors verificables.
- El entrenamiento se realizó sobre 85.000 panoramas sin etiquetas; no se documenta la composición del corpus, por lo que pueden existir sesgos geográficos o de dominio (tipo de escenas, iluminación, regiones) no cuantificados.
- El objetivo de rotación cruzada no garantiza buenas representaciones para tareas que requieran detalle fino o semántica específica; hará falta evaluar con *probes* en el dominio objetivo.
- No se publican benchmarks, métricas ni comparativas oficiales, lo que dificulta justificar su elección frente a DINOv3-L sin adaptar.
- La model card no detalla la diferencia entre las variantes `p` y `c` ni el número exacto de parámetros.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Sofilyzia/360-JEPA
- Codigo e instrucciones de inferencia: https://github.com/DeepCybo-PhysAI/360-JEPA
- DINOv3 (repositorio original): https://github.com/facebookresearch/dinov3
- MTPano-140k: https://huggingface.co/jdzhang0929/MTPano
