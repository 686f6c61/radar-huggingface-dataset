# torch-pointcloud/regtr.3dmatch.zi-jian-yew

## Resumen

RegTR es un modelo de registro de nubes de puntos (point cloud registration) que estima la transformación rígida entre dos nubes mediante la predicción directa de correspondencias punto a punto con un transformer. Este checkpoint concreto, publicado por el proyecto torch-pointcloud, es la conversión del modelo original de Zi Jian Yew y Gim Hee Lee (CVPR 2022) entrenado sobre el conjunto de datos 3DMatch, y está empaquetado en formato safetensors para su uso con la librería `torch-pointcloud`.

El modelo resuelve el problema clásico de alineamiento de escaneos 3D: dadas dos vistas parciales de una misma escena, predice qué puntos de una corresponden a puntos de la otra y deriva de ahí la matriz de transformación 4x4. Frente a pipelines tradicionales basados en descriptores locales más RANSAC, RegTR aborda el problema de extremo a extremo y evita el coste computacional del muestreo aleatorio.

Con 11,7 millones de parámetros, es un modelo compacto y ligero, orientado a inferencia sobre GPU de gama media. Su relevancia actual está en el ecosistema de robótica, reconstrucción 3D y SLAM, donde el registro de escaneos RGB-D o LiDAR es una operación fundamental y donde disponer de checkpoints reproducibles en safetensors simplifica el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para regresión de correspondencias punto a punto (RegTR) |
| Parametros totales | 11.714.739 (11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre nubes de puntos, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch no documentada) |
| Idiomas soportados | no disponible (modelo geométrico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 1 |
| Dimension de features | 1024 |
| Dataset de entrenamiento | 3DMatch |
| Libreria | torch-pointcloud |

## Arquitectura y entrenamiento

RegTR es un transformer que procesa dos nubes de puntos de forma conjunta y predice, para cada punto de la nube fuente, una posición correspondiente en la nube de referencia, junto con una puntuación de confianza. A partir de esas correspondencias, un módulo de decodificación estima la transformación rígida (matriz 4x4) sin recurrir a RANSAC. La arquitectura emplea atención sobre features geométricas de 1024 dimensiones y un canal de entrada, con un total de 11,7 M de parámetros.

El checkpoint fue entrenado sobre el conjunto 3DMatch, un benchmark de registro de escaneos RGB-D de interiores ampliamente utilizado. La model card no detalla el número de tokens ni la composición exacta del dataset más allá de la referencia a 3DMatch, ni indica si se aplicaron etapas de refinamiento posteriores al entrenamiento supervisado. El modelo original se describe en el paper REGTR (arXiv:2203.14517) y este checkpoint es una conversión directa del repositorio oficial `yewzijian/RegTR`, también bajo licencia MIT.

## Capacidades

- Registro de nubes de puntos: estima la transformación rígida entre dos vistas parciales de una escena 3D.
- Predicción de correspondencias punto a punto con puntuaciones de confianza asociadas.
- Funcionamiento de extremo a extremo sin RANSAC ni muestreo aleatorio en la fase de decodificación.
- Manejo de pares de nubes con solapamiento parcial, incluidos casos de bajo solapamiento (evaluado en 3DLoMatch).
- Entrada geométrica pura (coordenadas 3D), sin dependencia de color ni intensidad.
- Integración con la librería `torch-pointcloud` mediante `tp.create_model` y API de decodificación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente geométrico.

## Casos de uso

- Reconstrucción 3D de interiores: alinear secuencias de escaneos RGB-D de una misma habitación para fusionarlas en una malla única; el modelo está entrenado específicamente en 3DMatch, cuyo dominio son escenas de interior.
- SLAM y odometría visual: estimar el desplazamiento relativo entre dos capturas consecutivas de una cámara de profundidad para cerrar bucles en un mapa 3D.
- Registro de escaneos LiDAR de corto alcance: alinear nubes de puntos parciales en robótica móvil cuando el solapamiento es moderado o bajo, aprovechando su rendimiento en 3DLoMatch.
- Digitalización de patrimonio y objetos: emparejar vistas parciales de una escultura o pieza para generar un modelo completo a partir de múltiples ángulos.
- Automatización en inspección industrial: comparar la nube de puntos de una pieza escaneada con la nube de referencia CAD para detectar desviaciones geométricas.
- Preprocesado en pipelines de aprendizaje 3D: generar correspondencias y transformaciones pseudo-etiquetadas para entrenar otros modelos de segmentación o detección.
- Prototipado rápido en investigación: al ser un checkpoint ligero (11,7 M de parámetros) en safetensors, permite iterar en experimentos de registro sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| RR (recall de registro) | 3DMatch | 92,08 |
| 3DLoMatch / RR | 3DLoMatch | 64,63 |

No se han publicado en la información disponible otros resultados de benchmarks (como métricas de error de rotación o traslación) ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 11,7 M de parámetros los pesos ocupan del orden de decenas de MB en fp32, y la memoria dominante la determina el número de puntos de entrada (por ejemplo, 8192 puntos en el ejemplo de la model card).
- GPU recomendadas: cualquier GPU con soporte CUDA moderna; una RTX 3060 o superior es más que suficiente. Para lotes grandes de nubes de puntos conviene una RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos unos pocos GB de VRAM, dado el tamaño del modelo.
- Opciones de despliegue: `torch-pointcloud` con PyTorch; requiere `pyg-lib` compilado para la versión concreta de torch y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son entornos de modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegTR (este checkpoint) | 11,7 M | Nubes de puntos 3D | RR 92,08 en 3DMatch; 64,63 en 3DLoMatch | MIT | Hugging Face (torch-pointcloud) |
| Predator | no disponible en la información | Nubes de puntos 3D | no disponible en la información | no disponible | no disponible |
| GeoTransformer | no disponible en la información | Nubes de puntos 3D | no disponible en la información | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificados de parámetros, contexto o rendimiento de Predator ni GeoTransformer, por lo que la comparación cuantitativa no puede completarse. RegTR destaca por su enfoque de extremo a extremo sin RANSAC y por su reducido tamaño.

## Limitaciones y advertencias

- Entrenado exclusivamente en 3DMatch (escenas de interior RGB-D); su generalización a escenas exteriores, LiDAR de largo alcance o dominios muy distintos no está garantizada.
- El rendimiento cae notablemente en condiciones de bajo solapamiento: el recall en 3DLoMatch (64,63) es sustancialmente inferior al de 3DMatch (92,08).
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos antes de usarlos en producción.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Requiere `pyg-lib` compilado para la combinación exacta de PyTorch y CUDA, lo que puede complicar el despliegue en entornos heterogéneos.
- Riesgo de alucinación en el sentido geométrico: puede predecir correspondencias espurias en regiones sin solapamiento real; las puntuaciones de confianza deben filtrarse.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución a los autores originales y al proyecto torch-pointcloud.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/regtr.3dmatch.zi-jian-yew
- Paper REGTR: https://arxiv.org/abs/2203.14517
- Repositorio original: https://github.com/yewzijian/RegTR
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
