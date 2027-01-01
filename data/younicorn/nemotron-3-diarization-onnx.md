# Younicorn/Nemotron-3-Diarization-ONNX

## Resumen

Nemotron-3-Diarization-ONNX es una conversion a formato ONNX del modelo de diarizacion de hablantes nvidia/Nemotron-3-Diarization, publicada por el usuario Younicorn. El modelo realiza clasificacion de fotogramas de audio (audio-frame-classification) para tareas de speaker diarization, speaker tagging y deteccion de actividad de voz (VAD), sobre una arquitectura de tipo streaming Sortformer. La relevancia de esta version radica en que empaqueta todas las precisiones cuantizadas en un unico repositorio de 0,7 GB y permite ejecutar el modelo directamente con cualquier runtime de ONNX (Python, C++, C#, transformers.js), incluyendo navegador via WebGPU y WASM.

El repositorio incluye seis precisiones distintas (fp16, q8f16, int16, int8, q8 y q4f16), cada una con su grafo `onnx/{component}_{precision}.onnx` y pesos externos `*.onnx_data`. Las mediciones del autor se hicieron sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, documentando tamano, fidelidad respecto a float32, velocidad y memoria. Se trata de un modelo especializado en audio, no de un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (clasificacion de fotogramas de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, int16, int8, q8, q4f16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (heredada de nvidia/Nemotron-3-Diarization) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-3-Diarization emplea una arquitectura Streaming Sortformer orientada a clasificacion de fotogramas de audio, con las etiquetas speaker-diarization, speaker-tagging y voice-activity-detection. Esta version ONNX no modifica la arquitectura: exporta los grafos del modelo original en diversas precisiones, incluyendo cuantizaciones de 8 bits (estaticas y dinamicas) y de 4 bits con computo en float16. Los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones, pero no se publican en el repositorio.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio diseno streaming del Sortformer base.

## Capacidades

- Diarizacion de hablantes (speaker diarization) sobre audio, identificando quien habla en cada segmento.
- Speaker tagging, es decir, etiquetado de hablantes concretos sobre fotogramas de audio.
- Deteccion de actividad de voz (voice-activity-detection), pipeline declarado en el repositorio.
- Clasificacion de fotogramas de audio mediante el pipeline audio-frame-classification.
- Ejecucion en navegador via ONNX Runtime Web con WebGPU (onnxruntime-web 1.30 o superior) y WASM.
- Ejecucion en CPU, GPU con CUDA, NPU y WebNN segun la precision elegida.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones con separacion de hablantes: el modelo etiqueta los fotogramas de audio por hablante y se combina con un ASR para producir transcripciones con atribucion de turno; su ejecucion en CPU o GPU con precisiones int8 o q8 lo hace adecuado para procesar grabaciones sin requisitos elevados de hardware.
- Atencion al cliente con analitica de llamadas: permite segmentar llamadas grabadas por agente y cliente para medir tiempos de habla, silencios y solapamientos, usando int8 (22,6 runs/s en CPU, 131 MB de memoria) en servidores sin GPU.
- Deteccion de voz para pipelines de activacion (VAD) en aplicaciones de voz: el modelo puede actuar como filtro previo a un sistema de reconocimiento de voz, descartando segmentos sin habla mediante la etiqueta voice-activity-detection.
- Diarizacion en navegador sin backend: con onnxruntime-web 1.30+ y WebGPU se puede ejecutar la precision q8f16 (107 MB, 74,2 runs/s en GPU) o fp16 (199 MB, 84,7 runs/s en GPU) para tareas de etiquetado de hablantes en cliente, evitando enviar audio a un servidor.
- Dispositivos con NPU: la precision int16 (105 MB, fidelidad 0,999 respecto a float32) esta pensada para NPU (A16W8) y WebNN/WASM, adecuada para diarizacion embebida con bajo consumo.
- Analisis forense o de compliance de grabaciones: la precision fp16 mantiene fidelidad 1,000 respecto a float32 y permite segmentar conversaciones con maxima fidelidad cuando se necesita trazabilidad, usando CUDA o WebGPU.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar con pesos externos, se pueden cargar directamente desde C# o C++ con ONNX Runtime sin dependencias de Python, util en entornos de produccion empresariales.

## Benchmarks y rendimiento

El autor publica mediciones de tamano, fidelidad (similitud coseno frente a float32 en entradas reales), velocidad y memoria sobre RTX 4070 Ti (12 GB) e i7-8700K con ONNX Runtime 1.29. No se publican resultados de benchmarks academicos (DER, MMLU, etc.).

| Precision | Tamano | Plataformas | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 199 MB | GPU, CPU, WebGPU, WASM | 1,000 | 84,7 runs/s (GPU) | 409 MB |
| q8f16 | 107 MB | GPU, CPU, WebGPU, WASM | 1,000 | 74,2 runs/s (GPU) | 323 MB |
| int16 | 105 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| int8 | 105 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,998 | 22,6 runs/s (CPU) | 131 MB |
| q8 | 101 MB | CPU, WASM | 0,991 | 21,8 runs/s | 120 MB |
| q4f16 | 58 MB | GPU, CPU, WebGPU, WASM | 0,931 | 75,8 runs/s (GPU) | 277 MB |

Un "run" se define como una llamada de todos los componentes del modelo sobre entradas grabadas. La memoria indicada corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Requisitos de hardware

- VRAM/RAM: entre 58 MB (q4f16) y 199 MB (fp16) de pesos; la memoria total del proceso medida va de 120 MB (q8) a 409 MB (fp16).
- La precision q4f16 (58 MB) y q8 (101 MB) caben holgadamente en cualquier GPU de consumo, incluso integradas, y en CPU.
- En GPU dedicada se recomiendan las variantes GPU (fp16, q8f16, q4f16) con proveedor CUDA o WebGPU; se han medido 74-85 runs/s en una RTX 4070 Ti.
- En CPU (i7-8700K) se midieron 22,6 runs/s con int8 y 21,8 runs/s con q8.
- Precisiones para NPU y WebNN: int16 (A16W8) e int8 (W8A8).
- Navegador: WebGPU requiere onnxruntime-web 1.30 o superior (importacion `onnxruntime-web/webgpu`, `executionProviders: ["webgpu"]`); la importacion antigua no carga las capas de 8 bits de q8f16 y algunas grafos fp16 dan salidas incorrectas. WASM funciona desde ambas importaciones.
- Despliegue: cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, ONNX Runtime con CUDA, TensorRT, WebNN). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/Nemotron-3-Diarization-ONNX | Diarizacion ONNX cuantizada | 58-199 MB por precision (repo 0,7 GB) | openmdw-1.1 | Hugging Face, 105 descargas |
| nvidia/Nemotron-3-Diarization | Diarizacion (modelo base float32) | no disponible | openmdw-1.1 | Hugging Face (base de esta conversion) |
| Otras alternativas de diarizacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de diarizacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: al ser un clasificador de fotogramas de audio, puede asignar etiquetas erroneas de hablante o de voz en audio ruidoso; no se publican metricas DER ni tasas de error.
- Idiomas: no se especifican idiomas soportados; el rendimiento puede variar segun el idioma y la calidad del audio.
- Cuantizacion: q4f16 reduce la fidelidad a 0,931 respecto a float32, con posible degradacion en tareas sensibles; para maxima fidelidad usar fp16 o q8f16 (1,000).
- Compatibilidad web: con la importacion antigua de onnxruntime-web, q8f16 no carga y algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30+ con el proveedor WebGPU propio.
- Licencia: openmdw-1.1, heredada del modelo base; revise los terminos de uso comercial en el enlace oficial de la licencia antes de implantar en produccion.
- Grafos float32 de referencia no publicados: no es posible verificar la fidelidad mas alla de lo reportado por el autor.
- Repositorio con 105 descargas y 0 likes: proyecto personal de conversion, sin avales comunitarios ni pruebas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/Nemotron-3-Diarization-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia openmdw-1.1 (referencia del modelo base): https://huggingface.co/nvidia/Nemotron-3-Diarization
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
