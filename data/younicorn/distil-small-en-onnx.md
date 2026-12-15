# Younicorn/distil-small.en-ONNX

## Resumen

`Younicorn/distil-small.en-ONNX` es una exportación a formato ONNX del modelo de reconocimiento automático de voz `distil-whisper/distil-small.en`, publicada por el usuario Younicorn. El modelo base es una versión destilada de Whisper small.en, orientada exclusivamente a transcripción de audio en inglés y optimizada para reducir el coste computacional frente al Whisper small original. Esta variante ONNX empaqueta el modelo en múltiples precisiones (fp16, fp8, int16, q8 y yd-q8xf16) dentro de un mismo repositorio, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente.

La relevancia de esta publicación radica en que ofrece alternativas cuantizadas listas para desplegar en distintos entornos: desde GPU con CUDA o TensorRT hasta CPU, WebGPU, WASM o NPU, con tamaños que van de 172 MB (q8) a 492 MB (int16). El autor reporta mediciones de velocidad, memoria y fidelidad frente al grafo float32 de referencia, lo que facilita la selección de la precisión adecuada según el hardware disponible. Con 29 descargas y 0 likes, es un repositorio de reciente creación (diciembre de 2026) y de alcance limitado dentro del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) destilado, exportado a ONNX |
| Parametros totales | no disponible (el modelo base distil-small.en ronda los 166 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q8xf16 (Youni Dynamic, ~9.0 bits de media con computo fp16) |
| Idiomas soportados | ingles (modelo `.en`); no se listan otros idiomas |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, `distil-whisper/distil-small.en`, es una destilación de Whisper small.en que conserva la arquitectura encoder-decoder transformer de Whisper pero con menos capas y menor coste de inferencia. La destilación se realiza sobre el modelo grande como profesor, manteniendo el comportamiento de transcripción en inglés con una fracción de los parámetros. La model card de esta exportación no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada.

La contribución técnica de esta publicación es la exportación a ONNX en cinco precisiones distintas, con pesos externos adyacentes a cada grafo. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. Se incluye una precisión propietaria denominada "Youni Dynamic" (`yd-q8xf16`) que combina una media de 9.0 bits con cómputo en float16. Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Transcripción de audio a texto en inglés (speech-to-text).
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Selección de precisión según el compromiso calidad/velocidad/memoria: fp16 y fp8 para GPU, q8 para CPU/WASM, int16 para NPU/CPU/WebNN.
- Procesamiento por lotes (el autor advierte que lotes mayores incrementan el uso de memoria).
- No se documentan capacidades de traducción, detección de idioma, tool calling, agentes ni modo de razonamiento; al ser un modelo `.en` destilado, su alcance es la transcripción en inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo q8 (172 MB) corre a 5.0x tiempo real en CPU, lo que permite transcribir grabaciones en portátiles sin GPU.
- Subtitulado y postproducción de vídeo en inglés: con fp16 en GPU a 64.5x tiempo real, se puede transcribir material largo en segundos y generar subtítulos automáticos.
- Integración en aplicaciones web del navegador: las variantes WASM/WebGPU permiten transcripción local en el cliente sin enviar audio a servidores, útil por privacidad.
- Despliegue en dispositivos edge o NPU: la variante int16 (492 MB) está pensada para NPU, WebNN y WASM, adecuada para asistentes de voz embebidos.
- Pipelines de análisis de llamadas o atención al cliente en inglés: transcripción por lotes de grabaciones para extraer texto y alimentar sistemas de búsqueda o resumen posteriores.
- Prototipado rápido con ONNX Runtime: al incluir todas las precisiones en un repositorio, un equipo puede comparar latencia y fidelidad en su propio hardware sin reexportar el modelo.
- Servicios de accesibilidad: generación de transcripciones en tiempo casi real para contenido en inglés en aplicaciones de escritorio o móviles.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (RTX 4070 Ti 12 GB e Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 333 MB | GPU, CPU, WebGPU, WASM | WER 8.33 % en fleurs-en | 64.5x tiempo real (GPU) | 1,195 MB |
| fp8 | 248 MB | TensorRT, CUDA | fidelidad a float32: 0.997 | 66.0x tiempo real | 1,062 MB |
| int16 | 492 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1.000 | no disponible | no disponible |
| q8 | 172 MB | CPU, WASM | WER 8.07 % en fleurs-en | 5.0x tiempo real | 666 MB |
| yd-q8xf16 | 294 MB | GPU, CPU, WASM | WER 8.33 % en fleurs-en | 61.9x tiempo real (GPU) | 1,019 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico); la memoria corresponde a carga ligera del proceso; el tamano es lo que carga un programa (decoder fusionado o su par dividido, no ambos). La velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16. Las celdas vacías no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM/RAM estimada: entre 666 MB (q8 en CPU) y 1,195 MB (fp16 en GPU) según la tabla del autor, en carga ligera.
- GPU recomendadas: el autor midió sobre NVIDIA RTX 4070 Ti (12 GB) con CUDA; fp8 requiere TensorRT o CUDA; fp16 funciona en GPU, CPU, WebGPU y WASM.
- Cabe en GPU de consumo: sí, con margen amplio; cualquier GPU con al menos 2 GB de VRAM puede ejecutar fp16, y fp8 requiere soporte de FP8/TensorRT.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para fp8, WebGPU/WASM/WebNN para entornos web y NPU.
- Latencia y throughput: 64.5x tiempo real en GPU (fp16), 61.9x en GPU (yd-q8xf16), 66.0x en TensorRT (fp8) y 5.0x en CPU (q8), según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-small.en-ONNX | no disponible (base distil-small.en) | no disponible | WER 8.33 % (fp16, fleurs-en); 64.5x tiempo real GPU | MIT | Hugging Face (ONNX) |
| distil-whisper/distil-small.en | no disponible en la informacion | no disponible | no disponible en la informacion | MIT | Hugging Face (modelo base) |
| Whisper small.en (original) | no disponible en la informacion | no disponible | no disponible en la informacion | MIT | OpenAI / Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas en la información proporcionada; la única referencia es el modelo base del que deriva esta exportación.

## Limitaciones y advertencias

- Solo soporta inglés: al ser un modelo `.en`, no transcribe ni traduce otros idiomas.
- Riesgo de errores de transcripción (WER ~8 % en fleurs-en con fp16 y q8), especialmente en audio con ruido, acentos marcados o vocabulario técnico.
- La variante fp8 solo funciona en TensorRT o CUDA con soporte FP8; no es portable a CPU ni a navegador.
- El uso de memoria crece con lotes mayores y con el pool de memoria por defecto de ONNX Runtime.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la fidelidad reportada sin el original.
- Repositorio con muy poca tracción (29 descargas, 0 likes) y creado recientemente; conviene validar la calidad en el caso de uso concreto antes de llevarlo a producción.
- Licencia MIT heredada del modelo base: permite uso comercial, pero se recomienda revisar las condiciones del modelo `distil-whisper/distil-small.en` original.
- No se documentan sesgos específicos ni datos de entrenamiento; al derivar de Whisper, hereda los sesgos conocidos de ese modelo en cuanto a acentos y dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-small.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
