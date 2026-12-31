# torch-pointcloud/predator.modelnet40.prs-eth

## Resumen

Predator es un modelo de registro de nubes de puntos 3D diseñado específicamente para escenarios de bajo solapamiento entre dos nubes. Lo desarrolla el grupo PRS-ETH (Shengyu Huang, Zan Gojcic y colaboradores) y se publicó en CVPR 2021 con el artículo "PREDATOR: Registration of 3D Point Clouds with Low Overlap". Esta ficha corresponde al checkpoint concreto `predator.modelnet40.prs-eth`, convertido desde el repositorio original `prs-eth/OverlapPredator` y empaquetado para la librería torch-pointcloud.

El modelo resuelve el problema de estimar la transformación rígida (rotación y traslación) que alinea dos nubes de puntos cuando solo comparten una fracción pequeña de superficie. Para ello predice primero la probabilidad de solapamiento punto a punto mediante atención entre nubes y, a partir de ahí, genera descriptores de puntos que alimentan un módulo posterior de estimación de correspondencias y transformación. Cuenta con unos 22,6 millones de parámetros y acepta nubes con coordenadas de 3 dimensiones sin canales adicionales.

Es relevante porque el registro de bajo solapamiento es un cuello de botella clásico en reconstrucción 3D, robótica y emparejamiento de escaneos parciales, donde los métodos basados solo en geometría local fallan. El checkpoint está entrenado sobre ModelNet40 y se publica con licencia MIT, lo que facilita su integración en pipelines académicos y comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de atencion para solapamiento y descriptores de puntos (Predator), orientada a registro de nubes de puntos |
| Parametros totales | 22,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de nube de puntos; la model card muestra ejemplos con 8192 puntos) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors/FP32; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo 3D, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria torch-pointcloud) |

Otros datos técnicos destacados: canales de entrada 1, dimensión de características 2048, dataset de entrenamiento ModelNet40, tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

Predator es una arquitectura de red neuronal profunda para nubes de puntos. Su innovación principal es un módulo de atención de solapamiento que estima, mediante mecanismos de atención entre las dos nubes, qué puntos pertenecen a la región compartida; esa información sirve para ponderar la extracción de descriptores y reducir el impacto de los puntos sin correspondencia, algo crítico en bajo solapamiento. Sobre esos descriptores se construye después el emparejamiento de correspondencias y la estimación de la transformación rígida (matriz 4x4), tal como expone la API `model(...)` y `model.decode(out)` en el ejemplo de uso.

Según la model card, el checkpoint se entrenó sobre el conjunto de datos ModelNet40 (Zhirong Wu et al., CVPR 2015) y procede de la conversión del repositorio `prs-eth/OverlapPredator` (MIT). El artículo de referencia es "PREDATOR: Registration of 3D Point Clouds with Low Overlap" (CVPR 2021). No se proporciona en la información disponible el número de tokens ni la composición exacta de los datos de entrenamiento, ni si se aplicaron etapas de RLHF o DPO (no aplicables a este dominio), ni detalles adicionales sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Registro de nubes de puntos 3D: estima la transformación rígida de 4x4 (rotación y traslación) entre una nube origen y una nube referencia.
- Estimación de solapamiento: calcula qué puntos de cada nube pertenecen a la zona compartida, clave para escenarios de bajo solapamiento.
- Generación de descriptores de puntos de dimensión 2048 para emparejamiento de correspondencias.
- Predicción de correspondencias punto a punto mediante el método `decode`.
- Trabajo con pares de nubes de puntos de entrada de 3 canales (coordenadas XYZ) y procesamiento por lotes (`batch`, `batch_ref_pos`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión 2D, tool calling ni agentes.
- No se documentan capacidades multilingües ni modo de razonamiento (etiquetas think) por ser un modelo 3D especializado.
- Inferencia en PyTorch mediante la librería torch-pointcloud; requiere `pyg-lib` compilado para la versión de torch y CUDA correspondiente.

## Casos de uso

- Reconstrucción 3D de escenas: alinear escaneos parciales de una misma escena capturados desde distintas posiciones, aprovechando la estimación de solapamiento para descartar puntos sin correspondencia en zonas con poca superposición.
- Emparejamiento de escaneos LiDAR en robótica: registrar nubes consecutivas de un sensor LiDAR donde el movimiento del robot deja solo una fracción común de la escena, usando la transformación 4x4 predicha para actualizar la pose.
- Registro en SLAM y odometría: emplear el transform predicho como inicialización o verificación de la pose relativa entre fotogramas de nube de puntos.
- Modelado de objetos y escáner 3D: fusionar dos capturas parciales de una pieza mecánica o una escultura obtenidas desde ángulos distintos, corrigiendo la posición relativa con la salida del modelo.
- Benchmarking de métodos de registro: usar el checkpoint como referencia reproducible sobre ModelNet40 con las métricas RRE, RTE y RMSE documentadas por el autor.
- Investigación en aprendizaje de descriptores 3D: servir de base para entrenar o evaluar modelos de correspondencia de puntos en datasets derivados de ModelNet40.
- Integración en pipelines de visión 3D en PyTorch: cargar el modelo con `tp.create_model(..., pretrained=True)` y procesar lotes de pares de nubes mediante `collate`, con soporte de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Tarea | Dataset |
|---|---|---|---|
| RRE | 1,939 | point-cloud-registration | ModelNet40 |
| RTE | 0,022 | point-cloud-registration | ModelNet40 |
| RMSE | 0,021 | point-cloud-registration | ModelNet40 |
| ModelLoNet/RRE | 5,784 | point-cloud-registration | ModelNet40 |
| ModelLoNet/RTE | 0,129 | point-cloud-registration | ModelNet40 |
| ModelLoNet/RMSE | 0,127 | point-cloud-registration | ModelNet40 |

No se han publicado en la información disponible comparaciones con otros modelos ni resultados adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a este dominio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 22,6 millones de parámetros, el checkpoint en precisión completa ocupa del orden de decenas de MB, aunque el consumo en inferencia depende del número de puntos y del grafo/atención construido en `pyg-lib`.
- GPU recomendadas: no disponible; cualquier GPU con CUDA compatible con la build de `pyg-lib` y la versión de PyTorch instalada debería ser suficiente.
- Cabida en GPU de consumo: no disponible de forma explícita; por tamaño de parámetros es un modelo pequeño, pero el coste real lo determina la nube de puntos (el ejemplo de la model card usa 8192 puntos), no el número de parámetros.
- Opciones de despliegue: PyTorch con la librería torch-pointcloud (`pip install torch-pointcloud`) y `pyg-lib` compilado para la versión correspondiente de torch y CUDA; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo 3D de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de registro de nubes de puntos (como GeoTransformer, RPMNet o D3Feat) ni datos de los mismos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. El modelo está entrenado sobre ModelNet40, un dataset sintético de objetos, por lo que su generalización a escenas reales, LiDAR o dominios distintos no está garantizada.
- Riesgo de alucinación: no aplica en el sentido textual; en cambio, puede producir correspondencias y transformaciones incorrectas en pares con muy bajo solapamiento o con geometrías fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la limitación relevante es el tamaño de la nube de puntos procesada y la dependencia de `pyg-lib`.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, siempre que se conserve el aviso de copyright y la atribución correspondiente.
- Caveats para producción: los resultados del model-index figuran como no verificados; la instalación requiere compilar `pyg-lib` para la versión exacta de PyTorch y CUDA; el checkpoint procede de una conversión del repositorio original (`prs-eth/OverlapPredator`), por lo que conviene validar la equivalencia numérica frente al original; las métricas se declaran sobre ModelNet40 y no se aportan resultados en otros conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/predator.modelnet40.prs-eth
- Artículo PREDATOR: https://arxiv.org/abs/2011.13005
- Repositorio original (OverlapPredator): https://github.com/prs-eth/OverlapPredator
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentación de instalación: https://pytorch-pointcloud.org/latest/installation/
