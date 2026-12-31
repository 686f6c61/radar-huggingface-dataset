# promc/gnm-v4-prediction-onnx

## Resumen

GNM v4 Prediction ONNX es una exportación independiente a formato ONNX de los modelos predictivos GNM v4 de Google: GLR (detección de 729 landmarks faciales en 2D con varianzas de incertidumbre) y GMR (predicción de parámetros de reconstrucción facial 3D condicionada por cámara). Los pesos originales pertenecen a Google LLC y se publican bajo licencia Apache 2.0; esta conversión, realizada por el usuario `promc`, cambia la serialización del grafo y la interfaz de entrada a float de ONNX, sin reentrenamiento.

La release incluye seis ficheros inferibles: GLR Edge XXS (33,3 MB en FP32), GLR ViT-Large (1.587,6 MB) y GMR ViT-Large (1.872,3 MB), cada uno en dos variantes de precisión (FP32 y almacenamiento de pesos en FP16). El objetivo es la interoperabilidad con ONNX Runtime y runtimes WebGPU, sustituyendo el runtime original LiteRT/TFLite.

Es relevante porque permite integrar predicción facial 3D de Google en pipelines estándar de ONNX sin dependencias del ecosistema LiteRT, aunque no incluye los assets de forma, el pipeline de detección/seguimiento, el fitting ni el runtime WebGPU/WGSL originales descritos en su documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión (ViT-Large y variante Edge XXS) exportada a grafo ONNX; arquitectura interna exacta no disponible en la información proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 y almacenamiento de pesos en FP16 (grafo y E/S en FP32); no se documentan cuantizaciones INT8 |
| Idiomas soportados | No aplica (entrada de imagen); no disponibles |
| Licencia | Apache 2.0 (pesos originales de Google LLC) |
| Formato de pesos | ONNX (`model-fp32.onnx`, `model-weight-fp16.onnx`), NHWC, batch fijo 1 |

Tabla de variantes:

| Modelo | FP32 | Peso FP16 | Entrada |
|---|---:|---:|---|
| GLR Edge XXS | 33,3 MB | 22,1 MB | Recorte facial RGB 448×448 |
| GLR ViT-Large | 1.587,6 MB | 794,9 MB | Recorte facial RGB 448×448 |
| GMR ViT-Large | 1.872,3 MB | 937,5 MB | Recorte facial RGB 252×252 + intrínsecos de cámara |

## Arquitectura y entrenamiento

El modelo base es GNM v4 de Google, que separa dos etapas: GLR predice 729 landmarks faciales en espacio de píxel del recorte junto con su varianza (`landmarks_pixel`, forma `[1,729,2]`; `landmarks_variances`, forma `[1,729,1]`), y GMR, condicionado por cámara, estima coeficientes de identidad (253) y expresión (383), 4 matrices de rotación 3×3 y una traslación de 3 componentes, permitiendo reconstruir malla 3D con los assets GNM Head.

Esta release es una conversión: modifica la serialización del grafo ONNX, expone las entradas como float32 sin normalizar (RGB en [0,255], batch fijo 1, NHWC) y, en los ficheros FP16, solo almacena pesos seleccionados en FP16 decodificándolos a FP32 mediante nodos Cast. En GLR Edge XXS la compresión se limita a matrices MatMul, manteniendo convoluciones en FP32 para paridad numérica. No es un grafo de inferencia FP16 completo ni garantiza menor memoria pico en ejecución. No hubo entrenamiento ni fine-tuning en esta conversión; los datos de entrenamiento originales no están detallados en la información proporcionada.

## Capacidades

- Predicción de 729 landmarks faciales 2D en coordenadas de píxel del recorte, con varianza de incertidumbre por punto (GLR).
- Reconstrucción de parámetros faciales 3D condicionada por cámara (GMR): coeficientes de identidad y expresión, rotaciones y traslación.
- Inferencia standalone en ONNX Runtime (solo requiere ONNX Runtime, NumPy y Pillow, según la model card).
- Validación de paridad con LiteRT/TFLite en CPU: 24 comprobaciones deterministas con intrínsecos variados y 12 casos condicionados por cámara para GMR.
- Soporte de ejecución en WebGPU vía ONNX (probado en GNM Studio con los exports FP32).
- No soporta tool calling, generación de texto ni conversación: es un modelo de visión.
- No incluye detección, seguimiento, fitting de vídeo ni assets de forma; el usuario debe aportar recortes correctamente encuadrados e intrínsecos calibrados.

## Casos de uso

- Reconstrucción facial 3D en aplicaciones web o de escritorio: GMR recibe el recorte 252×252 y la matriz intrínseca calibrada para devolver coeficientes de identidad, expresión y pose, que se combinan con los assets GNM Head para generar la malla en tiempo casi real.
- Efectos y filtros AR en tiempo real: GLR Edge XXS (33,3 MB) procesa recortes de 448×448 con baja huella de modelo en el dispositivo; sus varianzas permiten filtrar landmarks inestables antes de animar un avatar.
- Gestión de identidad y privacidad: GLR puede usarse para anonimizar landmarks en lugar de almacenar imágenes; GMR permite separar coeficientes de identidad y expresión para generar rostros sintéticos sin exponer la foto original.
- Edición facial en postproducción: los coeficientes de expresión permiten transferir expresiones entre fotogramas y conducir retargeting en animación con control independiente de identidad y expresión.
- Análisis biométrico y de UI: GLR aporta 729 puntos con incertidumbre, útil para seguimiento ocular, lectura de emociones o análisis de usabilidad basado en expresiones.
- Integración en pipelines de investigación: exportación ONNX estándar, manifiesto y hashes SHA256 permiten reproducir experimentos y validar contra los checkpoints LiteRT originales antes de desplegar en un Execution Provider concreto.
- Prototipado en navegador: los exports FP32 están validados en WebGPU (GNM Studio), lo que permite demos sin servidor y con toda la inferencia en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: GLR Edge XXS ≈ 0,1 GB (FP32) / 0,08 GB (peso FP16); GLR ViT-Large ≈ 1,7 GB (FP32) / 1,1 GB (FP16); GMR ViT-Large ≈ 2 GB (FP32) / 1,3 GB (FP16). Estimaciones a partir del tamaño de ficheros; la model card advierte que el almacenamiento de pesos en FP16 no asegura menor memoria pico.
- GPU recomendadas: para ViT-Large, GPU con ≥8 GB (RTX 3060 Ti/4060, RTX 4090, A10, L4); para Edge XXS, cualquier GPU o CPU moderna.
- GPU de consumo: cabe en RTX 3050/3060 (Edge XXS sin desplegar VRAM apreciable; ViT-Large en RTX 3060 12 GB o superior). También ejecutable en CPU, como confirma la validación de paridad.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT), WebGPU vía ONNX; llama.cpp y Ollama no aplican (no es un LLM).
- Latencia y throughput: no disponibles. La model card indica que el rendimiento puede variar según el Execution Provider y que conviene verificar que implementa todos los operadores.

## Comparativa con modelos similares

| Modelo | Predicción | Tamaño | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GNM v4 ONNX (esta release) | 729 landmarks 2D + parámetros 3D condicionados por cámara | 33 MB – 1,9 GB | Apache 2.0 | ONNX | No incluye assets ni pipeline |
| GLR v4 / GMR v4 originales (Google) | Ideénticas | No disponible | Apache 2.0 | TFLite/LiteRT | Runtime original y pipeline completo |
| MediaPipe Face Landmarker | 468–478 puntos 3D | Decenas de MB | Apache 2.0 | LiteRT | Ecosistema más amplio, sin varianzas |
| Modelos de reconstrucción 3D facial (p. ej. DECA, EMOCA) | Malla UV + parámetros | 100–500 MB | MIT/CC-NC según variante | PyTorch | Requieren reimplementación para ONNX |

No se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Esta es una conversión independiente, no una release oficial de Google; no incluye los assets GNM Head/Body, detección, seguimiento, fitting ni el runtime WebGPU/WGSL original.
- La reconstrucción de una malla o el procesamiento de vídeo requieren código y assets adicionales.
- Las imágenes deben ser recortes faciales correctamente encuadrados; estirar una foto completa al tamaño de entrada degrada la predicción. Los píxeles van en RGB sin normalizar [0,255].
- Los pesos vienen limitados por las restricciones de uso previstas de GNM: no identificación biométrica, no uso médico ni vigilancia, y es necesario evaluar el rendimiento para cada aplicación.
- La paridad validada en CPU no garantiza que CUDA, TensorRT, mobile u otros Execution Providers implementen todos los operadores ni con el mismo rendimiento.
- Los ficheros de peso FP16 no usan un grafo FP16 completo; la velocidad puede no mejorar respecto a FP32.
- Riesgos de sesgo, alucinación o degradación con oclusiones, iluminación adversa y expresiones extremas heredados del modelo original no están cuantificados en la información disponible.
- El repositorio ocupa 5,2 GB; conviene descargar solo el modelo y la precisión necesarios.
- Uso comercial permitido por Apache 2.0, con obligación de conservar LICENSE y NOTICE y citar el trabajo upstream de GNM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/promc/gnm-v4-prediction-onnx
- GLR v4 (Google): https://huggingface.co/google/glr-v4
- GMR v4 (Google): https://huggingface.co/google/gmr-v4
- Proyecto GNM Prediction: https://google.github.io/GNM/prediction/
- Repositorio GNM: https://github.com/google/GNM
