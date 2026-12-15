# Younicorn/rf-detr-base-ONNX

## Resumen

rf-detr-base-ONNX es una conversión a formato ONNX del modelo de detección de objetos Roboflow/rf-detr-base, publicada por el usuario Younicorn. El repositorio reúne en un único espacio los grafos ONNX del modelo en varias precisiones (fp32, fp16, int16 y q8), junto con los pesos externos necesarios para su carga. El objetivo es facilitar el despliegue del detector en entornos donde ONNX Runtime está disponible, como Python, C++, C#, WebGPU, WASM o transformers.js.

El modelo base, RF-DETR (Real-Time Detection Transformer), es un detector de objetos de la familia DETR desarrollado por Roboflow. Esta versión no modifica la arquitectura ni el entrenamiento del original: se limita a exportar y cuantizar los grafos para distintos backends y hardware. La relevancia actual radica en que ofrece alternativas cuantizadas con fidelidad medida frente al grafo float32, lo que permite ejecutar detección en tiempo real en GPU de consumo, CPU e incluso navegador.

El repositorio ocupa aproximadamente 0,5 GB e incluye grafos separados por componente y precisión, con nombres del tipo `onnx/{component}_{precision}.onnx` y ficheros de pesos externos `*.onnx_data`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de detección de objetos (RF-DETR, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), q8 (int8 dinámico) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Roboflow/rf-detr-base es un detector de objetos basado en la arquitectura DETR (Detection Transformer), que combina un backbone de extracción de características con un decoder transformer para predecir cajas y clases. La información proporcionada no detalla el número de capas, dimensiones del backbone, número de tokens de entrenamiento ni la composición del dataset utilizado por Roboflow.

Esta publicación concreta no incluye entrenamiento adicional: es una exportación a ONNX y una cuantización del modelo original. Se publican cuatro precisiones: fp32 como referencia, fp16 con pesos y cómputo en float16, int16 con activaciones int16 y pesos int8 (A16W8), y q8 con cuantización dinámica int8 en pesos y activaciones. Según la model card, las variantes que perdían calidad o no aportaban ventajas fueron eliminadas y no se listan. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Detección de objetos en imágenes mediante grafos ONNX ejecutables con ONNX Runtime.
- Ejecución multiplataforma: Python, C++, C#, WebGPU, WASM, WebNN y transformers.js.
- Soporte de varias precisiones para adaptar el equilibrio entre calidad, velocidad y memoria.
- Ejecución en GPU con CUDA (fp16 y fp32), en CPU (todas las precisiones, incluidas int16 y q8) y en NPU/WebNN (int16).
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.
- No se documenta modo thinking, audio ni otras modalidades.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones de escritorio: cargando el grafo fp16 en ONNX Runtime con CUDA se obtienen unas 80,7 ejecuciones por segundo en una RTX 4070 Ti, suficiente para procesar vídeo a alta tasa de fotogramas.
- Procesamiento en navegador: el grafo fp16 o fp32 puede ejecutarse vía WebGPU o WASM con transformers.js, lo que permite detección local sin enviar imágenes a un servidor.
- Sistemas embebidos y dispositivos con NPU: la precisión int16 (A16W8) está pensada para NPU, CPU y WebNN, con una fidelidad de 0,980 frente a float32 y un tamaño de 36 MB.
- Servicios en CPU sin GPU: la variante q8 ocupa 30 MB y 188 MB de memoria en proceso, con 2,4 ejecuciones por segundo en un Intel i7-8700K, adecuada para cargas por lotes o baja concurrencia.
- Integración en pipelines en C++ o C#: al ser grafos ONNX estándar con pesos externos, se pueden cargar directamente en aplicaciones nativas sin dependencias de Python.
- Prototipado y validación de precisión: al publicarse también el grafo fp32 de referencia, se pueden comparar salidas y medir la degradación introducida por cada cuantización antes de desplegar en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de tamaño, velocidad, memoria y fidelidad medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se publican resultados de benchmarks estándar de detección (mAP, COCO, etc.).

| Precision | Tamano | Ejecucion | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 80,7 runs/s (GPU) | 421 MB |
| fp32 | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 79,4 runs/s (GPU) | 653 MB |
| int16 | 36 MB | NPU, CPU, WebNN, WASM | 0,980 | no disponible | no disponible |
| q8 | 30 MB | CPU, WASM | 0,977 | 2,4 runs/s | 188 MB |

Notas de la model card: una ejecución corresponde a una llamada de todos los componentes sobre entradas grabadas; la memoria indicada es la del proceso con carga ligera y puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamaño corresponde a lo que carga un programa (un decoder fusionado o su par separado, no ambos); los campos vacíos no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: el grafo fp16 ocupa 55 MB de pesos y 421 MB de memoria de proceso en carga ligera; el fp32 ocupa 108 MB y 653 MB respectivamente. La memoria real puede crecer con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Por tamaño, cualquier GPU con al menos unos pocos cientos de MB libres debería poder ejecutar las variantes fp16 y fp32, aunque no se proporcionan mediciones en otras GPU.
- Cabe en GPU de consumo: sí; el propio autor midió en una RTX 4070 Ti. No hay datos para GPU de gama más baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, CUDA, WASM, WebGPU, WebNN) y transformers.js.
- Latencia y throughput: 80,7 runs/s en fp16 y 79,4 runs/s en fp32 sobre RTX 4070 Ti; 2,4 runs/s en q8 sobre Intel i7-8700K. No se midió velocidad para int16.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna, las cuatro precisiones del propio repositorio se comparan entre sí en la tabla de benchmarks: fp16 mantiene fidelidad 1.000 con 55 MB, int16 reduce a 36 MB con fidelidad 0,980 y q8 reduce a 30 MB con fidelidad 0,977 pero a costa de una velocidad muy inferior en CPU.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni riesgos de alucinación; al ser un detector de objetos, el riesgo principal es la precisión de detección, no cubierta con métricas mAP en esta publicación.
- La información sobre el modelo base (datos de entrenamiento, composición del dataset, número de parámetros) no está disponible en esta ficha.
- No se especifican idiomas ni capacidades de texto: es un modelo exclusivamente de visión.
- La fidelidad de int16 (0,980) y q8 (0,977) implica una degradación medible frente a float32; conviene validar en el dominio de aplicación antes de desplegar.
- Las mediciones de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti e i7-8700K) y a ONNX Runtime 1.29; en otros entornos pueden variar.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero se hereda del modelo base Roboflow/rf-detr-base y conviene verificar sus términos.
- Los grafos requieren los ficheros de pesos externos `*.onnx_data` junto al `.onnx`; no son autocontenidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-base-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-base
