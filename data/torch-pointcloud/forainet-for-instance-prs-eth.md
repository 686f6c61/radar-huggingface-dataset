# torch-pointcloud/forainet.for-instance.prs-eth

## Resumen
`forainet.for-instance.prs-eth` es un modelo de segmentación de instancias sobre nubes de puntos 3D desarrollado por el grupo torch-pointcloud a partir del código original de prs-eth (ETH Zúrich). Implementa la red PointGroup con una cabeza de embeddings de instancia orientada a la detección y delimitación de árboles individuales, y está entrenado sobre el conjunto de datos FOR-instance, un benchmark de escaneo láser aéreo con UAV para inventario forestal.

El modelo cuenta con 11,3 millones de parámetros, acepta nubes de puntos de 4 canales de entrada y predice una única clase (árboles individuales). Su interés radica en que traslada técnicas de deep learning 3D de vanguardia a un problema aplicado de inventario forestal automatizado: segmentar cada árbol de forma individual a partir de LiDAR de alta densidad, algo crítico para estimar biomasa, volumen de madera y salud del bosque a escala de rodal.

Se distribuye en formato safetensors a través de la librería torch-pointcloud y con licencia BSD-3-Clause, lo que facilita su uso en investigación y en pipelines de producción. En FOR-instance alcanza un F1 de 82,64 y un mIoU de 74,52, cifras que lo sitúan como una referencia práctica para tareas de segmentación de instancias en nubes de puntos forestales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointGroup (red de segmentación de instancias sobre nubes de puntos) con cabeza de embeddings de instancia |
| Parametros totales | 11.360.494 (11,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (nubes de puntos; el ejemplo de la model card usa 8192 puntos) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo 3D, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería torch-pointcloud) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura PointGroup, una red de segmentación de instancias en nubes de puntos que combina una etapa de segmentación semántica con una etapa de agrupación de instancias. Para ello utiliza una cabeza de embeddings de instancia que produce representaciones por punto o por vóxel (16 características por vóxel, según la model card, exportables mediante `forward_features`), sobre las que se aplica un proceso de agrupación para obtener las instancias finales. La entrada son nubes de puntos de 4 canales (posiciones xyz más un canal adicional) y la salida es una única clase, orientada a árboles individuales. El modelo emplea kernels GPU-only (depende de `spconv` y `pyg-lib`), lo que lo hace dependiente de compilaciones específicas de torch y CUDA.

El entrenamiento se realizó sobre el conjunto FOR-instance, un benchmark de escaneo láser aéreo con UAV para segmentación semántica y de instancias de árboles individuales (Puliti et al., 2023). El modelo se convierte desde el repositorio original prs-eth/ForAINet y se acompaña de la publicación "Automated forest inventory: analysis of high-density airborne LiDAR point clouds with 3D deep learning" (Xiang et al., Remote Sensing of Environment, 2024). No se documentan en la información disponible detalles sobre número de tokens/puntos de entrenamiento, composición exacta del dataset, ni uso de RLHF/DPO (no aplicable a este tipo de modelo). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Segmentación de instancias sobre nubes de puntos 3D: identifica y separa árboles individuales en una nube de puntos.
- Segmentación semántica implícita: la red PointGroup produce etiquetas semánticas antes de agrupar instancias.
- Extracción de características por vóxel mediante `forward_features` (vector de 16 dimensiones por vóxel), útil para tareas aguas abajo.
- Predicción de máscaras de instancia, etiquetas, puntuaciones y batch (`model.decode` devuelve `mask_index`, `labels`, `scores` y `batch`).
- Procesamiento de nubes de puntos de 4 canales de entrada.
- Ejecución en GPU (kernels GPU-only; no se documenta soporte CPU).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Inventario forestal automatizado: el modelo segmenta árboles individuales a partir de nubes LiDAR de alta densidad, permitiendo contar árboles y estimar densidad por rodal; es adecuado porque está entrenado específicamente sobre FOR-instance, un benchmark de inventario forestal.
- Estimación de biomasa y volumen de madera: al delimitar cada árbol individual se pueden calcular métricas dasométricas (altura, diámetro, copa) por instancia; encaja por su salida de instancias con máscaras y puntuaciones.
- Monitorización de salud y estructura del bosque: la segmentación de instancias permite comparar inventarios en el tiempo y detectar cambios en la estructura del rodal; el modelo ofrece mIoU de 74,52 en FOR-instance, adecuado para análisis comparativos.
- Integración en pipelines de teledetección con UAV: el modelo se carga con torch-pointcloud y acepta nubes de puntos preprocesadas con `info["transform"]`, lo que facilita su inclusión en flujos de procesamiento de LiDAR aéreo.
- Extracción de características para modelos aguas abajo: mediante `forward_features` se obtienen embeddings por vóxel (16 dimensiones) que pueden alimentar clasificadores o modelos de regresión para predicción de atributos forestales.
- Investigación en deep learning 3D: como implementación reproducible de PointGroup convertida desde prs-eth/ForAINet y con licencia BSD-3-Clause, sirve como base para experimentos de segmentación de instancias en nubes de puntos.
- Prototipado con datos sintéticos: la model card incluye un ejemplo con nubes sintéticas de 8192 puntos, útil para validar la instalación y el pipeline antes de procesar datos reales.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo en el dataset FOR-instance (tarea `point-cloud-instance-segmentation`):

| Metrica | Valor | Verificado |
|---|---|---|
| F1 | 82,64 | no |
| Precision | 85,95 | no |
| Recall | 79,57 | no |
| MUCov | 77,64 | no |
| mIoU | 74,52 | no |

No se han publicado en la información disponible resultados comparativos con otros modelos para esta tarea.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 11,3 M de parámetros, el peso del modelo es pequeño (decenas de MB en fp32), pero el consumo real dependerá del número de puntos procesados (el ejemplo usa 8192 puntos) y de las estructuras intermedias de PointGroup/vóxeles.
- GPU recomendadas: no se especifican modelos concretos. El modelo requiere kernels GPU-only (`spconv`, `pyg-lib`), por lo que se necesita una GPU NVIDIA compatible con CUDA.
- ¿Cabe en consumer GPU? No se documenta explícitamente; por el tamaño del modelo es plausible en GPUs de consumo con CUDA, pero debe verificarse con la compilación de `spconv`/`pyg-lib` adecuada.
- Opciones de despliegue: vía librería `torch-pointcloud` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Se requiere `pip install torch-pointcloud` más `spconv` y `pyg-lib` compilados para la versión de torch y CUDA correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. Como referencia arquitectónica, la model card indica que se trata de una red PointGroup convertida desde prs-eth/ForAINet; no se ofrecen cifras de otros modelos para una comparación cuantitativa.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forainet.for-instance.prs-eth | 11,3 M | nubes de puntos de 4 canales | F1 82,64; mIoU 74,52 en FOR-instance | BSD-3-Clause | Hugging Face (torch-pointcloud) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre FOR-instance, el rendimiento puede degradarse en bosques o sensores con distribuciones distintas a las del dataset.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos/negativos en la detección y agrupación de instancias (precision 85,95 y recall 79,57 indican margen de error, especialmente en recall).
- Limitaciones de contexto o idioma: no aplica el concepto de idioma; la entrada son nubes de puntos. No se documenta el número máximo de puntos soportado, aunque el ejemplo usa 8192.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin respaldo; debe conservarse el aviso de copyright y la licencia. El modelo deriva de prs-eth/ForAINet (también BSD-3-Clause).
- Caveats para producción: requiere GPU con kernels CUDA y compilaciones específicas de `spconv` y `pyg-lib` que deben coincidir con la versión de torch y CUDA; esto complica el despliegue reproducible. El modelo es GPU-only (no se documenta ruta CPU).
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) por el autor.
- Repo de tamaño 0.0 GB en los metadatos del Hub y 79 descargas, lo que sugiere un modelo poco adoptado; conviene validar el pipeline y el rendimiento en datos propios antes de usarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/torch-pointcloud/forainet.for-instance.prs-eth
- Repositorio original ForAINet (prs-eth): https://github.com/prs-eth/ForAINet
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Paper ForAINet (arXiv:2312.15084): https://arxiv.org/abs/2312.15084
- Paper FOR-instance (arXiv:2309.01279): https://arxiv.org/abs/2309.01279
- DOI Zenodo de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
