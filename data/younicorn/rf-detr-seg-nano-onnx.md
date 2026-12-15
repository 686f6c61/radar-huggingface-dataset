# Younicorn/rf-detr-seg-nano-ONNX

## Resumen

`rf-detr-seg-nano-ONNX` es una exportación a formato ONNX del modelo `Roboflow/rf-detr-seg-nano`, un detector y segmentador de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) en su variante "nano". El repositorio, publicado por el usuario Younicorn, reúne en un único paquete todas las precisiones cuantizadas del modelo (fp32, fp16, int16, int8 y q8) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.) puede cargarlas directamente sin necesidad de conversión previa.

El problema que resuelve es la distribución práctica de un modelo de visión por computador para despliegue en producción: en lugar de obligar al desarrollador a exportar y cuantizar el modelo por su cuenta, el repositorio ofrece grafos ya optimizados con métricas de fidelidad respecto al grafo float32 de referencia. Es relevante porque cubre todo el espectro de hardware, desde GPU con CUDA hasta CPU, NPU, WebGPU, WASM y WebNN, con tamaños que van de 33 MB a 123 MB por componente.

La ficha se centra en las características del paquete ONNX; los detalles de arquitectura y entrenamiento del modelo base se describen solo en la medida en que la información disponible los refleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), variante de segmentación; exportada a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico |
| Idiomas soportados | no disponible (modelo de visión; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-seg-nano` es un detector-segmentador basado en transformer (RF-DETR) en su variante más pequeña ("nano"). La información disponible no detalla el número de parámetros, la composición del dataset de entrenamiento ni el proceso de entrenamiento (si hubo RLHF, DPO u otras técnicas), por lo que esos datos se consideran no disponibles.

La contribución técnica del repositorio es la exportación y cuantización del modelo a ONNX. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado, y se ofrecen cinco precisiones validadas: fp32 como referencia, fp16 con pesos y cómputo en float16, int16 con activaciones int16 y pesos int8 (A16W8), int8 estático (W8A8) y q8 dinámico. Las variantes que perdían calidad o no aportaban ventaja fueron eliminadas. Las métricas de fidelidad se midieron como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Detección de objetos y segmentación de instancias sobre imágenes, heredadas del modelo base RF-DETR-seg-nano.
- Inferencia en múltiples backends: GPU con CUDA, CPU, NPU, TensorRT, WebGPU, WASM y WebNN, según la precisión elegida.
- Ejecución desde Python, C++, C#, transformers.js y cualquier programa compatible con ONNX Runtime.
- Selección de precisión según el compromiso calidad/velocidad/memoria: fp16 (fidelidad 0.991, 72.5 runs/s en GPU), fp32 (referencia, 65.6 runs/s en GPU), int8 (fidelidad 0.914, 6.2 runs/s), q8 (fidelidad 0.948, 3.1 runs/s).
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Detección y segmentación en tiempo real en aplicaciones de visión artificial: con fp16 sobre GPU se alcanzan 72.5 ejecuciones por segundo (una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas), adecuado para vídeo o inspección en línea.
- Despliegue en dispositivos de borde sin GPU: las variantes int16, int8 y q8 (33-38 MB) están pensadas para NPU, CPU, WASM y WebNN, lo que permite integrar el modelo en navegadores o sistemas embebidos con poca memoria (98-105 MB en carga ligera para q8 e int8).
- Aplicaciones web en el cliente: las precisiones fp16, fp32 e int8 soportan WebGPU y WASM, de modo que la inferencia puede ejecutarse en el navegador mediante transformers.js sin servidor.
- Integración en pipelines en C++ o C#: al publicarse grafos ONNX estándar, se pueden cargar directamente en aplicaciones de escritorio o servicios nativos con ONNX Runtime.
- Prototipado y validación de precisión: el repositorio incluye el grafo fp32 de referencia, útil para comparar fidelidad de las variantes cuantizadas antes de elegir una para producción.
- Segmentación de objetos en flujos de análisis de imagen por lotes: la variante int8 (6.2 runs/s en CPU) permite procesar conjuntos de imágenes en entornos sin acelerador dedicado.

## Benchmarks y rendimiento

Los datos de rendimiento publicados corresponden a mediciones del propio repositorio sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

| Precisión | Tamaño | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 0.991 | 72.5 runs/s (GPU) | 303 MB |
| fp32 | 123 MB | GPU, CPU, WebGPU, WASM | referencia | 65.6 runs/s (GPU) | 425 MB |
| int16 | 38 MB | NPU, CPU, WebNN, WASM | 0.959 | no disponible | no disponible |
| int8 | 38 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.914 | 6.2 runs/s | 105 MB |
| q8 | 33 MB | CPU, WASM | 0.948 | 3.1 runs/s | 98 MB |

La memoria indicada es la que ocupa el proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). No se han publicado resultados de benchmarks de precisión (mAP, IoU) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: la memoria de proceso medida es de 303 MB para fp16, 425 MB para fp32, 105 MB para int8 y 98 MB para q8, en carga ligera; el consumo real crece con el tamaño de lote.
- GPU recomendadas: el autor midió sobre RTX 4070 Ti (12 GB) con CUDA; al ser un modelo nano, cabe holgadamente en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~0.5 GB de VRAM libre para fp16/fp32.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, TensorRT (para int8) y NPU (para int16).
- Latencia y throughput: 72.5 runs/s en GPU para fp16, 65.6 runs/s en GPU para fp32, 6.2 runs/s para int8 y 3.1 runs/s para q8 (medidos en RTX 4070 Ti / i7-8700K con ONNX Runtime 1.29).

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría en la información proporcionada. Como referencia estructural, el propio modelo base `Roboflow/rf-detr-seg-nano` en formato PyTorch es la alternativa directa al paquete ONNX; las variantes cuantizadas del repositorio comparan entre sí con las métricas de la tabla de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de visión entrenado por Roboflow, los sesgos dependerán del dataset del modelo base, no detallado aquí.
- Riesgo de alucinación: aplicable a la detección/segmentación como falsos positivos o máscaras imprecisas; no se han publicado métricas de precisión (mAP, IoU) en la información disponible.
- Limitaciones de contexto o idioma: no aplica en el sentido lingüístico; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0, la misma que el modelo base, por lo que permite uso comercial con las obligaciones de atribución de dicha licencia.
- Caveats para producción: la fidelidad de int8 (0.914) y q8 (0.948) respecto a fp32 implica una pérdida no trivial; conviene validar la precisión en el dominio concreto antes de desplegar estas variantes. Las mediciones de velocidad y memoria son del autor en un hardware concreto y con carga ligera; el throughput real puede variar con el lote y la configuración del runtime.
- El repositorio no documenta parámetros totales, arquitectura interna ni datos de entrenamiento del modelo base; para esos detalles hay que consultar la ficha de `Roboflow/rf-detr-seg-nano`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
