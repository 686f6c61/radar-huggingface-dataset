# torch-pointcloud/regtr.3dmatch.zi-jian-yew

## Resumen

`regtr.3dmatch.zi-jian-yew` es un modelo de registro de nubes de puntos 3D que predice correspondencias entre dos escaneos y la transformación rígida que los alinea. Lo desarrollan Zi Jian Yew y Gim Hee Lee (paper REGTR, CVPR 2022) y esta versión concreta es una conversión a la librería `torch-pointcloud` de Arthur Dujardin, publicada en el Hub de Hugging Face bajo el identificador `torch-pointcloud/regtr.3dmatch.zi-jian-yew`.

El modelo tiene 11,7 millones de parámetros, recibe un canal de entrada por punto y trabaja con representaciones de 1024 características. Está entrenado sobre el conjunto 3DMatch (interiores RGB-D reconstruidos) y reporta un recall (RR) de 92,16 en 3DMatch y de 64,72 en 3DLoMatch, el subconjunto de pares con solapamiento bajo.

Su relevancia práctica está en que resuelve el registro de forma *end-to-end* con transformers: en lugar de extraer descriptores, emparejarlos con RANSAC y estimar la transformación en etapas, el modelo regresa directamente las correspondencias y la matriz de transformación 4x4. Es un checkpoint pequeño (11,7 M de parámetros), con licencia MIT y pesos en safetensors, utilizable en pipelines de reconstrucción 3D, robótica o SLAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para registro de nubes de puntos (regresión de correspondencias y transformación rígida, REGTR) |
| Parámetros totales | 11.714.739 (aprox. 11,7 M) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de nube de puntos con número variable de puntos; ejemplo de la model card con 8192 puntos) |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar; el repo no declara variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo geométrico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `torch-pointcloud`; requiere `pyg-lib` compilado para la versión de torch y CUDA) |

Otros datos de la model card: canales de entrada 1, dimensionalidad de características 1024, conjunto de entrenamiento 3DMatch, biblioteca `torch-pointcloud`, pipeline del Hub no disponible.

## Arquitectura y entrenamiento

REGTR es una arquitectura basada en transformer que opera sobre nubes de puntos representadas como conjuntos: un encoder compartido extrae características por punto y un módulo de atención cruzada entre la nube fuente y la de referencia infiere correspondencias punto a punto. A partir de esas correspondencias, el modelo regresa la transformación rígida (matriz 4x4) de forma diferenciable, prescindiendo del postprocesado clásico con RANSAC o SVD. El checkpoint usa 1 canal de entrada y 1024 características, con 11,7 millones de parámetros totales.

El entrenamiento se realizó sobre 3DMatch, un dataset de fragmentos de reconstrucciones RGB-D de interiores, y se evalúa en 3DMatch y 3DLoMatch (pares con bajo solapamiento). La model card no detalla el número de tokens/iteraciones, la composición exacta del dataset, ni si se empleó RLHF/DPO (no aplica a un modelo geométrico); esa información figura, en su caso, en el paper original. La conversión a `torch-pointcloud` proviene del repositorio de referencia `yewzijian/RegTR` (MIT).

## Capacidades

- Estimación de correspondencias punto a punto entre dos nubes de puntos 3D.
- Regresión directa de la transformación rígida (matriz 4x4) a partir de las correspondencias, sin postprocesado iterativo obligatorio.
- Registro end-to-end de fragmentos de escaneo de interiores (3DMatch/3DLoMatch).
- Manejo de pares con solapamiento parcial, incluidos escenarios de bajo solapamiento (evaluados en 3DLoMatch).
- Procesamiento por lotes (`batch`) de pares de nubes mediante la API de `torch-pointcloud`.
- No dispone de capacidades de texto, visión 2D, tool calling ni agentes: es un modelo puramente geométrico.

## Casos de uso

- Reconstrucción 3D de interiores: alinear fragmentos parciales de escaneos RGB-D para fusionarlos en una malla o nube global coherente; el modelo está entrenado específicamente sobre 3DMatch, el dominio de interiores.
- Robótica de interiores y navegación: estimar el desplazamiento relativo entre dos tomas consecutivas de profundidad para localización y mapeo, aprovechando que el modelo devuelve directamente la transformación 4x4.
- SLAM de baja sobrecarga: usar el modelo como módulo de relocalización cuando el solapamiento entre tomas es bajo, escenario cubierto por su evaluación en 3DLoMatch.
- Escaneo con dispositivos móviles o de consumo: el tamaño de 11,7 M de parámetros permite ejecutar la inferencia en GPUs de gama media o incluso en CPU para lotes reducidos.
- Repositorio base para fine-tuning: al ser un checkpoint MIT de una arquitectura publicada, se puede reentrenar sobre dominios propios (por ejemplo, exteriores o LiDAR) partiendo de pesos preentrenados en 3DMatch.
- Integración en pipelines de visión por computador en PyTorch: la API de `torch-pointcloud` expone `create_model` y `decode`, lo que facilita encadenar el registro con etapas posteriores de reconstrucción o detección.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Point-cloud-registration | 3DMatch | RR (recall) | 92,16 |
| Point-cloud-registration | 3DLoMatch | RR (recall) | 64,72 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, métricas de error de rotación/traslación o comparaciones con otros métodos) más allá de los valores anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 11,7 M de parámetros (unos 47 MB en FP32 para los pesos), la huella dominante será la memoria de las nubes de puntos de entrada (por ejemplo, 8192 puntos por nube en el ejemplo de la model card) y los tensores intermedios de atención.
- GPU recomendadas: no se especifica ninguna; por tamaño, cualquier GPU con soporte CUDA compatible con `pyg-lib` debería ser suficiente (GTX/RTX de gama media o superior, A100/H100 si se requiere mayor throughput).
- ¿Cabe en GPU de consumo? Por número de parámetros sí es viable en GPUs de consumo; el límite real vendrá de la compilación de `pyg-lib` para la versión de torch y CUDA instalada y del número de puntos por nube.
- Opciones de despliegue: la model card solo documenta `torch-pointcloud` (instalación vía `pip install torch-pointcloud` más `pyg-lib`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia internar del propio modelo, su paper original (REGTR, CVPR 2022) es la única fuente citada, y la model card no incluye tabla comparativa frente a otros métodos de registro.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regtr.3dmatch.zi-jian-yew | 11,7 M | no aplica | RR 92,16 (3DMatch), RR 64,72 (3DLoMatch) | MIT | Hugging Face (`torch-pointcloud/regtr.3dmatch.zi-jian-yew`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio de entrenamiento limitado: entrenado en 3DMatch (escaneos RGB-D de interiores). Su rendimiento en exteriores, LiDAR o geometrías muy distintas no está garantizado.
- Solapamiento: aunque se evalúa en 3DLoMatch, el recall cae de 92,16 a 64,72 en pares de bajo solapamiento; en escenarios reales con solapamiento muy reducido puede fallar.
- Sin verificación independiente: los resultados del `model-index` están marcados como `verified: false`, es decir, son cifras declaradas por el autor.
- Licencia MIT: permite uso comercial con atribución; no obstante, conviene revisar las licencias de las dependencias (`pyg-lib`, `torch-pointcloud`) y del dataset 3DMatch si se reentrena.
- Requisito de compilación: `pyg-lib` debe compilarse para la versión exacta de PyTorch y CUDA; esto puede dificultar el despliegue en entornos no reproducibles.
- Uso no lingüístico: no soporta texto, idiomas ni razonamiento; no debe tratarse como un modelo generativo.
- Punto de entrada: la model card no documenta límites máximos de puntos, ni el comportamiento con nubes muy densas o muy dispersas; hay que validarlo en cada caso de uso.
- Datos incompletos: no hay información sobre cuantización, latencia, requisitos exactos de VRAM ni sesgos específicos más allá de los propios del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regtr.3dmatch.zi-jian-yew
- Paper REGTR: https://arxiv.org/abs/2203.14517
- Repositorio original RegTR: https://github.com/yewzijian/RegTR
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de PyTorch PointCloud: https://pytorch-pointcloud.org/latest/installation/
- Dataset 3DMatch (paper CVPR 2017): https://arxiv.org/abs/1703.02915
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
