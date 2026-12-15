# Younicorn/Nemotron-3-Diarization-ONNX

## Resumen

Nemotron-3-Diarization-ONNX es una conversión a formato ONNX del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes (identificación de quién habla en cada momento de un audio) desarrollado originalmente por NVIDIA. El repositorio lo mantiene el usuario Younicorn y publica los grafos ONNX en múltiples precisiones (fp16, int16, int8, q4f16, q8 y q8f16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo base es propiedad de NVIDIA y la conversión no introduce cambios algorítmicos: se limita a exportar y cuantizar los grafos para su despliegue en distintos entornos (GPU con CUDA, CPU, WebGPU, WASM, NPU, WebNN o TensorRT). La relevancia de esta versión radica en que reduce el tamaño de los artefactos a entre 58 MB y 199 MB según la precisión, con una fidelidad respecto al grafo float32 de referencia entre 0,931 y 1,000, lo que facilita la integración en aplicaciones de transcripción y análisis de reuniones sin depender de PyTorch.

El repositorio ocupa 0,7 GB y no incluye los grafos float32 de referencia, que no se publican. La licencia es openmdw-1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX derivado de nvidia/Nemotron-3-Diarization) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (licencia "other" con license_name openmdw-1.1) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 199 MB | GPU, CPU, WebGPU, WASM | 1,000 | 84,7 runs/s (GPU) | 409 MB |
| int16 | 105 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| int8 | 105 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,998 | 22,6 runs/s | 131 MB |
| q4f16 | 58 MB | GPU, CPU, WebGPU, WASM | 0,931 | 75,8 runs/s (GPU) | 277 MB |
| q8 | 101 MB | CPU, WASM | 0,991 | 21,8 runs/s | 120 MB |
| q8f16 | 107 MB | GPU, CPU, WASM | 1,000 | 74,2 runs/s (GPU) | 323 MB |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base: solo indica que se trata de grafos ONNX exportados desde nvidia/Nemotron-3-Diarization, con pesos externos almacenados junto a cada archivo `.onnx`. No se proporcionan datos sobre el tipo de red (transformer, SSM, híbrida u otra), el número de parámetros, el volumen de datos de entrenamiento ni si hubo etapas de ajuste fino o alineación.

La innovación técnica destacable de este repositorio es la publicación sistemática de varias precisiones cuantizadas con métricas de fidelidad frente al grafo float32 de referencia (similitud coseno sobre entradas reales), junto con requisitos de memoria y velocidad medidos en hardware concreto. Las variantes que perdían calidad o no aportaban ventaja fueron eliminadas y no se listan. Los grafos float32 no se publican.

## Capacidades

- Diarización de hablantes: identificación de qué hablante interviene en cada segmento de un audio.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT según la precisión elegida.
- Despliegue en GPU con CUDA (precisiones fp16, q4f16, q8f16) y en CPU (int8, q8, int16, fp16).
- Cuantización configurable con distintos compromisos entre tamaño, velocidad y fidelidad.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento, dado que el modelo es específicamente de diarización de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablantes: el modelo asigna cada segmento de audio a un hablante, lo que permite generar actas o transcripciones diferenciadas por participante en herramientas de videoconferencia.
- Análisis de llamadas de atención al cliente: al separar agente y cliente en grabaciones, se pueden calcular métricas como tiempos de habla, interrupciones o silencios por rol.
- Subtitulado y postproducción de audio: la diarización permite etiquetar entrevistas, pódcasts o debates antes de aplicar correcciones o edición por voz.
- Sistemas de búsqueda sobre archivos de audio: al asociar segmentos a hablantes, se habilita la búsqueda por persona dentro de un archivo histórico de grabaciones.
- Despliegue en navegador o dispositivos sin GPU: las precisiones q8, int8 y fp16 con WASM o WebGPU permiten ejecutar la diarización en clientes ligeros o en el propio navegador.
- Integración en pipelines de datos con ONNX Runtime: al cargar los grafos directamente desde Python, C++ o C#, se puede encadenar la diarización con modelos de reconocimiento automático del habla en un mismo proceso.
- Procesamiento en NPU o TensorRT: la precisión int8 está orientada a aceleradores especializados y a TensorRT, útil en entornos de borde con requisitos de latencia estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de diarización (por ejemplo, tasas de error de diarización) en la información disponible. El autor solo publica métricas de fidelidad frente al grafo float32 y de rendimiento de ejecución:

| Precision | Fidelidad (similitud coseno) | Velocidad | Memoria |
|---|---|---|---|
| fp16 | 1,000 | 84,7 runs/s (GPU) | 409 MB |
| int16 | 0,999 | no disponible | no disponible |
| int8 | 0,998 | 22,6 runs/s | 131 MB |
| q4f16 | 0,931 | 75,8 runs/s (GPU) | 277 MB |
| q8 | 0,991 | 21,8 runs/s | 120 MB |
| q8f16 | 1,000 | 74,2 runs/s (GPU) | 323 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM/memoria estimada: entre 120 MB (q8) y 409 MB (fp16) en carga ligera según las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió con una RTX 4070 Ti de 12 GB; por el tamaño de los artefactos, cualquier GPU con CUDA y al menos 1 GB de VRAM libre debería poder ejecutar las precisiones para GPU (fp16, q4f16, q8f16).
- Cabe en GPU de consumo: sí, con amplio margen, dado que el mayor artefacto pesa 199 MB y la memoria medida no supera 409 MB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Latencia y throughput: 84,7 runs/s en GPU con fp16, 75,8 runs/s con q4f16, 74,2 runs/s con q8f16, 22,6 runs/s con int8 y 21,8 runs/s con q8 (medidos en el hardware indicado).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo base nvidia/Nemotron-3-Diarization es el origen de esta conversión, pero no se han incluido sus especificaciones ni las de alternativas de diarización en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de error de diarización ni comportamiento en condiciones acústicas adversas.
- No se publican los grafos float32 de referencia, por lo que no es posible reproducir la comparación de fidelidad desde este repositorio.
- La precisión q4f16 reduce la fidelidad a 0,931, un descenso notable frente al resto de precisiones; conviene evaluarla en el caso de uso concreto antes de adoptarla.
- La licencia openmdw-1.1 es la del modelo base de NVIDIA; deben revisarse sus términos para uso comercial, ya que la model card solo enlaza a la licencia del modelo original.
- No se indican idiomas soportados ni longitud de contexto, datos relevantes si se va a procesar audio en varios idiomas o segmentos muy largos.
- El repositorio tiene muy pocas descargas (34) y ningún "like", por lo que no hay evidencia comunitaria de uso en producción.
- El autor advierte que las mediciones de memoria corresponden a carga ligera y que un lote mayor o la configuración por defecto de ONNX Runtime consumen más recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Nemotron-3-Diarization-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia (enlace indicado en la model card): https://huggingface.co/nvidia/Nemotron-3-Diarization
