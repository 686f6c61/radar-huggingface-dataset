# Younicorn/yolo-nas-m-ONNX

## Resumen

Younicorn/yolo-nas-m-ONNX es un repositorio de exportaciones ONNX del modelo de detección de objetos YOLO-NAS-M, publicado por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para detección de objetos, convertido a formato ONNX en tres precisiones (fp16, fp32 e int16) para su uso directo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, WebNN).

El repositorio agrupa todos los grafos en un único lugar con pesos externos (`*.onnx_data`), lo que facilita el despliegue en entornos de producción sin depender de PyTorch. Incluye mediciones de rendimiento y memoria realizadas sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, así como métricas de fidelidad (similitud coseno) frente al grafo float32 de referencia.

Su relevancia radica en la disponibilidad de variantes cuantizadas (int16, A16W8) y de precisión reducida (fp16) con pérdidas de calidad mínimas, lo que permite desplegar detección de objetos en hardware variado, desde GPUs de consumo hasta NPUs y entornos web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS-M (detector de objetos, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16, fp32, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es YOLO-NAS-M, un detector de objetos de la familia YOLO-NAS (Neural Architecture Search) distribuido por Ultralytics en su release de assets (`yolo_nas_m.pt`). El repositorio no entrena un modelo nuevo: exporta el checkpoint oficial a grafos ONNX en tres precisiones y publica el grafo float32 como referencia.

Las variantes incluidas son `fp16` (pesos y cómputo en float16), `fp32` (referencia en float32) e `int16` (activaciones int16 con pesos int8, esquema A16W8). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se proporciona información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni detalles de RLHF/DPO (no aplica a un detector).

## Capacidades

- Detección de objetos en imágenes (salida con cajas y clases, evaluado sobre COCO val).
- Inferencia en GPU, CPU, WebGPU, WASM, NPU y WebNN según la precisión.
- Carga directa en cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecución con pesos externos (`*.onnx_data`) junto al grafo.
- Tres niveles de precisión con métricas de fidelidad publicadas frente al grafo float32.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Detección de objetos en servidores con GPU: usar la variante `fp16` (68 MB, 30,3 imágenes/s en RTX 4070 Ti) para pipelines de visión en producción con requisitos de latencia moderados.
- Despliegue en CPU sin GPU: la variante `int16` (36 MB) está pensada para CPU, NPU, WebNN y WASM, adecuada para entornos edge o servidores sin acelerador.
- Inferencia en navegador: las variantes fp16 y fp32 indican soporte para WebGPU y WASM, lo que permite ejecutar detección en cliente con transformers.js.
- Integración en aplicaciones C++ o C#: al ser ONNX con pesos externos, se carga directamente en ONNX Runtime sin dependencias de PyTorch.
- Sistemas de videovigilancia o conteo: el rendimiento de 30-36 imágenes/s en GPU permite procesar flujos de vídeo a framerate moderado.
- Validación de calidad en pipelines de visión: el grafo `fp32` sirve como referencia para comparar la fidelidad de las variantes cuantizadas (similitud coseno 99,89 % en fp16 y 97,49 % en int16).
- Prototipado rápido en entornos con memoria limitada: la variante `int16` reduce el tamaño a 36 MB frente a los 136 MB de fp32.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (COCO val) | Velocidad (RTX 4070 Ti) | Memoria |
|---|---|---|---|---|
| fp16 | 68 MB | f1 69,62 % · acuerdo 99,89 % | 30,3 img/s (GPU) | 367 MB |
| fp32 | 136 MB | f1 69,57 % | 36,4 img/s (GPU) | 541 MB |
| int16 | 36 MB | f1 69,39 % · acuerdo 97,49 % | no medido | no medido |

Las métricas de calidad se midieron sobre COCO val; la "agreement" es la similitud coseno de las salidas frente al grafo float32. La velocidad y memoria se midieron con ONNX Runtime 1.29 sobre una RTX 4070 Ti (12 GB) e Intel i7-8700K. El autor advierte que la memoria corresponde a carga ligera y que lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: 367 MB en fp16 y 541 MB en fp32 según las mediciones del autor (carga ligera); int16 no medido.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con soporte CUDA y al menos ~1 GB libre debería ser suficiente para las variantes fp16/fp32.
- Cabe en GPU de consumo: sí, con margen amplio (menos de 600 MB en carga ligera).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU.
- Latencia y throughput: 30,3 img/s en fp16 y 36,4 img/s en fp32 sobre RTX 4070 Ti; int16 no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-NAS-M ONNX (este) | no disponible | no aplica | f1 69,57 % COCO val (fp32) | AGPL-3.0 | Hugging Face (ONNX) |
| YOLO-NAS-M original (Ultralytics) | no disponible | no aplica | no disponible en la info | AGPL-3.0 | Release de Ultralytics |
| Otras variantes YOLO (p. ej. YOLOv8) | no disponible | no aplica | no disponible en la info | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa se limita a señalar que el modelo base es YOLO-NAS-M de Ultralytics y que otras familias YOLO comparten licencia AGPL-3.0.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revisión legal, ya que la AGPL exige liberar el código de las obras derivadas y, en el caso de servicios en red, el código del servicio.
- Modelo de visión: no soporta texto, razonamiento, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- No se publican parámetros totales, dataset de entrenamiento ni detalles de arquitectura interna más allá de la referencia a YOLO-NAS-M.
- El rendimiento y la memoria solo se han medido en una configuración concreta (RTX 4070 Ti + i7-8700K, ONNX Runtime 1.29); en otro hardware los valores pueden variar.
- La variante int16 no tiene mediciones de velocidad ni memoria publicadas.
- Riesgo de alucinación no aplica; el riesgo relevante es la pérdida de precisión en detección (f1 69,39 % en int16 frente a 69,57 % en fp32).
- El repositorio tiene pocas descargas (41) y ningún like, lo que indica poca validación comunitaria.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto al grafo; cargar solo el `.onnx` sin los datos fallará.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-m-ONNX
- Checkpoint original YOLO-NAS-M: https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_m.pt
