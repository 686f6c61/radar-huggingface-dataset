# Younicorn/yolo26x-ONNX

## Resumen

Younicorn/yolo26x-ONNX es un repositorio que distribuye los grafos ONNX del modelo de detección de objetos yolo26x, originalmente publicado por Ultralytics en formato PyTorch (`.pt`). El autor, Younicorn, ha convertido los pesos a ONNX en dos precisiones (fp16 y fp32) para que puedan cargarse directamente en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), sin necesidad de PyTorch.

El modelo resuelve el problema de la portabilidad en inferencia: al ofrecer grafos ONNX con pesos externos (`*.onnx_data`), permite desplegar un detector de objetos de alta capacidad (variante "x" de la familia yolo26) en entornos donde PyTorch no está disponible o no es deseable, como aplicaciones web con WebGPU/WASM o servicios embebidos. El repositorio ocupa 0,4 GB y contiene tanto las variantes cuantizadas como el grafo de referencia en float32.

La relevancia actual radica en que unifica todas las precisiones en un solo repositorio y documenta métricas de fidelidad frente al grafo float32 original, algo poco habitual en conversiones ONNX de terceros. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia yolo26, variante x); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafos en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO, en su variante "x" (la de mayor capacidad de la familia yolo26 según la nomenclatura de Ultralytics). El repositorio no incluye detalles sobre la arquitectura interna (número de capas, bloques, mecanismos de atención) ni sobre el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un detector de visión).

La innovación técnica del repositorio es la conversión a ONNX con pesos externos y la publicación conjunta de todas las precisiones en un único repositorio. El autor documenta que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que el grafo float32 se publica como referencia para construir las demás precisiones. Las métricas de fidelidad se miden como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Capacidades

- Detección de objetos en imágenes (tarea principal del modelo yolo26x).
- Inferencia en GPU, CPU, WebGPU y WASM gracias al formato ONNX.
- Carga directa desde cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecución con pesos fp16 (112 MB) o fp32 (223 MB).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo, al tratarse de un detector de objetos.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Detección de objetos en aplicaciones web: el grafo fp16 puede ejecutarse con WebGPU o WASM en el navegador mediante transformers.js, permitiendo detección en cliente sin backend.
- Servicios de inferencia en C++ o C#: al ser ONNX, se integra en aplicaciones de escritorio o servicios nativos con ONNX Runtime sin dependencia de PyTorch.
- Pipelines de visión por computador en producción: el grafo fp32 sirve como referencia de calidad (f1 76,62 % en coco-val) para validar conversiones o comparar frente a otras precisiones.
- Sistemas de videovigilancia o conteo de objetos: con 35,3 imágenes/s en GPU (RTX 4070 Ti) en fp16, es adecuado para procesamiento en tiempo casi real de flujos de vídeo.
- Prototipado rápido en CPU: la variante fp16 corre también en CPU, lo que permite pruebas locales sin GPU dedicada.
- Validación de fidelidad de conversiones: el grafo fp32 y las métricas de similitud coseno (99,91 % de acuerdo en coco-val-agreement para fp16) permiten auditar la calidad de la cuantización en despliegues propios.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 112 MB | detection coco-val: f1 76,71 %; coco-val-agreement: 99,91 % | 35,3 imágenes/s (GPU) | 529 MB |
| fp32 | 223 MB | detection coco-val: f1 76,62 % | 35,0 imágenes/s (GPU) | 839 MB |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a ella). La memoria corresponde al proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más. No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un detector de objetos.

## Requisitos de hardware

- VRAM estimada: 529 MB en fp16 y 839 MB en fp32 en carga ligera (medido en RTX 4070 Ti); un batch mayor incrementa el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la plataforma de medición; cualquier GPU con CUDA y al menos ~1 GB de VRAM libre debería ser suficiente para carga ligera.
- Cabe en GPU de consumo: sí, con amplio margen en tarjetas de 4 GB o más; también corre en CPU (Intel i7-8700K) y en WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM.
- Latencia y throughput: 35,3 imágenes/s en GPU con fp16 y 35,0 imágenes/s con fp32 (RTX 4070 Ti); no se documentan latencias por imagen ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-ONNX (este) | no disponible | no aplica | f1 76,71 % en coco-val (fp16) | AGPL-3.0 | Hugging Face, ONNX |
| yolo26x.pt (Ultralytics) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics Assets |
| Otras variantes YOLO (yolo26s/m/l) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la licencia y la disponibilidad de formatos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso comercial en servicios requiere revisar el cumplimiento de la AGPL.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero un detector de objetos puede producir falsos positivos y falsos negativos; el f1 de 76,71 % en coco-val indica un margen de error no despreciable.
- Limitaciones de contexto o idioma: no aplican; es un modelo de visión.
- La model card no documenta sesgos, clases soportadas, resolución de entrada ni requisitos de preprocesado.
- El rendimiento medido corresponde a un único hardware (RTX 4070 Ti e i7-8700K) y a ONNX Runtime 1.29; otros entornos pueden variar.
- El repositorio no incluye pipeline declarado en Hugging Face ni idiomas, lo que puede dificultar el descubrimiento automático.
- Los pesos están en archivos externos (`*.onnx_data`); es necesario descargar el grafo y sus datos junto con él.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-ONNX
- Pesos originales PyTorch: https://github.com/ultralytics/assets/releases/latest/download/yolo26x.pt
- Repositorio Ultralytics: https://github.com/ultralytics/assets
