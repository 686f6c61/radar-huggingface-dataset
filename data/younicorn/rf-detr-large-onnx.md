# Younicorn/rf-detr-large-ONNX

## Resumen

rf-detr-large-ONNX es una conversión a formato ONNX del modelo de detección de objetos RF-DETR (variante large) desarrollado originalmente por Roboflow. El repositorio, publicado por el usuario Younicorn, no contiene un modelo nuevo entrenado desde cero, sino una colección de grafos ONNX derivados de Roboflow/rf-detr-large en múltiples precisiones numéricas, pensados para su ejecución directa con ONNX Runtime en Python, C++, C#, JavaScript (transformers.js) y otros entornos compatibles.

El valor de esta publicación reside en la variedad de cuantizaciones incluidas: desde fp16 e int8 estándar hasta variantes propietarias denominadas "Youni Dynamic" (yd-q4mf16, yd-q8xf16, etc.) con medias de bits por peso comprendidas entre 4,5 y 9,0. El autor documenta la fidelidad de cada grafo respecto al float32 de referencia mediante similitud coseno sobre entradas reales, lo que permite elegir un compromiso entre tamaño, precisión y plataforma de destino.

La relevancia es práctica: facilita el despliegue de un detector de objetos de la familia DETR en entornos con recursos limitados (NPU, CPU, WebGPU) sin necesidad de reexportar el modelo original. La licencia Apache 2.0 heredada de Roboflow permite uso comercial. No obstante, la información publicada es escasa: no se detallan parámetros, contexto, idiomas ni benchmarks de detección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (familia DETR, transformer para deteccion de objetos); variante large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base, Roboflow/rf-detr-large, pertenece a la familia RF-DETR, una arquitectura de detección de objetos basada en transformers de la estirpe DETR (Detection Transformer), que predice cajas y clases directamente sin necesidad de anclas ni supresión no máxima. La variante "large" indica el mayor tamaño dentro de la familia. Esta publicación no aporta información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de imagen vistos ni si se aplicaron técnicas de alineación como RLHF (no aplicable a visión) o ajuste fino supervisado.

La contribución técnica del repositorio es la exportación y cuantización a ONNX. El autor genera grafos independientes por componente y precisión, con pesos externos en archivos `.onnx_data`, y documenta la fidelidad de cada uno frente al grafo float32 de referencia mediante similitud coseno sobre entradas reales. Las variantes "Youni Dynamic" aplican esquemas de cuantización de precisión mixta con medias de bits variables (4,5 a 9,0 bits por peso), combinadas con cómputo en float16. El autor indica que las variantes que perdían calidad fueron descartadas y no se listan, y que los grafos float32 de referencia no se publican.

## Capacidades

- Detección de objetos en imágenes: el modelo base RF-DETR predice cajas delimitadoras y clases sobre imágenes de entrada.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm, NPU y TensorRT según la precisión elegida.
- Cuantización seleccionable por plataforma: int16 e int8 para NPU, q8 para CPU, fp16 para GPU y WebGPU, yd-q4* para GPU/CPU/wasm con bajo consumo de memoria.
- Métricas de fidelidad documentadas: similitud coseno de 0,913 (int8) a 1,000 (yd-q8mf16) respecto a float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades adicionales (audio, vídeo, texto), al tratarse de un modelo de visión por computador.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- Detección de objetos en el navegador con WebGPU: usar el grafo `fp16` (62 MB, fidelidad 0,991) o `q8f16` (36 MB) para ejecutar inferencia de detección directamente en el cliente sin backend, útil en aplicaciones web de análisis de imágenes en tiempo real.
- Despliegue en dispositivos de borde con NPU: emplear `int16` (40 MB, fidelidad 0,996) o `int8` (40 MB, fidelidad 0,913) en aceleradores neuronales integrados para tareas de vigilancia o inspección industrial con presupuesto de memoria reducido.
- Procesamiento por lotes en CPU: usar `q8` (34 MB, fidelidad 0,964) en servidores sin GPU para pipelines de anotación automática, moderación de contenido visual o indexación de imágenes.
- Integración en aplicaciones .NET o C++: cargar los grafos ONNX con las APIs nativas de ONNX Runtime para incorporar detección de objetos en software de escritorio, sistemas embebidos o herramientas de visión industrial.
- Prototipado rápido en Python: usar los grafos con el paquete `onnxruntime` para validar un pipeline de detección antes de invertir en un despliegue optimizado, aprovechando la variedad de precisiones para comparar calidad y velocidad.
- Inferencia en entornos wasm/edge sin GPU dedicada: emplear las variantes `yd-q4mf16` (22 MB) o `yd-q4sf16` (21 MB) en navegadores o runtimes wasm donde el espacio y la memoria son críticos, aceptando una fidelidad de 0,922-0,931.
- Evaluación comparativa de cuantizaciones: usar el repositorio como banco de pruebas para medir el impacto de distintas precisiones (4,5 a 9,0 bits medios) sobre la calidad de detección en un dataset propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de detección (mAP, precisión, recall) en la informacion disponible. El autor solo documenta la fidelidad de cada grafo respecto al float32 de referencia (similitud coseno) y el tamaño de cada archivo:

| Precision | Tamano | Plataformas | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 62 MB | GPU, WebGPU | 0,991 |
| int16 | 40 MB | NPU | 0,996 |
| int8 | 40 MB | NPU, TensorRT, CPU | 0,913 |
| q8 | 34 MB | CPU | 0,964 |
| q8f16 | 36 MB | GPU, wasm | 0,996 |
| yd-q4mf16 | 22 MB | GPU, CPU, wasm | 0,931 |
| yd-q4sf16 | 21 MB | GPU, CPU, wasm | 0,922 |
| yd-q4xf16 | 24 MB | GPU, CPU, wasm | 0,917 |
| yd-q8mf16 | 35 MB | GPU, CPU, wasm | 1,000 |
| yd-q8xf16 | 37 MB | GPU, CPU, wasm | 0,996 |

Las columnas de velocidad y VRAM aparecen vacías en la model card. El autor indica que las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los grafos oscila entre 21 MB (yd-q4sf16) y 62 MB (fp16), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU de referencia usada por el autor: NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre; también en iGPU y NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), transformers.js, WebGPU, wasm, TensorRT (para int8), ejecución en NPU (int16, int8).
- Latencia y throughput: no disponibles; la model card deja vacías las columnas de velocidad y VRAM.
- Requisitos de disco: el repositorio completo ocupa 0,4 GB; cada grafo individual requiere entre 21 y 62 MB más sus pesos externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-large-ONNX | no disponible | no aplica | ONNX (multiples precisiones) | apache-2.0 | Hugging Face |
| Roboflow/rf-detr-large | no disponible | no aplica | PyTorch (pesos originales) | apache-2.0 | Hugging Face |
| Otros detectores DETR (p. ej. variantes de la familia DETR) | no disponible | no aplica | PyTorch / ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento (mAP) para establecer una comparación cuantitativa con alternativas. La comparación más directa es con el modelo base Roboflow/rf-detr-large, del que este repositorio es una conversión; la diferencia principal es el formato (ONNX con cuantizaciones múltiples frente a PyTorch) y el tamaño de los artefactos.

## Limitaciones y advertencias

- Información muy escasa: no se documentan parámetros, dataset de entrenamiento, métricas de detección ni requisitos de hardware detallados.
- Fidelidad no equivalente a precisión: la similitud coseno respecto a float32 no garantiza que el mAP se mantenga; int8 (0,913) y yd-q4sf16 (0,922) pueden degradar la detección en escenarios difíciles.
- Grafos float32 no publicados: no es posible reproducir la referencia de fidelidad desde el propio repositorio.
- Modelo de visión: no admite texto, tool calling, agentes ni capacidades multilingües; no debe evaluarse con métricas de LLM.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; el autor no ofrece garantías de soporte.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones de Roboflow/rf-detr-large y de los datasets con los que se entrenó originalmente.
- Riesgo de sesgos y alucinaciones visuales: no documentado por el autor; al ser un detector, los fallos se manifiestan como detecciones falsas o cajas mal localizadas.
- Sin datos de latencia ni throughput: no es posible estimar rendimiento en producción a partir de la información publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- ONNX Runtime: https://onnxruntime.ai/
- Repositorio de ONNX: https://github.com/onnx/onnx
