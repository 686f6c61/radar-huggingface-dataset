# strangelab/depth-anything-v2-small-fp16-storage

## Resumen

Depth Anything V2 Small es un modelo de estimación de profundidad monocular desarrollado por Lihe Yang y colaboradores (publicado en arXiv:2406.09414). Dado un único imagen RGB, predice un mapa de profundidad relativa inversa: valores mayores indican superficies más cercanas a la cámara. La arquitectura se basa en un backbone DINOv2 y produce mapas densos de profundidad sin necesidad de calibración por escena, lo que lo hace útil para visión por computador en robótica, realidad aumentada o generación 3D.

La ficha que nos ocupa, `strangelab/depth-anything-v2-small-fp16-storage`, es una conversión de los pesos originales de float32 a float16 realizada por Strange Lab con fines exclusivos de almacenamiento y transferencia. No se ha reentrenado ni modificado la arquitectura ni el preprocesado: el autor documenta que la correlación de Spearman mínima entre los mapas predichos por los pesos originales y los compactos es de 0,999994 sobre una rejilla de cuatro píxeles, y que las decisiones cerca/lejos coinciden en 393.035 de 393.051 muestras del benchmark TUM RGB-D. El modelo tiene 24.785.089 parámetros totales y mantiene la licencia Apache-2.0 del modelo base.

La relevancia de esta variante es logística: reduce el tamaño del repositorio de aproximadamente 99,2 MB a 49,6 MB, lo que abarata el almacenamiento y la distribución. Conviene tener en cuenta que al cargarse en CPU con Transformers 4.51.3 los pesos se expanden de nuevo a float32, por lo que el ahorro aplica al almacenamiento y la transferencia, no necesariamente a la memoria en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv2 y cabecera de estimación de profundidad densa (Depth Anything V2) |
| Parametros totales | 24.785.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen única) |
| Tipos de cuantizacion | float16 en almacenamiento; float32 al cargar en CPU con Transformers 4.51.3; existen variantes ONNX FP16 y Q4F16 en el port de onnx-community |
| Idiomas soportados | no disponible (modelo sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Depth Anything V2 Small emplea un backbone DINOv2 de tamaño Small con una cabeza de predicción de profundidad que genera mapas densos de profundidad relativa inversa. La versión V2 del trabajo original sustituye el uso de datos etiquetados reales por datos sintéticos de alta calidad durante el entrenamiento, complementados con pseudoetiquetado sobre imágenes reales no etiquetadas a gran escala, lo que mejora la generalización y reduce artefactos en bordes y superficies finas respecto a la V1.

Esta ficha concreta no aporta información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de regresión densa de profundidad). La única modificación respecto al modelo base es la conversión de pesos de float32 a float16 para almacenamiento; el autor indica que se preservan la arquitectura y el preprocesado upstream. La evaluación reportada se limita a la equivalencia numérica entre pesos originales y compactos sobre el benchmark TUM RGB-D, no a una reevaluación del rendimiento absoluto del modelo.

## Capacidades

- Estimación de profundidad relativa inversa a partir de una imagen RGB única.
- Generación de mapas densos de profundidad con resolución espacial completa.
- Funcionamiento sin calibración ni escala absoluta: la salida es relativa, no métrica.
- Inferencia en CPU y GPU mediante la pipeline `depth-estimation` de Transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Exportación a ONNX disponible a través del port de la comunidad (grafos FP16 y Q4F16).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de regresión.

## Casos de uso

- Robótica móvil y navegación: el modelo proporciona un mapa de profundidad relativa por fotograma que permite estimar distancias ordenadas y detectar obstáculos cercanos en robots con una sola cámara RGB, sin necesidad de sensores de profundidad dedicados.
- Realidad aumentada: inserción de objetos virtuales con oclusión coherente respecto a la escena real, usando el mapa de profundidad para determinar qué píxeles están delante o detrás del objeto virtual.
- Reconstrucción 3D y fotogrametría ligera: generación de nubes de puntos a partir de imágenes individuales o secuencias, útil cuando no se dispone de pares estéreo ni de LiDAR.
- Preprocesado para segmentación y detección: el mapa de profundidad sirve como canal adicional de entrada para modelos de segmentación semántica o detección de objetos, mejorando la separación de instancias superpuestas.
- Edición de imagen y desenfoque de profundidad sintético: generación de máscaras de profundidad para efectos de bokeh, reenfoque o sustitución de fondos en pipelines de postproducción.
- Automoción y ADAS de bajo coste: estimación de profundidad monocular como señal auxiliar en sistemas de asistencia a la conducción que ya cuentan con cámara frontal, para clasificar proximidad de vehículos y peatones.
- Despliegue en dispositivos con recursos limitados: gracias al tamaño reducido de los pesos (49,6 MB en fp16) y a las variantes ONNX Q4F16 (19,1 MB), puede ejecutarse en entornos de borde o en CPU con latencias del orden de 250 ms por imagen, según la medición local del autor.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar de estimación de profundidad (como NYUv2, KITTI o Sintel) para esta variante. La única evaluación reportada es una comparación de equivalencia entre los pesos originales y los compactos sobre el benchmark TUM RGB-D:

| Metrica | Pesos originales (float32) | Esta exportacion (fp16) |
|---|---|---|
| Decisiones cerca/lejos coincidentes con el otro modelo | 393.585 de 393.051 muestras | 383.579 de 393.051 muestras |
| Correlacion de Spearman minima por imagen | 0,999994 (referencia) | 0,999994 (referencia) |
| Tiempo mediano en caliente (CPU local) | 250 ms | 257 ms |
| Tamano en almacenamiento | 99.173.660 bytes | 49.603.410 bytes |

No se han publicado resultados de benchmarks de rendimiento absoluto (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no aplican a un modelo de estimación de profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para una imagen de resolución estándar; el modelo es muy ligero (24,8 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100, H100 y GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer de los últimos años, e incluso en CPU.
- Opciones de despliegue: pipeline `depth-estimation` de Transformers, ONNX Runtime (grafos FP16 y Q4F16 del port de onnx-community), y exportación a otros runtimes mediante ONNX.
- Latencia y throughput: el autor reporta un tiempo mediano en caliente de 250 ms (original) y 257 ms (esta exportación) en una ejecución local en CPU; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth Anything V2 Small (esta ficha) | 24,8 M | imagen RGB unica | Apache-2.0 | Hugging Face, ONNX |
| Depth Anything V2 Small (original float32) | 24,8 M | imagen RGB unica | Apache-2.0 | Hugging Face |
| Depth Anything V2 Base / Large | no disponible en la informacion | imagen RGB unica | Apache-2.0 | Hugging Face |
| MiDaS / DPT (familia) | no disponible en la informacion | imagen RGB unica | licencias variables | Hugging Face, torch.hub |

La comparación con alternativas de la misma categoría (MiDaS, DPT, Depth Anything V1) no está disponible con datos numéricos en la información proporcionada; solo se confirma que el modelo base y esta exportación comparten arquitectura y licencia, diferenciándose únicamente en el formato de almacenamiento de los pesos.

## Limitaciones y advertencias

- La salida es profundidad relativa inversa, sin escala absoluta: no puede usarse directamente para medir distancias en metros sin calibración adicional.
- La evaluación reportada cubre solo escenas interiores de Kinect del benchmark TUM RGB-D, con cinco secuencias y 25 imágenes; la generalización a exteriores, escenas nocturnas o dominios muy distintos no está validada en esta ficha.
- El autor advierte que los fotogramas dentro de cada grabación están relacionados, por lo que la muestra no es independiente y los resultados deben interpretarse con cautela.
- El ahorro de tamaño aplica a almacenamiento y transferencia; al cargar en CPU con Transformers 4.51.3 los pesos se expanden a float32, por lo que la memoria en tiempo de inferencia no se reduce necesariamente.
- Riesgo de alucinación en el sentido de mapas de profundidad plausibles pero incorrectos en regiones ambiguas (superficies reflectantes, transparentes o con texturas repetitivas), inherente a los modelos monoculares.
- No se han documentado sesgos específicos ni evaluaciones de equidad para esta variante; al ser un modelo visual, los sesgos provendrían de los datos de entrenamiento del modelo base.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución del modelo base y del trabajo original.
- Para producción, verificar la versión exacta de Transformers (probada con 4.51.3) y validar la equivalencia numérica en el dominio de aplicación concreto antes de sustituir los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/depth-anything-v2-small-fp16-storage
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Revisión upstream referenciada: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf/tree/5426e4f0f36572d16453bbda7a8389317b1bef99
- Paper: https://arxiv.org/abs/2406.09414
- Benchmark TUM RGB-D: https://cvg.cit.tum.de/data/datasets/rgbd-dataset
- Port ONNX de la comunidad: https://huggingface.co/onnx-community/depth-anything-v2-small/tree/4472b7362082ad9968fee890ca0f1e5aca36b93d/onnx
