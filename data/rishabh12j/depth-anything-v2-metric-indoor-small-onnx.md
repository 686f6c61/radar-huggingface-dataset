# Rishabh12j/depth-anything-v2-metric-indoor-small-ONNX

## Resumen

Depth-Anything-V2-Metric-Indoor-Small-ONNX es una exportación a formato ONNX del modelo Depth-Anything-V2-Metric-Indoor-Small, desarrollado originalmente por el equipo Depth Anything y distribuido en este repositorio por el usuario Rishabh12j. El modelo resuelve la estimación de profundidad métrica en interiores, es decir, predice distancias reales en metros a partir de una única imagen RGB, con una profundidad máxima de 20 metros. La exportación está pensada para su uso en navegador mediante transformers.js.

Esta variante mantiene la arquitectura del modelo base Depth-Anything-V2 Small (backbone de tipo transformer con codificador DINOv2 y decodificador de profundidad) y ofrece tres formatos de pesos ONNX: fp32, fp16 y cuantizado dinámicamente a uint8. El repositorio ocupa 0,2 GB y está bajo licencia Apache-2.0, lo que facilita su integración en aplicaciones web y pipelines de visión por computador sin dependencias de Python en el cliente.

Su relevancia actual radica en que permite ejecutar estimación de profundidad métrica directamente en el navegador con ONNX Runtime Web, algo útil para aplicaciones de realidad aumentada, medición de espacios interiores y experiencias interactivas en el cliente, evitando el envío de imágenes a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv2 y decodificador de profundidad (Depth Anything V2) |
| Parametros totales | No disponible (variante Small del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen con H y W dinámicos múltiplos de 14) |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16 con entradas/salidas fp32), uint8 dinámica |
| Idiomas soportados | No disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnx/model.onnx, onnx/model_fp16.onnx, onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Depth Anything V2 en su variante Small, que combina un codificador visual basado en DINOv2 con un decodificador de profundidad que produce un mapa de profundidad métrica a partir de una imagen RGB. La entrada es un tensor `pixel_values` de tipo float32 con forma `[1, 3, H, W]`, donde H y W son dinámicos y deben ser múltiplos de 14. El preprocesamiento consiste en redimensionado bilineal, división por 255 y normalización con media ImageNet `[0.485, 0.456, 0.406]` y desviación estándar `[0.229, 0.224, 0.225]`. La salida `predicted_depth` es un tensor float32 de forma `[1, H, W]` expresado en metros.

Según la model card, el modelo base fue entrenado con el conjunto de datos Hypersim (interiores) para la cabeza métrica indoor. La exportación se realizó con `torch.onnx.export` (exportador legacy, opset 17, H y W dinámicos) sobre un wrapper que devuelve `predicted_depth`. La conversión a fp16 se hizo con `onnxruntime.transformers.float16.convert_float_to_float16(keep_io_types=True)` y la cuantización a uint8 con `quantize_dynamic(weight_type=QUInt8)`. El script de exportación se encuentra en `tools/export_metric_depth.py` del repositorio DepthLens-Live.

## Capacidades

- Estimación de profundidad métrica en interiores a partir de una única imagen RGB, con salida en metros y profundidad máxima de 20 metros.
- Entrada de imagen con resolución dinámica (H y W múltiplos de 14), lo que permite adaptar la resolución al coste computacional disponible.
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web.
- Tres niveles de precisión seleccionables (fp32, fp16, uint8 dinámica) para equilibrar exactitud y tamaño.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión.

## Casos de uso

- Realidad aumentada en navegador: el modelo puede estimar la profundidad métrica de una escena interior en el cliente y usarse para colocar objetos virtuales a distancias reales, gracias a la salida en metros y a la ejecución con transformers.js.
- Medición de espacios interiores: a partir de una foto de una habitación, el modelo genera un mapa de profundidad métrica que permite estimar distancias a paredes y muebles, útil en aplicaciones de decoración o inventario.
- Escaneo 3D aproximado en el navegador: combinando la profundidad métrica con la imagen RGB se pueden generar nubes de puntos o mallas simples sin servidor, usando la variante fp16 o uint8 para reducir el tamaño de descarga.
- Segmentación asistida por profundidad: el mapa de profundidad sirve como entrada auxiliar para separar primer plano y fondo en aplicaciones de edición de imagen o vídeo en el cliente.
- Robótica y drones de bajo coste: la variante ONNX puede integrarse en dispositivos embebidos con ONNX Runtime para navegación indoor basada en profundidad métrica, siempre que la escena esté dentro del rango de 20 metros.
- Pruebas de accesibilidad y navegación asistida: el modelo puede estimar distancias a obstáculos en interiores para aplicaciones de asistencia visual en tiempo real, ejecutándose localmente sin enviar imágenes a la nube.
- Prototipado rápido en frontend: al estar exportado para transformers.js, permite integrar estimación de profundidad en demos web sin infraestructura de backend.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K, que no aplican a un modelo de profundidad). Sí incluye datos de paridad frente al modelo PyTorch original:

| Prueba | Resultado |
|---|---|
| Paridad fp32 (50 frames ARKitScenes, 256x192, varias resoluciones) | Diferencia absoluta máxima 8,96e-05 m; peor mediana de diferencia relativa 4,71e-06 |
| Paridad fp16 | Verificada solo mediante autotest en navegador (ONNX Runtime CPU no puede ejecutarla) |
| Paridad q8 (uint8 dinámica) | Mediana de diferencia relativa 0,0304; peor imagen/tamaño 0,279; diferencia absoluta máxima 3,97 m |
| Consistencia entre tamaños | Mediana de profundidad a 280x210 dividida por mediana a 518x392: 1,300 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la variante fp32 ronda ese tamaño en memoria y las variantes fp16 y uint8 son sustancialmente menores.
- GPU recomendadas: no se especifican; al estar orientado a transformers.js y ONNX Runtime Web, el despliegue típico es en CPU del navegador o en GPU integrada mediante WebGPU/WebGL.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo (variante Small), cabe en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: transformers.js en navegador, ONNX Runtime (CPU o GPU) en escritorio y servidor, y ONNX Runtime Web con WebGPU.
- Latencia y throughput: no disponibles. La model card indica que las pruebas de paridad se ejecutaron con ONNX Runtime 1.24.4 en CPU, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything-V2-Metric-Indoor-Small-ONNX (este) | No disponible (Small) | Imagen HxW múltiplo de 14, salida métrica hasta 20 m | Paridad fp32 con PyTorch: 8,96e-05 m de diferencia máxima | Apache-2.0 | Hugging Face, formato ONNX para transformers.js |
| depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf | No disponible (Small) | Imagen, salida métrica indoor | Modelo de referencia PyTorch | Apache-2.0 | Hugging Face, formato PyTorch |
| Depth-Anything-V2 (variantes Base/Large) | Mayores que Small | Imagen, salida de profundidad relativa o métrica según cabeza | Mayor precisión a mayor coste computacional | Apache-2.0 (según modelo base) | Hugging Face |
| Modelos de profundidad relativa (p. ej. MiDaS/ZoeDepth) | Variables | Imagen, salida relativa o métrica | No comparable directamente por tarea (relativa vs métrica) | Variables | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de precisión frente a estos modelos.

## Limitaciones y advertencias

- La cabeza métrica no es invariante a la escala entre tamaños de entrada: la mediana de profundidad a 280x210 es 1,300 veces la obtenida a 518x392, por lo que un consumidor que ejecute a resoluciones pequeñas puede necesitar reescalar la salida.
- La cuantización uint8 dinámica introduce errores notables: mediana de diferencia relativa de 0,0304 y diferencia absoluta máxima de 3,97 m en las pruebas de paridad, lo que puede ser problemático en aplicaciones que requieran precisión métrica fina.
- El modelo está entrenado para interiores (Hypersim) con profundidad máxima de 20 metros; su uso en exteriores o escenas que superen ese rango no está garantizado.
- La variante fp16 no pudo validarse en CPU con ONNX Runtime; solo se comprobó mediante autotest en navegador.
- Al ser un modelo de visión, no soporta texto, tool calling ni razonamiento multi-paso; no debe emplearse para tareas de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento (Hypersim) para usos concretos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican sesgos conocidos ni limitaciones idiomáticas, al no manejar texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rishabh12j/depth-anything-v2-metric-indoor-small-ONNX
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf
- Repositorio DepthLens-Live (script de exportación `tools/export_metric_depth.py`): no disponible como enlace directo en la información proporcionada
- Documentación de transformers.js: no disponible como enlace directo en la información proporcionada
