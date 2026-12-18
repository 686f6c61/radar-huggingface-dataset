# Younicorn/yolo26s-obb-ONNX

## Resumen

yolo26s-obb-ONNX es una exportación a formato ONNX del modelo YOLO26s-OBB de Ultralytics, orientado a detección de objetos con cajas delimitadoras orientadas (oriented bounding boxes). El repositorio, publicado por el usuario Younicorn, agrupa en un único paquete los grafos ONNX en dos precisiones (`fp32` y `fp16`) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX puede cargarlos directamente sin depender de PyTorch.

El modelo resuelve la tarea de detección de objetos con cajas rotadas, especialmente útil en imágenes aéreas o de satélite donde los objetos aparecen con orientaciones arbitrarias. Al estar distribuido como grafos ONNX, es portable a Python, C++, C#, navegadores (WebGPU y WASM mediante onnxruntime-web 1.30 o superior) y entornos de producción donde no se desea arrastrar el stack de entrenamiento.

La relevancia actual radica en su ligereza (40 MB en fp32, 20 MB en fp16) y en que el autor ha medido fidelidad y rendimiento en hardware consumer (RTX 4070 Ti e Intel i7-8700K), facilitando la evaluación rápida antes de integrarlo en pipelines de visión por computador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s-OBB (detector de objetos con cajas orientadas, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO de la familia YOLO26 en su variante "s" (small) con cabeza OBB (oriented bounding box). El grafo se distribuye en dos precisiones: `fp32` (pesos y cómputo en float32) y `fp16` (pesos y cómputo en float16). Los grafos se organizan como `onnx/{component}_{precision}.onnx`, con los pesos externos almacenados en ficheros `*.onnx_data` adyacentes.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron técnicas de ajuste fino o aumentación específicas. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan, y que el grafo float32 se publica como referencia a partir del cual se construyen las demás precisiones.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB), adecuada para objetos rotados en imágenes aéreas o de satélite.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecución en navegador con onnxruntime-web 1.30 o superior (importando `onnxruntime-web/webgpu` para el proveedor WebGPU).
- Carga directa desde Python, C++, C# y transformers.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, por tratarse de un modelo de visión.

## Casos de uso

- Detección de vehículos y barcos en imágenes de satélite: el modelo devuelve cajas orientadas que se ajustan a la rotación real de los objetos, algo que las cajas axis-aligned no capturan bien en escenas aéreas.
- Análisis de imágenes aéreas con drones: al ser un modelo "s" de 20-40 MB, puede desplegarse en equipos con GPU consumer o incluso en el navegador para previsualización en campo.
- Integración en aplicaciones web sin backend de inferencia: mediante onnxruntime-web con WebGPU o WASM, el modelo corre en el cliente y evita enviar imágenes a un servidor.
- Pipelines de visión en C++ o C#: los grafos ONNX con pesos externos se cargan directamente en aplicaciones de escritorio o servicios industriales sin dependencia de PyTorch.
- Prototipado rápido en Python con ONNX Runtime: útil para validar la calidad de detección antes de decidir un despliegue mayor.
- Procesamiento por lotes en CPU para entornos sin GPU: el autor reporta que las precisiones "hechas para CPU" se midieron en un Intel i7-8700K con ONNX Runtime 1.29.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria es la del proceso en carga ligera. El tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 40 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 45.5 imágenes/s (GPU) | 381 MB |
| `fp16` | 20 MB | GPU, CPU, WebGPU, WASM | vision aerial-obb: fidelidad 100.00 % | 41.3 imágenes/s (GPU) | 297 MB |

No se han publicado resultados de benchmarks estándar (mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el proceso consume 381 MB en fp32 y 297 MB en fp16 en carga ligera según las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midió en una RTX 4070 Ti (12 GB); por el tamaño del modelo cabe holgadamente en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, con amplio margen (el modelo pesa 20-40 MB y el proceso ronda los 300-400 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web con WebGPU o WASM (versión 1.30 o superior).
- Latencia y throughput: 45.5 imágenes/s en fp32 y 41.3 imágenes/s en fp16 sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (por ejemplo, otras exportaciones ONNX de YOLO con cabeza OBB) que permitan una comparativa cuantitativa fiable. No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de software que integre el modelo; conviene revisar el cumplimiento antes de usarlo en producción.
- No se documentan sesgos conocidos ni tasas de alucinación (no es un modelo generativo de texto).
- No se especifican limitaciones de idioma porque el modelo es puramente visual.
- El autor advierte que el import plano de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior) para el proveedor WebGPU actual.
- Las mediciones de velocidad y memoria corresponden a un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y pueden variar en otros hardware o versiones del runtime.
- El repositorio tiene pocas descargas (87) y ningún "like", lo que sugiere poca validación comunitaria; conviene verificar la calidad del modelo en el caso de uso propio.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-obb-ONNX
- Pesos originales (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-obb.pt
