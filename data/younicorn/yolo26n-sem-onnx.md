# Younicorn/yolo26n-sem-ONNX

## Resumen

Younicorn/yolo26n-sem-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion semantica yolo26n-sem de Ultralytics, publicado por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un modelo de vision por computador para segmentacion de imagenes, exportado a formato ONNX para su ejecucion en cualquier runtime compatible (Python, C++, C#, transformers.js y navegador mediante onnxruntime-web).

El repositorio agrupa varias precisiones del mismo grafo (fp32 y fp16) en un unico lugar, con nombres del tipo `onnx/{component}_{precision}.onnx` y pesos externos adyacentes (`*.onnx_data`). El modelo base es un YOLO de la familia 26 en su variante `n` (nano) para segmentacion semantica, lo que implica un modelo muy ligero (7 MB en fp32) orientado a inferencia de baja latencia en entornos con recursos limitados.

Su relevancia actual radica en la distribucion multiplataforma: al estar en ONNX, el modelo puede desplegarse tanto en GPU con CUDA como en CPU, WebGPU y WASM, lo que facilita su integracion en aplicaciones web y en pipelines de vision en produccion sin depender de PyTorch. El repositorio tiene un tamano practicamente nulo (0.0 GB reportado) y muy pocas descargas (82), lo que sugiere un proyecto reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo YOLO (variante nano, segmentacion semantica); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX); no se listan otras precisiones |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportacion a ONNX del checkpoint `yolo26n-sem.pt` de Ultralytics, correspondiente a la familia YOLO 26 en variante nano y tarea de segmentacion semantica (`sem`). No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplicaron tecnicas de ajuste fino o destilacion. La model card no detalla la arquitectura interna mas alla de la referencia al checkpoint original.

La innovacion principal del repositorio no esta en el modelo en si, sino en el empaquetado: se publican simultaneamente el grafo de referencia en float32 y una version en float16, con pesos externos separados en archivos `*.onnx_data`. La model card indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Para el navegador, se especifica que WebGPU y WASM requieren onnxruntime-web 1.30 o posterior, y que la importacion `onnxruntime-web/webgpu` debe usarse con `executionProviders: ["webgpu"]` porque la importacion simple `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16.

## Capacidades

- Segmentacion semantica de imagenes: el pipeline declarado es `image-segmentation`, por lo que el modelo produce mascaras de segmentacion por clase sobre la imagen de entrada.
- Inferencia multiplataforma: los grafos ONNX son cargables desde Python, C++, C#, transformers.js y navegador (WebGPU y WASM).
- Ejecucion en GPU y CPU: la model card reporta mediciones tanto con CUDA en GPU como en CPU para las precisiones disenadas para ella.
- Precisión configurable: fp32 como referencia de fidelidad y fp16 con fidelidad del 99,85 % respecto a fp32 en el conjunto coco-sem.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentacion de imagenes en aplicaciones web: el modelo puede cargarse en el navegador mediante onnxruntime-web con WebGPU o WASM, permitiendo segmentar imagenes del usuario sin enviar datos a un servidor. Es adecuado por su tamano reducido (4-7 MB) y su compatibilidad con ambos backends.
- Procesamiento en dispositivos de borde: al ejecutarse en CPU con ONNX Runtime, puede desplegarse en dispositivos sin GPU dedicada para tareas de segmentacion en tiempo real o casi real, como conteo de objetos o analisis de escenas.
- Pipelines de vision en produccion con C++ o C#: la disponibilidad de grafos ONNX con pesos externos permite integrar el modelo en aplicaciones de escritorio o servicios backend sin dependencias de PyTorch.
- Prototipado rapido en Python: el grafo fp32 sirve como referencia de fidelidad para validar resultados antes de pasar a fp16 en produccion, comparando la similitud coseno de las salidas.
- Analisis de imagenes en entornos con memoria limitada: con 4 MB en fp16 y un consumo de proceso de aproximadamente 389 MB en carga ligera, encaja en contenedores o servicios con presupuesto de memoria ajustado.
- Evaluacion comparativa de precisiones: el repositorio permite medir el compromiso entre fidelidad (99,85 % en fp16 frente a fp32) y velocidad (50,9 frente a 54,4 imagenes/s en GPU) para elegir la precision adecuada segun el caso.

## Benchmarks y rendimiento

La model card incluye una tabla de prestaciones medida en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identico).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 7 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 54,4 imagenes/s (GPU) | 385 MB |
| fp16 | 4 MB | GPU, CPU, WebGPU, WASM | vision coco-sem: fidelidad 99,85 % | 50,9 imagenes/s (GPU) | 389 MB |

No se han publicado resultados de benchmarks adicionales (mAP, IoU u otras metricas de segmentacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta VRAM especifica; la model card indica memoria de proceso de 385 MB (fp32) y 389 MB (fp16) en carga ligera, con la advertencia de que un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, el modelo es de 4-7 MB y las pruebas se hicieron en una RTX 4070 Ti; no se confirma compatibilidad con GPU de gama inferior en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o posterior con WebGPU o WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: 54,4 imagenes/s en GPU para fp32 y 50,9 imagenes/s en GPU para fp16, medidos en RTX 4070 Ti con ONNX Runtime 1.29; no se reportan cifras de CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la familia YOLO 26 de Ultralytics, pero no se incluyen metricas ni especificaciones de otros modelos de la misma categoria (por ejemplo, otras variantes de YOLO o modelos de segmentacion semantica) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente bajo la misma licencia. Conviene revisar las implicaciones antes de desplegarlo en produccion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de segmentaciones erroneas en imagenes fuera de la distribucion de entrenamiento; no se documentan tasas de error.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision y no se documentan idiomas.
- Arquitectura y entrenamiento no documentados: no se especifican parametros, dataset ni proceso de entrenamiento, lo que dificulta evaluar su robustez.
- Compatibilidad de WebGPU: la model card advierte que la importacion simple `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` con version 1.30 o posterior.
- Memoria en produccion: los valores de memoria reportados corresponden a carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Repositorio con muy poca traccion (82 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado ni de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-sem-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-sem.pt
