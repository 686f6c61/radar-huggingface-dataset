# Younicorn/rf-detr-seg-nano-ONNX

## Resumen

`Younicorn/rf-detr-seg-nano-ONNX` es un repositorio que recopila los grafos ONNX cuantizados del modelo de segmentación de instancias `Roboflow/rf-detr-seg-nano`, un detector-segmentador basado en la arquitectura RF-DETR de Roboflow. El autor, Younicorn, no entrena un modelo nuevo: toma el checkpoint original en float32 y lo exporta a ONNX en cinco precisiones distintas (fp32, fp16, int16, int8 y q8), cada una distribuida como componente separado en la ruta `onnx/{component}_{precision}.onnx` con sus pesos externos (`*.onnx_data`).

La relevancia de esta conversión está en el despliegue: al ser grafos ONNX estándar, se pueden cargar directamente desde ONNX Runtime en Python, C++, C# o `transformers.js`, y ejecutar en GPU CUDA, CPU, NPU, WebNN, WebGPU o WASM sin depender del framework original. El repositorio incluye además mediciones de fidelidad frente al grafo fp32 (similitud coseno), tamaño, velocidad y memoria para cada precisión, lo que permite elegir el compromiso calidad/rendimiento con datos concretos.

El modelo base es un segmentador de instancias orientado a visión por computador, con licencia Apache 2.0 y un tamaño de repositorio de 0,7 GB. No hay información publicada sobre número de parámetros, contexto ni idiomas, ya que no se trata de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector-segmentador de instancias basado en DETR); grafos exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8), int8 estático (W8A8), q8 dinámico |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, `Roboflow/rf-detr-seg-nano`, es un RF-DETR en su variante de segmentación de instancias y tamaño "nano". La arquitectura RF-DETR combina un backbone visual con un decoder tipo DETR para producir detecciones y máscaras de instancia en una sola pasada. El repositorio de Younicorn no entrena ni afina el modelo: únicamente exporta el checkpoint original a formato ONNX y genera variantes cuantizadas, eliminando las que perdían calidad o no aportaban ventaja frente a otras precisiones.

Cada variante se distribuye como un grafo por componente (por ejemplo, encoder y decoder por separado, o un decoder fusionado), con los pesos externos en archivos `*.onnx_data` adyacentes. La model card indica que una ejecución ("run") equivale a una llamada de todos los componentes sobre entradas registradas, y que la fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales.

## Capacidades

- Segmentación de instancias en imágenes: genera máscaras por objeto además de las detecciones.
- Detección de objetos integrada en el mismo grafo (RF-DETR es un detector-segmentador).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, `transformers.js`.
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior, usando los proveedores WebGPU y WASM.
- Ejecución en NPU, TensorRT, WebNN y CPU según la precisión elegida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación de instancias en el navegador: cargando los grafos fp16 o q8 con `onnxruntime-web` (WebGPU o WASM) se puede segmentar una imagen del usuario sin enviarla a un servidor, lo que resulta adecuado para aplicaciones de privacidad o edición de imágenes en cliente.
- Procesamiento en dispositivos de borde sin GPU: las variantes int8 y q8 están pensadas para CPU, NPU y WebNN; con 33-38 MB de tamaño y 98-104 MB de memoria en carga ligera, caben en dispositivos con recursos limitados.
- Analítica de imágenes en producción con GPU: la variante fp16 alcanza 72,5 ejecuciones por segundo en una RTX 4070 Ti con una fidelidad de 0,991 frente a fp32, lo que permite procesar vídeo o lotes de imágenes en tiempo real.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX, se pueden invocar desde C# o C++ con ONNX Runtime sin portar el código de entrenamiento, útil en sistemas industriales o de inspección.
- Automatización de recuento y medición de objetos: la segmentación de instancias permite contar objetos y calcular áreas o máscaras en flujos de control de calidad, agricultura o logística.
- Prototipado rápido con `transformers.js`: los grafos se pueden integrar en aplicaciones web con el stack de Hugging Face para JavaScript, sin backend Python.
- Despliegue en TensorRT o NPU: la variante int8 estática (W8A8) está marcada como compatible con TensorRT y NPU, pensada para maximizar el rendimiento en hardware de inferencia dedicado.

## Benchmarks y rendimiento

La model card no publica benchmarks de precisión (mAP, IoU) sobre conjuntos de datos, pero sí mediciones de fidelidad, velocidad y memoria de cada precisión, realizadas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K con ONNX Runtime 1.29:

| precision | tamano | ejecucion | fidelidad a fp32 (similitud coseno) | velocidad | memoria |
|---|---|---|---|---|---|
| fp32 | 123 MB | GPU, CPU, WebGPU, WASM | referencia (1) | 65,6 runs/s (GPU) | 425 MB |
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 0,991 | 72,5 runs/s (GPU) | 303 MB |
| int16 | 38 MB | NPU, CPU, WebNN, WASM | 0,959 | no medida | no medida |
| int8 | 38 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,919 | 5,6 runs/s (CPU) | 104 MB |
| q8 | 33 MB | CPU, WASM | 0,948 | 3,1 runs/s (CPU) | 98 MB |

No se han publicado resultados de benchmarks de precisión (mAP o máscaras) en la información disponible.

## Requisitos de hardware

- Ejecución en GPU: variantes fp32 y fp16 con CUDA; fp16 ocupa 303 MB de memoria en carga ligera y rinde 72,5 runs/s en RTX 4070 Ti.
- Ejecución en CPU: variantes fp32, fp16, int16, int8 y q8; int8 ofrece 5,6 runs/s y q8 3,1 runs/s en el i7-8700K medido.
- Ejecución en navegador: WebGPU o WASM con `onnxruntime-web` 1.30 o posterior; con WebGPU usar `onnxruntime-web/webgpu` para evitar salidas incorrectas en algunos grafos fp16.
- Ejecución en NPU: variantes int16 e int8; en TensorRT, la variante int8 estática.
- Cabe en GPU de consumo: sí, con fp32 (425 MB) y fp16 (303 MB) en tarjetas como RTX 4070 Ti o inferiores; no hay requisitos de VRAM elevados.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, `transformers.js`), TensorRT, WebNN, WebGPU y WASM.
- Latencia y throughput estimados: 65,6 runs/s (fp32 GPU), 72,5 runs/s (fp16 GPU), 5,6 runs/s (int8 CPU), 3,1 runs/s (q8 CPU); no hay datos de latencia por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/rf-detr-seg-nano-ONNX | Segmentación de instancias, grafos ONNX cuantizados | 0,7 GB en repo; 33-123 MB por grafo | Apache 2.0 | Hugging Face |
| Roboflow/rf-detr-seg-nano | Segmentación de instancias, modelo original | no disponible | Apache 2.0 | Hugging Face |
| Alternativas DETR de segmentación de la misma categoría | no disponible en la información | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican métricas de precisión (mAP, IoU) del modelo segmentador, solo la fidelidad de la cuantización respecto a fp32; la calidad final depende del modelo base.
- La variante q8 tiene menor fidelidad (0,948) que int8 (0,919) e int16 (0,959); conviene evaluar el compromiso en la tarea concreta antes de desplegar.
- En navegador con WebGPU, importar `onnxruntime-web` sin el subpaquete `/webgpu` usa un proveedor antiguo y puede producir salidas incorrectas con algunos grafos fp16; se requiere la versión 1.30 o posterior.
- La cuantización int8 estática puede degradar la segmentación en imágenes con objetos pequeños o poco contrastados; no hay mediciones de ese escenario.
- El modelo es de visión, sin capacidades de texto, agentes ni multilingües; no debe usarse para tareas fuera de segmentación/detección de imágenes.
- La licencia Apache 2.0 permite uso comercial, pero se mantiene la del modelo base `Roboflow/rf-detr-seg-nano`; no hay restricciones adicionales indicadas.
- Los datos de rendimiento se midieron en hardware concreto (RTX 4070 Ti, i7-8700K) con ONNX Runtime 1.29; los valores pueden variar en otros equipos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- `transformers.js`: https://huggingface.co/docs/transformers.js/index
