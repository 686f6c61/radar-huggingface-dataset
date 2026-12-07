# weecology/deepforest-tree-dinov3

## Resumen

deepforest-tree-dinov3 es un modelo de visión por computador publicado en Hugging Face por el grupo weecology, orientado a la detección de árboles en imágenes aéreas y de satélite. Se distribuye como pesos en formato safetensors (319 227 181 parámetros, aproximadamente 2,6 GB en el repositorio) empaquetados mediante la integración PyTorchModelHubMixin, lo que permite cargarlo directamente desde el Hub con la librería deepforest.

El nombre indica que el modelo combina el framework DeepForest (detección de objetos sobre imágenes RGB de dosel forestal) con un backbone DINOv3, el extractor de características visuales auto-supervisado de Meta. La model card publicada es prácticamente vacía: no incluye código, paper, documentación, licencia, idiomas ni pipeline declarados, por lo que la mayor parte de las especificaciones no están disponibles en la información proporcionada.

Es relevante para equipos de teledetección y ecología cuantitativa que quieran evaluar un detector de copas de árbol preentrenado con un backbone moderno, pero debe tratarse como un artefacto experimental: sin model card sustantiva ni métricas publicadas, cualquier uso en producción exige validación propia sobre el dataset objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, detector de objetos DeepForest con backbone DINOv3; no confirmado en la model card) |
| Parametros totales | 319 227 181 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (integración PyTorchModelHubMixin) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna en la model card. El identificador del repositorio sugiere un detector de objetos tipo DeepForest (cajas delimitadoras sobre copas de árbol en imágenes aéreas) cuyo extractor de características sería DINOv3, un modelo de visión auto-supervisado. No se confirma en la documentación disponible ni el tipo de cabeza de detección, ni la resolución de entrada, ni el número de clases.

Tampoco se dispone de datos sobre el conjunto de entrenamiento: número de imágenes, composición del dataset, resolución espacial, regiones geográficas cubiertas, si hubo aumento de datos o ajuste fino supervisado desde DINOv3. No se han publicado detalles de RLHF, DPO ni de ninguna innovación técnica específica. Toda la información de entrenamiento figura como "More Information Needed" en la model card.

## Capacidades

- Detección de objetos sobre imágenes RGB, presumiblemente copas de árbol (no confirmado explícitamente en la model card).
- Extracción de características visuales mediante un backbone basado en DINOv3 (inferido del nombre del repositorio).
- Carga directa desde el Hub mediante PyTorchModelHubMixin.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Modo thinking, visión generativa, audio: no disponible.

## Casos de uso

- Inventario forestal a partir de ortofotos: ejecutar el detector sobre mosaicos RGB de alta resolución para contar copas de árbol y estimar densidad de dosel por parcela, siempre que se valide previamente contra inventarios de campo.
- Seguimiento de cubierta arbórea urbana: procesar imágenes aéreas de ciudades para localizar árboles individuales y alimentar índices de arbolado urbano; el modelo actúa como etapa de detección dentro de un pipeline SIG.
- Monitorización de reforestación: comparar detecciones entre vuelos temporales para estimar supervivencia de plantaciones, usando el modelo como detector base y un paso posterior de emparejamiento entre fechas.
- Investigación ecológica reproducible: servir como línea base preentrenada en experimentos de ecología cuantitativa, con la ventaja de cargarse directamente desde el Hub mediante PyTorchModelHubMixin.
- Etiquetado asistido (active learning): usar las detecciones como preanotaciones para acelerar el etiquetado manual de nuevos datasets de dosel, revisando y corrigiendo las cajas generadas.
- Integración en pipelines de teledetección: incorporarlo como módulo de inferencia por lotes sobre teselas (por ejemplo, en flujos con GDAL/Rasterio) para generar capas vectoriales de copas de árbol.
- Evaluación comparativa de backbones: medir el efecto de sustituir el extractor de características clásico de DeepForest por DINOv3 en tareas de detección de copas, dado el interés creciente en backbones auto-supervisados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,3 GB solo para pesos (319 M de parámetros × 4 bytes), más activaciones; en la práctica, unos 2-4 GB según resolución de entrada y tamaño de lote.
- En FP16/BF16 los pesos ocupan aproximadamente 0,64 GB, con lo que el modelo cabe holgadamente en cualquier GPU de consumo con 8 GB o más.
- GPU recomendadas: RTX 3060/4060 o superiores para lotes pequeños; A100/H100 o L4 para procesado masivo de teselas a gran escala.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660 6 GB en adelante con lotes pequeños (estimación, no verificada).
- Opciones de despliegue: carga nativa vía PyTorchModelHubMixin; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weecology/deepforest-tree-dinov3 | 319 M | Detección de árboles (inferida) | no aplica | no disponible | Hugging Face |
| DeepForest (weecology) | no disponible en la información | Detección de copas de árbol | no aplica | no disponible en la información | GitHub / PyPI |
| DINOv3 (Meta) | no disponible en la información | Backbone visual auto-supervisado | no aplica | no disponible en la información | Hugging Face / Meta |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no incluye licencia: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- No hay métricas publicadas (mAP, precisión/recall) ni descripción del dataset de entrenamiento, por lo que se desconoce su dominio de validez (regiones, tipos de bosque, sensores, resoluciones).
- Riesgo de falsos positivos y negativos en imágenes fuera de la distribución de entrenamiento (por ejemplo, imágenes de dron, LiDAR o satélites de baja resolución).
- No se documentan sesgos geográficos ni demográficos; en teledetección es habitual que los modelos fallen en biomas no representados en el entrenamiento.
- Alucinación en sentido estricto no aplica (no genera texto), pero sí puede producir detecciones espurias en texturas que se parezcan a copas.
- El repositorio tiene muy poca tracción (24 descargas, 0 likes) y la documentación está marcada como pendiente: trátese como artefacto experimental.
- Sin información sobre resolución de entrada esperada ni preprocesado, la integración requiere ingeniería inversa del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weecology/deepforest-tree-dinov3
- Integración PyTorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
- Organización weecology en Hugging Face: https://huggingface.co/weecology
- Repositorio DeepForest (GitHub): no disponible en la información proporcionada
- Paper: no disponible
- Documentación: no disponible
