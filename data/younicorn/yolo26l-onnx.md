# Younicorn/yolo26l-ONNX

## Resumen
Younicorn/yolo26l-ONNX es un repositorio de grafos ONNX exportados a partir de los pesos oficiales de YOLO26l (variante "large" de la familia YOLO26 de Ultralytics), distribuidos en dos precisiones: fp32 y fp16. El objetivo es ofrecer los modelos listos para cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js y navegador) sin necesidad de reconvertir desde PyTorch.

El modelo resuelve deteccion de objetos en imagenes con un pipeline estandar de Ultralytics, y resulta relevante porque unifica todas las precisiones utiles en un unico repositorio con pesos externos (`*.onnx_data`), documentando fidelidad respecto al grafo fp32 y rendimiento medido en hardware concreto (RTX 4070 Ti con CUDA e Intel i7-8700K para CPU). Ocupa 0,2 GB en el repositorio y se publica bajo licencia AGPL-3.0, heredada de los pesos originales de Ultralytics.

Se trata de un modelo de vision por computador especializado en deteccion, no de un modelo de lenguaje: no dispone de ventana de contexto ni de capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos de la familia YOLO26 (Ultralytics); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (las variantes que perdian calidad o no aportaban nada fueron eliminadas) |
| Idiomas soportados | no disponible (tarea de vision, sin idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), un fichero por componente y precision: `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento
El repositorio contiene grafos ONNX exportados de `yolo26l.pt`, la variante large de la familia YOLO26 publicada por Ultralytics. No se detalla en la informacion disponible la arquitectura interna (backbone, neck, cabeza de deteccion), ni el numero de tokens, ni la composicion del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplica al ser un modelo de vision). Tampoco se especifican los parametros totales ni los datos de preentrenamiento.

La innovacion tecnica destacable de este repositorio es la publicacion conjunta de dos precisiones (fp32 como referencia y fp16) con metricas de fidelidad explicitas: la similitud coseno de las salidas respecto al grafo fp32 es 1.000 para fp16, y la concordancia en coco-val es del 99.95 %. El modelo fp32 alcanza f1 75.75 % en coco-val y el fp16 f1 75.78 %. En navegador se indica que WebGPU y WASM requieren onnxruntime-web 1.30 o superior, y que el proveedor WebGPU antiguo del import plano `onnxruntime-web` da salidas incorrectas con algunos grafos fp16.

## Capacidades
- Deteccion de objetos en imagenes (pipeline `object-detection`) sobre coco-val con f1 en torno al 75,7-75,8 %.
- Ejecucion en multiples precisiones: fp32 (101 MB, 535 MB de memoria en carga ligera) y fp16 (51 MB, 381 MB de memoria), ambas sobre GPU, CPU, WebGPU y WASM.
- Compatibilidad con cualquier programa de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior con proveedor WebGPU o WASM.
- Soporte de tool calling / function calling: no disponible (modelo de vision, no de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos adicionales (vision, audio, thinking) mas alla de la deteccion de objetos.

## Casos de uso
- Vigilancia y analitica de video en produccion: integrar los grafos fp16 en un pipeline con ONNX Runtime y CUDA para detectar objetos en flujos de CCTV a ~35 imagenes/s en una RTX 4070 Ti, con memoria reducida (381 MB) para permitir otros procesos en la misma GPU.
- Deteccion en el navegador sin backend: cargar `onnx/fp16_fp16.onnx` (o el componente correspondiente) via onnxruntime-web 1.30 con proveedor WebGPU para aplicaciones web de inspeccion de imagenes sin enviar datos al servidor.
- Procesamiento en dispositivos sin GPU: ejecutar el grafo fp32 con ONNX Runtime en CPU (medido en i7-8700K) para entornos industriales o embebidos donde no hay acelerador, aceptando mayor latencia.
- Automatizacion de control de calidad en lineas de fabricacion: el bajo consumo de memoria (535 MB en fp32, 381 MB en fp16) permite desplegar varias instancias en una misma GPU para inspeccion de piezas.
- Apps moviles o de escritorio en C++/C#: usar los ficheros ONNX con pesos externos dentro de aplicaciones nativas que ya dependen de ONNX Runtime, evitando introducir PyTorch en el stack.
- Sistemas de analitica de inventario o retail: deteccion de productos y personas en imagenes fijas por lotes, con la variante fp16 para reducir el ancho de banda de despliegue (51 MB frente a 101 MB del fp32).
- Prototipado comparativo: el grafo fp32 sirve como referencia numerica para validar fidelidad de otras precisiones o de despliegues propios midiendo similitud coseno frente a las salidas de referencia.

## Benchmarks y rendimiento
Los datos publicados en la model card son mediciones propias de calidad y rendimiento, no una tabla comparativa frente a terceros.

| Precision | Tamano | Plataforma | Calidad | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp32` | 101 MB | GPU, CPU, WebGPU, WASM | coco-val f1 75.75 % | referencia | 36.3 imagenes/s (GPU) | 535 MB |
| `fp16` | 51 MB | GPU, CPU, WebGPU, WASM | coco-val f1 75.78 % · acuerdo coco-val 99.95 % | 1.000 | 35.0 imagenes/s (GPU) | 381 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; placa con CUDA, CPU para las precisiones destinadas a ella. La memoria refleja el proceso en carga ligera y puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

No se han publicado resultados de benchmarks en la informacion disponible frente a otros modelos de deteccion (YOLO previo, RT-DETR, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra de VRAM; la model card reporta memoria del proceso en carga ligera de 535 MB (fp32) y 381 MB (fp16), que puede crecer con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: la medicion se hizo en una NVIDIA RTX 4070 Ti (12 GB), donde fp32 rinde 36.3 imagenes/s y fp16 35.0 imagenes/s. No se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun los datos de memoria; la RTX 4070 Ti es la GPU de referencia medida.
- Opciones de despliegue: cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js); en navegador onnxruntime-web 1.30 o superior, con WebGPU (`import 'onnxruntime-web/webgpu'`) o WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de deteccion ONNX).
- Latencia y throughput estimados: 36.3 imagenes/s (fp32) y 35.0 imagenes/s (fp16) en GPU RTX 4070 Ti; la velocidad en CPU (i7-8700K) se midio pero no se publico el valor.
- Nota de carga: cada fichero ONNX va acompanado de sus pesos externos (`*.onnx_data`); se debe cargar un decoder fusionado o su pareja dividida, no ambos.

## Comparativa con modelos similares
No se dispone de datos de comparacion dentro de la informacion proporcionada. A continuacion se resumen las alternativas plausibles de la misma categoria, indicando solo los datos que pueden contrastarse con lo aportado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-ONNX (este) | no disponible | no aplica | coco-val f1 75.75 % (fp32); 75.78 % (fp16); 36.3/35.0 img/s en RTX 4070 Ti | AGPL-3.0 | Hugging Face, ONNX (fp32 y fp16) |
| yolo26l.pt (Ultralytics) | no disponible | no aplica | no disponible (pesos originales de los que se exporta) | AGPL-3.0 | GitHub de Ultralytics |
| Otras variantes YOLO26 (n, s, m, x) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub de Ultralytics |
| Otros detectores ONNX de la misma tarea | no disponible | no aplica | no disponible | variable | Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre coco (dataset de imagenes naturales), caben sesgos de dominio y de clases propias de ese conjunto.
- Riesgo de alucinacion: en un detector se traduce en falsos positivos y falsos negativos; la f1 reportada en coco-val es ~75,7-75,8 %, por lo que hay margen de error apreciable.
- Limitaciones de contexto o idioma: no aplica (no es modelo de lenguaje), pero la model card no detalla clases, resolucion de entrada ni idiomas de prompt.
- Restricciones de licencia: AGPL-3.0, copyleft fuerte; el uso comercial en productos distribuidos o como servicio puede exigir liberar el codigo fuente bajo esa misma licencia. Verificar con el titular de la obra derivada.
- Caveats de produccion: en navegador, el proveedor WebGPU antiguo del import plano `onnxruntime-web` produce salidas incorrectas con algunos grafos fp16; es necesario onnxruntime-web 1.30+ con el import `onnxruntime-web/webgpu`. Los pesos externos (`*.onnx_data`) deben acompanar a su grafo y no mezclarse con el decoder fusionado. Las mediciones se hicieron con ONNX Runtime 1.29 y un hardware concreto; el rendimiento en otros equipos puede variar. Las precisiones que perdian calidad o no aportaban fueron eliminadas, por lo que no hay opciones por debajo de fp16 (por ejemplo, int8).
- Idiomas: no disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26l-ONNX
- Pesos originales YOLO26l (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26l.pt
- ONNX Runtime: no enlazado en la model card
- onnxruntime-web (1.30+): no enlazado en la model card
- Demo: no disponible
