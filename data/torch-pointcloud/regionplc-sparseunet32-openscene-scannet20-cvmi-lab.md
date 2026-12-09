# torch-pointcloud/regionplc-sparseunet32-openscene.scannet20.cvmi-lab

## Resumen

RegionPLC es un modelo de segmentación de nubes de puntos en 3D con capacidad de vocabulario abierto (open-vocabulary), desarrollado por el grupo CVMI-Lab y empaquetado para la librería torch-pointcloud. Concretamente, este checkpoint es una SparseUNet de 32 canales de características alineada con el espacio de texto de CLIP, entrenada sobre ScanNet con 20 clases semánticas. Su propósito es asignar una etiqueta semántica a cada punto de una escena 3D sin depender de un conjunto cerrado de categorías predefinidas.

La innovación principal reside en el aprendizaje contrastivo región-texto: el modelo aprende a proyectar regiones de la nube de puntos al mismo espacio de embeddings que los textos de CLIP, de modo que en inferencia basta con calcular la similitud coseno entre el embedding de cada punto (512 dimensiones) y los prompts de texto de las categorías deseadas para etiquetar la escena. Esto permite segmentar categorías no vistas durante el entrenamiento simplemente cambiando el vocabulario de texto.

Con 30,2 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto y especializado, pensado para investigación en comprensión de escenas 3D y para integrarse en pipelines de percepción 3D. La licencia Apache-2.0 facilita su uso comercial. El checkpoint fue publicado en diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SparseUNet (convolución dispersa 3D) con alineación a espacio CLIP |
| Parametros totales | 30.194.112 (30,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal punto-texto; el texto se procesa vía CLIP) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una SparseUNet con 32 canales de características y 6 canales de entrada (coordenadas y color), que produce embeddings de 512 dimensiones alineados con `openai/clip-vit-base-patch32`. La arquitectura emplea convoluciones dispersas (spconv), lo que permite procesar nubes de puntos de forma eficiente al operar únicamente sobre las posiciones ocupadas del espacio 3D. La alineación con CLIP se logra mediante aprendizaje contrastivo región-texto: las regiones de la nube de puntos se emparejan con descripciones textuales (region captions) y se optimiza la similitud entre ambas modalidades.

El entrenamiento se realizó sobre ScanNet con 20 clases semánticas. No se dispone en la información proporcionada del número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). El checkpoint se convirtió desde el repositorio oficial CVMI-Lab/PLA (Apache-2.0) y requiere `spconv` y `transformers` para su ejecución, con kernels exclusivos de GPU.

## Capacidades

- Segmentación semántica de nubes de puntos 3D en 20 clases de ScanNet.
- Segmentación de vocabulario abierto: permite etiquetar categorías arbitrarias definidas mediante prompts de texto gracias a la alineación con CLIP.
- Extracción de características por punto (32 canales) mediante `forward_features`.
- Procesamiento de nubes de puntos con coordenadas y color (6 canales de entrada).
- Inferencia por similitud coseno entre embeddings de puntos y embeddings de texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: dependen del modelo de texto CLIP asociado, no del checkpoint en sí.

## Casos de uso

- Segmentación de escenas de interior para robótica móvil: el modelo etiqueta sillas, mesas, paredes y suelo en nubes de puntos capturadas por sensores RGB-D, permitiendo a un robot doméstico construir mapas semánticos del entorno.
- Anotación automática de datasets 3D: dado que soporta vocabulario abierto, se puede usar para pre-etiquetar grandes volúmenes de escaneos y reducir el coste de anotación manual, revisando después las predicciones.
- Realidad aumentada y virtual: segmentar objetos de una habitación escaneada para permitir su manipulación virtual o la sustitución de muebles en aplicaciones de diseño de interiores.
- Búsqueda semántica en escenas 3D: al proyectar puntos y texto al mismo espacio, se pueden localizar objetos descritos con lenguaje natural ("la mesa junto a la ventana") dentro de un escaneo.
- Percepción para vehículos y drones en interiores: integración en pipelines de percepción que requieren comprensión semántica de espacios cerrados con recursos computacionales limitados (30 M de parámetros).
- Investigación en open-vocabulary 3D: base para experimentar con nuevos vocabularios y comparar contra otros métodos de segmentación de vocabulario abierto sobre ScanNet.
- Preprocesamiento para gemelos digitales: generar capas semánticas de edificios escaneados que alimenten modelos BIM o simulaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| mIoU | 63,64 |
| mAcc | 80,21 |
| OA | 80,02 |

Dataset: ScanNet (20 clases). Tarea: segmentación de nubes de puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 30,2 M de parámetros el peso del modelo es de aproximadamente 120 MB en fp32, por lo que la VRAM necesaria es modesta y vendrá dominada por el tamaño de la nube de puntos y las estructuras dispersas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA compatible con `spconv`; se requieren kernels exclusivos de GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (p. ej. RTX 3060 en adelante), aunque no se especifican requisitos mínimos exactos.
- Opciones de despliegue: librería `torch-pointcloud` con `spconv` y `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables (parámetros, contexto, rendimiento o licencia) para establecer una comparativa rigurosa. Se indica, por tanto: no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Entrenado sobre ScanNet con 20 clases; el rendimiento en dominios distintos (exteriores, escenas industriales) puede degradarse.
- La calidad de la segmentación de vocabulario abierto depende del modelo de texto CLIP y de la formulación de los prompts; vocabularios mal formulados producen etiquetas erróneas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Requiere `spconv` compilado contra la versión de PyTorch y CUDA del entorno, lo que puede complicar el despliegue.
- Solo funciona en GPU (kernels exclusivos de GPU), lo que limita entornos sin acelerador.
- Riesgo de sesgos heredados de ScanNet (escenas de interior predominantemente domésticas y de oficina) y de CLIP.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de las dependencias (`spconv`, `transformers`, CLIP) y del dataset ScanNet para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet32-openscene.scannet20.cvmi-lab
- Paper RegionPLC (arXiv): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación: https://pytorch-pointcloud.org/latest/installation/
- Modelo de texto CLIP: https://huggingface.co/openai/clip-vit-base-patch32
