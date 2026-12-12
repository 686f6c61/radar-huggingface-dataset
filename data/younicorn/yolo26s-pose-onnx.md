# Younicorn/yolo26s-pose-ONNX

## Resumen

Younicorn/yolo26s-pose-ONNX es una conversión a formato ONNX del modelo YOLO26s-Pose de Ultralytics, especializado en estimación de pose (detección de puntos clave del cuerpo humano). El repositorio publica únicamente la variante en precisión fp16 del grafo ONNX, derivada del checkpoint original en PyTorch distribuido por Ultralytics. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para tareas de pose estimation.

El modelo está pensado para su integración en aplicaciones que usan ONNX Runtime, lo que permite desplegarlo en Python, C++, C#, o incluso en el navegador mediante transformers.js y WebGPU. La conversión mantiene una fidelidad del 99,75 % respecto al grafo original en float32 (medida como similitud coseno de las salidas sobre entradas reales), lo que la hace adecuada para producción cuando se busca un equilibrio entre precisión y eficiencia.

La relevancia de esta ficha es limitada en el contexto de modelos de lenguaje: se trata de un artefacto de conversión de un modelo de visión ya existente, con licencia AGPL-3.0 heredada del original, y con información muy escasa sobre entrenamiento, dataset o benchmarks propios. El repositorio no incluye pesos en otros formatos (safetensors, GGUF) ni variantes de cuantización adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-Pose (modelo de visión para estimación de pose, arquitectura CNN tipo YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (única precisión publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos en archivos `*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26s-Pose de Ultralytics, un modelo de detección de objetos y puntos clave basado en la familia YOLO. El repositorio no documenta la arquitectura interna, el número de parámetros ni los detalles del entrenamiento; simplemente referencia el checkpoint original `yolo26s-pose.pt` alojado en las releases de Ultralytics.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens (no aplica), la composición de los datos ni si hubo fases de RLHF o DPO (no aplica a un modelo de visión). La única innovación técnica documentada es la conversión a ONNX en precisión fp16, con pesos externos, y la verificación de fidelidad respecto al grafo float32 de referencia (99,75 % de similitud coseno). Las variantes que perdían calidad fueron eliminadas y no se listan; los grafos float32 no se publican.

## Capacidades

- Estimación de pose humana: detección de puntos clave del cuerpo (keypoints) sobre imágenes, tarea propia de YOLO26s-Pose.
- Inferencia en múltiples lenguajes y entornos mediante ONNX Runtime: Python, C++, C#, y transformers.js.
- Ejecución en GPU y en WebGPU (según la model card, la variante fp16 corre en GPU y WebGPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la pose estimation.

## Casos de uso

- Análisis de movimiento deportivo: el modelo detecta keypoints corporales en fotogramas de vídeo, lo que permite calcular ángulos articulares y trayectorias para entrenadores o aplicaciones de fitness. Su tamaño reducido (21 MB en fp16) facilita el despliegue en dispositivos con recursos limitados.
- Control de calidad en ergonomía laboral: integrado en un pipeline de ONNX Runtime, puede procesar imágenes de puestos de trabajo para estimar posturas y detectar riesgos ergonómicos, con una latencia de 45,1 items/s en una RTX 4070 Ti.
- Aplicaciones web interactivas: al ejecutarse en WebGPU mediante transformers.js, permite estimación de pose en el navegador sin backend, útil para demos de realidad aumentada o filtros corporales.
- Análisis de vídeo de vigilancia: la detección de pose sobre secuencias permite identificar caídas o comportamientos anómalos; el modelo fp16 con 293 MB de VRAM es viable en GPUs de gama media.
- Rehabilitación y fisioterapia: seguimiento de ejercicios guiados por cámara, donde el modelo estima la posición de las articulaciones en tiempo real para dar retroalimentación correctiva.
- Investigación en visión por computador: como baseline reproducible en ONNX, sirve para comparar pipelines de inferencia o para integración en sistemas embebidos con ONNX Runtime.
- Generación de avatares y animación: extracción de keypoints para rigging automático o animación de personajes a partir de vídeo.

## Benchmarks y rendimiento

La model card proporciona una única medida de rendimiento para la variante fp16:

| Metrica | Valor |
|---|---|
| Calidad (fidelidad a float32) | 99,75 % (similitud coseno) |
| Velocidad | 45,1 items/s |
| VRAM | 293 MB |
| Tamano | 21 MB |
| Hardware de medida | NVIDIA RTX 4070 Ti (12 GB), ONNX Runtime 1.29, CUDA |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de visión. Tampoco se ofrecen métricas de precisión de pose (mAP, OKS) sobre datasets como COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: 293 MB en fp16 (medido en RTX 4070 Ti).
- GPU recomendadas: NVIDIA RTX 4070 Ti (hardware de referencia); cualquier GPU compatible con CUDA y ONNX Runtime, así como WebGPU para ejecución en navegador.
- Cabe en GPUs de consumo: sí, con un consumo de VRAM muy bajo (293 MB), por lo que es viable en tarjetas de gama baja e incluso en iGPUs con soporte WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js con WebGPU. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 45,1 items/s en RTX 4070 Ti con ONNX Runtime 1.29 y CUDA.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar que el modelo original YOLO26s-Pose de Ultralytics es la referencia directa, pero no se han publicado datos comparativos de rendimiento frente a otras variantes (YOLO26m-Pose, YOLO26l-Pose, etc.) ni frente a otros modelos de pose estimation en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26s-pose-ONNX | no disponible | no aplica | 45,1 items/s (RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| YOLO26s-Pose (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub releases |
| Otros modelos de pose | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo de visión, puede heredar sesgos del dataset de entrenamiento original de Ultralytics (no especificado).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero puede producir detecciones falsas de keypoints en imágenes con oclusiones o poses atípicas.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no se documentan limitaciones de resolución de entrada ni de dominio.
- Restricciones de licencia: AGPL-3.0, licencia copyleft fuerte que exige liberar el código fuente de las modificaciones y del software que lo integre en red; puede ser incompatible con uso comercial propietario sin cumplir las condiciones.
- Caveats para producción: solo se publica la variante fp16; no hay pesos float32 ni otras cuantizaciones. El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria. La fecha de creación (2026-12-12) es futura respecto a la información habitual, lo que puede indicar un artefacto generado o una fecha anómala. No se documentan métricas de precisión de pose sobre datasets estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-pose-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-pose.pt
- Repositorio Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/ (referencia de assets)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
