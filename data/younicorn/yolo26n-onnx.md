# Younicorn/yolo26n-ONNX

## Resumen

yolo26n-ONNX es una exportación a formato ONNX del modelo de detección de objetos yolo26n, distribuido por el usuario Younicorn a partir de los pesos publicados por Ultralytics en su repositorio de assets. No se trata de un modelo de lenguaje, sino de una red neuronal convolucional para visión por computador, concretamente para detección de objetos, empaquetada como grafo ONNX con pesos externos para su carga directa en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.).

El repositorio se presenta como un contenedor único de precisión: en esta versión solo se publica la variante `fp16`, con pesos y cómputo en coma flotante de 16 bits, mientras que los grafos de referencia en float32 no se distribuyen. Según la model card, las variantes que perdían calidad fueron eliminadas en lugar de listarse, por lo que el catálogo publicado es reducido. El tamaño declarado del repositorio es de 0,0 GB, lo que concuerda con un artefacto de pocos megabytes.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo tiene cero descargas y cero likes, fue creado y actualizado el mismo día (12 de diciembre de 2026), y la información disponible procede exclusivamente de la model card del autor. No hay pipeline declarado, no se especifican idiomas (es un modelo de visión, por lo que la noción de idioma no aplica directamente) y la licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional para detección de objetos (familia YOLO, variante n); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | solo `fp16` publicado (float16 en pesos y cómputo); float32 de referencia no publicado |
| Idiomas soportados | no disponible (modelo de visión; no aplica idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de identificarla como la variante "n" (nano) de la familia YOLO en su iteración 26, exportada a ONNX. No se proporcionan datos sobre el número de capas, el backbone, la cabeza de detección, el número de parámetros ni la resolución de entrada. Tampoco se documentan los datos de entrenamiento, el número de tokens (concepto no aplicable), la composición del dataset ni si hubo etapas de ajuste fino o refuerzo.

La única información técnica concreta es la relativa a la exportación: los grafos se organizan como `onnx/{component}_{precision}.onnx` con pesos externos adyacentes en archivos `*.onnx_data`, y se indica que cualquier programa basado en ONNX Runtime puede cargarlos directamente. Las mediciones de la model card se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti de 12 GB, con CUDA salvo en precisiones exclusivas de CPU. No se mencionan innovaciones técnicas adicionales como decodificación especulativa, atención lineal u otras.

## Capacidades

- Detección de objetos en imágenes: la tarea declarada es detección, evaluada sobre coco-val.
- Ejecución en GPU y WebGPU en la variante `fp16` publicada.
- Carga directa en ONNX Runtime desde múltiples lenguajes (Python, C++, C#, transformers.js).
- No se documentan capacidades de segmentación, clasificación, pose, tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje o audio.
- No se documentan capacidades multilingües (no aplica a un modelo de visión).

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones de escritorio: el grafo `fp16` puede cargarse con ONNX Runtime en Python o C++ y ejecutarse en GPU, adecuado para prototipos de visión embebida gracias a su tamaño reducido (5 MB).
- Despliegue en navegador mediante WebGPU: al estar exportado a ONNX y soportar WebGPU, puede integrarse en aplicaciones web con transformers.js para detección en el cliente sin backend.
- Preprocesado en pipelines de análisis de imágenes: uso como primer filtro para localizar objetos antes de etapas más costosas, aprovechando su bajo consumo de VRAM (234 MB medidos).
- Integración en sistemas de videovigilancia o conteo: la velocidad medida de 41,8 ítems/s en una RTX 4070 Ti permite procesar flujos de vídeo a resolución moderada, aunque no se especifica el tamaño de entrada.
- Evaluación comparativa de exportaciones ONNX: útil como referencia para medir fidelidad y rendimiento de grafos `fp16` frente a float32 en un entorno ONNX Runtime concreto.
- Docencia y experimentación: al ser un artefacto pequeño y de carga sencilla, sirve para demostrar el flujo de exportación y ejecución de modelos YOLO en ONNX sin infraestructura pesada.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de la variante `fp16`, medidos en una RTX 4070 Ti con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| `fp16` | 5 MB | detección coco-val: f1 64,76 %; acuerdo con float32 en coco-val: 89,95 % | 41,8 ítems/s | 234 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 234 MB medidos para `fp16` en una RTX 4070 Ti.
- GPU recomendadas: los datos se obtuvieron en una NVIDIA RTX 4070 Ti (12 GB); no se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, con un consumo de VRAM muy bajo (234 MB), por lo que es viable en tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con soporte de CUDA y WebGPU según la model card.
- Latencia y throughput: 41,8 ítems/s medidos en la configuración indicada; no se detalla la latencia por ítem ni el tamaño de entrada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras variantes de YOLO ni con modelos alternativos de detección de objetos, y no se dispone de datos verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Solo se publica la variante `fp16`; los grafos float32 de referencia no están disponibles, lo que limita la reproducibilidad de las mediciones de fidelidad.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día, por lo que no hay evidencia de uso ni validación por parte de la comunidad.
- No se documentan sesgos conocidos, pero al ser un modelo de detección entrenado sobre coco-val, hereda los sesgos de composición de dicho dataset.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y detecciones espurias inherente a la detección de objetos.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial y la distribución de obras derivadas requieren cumplir sus condiciones, incluida la publicación del código fuente en determinados supuestos.
- No se especifican la resolución de entrada, el número de clases ni el formato exacto de salida, lo que dificulta la integración sin inspeccionar el grafo.
- No hay información sobre mantenimiento, versionado ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26n-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n.pt
