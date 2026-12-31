# torch-pointcloud/ptv3-ppt.scannet20.pointcept

## Resumen

`ptv3-ppt.scannet20.pointcept` es un checkpoint de segmentacion semantica de nubes de puntos 3D basado en Point Transformer V3 (PTV3), publicado por el usuario `torch-pointcloud` y convertido desde la implementacion de referencia Pointcept. El modelo asigna una de 20 clases semantica de interior (el conjunto de clases de ScanNet) a cada punto de una nube 3D, y expone tambien extraccion de caracteristicas de 64 dimensiones por punto.

El checkpoint combina el backbone PTV3 con el entrenamiento conjunto de Point Prompt Training (PPT) sobre ScanNet y Structured3D, del que se conservan las capas de normalizacion de ScanNet y una cabeza lineal derivada de las embeddings de texto CLIP ViT-B/16 de los nombres de clase. El resultado es un modelo pequeno (97,3 M de parametros, repo de 0,4 GB en safetensors) con 78,43 mIoU y 92,43 OA en ScanNet de 20 clases, pensado para integrarse rapidamente en pipelines de pytorch-pointcloud.

Su relevancia practica es que empaqueta un baseline fuerte de segmentacion 3D en formato de libreria (`pip install torch-pointcloud`) en lugar de obligar a montar el ecosistema completo de Pointcept. Es, no obstante, un modelo de investigacion con dependencias nativas (spconv y flash-attn), entrenado solo para dominios de interior y sin datos publicados de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (neighborhood attention serializada, encoder-decoder sobre nube de puntos) |
| Parametros totales | 97.432.432 (97,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (rango de percepcion por vecindad serializada, sin valor publicado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo oficial usa `pretrained=True` en punto flotante y kernel de GPU) |
| Idiomas soportados | No disponible (modelo de vision 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB) |

Datos adicionales de la model card: canales de entrada 6 (posicion, color y normal), 20 clases de salida, 64 canales de caracteristicas, libreria `torch-pointcloud`, datasets de entrenamiento ScanNet y Structured3D.

## Arquitectura y entrenamiento

PTV3 sustituye las consultas de atencion por una atencion de vecindad serializada que ordena los puntos por codigos espaciales, lo que permite procesar nubes de puntos con bloques densos y kernels eficientes en lugar de operaciones dispersas arbitrarias. La variante aqui publicada es un encoder-decoder de segmentacion con 97,3 M de parametros y 6 canales de entrada, entrenado para etiquetar cada punto con una de las 20 clases de ScanNet.

El entrenamiento sigue Point Prompt Training (PPT, arXiv:2308.09718): entrenamiento conjunto sobre ScanNet y Structured3D, con un conjunto independiente de capas de normalizacion por dataset y una cabeza que puntua cada clase contra las embeddings de texto CLIP ViT-B/16 de los nombres de clase. Este checkpoint conserva las capas de normalizacion de ScanNet y colapsa esa cabeza en una unica capa lineal sobre las 20 clases de ScanNet; la propia model card advierte de que predice las mismas clases con probabilidades menos nitidas que la cabeza original. No se detalla en la informacion disponible el numero de tokens, epocas ni el esquema de optimizacion, y no hay indicios de un ajuste posterior con RLHF o DPO (no aplica a un modelo discriminativo).

## Capacidades

- Segmentacion semantica de nubes de puntos 3D por punto, con 20 clases de interior de ScanNet.
- Entrada multimodal a nivel de punto: coordenadas espaciales, color RGB y normal (6 canales en total).
- Extraccion de caracteristicas por punto de 64 dimensiones (`forward_features`), reutilizables para tareas posteriores.
- Clasificacion por punto a partir de una cabeza lineal que se puede sustituir con `reset_classifier(num_classes=0)`.
- Procesamiento por lotes de nubes (`collate`) con mascara de batch.
- Ejecucion exclusiva en GPU, dado que los kernels de spconv y flash-attn no tienen implementacion CPU equivalente en el flujo oficial.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modo con etiquetas think.

## Casos de uso

- Reconstruccion y etiquetado de interiores en escaneos RGB-D: aplicar el modelo a una nube de 8192 puntos o mas procedente de un escaner de interior para obtener una etiqueta por punto (suelo, pared, silla, mesa, etc.), lo que acelera la anotacion de datasets propios partiendo de las 20 clases de ScanNet.
- Censado de mobiliario y superficies en gemelos digitales: ejecutar la segmentacion sobre capturas de una oficina o vivienda y agrupar por clase para calcular areas de suelo o inventarios de activos sin anotacion manual.
- Preprocesado para robotica de interior: usar la salida por punto como capa de comprension de escena antes de planificacion de trayectorias o navegacion, filtrando suelo y obstaculos de forma automatica.
- Generacion de embeddings para busqueda 3D: aprovechar `forward_features` y la cabeza desactivada (`num_classes=0`) para obtener vectores de 64 dimensiones por punto, utiles en indexacion, agrupacion o recuperacion de escenas similares.
- Punto de partida para fine-tuning: el checkpoint MIT y la libreria `torch-pointcloud` permiten reentrenar sobre un dataset de interior propio con un numero de clases distinto llamando a `reset_classifier`.
- Inspeccion de calidad de escaneos: la probabilidad por punto sirve para detectar regiones mal reconstruidas (puntos con clase inestable) y marcar zonas a reescanear.
- Investigacion comparativa en segmentacion 3D: baseline reproducible de PTV3 a 78,43 mIoU en ScanNet20 sobre el que medir variantes de arquitectura o tecnicas de serializacion de vecindad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| ScanNet (20 clases) | mIoU | 78,43 |
| ScanNet (20 clases) | OA | 92,43 |
| ScanNet (20 clases) | simple/mIoU | 77,24 |
| ScanNet (20 clases) | simple/OA | 91,91 |

No se han publicado resultados de benchmarks en la informacion disponible para comparativas directas con otros modelos.

## Requisitos de hardware

- El ejemplo oficial ejecuta el modelo con `model.cuda().eval()` y advierte de que usa "GPU-only kernels": no hay ruta CPU documentada.
- VRAM estimada para inferencia: no disponible en la documentacion; como referencia, el repo pesa 0,4 GB en safetensors y el modelo tiene 97,3 M de parametros, de modo que el peso en fp32 ronda 0,4 GB y a eso se suman activaciones de atencion serializada y los buffers de spconv, cuyo consumo no se detalla.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de compilar `spconv` y `flash-attn` contra la version exacta de torch y CUDA reduce los escenarios validos.
- Opciones de despliegue: la via oficial es la libreria `torch-pointcloud` (`tp.create_model(..., pretrained=True)`), con `spconv` y `flash-attn` instalados. No se mencionan servidores de inferencia como vLLM, TGI, llama.cpp ni Ollama, que no aplican a un modelo de nube de puntos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados comparativos con otros modelos de segmentacion de nubes de puntos. Como referencia contextual, la model card indica que el checkpoint deriva de la implementacion Pointcept de PTV3 y que el articulo original de PTV3 (CVPR 2024) es la fuente de la arquitectura, sin cifras comparativas adicionales.

| Modelo | Parametros | Contexto / alcance | Rendimiento ScanNet20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3-ppt.scannet20.pointcept | 97,3 M | Nube completa, vecindad serializada | mIoU 78,43 / OA 92,43 | MIT | Hugging Face, libreria torch-pointcloud |
| PTV3 (Pointcept) | No disponible | No disponible | No disponible | MIT (repo Pointcept) | GitHub |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre ScanNet y Structured3D, ambos de interiores; el rendimiento en exteriores, LiDAR a larga distancia o industriales no esta documentado.
- Tasa de acierto no perfecta: 78,43 mIoU implica errores sistematicos en clases minoritarias o geometricamente ambiguas; la salida no es apta como verdad de referencia sin revision.
- Probabilidades mas planas que el modelo original: la model card advierte explicitamente de que al colapsar la cabeza CLIP en una capa lineal se obtienen predicciones correctas pero con confianza menos nitida, lo que afecta a umbrales de confianza y a la deteccion de incertidumbre.
- Sesgos: no se documenta ninguna analisis de sesgo demografico o geografico, pero la composicion de ScanNet y Structured3D condiciona el vocabulario de 20 clases y la apariencia de los escaneos.
- Riesgo de alucinacion: no aplica en sentido generativo; el riesgo analogo es la asignacion segura de una clase erronea en puntos fuera de distribucion.
- Dependencias fragiles: requiere `spconv` y `flash-attn` compilados para la version concreta de torch y CUDA, y ejecucion en GPU; no hay soporte CPU documentado.
- Licencia MIT, permisiva para uso comercial, pero la atribucion y las citas de PTV3, ScanNet y PyTorch PointCloud deben mantenerse.
- Los resultados del model-index figuran como no verificados (`verified: false`), por lo que conviene reproducirlos antes de usarlos como referencia de produccion.
- No se especifica longitud de contexto ni rango maximo de puntos por nube; el ejemplo usa 8192 puntos, sin documentar limites superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.scannet20.pointcept
- Paper PTV3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Repo Pointcept: https://github.com/Pointcept/Pointcept
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
- DOI de la libreria: https://doi.org/10.5281/zenodo.22159632
