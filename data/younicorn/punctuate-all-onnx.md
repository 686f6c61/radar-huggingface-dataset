# Younicorn/punctuate-all-ONNX

## Resumen
Younicorn/punctuate-all-ONNX es un paquete de grafos ONNX cuantizados del modelo kredor/punctuate-all, una red XLM-RoBERTa de clasificación de tokens dedicada a restaurar la puntuación de textos que carecen de ella. Lo publica el usuario Younicorn el 12 de diciembre de 2026 y lo actualiza el 31 de diciembre de 2026, empaquetando todas las precisiones disponibles en un único repositorio de 2,9 GB.

El modelo resuelve un problema típico de ASR (reconocimiento automático del habla) y OCR: transcripciones o textos extraídos sin signos de puntuación. Al ser una exportación ONNX, cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlo directamente, sin Need de atenerse al ecosistema de PyTorch.

Su relevancia actual radica en las cuatro precisiones publicadas (fp16, fp8, int16 y q4f16), que permiten ejecutar el modelo en GPU, CPU, NPU o navegador (WebGPU y WASM) según las restricciones del entorno, con fidelidades medidas respecto al grafo float32 de referencia entre 0,995 y 1,000.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (token-classification) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16 (4 bits, compute fp16) |
| Idiomas soportados | no disponible (evaluado en fleurs-en y fleurs-fr) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo base es kredor/punctuate-all, de arquitectura XLM-RoBERTa orientada a token-classification. La publicación Younicorn/punctuate-all-ONNX no redistribuye los pesos float32, que constituyen la referencia a partir de la cual se derivan las demás precisiones; el autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas.

No se dispone de detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La model card no documenta ni decodificación especulativa ni mecanismos de atención lineal.

## Capacidades
- Restauración de puntuación en textos sin signos, mediante clasificación de tokens.
- Genera grafos ONNX en cuatro precisiones (fp16, fp8, int16, q4f16), cada una con un conjunto de destinos distinto (GPU, CPU, NPU, WebGPU, WASM/TensorRT/CUDA/WebNN).
- Ejecutable en el navegador vía onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- Compatible con cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js).
- Fidelidades respecto al grafo float32 de 0,995 (q4f16) a 1,000 (fp16, int16).
- Precisiones de calidad medidas con punct_f1: 80,14–80,38 % en fleurs-en y 87,12–87,81 % en fleurs-fr.

## Casos de uso
- Preprocesado de transcripciones ASR: insertar puntuación en la salida bruta de un sistema de reconocimiento del habla; el modelo base está entrenado para clasificar tokens de puntuación y la variante fp8 ofrece 2140,6 textos/s en GPU.
- Post-procesado de OCR: añadir pausas y puntuación a texto extraído de imágenes o PDF; la variante int16 admite CPU y NPU para entornos sin GPU.
- Aplicaciones web del lado del cliente: usar q4f16 (433 MB) o fp16 (555 MB) en el navegador con onnxruntime-web 1.30+ y WebGPU/WASM para puntuar texto sin enviar datos al servidor.
- Procesado por lotes a gran volumen en servidores con TensorRT o CUDA: la variante fp8, con 279 MB y 2140,6 textos/s (ganancia sobre fp16 en TensorRT), reduce la huella de memoria a 740 MB y maximiza el throughput.
- Despliegue en dispositivos periféricos o embebidos con NPU: int16 (856 MB) soporta NPU, CPU y WebNN, lo que permite ejecución local en hardware con acelerador de red neuronal.
- Pipelines de subtitulado o accesibilidad: puntuar flujos de texto continuos de bajo coste, con la variante q4f16 (631 MB de memoria, 1660,0 textos/s) como equilibrio entre tamaño y fidelidad (0,995).

## Benchmarks y rendimiento
| Precision | Tamaño | Destinos | punct_f1 fleurs-en | punct_f1 fleurs-fr | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|---|
| fp16 | 555 MB | GPU, CPU, WebGPU, WASM | 80,14 % | 87,81 % | 1,000 | 1709,3 texts/s (GPU) | 809 MB |
| fp8 | 279 MB | TensorRT, CUDA | 80,38 % | 87,12 % | 0,999 | 2140,6 texts/s | 740 MB |
| int16 | 856 MB | NPU, CPU, WebNN, WASM | 80,14 % | 87,81 % | 1,000 | no disponible | no disponible |
| q4f16 | 433 MB | GPU, CPU, WebGPU, WASM | 80,22 % | 87,25 % | 0,995 | 1660,0 texts/s (GPU) | 631 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT, aplicada a la fila fp16.

## Requisitos de hardware
- VRAM estimada: 631 MB (q4f16), 740 MB (fp8), 809 MB (fp16); int16 no tiene memoria medida.
- GPU recomendadas: RTX 4070 Ti (12 GB) para las mediciones de referencia, aunque la huella (<1 GB) permite GPUs mucho más modestas.
- Cabe en GPU consumer: sí; las precisiones fp16, fp8 y q4f16 emplean como máximo ~1 GB de memoria, por debajo de cualquier tarjeta consumer actual.
- Alternativas de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT/CUDA para fp8, NPU/WebNN para int16, WebGPU y WASM para navegador (onnxruntime-web 1.30+, import onnxruntime-web/webgpu para evitar el proveedor WebGPU antiguo que da salidas erróneas con algunos grafos fp16).
- Throughput: 1709,3 texts/s (fp16 GPU), 2140,6 texts/s (fp8), 1660,0 texts/s (q4f16 GPU); latencia no disponible.
- Memoria según modelo card: carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Comparativa con modelos similares
| Modelo | Precisiones | Tamaño | Licencia | Calidad |
|---|---|---|---|---|
| Younicorn/punctuate-all-ONNX | fp16, fp8, int16, q4f16 | 279–856 MB (por grafo) | MIT | punct_f1 80,14–80,38 % fleurs-en; 87,12–87,81 % fleurs-fr |
| kredor/punctuate-all (modelo base) | float32 (no publicado aquí) | no disponible | MIT | referencia (fidelidad 1,000) |
| Alternativas de otros modelos de puntuación | no disponible | no disponible | no disponible | no disponible |

Nota: el modelo base kredor/punctuate-all se cita en la model card como origen de los grafos; no se han localizado comparativas cuantitativas con otros modelos de puntuación en la información proporcionada.

## Limitaciones y advertencias
- No se documentan sesgos del modelo en la información disponible.
- Riesgo de alucinación: no documentado; la tarea es token-classification, pero la precisión en q4f16 baja a 0,995 de fidelidad y punct_f1 a 80,22 %/87,25 % frente a 80,14 %/87,81 % de fp16.
- Idiomas soportados no especificados; solo hay métricas de fleurs-en y fleurs-fr.
- Licencia MIT del modelo base; el autor declara heredar la licencia MIT. El uso comercial no presenta restricciones documentadas.
- fp8 solo es viable en TensorRT y CUDA; no funciona en CPU, NPU ni navegador.
- En navegador, debe importarse onnxruntime-web/webgpu 1.30 o posterior; la importación genérica onnxruntime-web mantiene un proveedor WebGPU antiguo que puede dar salidas incorrectas con algunos grafos fp16.
- El grafo float32 no se publica; la comparación de fidelidad se hace siempre frente a él.
- Velocidad y memoria de int16 no fueron medidas en sus condiciones; su uso en producción requiere validación propia.
- Tamaño del repositorio: 2,9 GB en total, lo que puede afectar al tiempo de descarga.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuate-all-ONNX
- Modelo base: https://huggingface.co/kredor/punctuate-all
