# Younicorn/opus-mt-id-en-ONNX

## Resumen

`Younicorn/opus-mt-id-en-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-id-en`, que traduce de indonesio a inglés. Lo publica el usuario Younicorn y su aportación principal no es el modelo en sí, sino el empaquetado: reúne en un único repositorio grafos ONNX del encoder y del decoder en siete precisiones distintas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con pesos externos adyacentes en ficheros `*.onnx_data`.

El modelo base es un transformer de la familia Marian, entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS, y está pensado para traducción de un solo par de idiomas (indonesio a inglés). Al estar en formato ONNX, los grafos se pueden cargar directamente desde cualquier runtime compatible con ONNX Runtime, incluido el navegador mediante `onnxruntime-web`, lo que facilita desplegar traducción en entornos sin PyTorch.

La relevancia práctica del repositorio radica en la tabla comparativa de precisiones que publica el autor, con medidas de fidelidad frente al grafo float32, tamaño en disco, memoria de proceso y velocidad sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K. Los grafos float32 de referencia no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Marian, encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | indonesio (id) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); arquitectura de referencia en float32 no publicada |

Detalle de las precisiones publicadas por el autor:

| Precision | Tamano | Ejecuta en | Fidelidad (vs. float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 202 MB | GPU, CPU, WebGPU, WASM | 1,000 | 42,1 runs/s (GPU) | 1.245 MB |
| fp8 | 156 MB | TensorRT, CUDA | 0,998 | no medido | no medido |
| int16 | 157 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 157 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,982 | 40,9 runs/s (CPU) | 637 MB |
| q8 | 102 MB | CPU, WASM | 0,991 | 20,3 runs/s | 307 MB |
| yd-q4sf16 | 152 MB | GPU, CPU, WASM | 0,990 | 40,3 runs/s (GPU) | 981 MB |
| mxfp4 | 138 MB | TensorRT, CPU | 0,979 | no medido | no medido |

La fidelidad indicada es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales. Una ejecución ("run") equivale a una llamada de cada componente sobre entradas grabadas. El tamaño corresponde a lo que carga un programa: un decoder fusionado o el par dividido, no ambos.

## Arquitectura y entrenamiento

La arquitectura es la de Marian, un transformer encoder-decoder estándar orientado a traducción neuronal entrenado sobre corpus paralelos de OPUS. El repositorio no aporta datos propios de entrenamiento, número de tokens ni composición del dataset del modelo base, por lo que esos detalles no están disponibles en la información proporcionada.

La innovación de este repositorio es de empaquetado e inferencia: los grafos se publican en siete precisiones diferentes a partir de un grafo float32 de referencia, con esquemas de cuantización heterogéneos (W8A8, A16W8, int8 dinámico y 4,5 bits de media para `yd-q4sf16`). Para `mxfp4` el autor advierte de que ONNX Runtime 1.29 no tiene kernel para calcular floats de 4 bits en la máquina de pruebas, así que la calidad se midió decodificando esos mismos pesos a float16; están destinados a GPU con soporte FP4. En navegador, WebGPU y WASM requieren `onnxruntime-web` 1.30 o posterior, y se recomienda importar `onnxruntime-web/webgpu` para evitar el proveedor WebGPU antiguo, con el que algunos grafos fp16 producen salidas incorrectas.

## Capacidades

- Traducción automática de textos en indonesio a inglés, pipeline `translation`.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, Node.js y navegador.
- Soporte de WebGPU y WASM en navegador con `onnxruntime-web` 1.30 o superior.
- Selección de precisión según el hardware destino: fp16 para GPU, int8/q8 para CPU, fp8 y mxfp4 para TensorRT y CUDA, int16 para NPU y WebNN.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad.
- El par de idiomas está restringido a id-en; no se documentan otros idiomas.

## Casos de uso

- Localización de contenidos de producto: para traducir fichas, descripciones y reseñas de comercio electrónico escritas en indonesio al inglés en pipelines por lotes, usando la precisión int8 o q8 si el coste de CPU importa.
- Traducción en el navegador sin backend: integrar el grafo fp16 o q8 con `onnxruntime-web` en una aplicación cliente para ofrecer traducción local cuando no se quiere enviar el texto a un servidor.
- Moderación y análisis de contenido en tiempo real: traducir comentarios de usuarios indonesios a inglés antes de alimentar un clasificador o un sistema de revisión, con el grafo fp16 en GPU dedicada si se necesita baja latencia.
- Procesamiento de correos y soporte al cliente: traducir hilos de correo entrantes en indonesio para equipos anglosajones, aprovechando la ejecución en CPU con q8 sin necesidad de GPU.
- Minería de corpus y análisis de redes sociales: traducir volúmenes grandes de texto indonesio para su posterior indexación o análisis de sentimiento, en un servidor con CPU usando int8.
- Despliegue en dispositivos con NPU: usar la variante int16 (A16W8) en dispositivos con acelerador integrado vía WebNN o NPU, manteniendo fidelidad 1,000 frente a float32.
- Evaluación comparativa de cuantizaciones: reutilizar el repositorio como banco de pruebas para medir fidelidad y rendimiento de distintos esquemas de cuantización sobre un modelo de traducción pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo publica métricas de fidelidad, velocidad y memoria de las cuantizaciones, recogidas en la tabla de especificaciones técnicas.

## Requisitos de hardware

- Tamaño de peso por precisión: entre 102 MB (q8) y 202 MB (fp16), con pesos externos `*.onnx_data`.
- Memoria de proceso medida por el autor a carga ligera: 307 MB (q8), 637 MB (int8), 981 MB (yd-q4sf16) y 1.245 MB (fp16).
- GPU de referencia en las pruebas: NVIDIA RTX 4070 Ti, 12 GB, con ONNX Runtime 1.29 y CUDA.
- CPU de referencia: Intel i7-8700K.
- Cabe holgadamente en cualquier GPU de consumo actual; en esas pruebas la VRAM no fue el cuello de botella.
- Velocidades medidas: fp16 42,1 runs/s en GPU; yd-q4sf16 40,3 runs/s en GPU; int8 40,9 runs/s en CPU; q8 20,3 runs/s en CPU.
- Opciones de despliegue: cualquier runtime ONNX (onnxruntime Python, C++, C#), TensorRT y CUDA para fp8 y mxfp4, NPU y WebNN para int16 e int8, y WASM o WebGPU en navegador con `onnxruntime-web` 1.30 o superior.
- fp8 y mxfp4 no tienen velocidad ni memoria publicadas en las condiciones de prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-id-en-ONNX | no disponible | no disponible | id, en | Apache-2.0 | ONNX (7 precisiones) |
| Helsinki-NLP/opus-mt-id-en | no disponible | no disponible | id, en | Apache-2.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-id | no disponible | no disponible | en, id | Apache-2.0 | PyTorch (safetensors/bin) |
| Otros modelos Marian OPUS (par de idiomas equivalente) | no disponible | no disponible | par heterogéneo | Apache-2.0 | PyTorch (safetensors/bin) |

La ventaja del repositorio de Younicorn frente al modelo base es la disponibilidad de formatos ONNX ya cuantizados y medidas de fidelidad; no se dispone de datos que indiquen mejoras de calidad frente al original.

## Limitaciones y advertencias

- Solo cubre el par indonesio a inglés; no se documenta soporte de otros idiomas.
- El grafo float32 de referencia no se publica, de modo que no se puede reproducir la fidelidad frente a él sin el modelo original.
- mxfp4 no pudo medirse en velocidad y memoria por falta de kernel FP4 en ONNX Runtime 1.29; requiere GPU con soporte FP4 para su uso previsto.
- Con `onnxruntime-web` en su importación antigua, algunos grafos fp16 producen salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30 o superior.
- La memoria y velocidad publicadas corresponden a carga ligera y lotes pequeños; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se han publicado campos de benchmarks, sesgos o limitaciones por longitud de contexto en la información disponible.
- El repo mide 2,5 GB en total porque contiene todas las precisiones; el uso en producción debería descargar solo la variante necesaria.
- Licencia Apache-2.0, la misma que el modelo base, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-id-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-id-en
- Repositorio modelo Helsinki-NLP/opus-mt-id-en (enlace de referencia en la model card): https://huggingface.co/Helsinki-NLP/opus-mt-id-en
