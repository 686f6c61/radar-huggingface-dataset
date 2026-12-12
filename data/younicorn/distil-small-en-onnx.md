# Younicorn/distil-small.en-ONNX

## Resumen

Distil-small.en-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) distil-whisper/distil-small.en, publicado por el usuario Younicorn. El modelo base es una version destilada de Whisper small.en de OpenAI, desarrollada por el equipo de Distil-Whisper, orientada a transcripcion de audio en ingles con un coste computacional reducido respecto al modelo original. Esta publicacion no entrena un modelo nuevo: empaqueta el modelo base en grafos ONNX con multiples precisiones numericas para su despliegue en distintos backends.

La relevancia de esta ficha reside en la portabilidad: el repositorio incluye cinco variantes de precision (fp16, fp8, int16, q8 y yd-q8xf16) en una unica ubicacion, con pesos externos en archivos `.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime puede cargarlas directamente. El repositorio ocupa 2,3 GB y la licencia es MIT, heredada del modelo base.

Se trata de un modelo especializado exclusivamente en transcripcion de voz en ingles, sin capacidades de generacion de texto, razonamiento o vision. Su interes practico esta en el despliegue de ASR en produccion con requisitos de latencia y memoria ajustados, no en tareas generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado), exportado a ONNX |
| Parametros totales | no disponible (modelo base: distil-whisper/distil-small.en) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; valor exacto no indicado en la informacion) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q8xf16 (Youni Dynamic, 9,0 bits de media) |
| Idiomas soportados | ingles (el sufijo `.en` del modelo base lo restringe a ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es distil-whisper/distil-small.en, una destilacion de Whisper small.en. La arquitectura es la de Whisper: un transformer encoder-decoder que procesa espectrogramas Mel del audio de entrada y genera tokens de transcripcion de forma autorregresiva, con tokens especiales para marcas de tiempo y deteccion de idioma. La destilacion reduce el numero de capas del decoder respecto al modelo original, lo que disminuye el coste de inferencia a costa de una ligera perdida de precision en la transcripcion.

Esta publicacion concreta no aporta entrenamiento nuevo: el autor exporta los pesos del modelo base a grafos ONNX en varias precisiones. Segun la model card, los grafos float32 son la referencia a partir de la cual se construyen las demas variantes y no se publican. Las variantes que perdian calidad fueron eliminadas y no se listan. No se detalla en la informacion disponible la composicion del dataset de destilacion ni si el modelo base uso RLHF u otras tecnicas de alineacion, ya que esos datos pertenecen al modelo original y no se reproducen aqui.

## Capacidades

- Transcripcion de audio a texto en ingles (reconocimiento automatico del habla).
- Generacion de marcas de tiempo (timestamps) en la transcripcion, segun el comportamiento estandar de la familia Whisper.
- Deteccion de silencio y segmentacion de audio larga mediante el pipeline habitual de Whisper.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y NPU.
- Soporte de precisiones mixtas para equilibrar calidad, velocidad y consumo de memoria.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada distinto de voz ni generacion de texto libre.
- Capacidad multilingue: no, el modelo esta restringido a ingles.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo convierte audio a texto con marcas de tiempo, adecuado para generar actas o subtitulos en pipelines internos donde el audio esta en ingles.
- Subtitulado automatico de video: la variante fp16 alcanza 49,8 veces el tiempo real en una RTX 4070 Ti, lo que permite procesar horas de video en minutos y generar subtitulos sincronizados.
- Despliegue en navegador con WebGPU o wasm: la variante yd-q8xf16 (567 MB) esta pensada para ejecutarse en GPU, CPU y wasm, permitiendo transcripcion local en el cliente sin enviar audio a un servidor.
- Asistentes de voz en dispositivos con NPU: la variante int16 (492 MB) esta orientada a aceleradores NPU, util para integrar ASR en hardware de bajo consumo.
- Servicios de transcripcion de bajo coste en CPU: la variante q8 (366 MB) funciona en CPU con un WER de 8,07 % en fleurs-en, apropiada para servidores sin GPU.
- Procesamiento por lotes de archivos de audio: el modelo puede integrarse en pipelines de datos para transcribir grandes volumenes de grabaciones en ingles con un coste de memoria reducido (784-936 MB de VRAM en las variantes medidas).
- Prototipado rapido con transformers.js: al estar en ONNX, se puede cargar en aplicaciones JavaScript sin infraestructura de Python.

## Benchmarks y rendimiento

Los datos de la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. La calidad se expresa como WER en fleurs-en (menor es mejor) o como fidelidad al grafo float32 (similitud coseno, 1 = identico).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 636 MB | GPU, WebGPU | transcripcion fleurs-en: WER 8,33 % | 49,8x tiempo real | 936 MB |
| fp8 | 248 MB | CUDA, TensorRT | fidelidad a float32 0,997 | no disponible | no disponible |
| int16 | 492 MB | NPU | fidelidad a float32 1,000 | no disponible | no disponible |
| q8 | 366 MB | CPU | transcripcion fleurs-en: WER 8,07 % | no disponible | no disponible |
| yd-q8xf16 | 567 MB | GPU, CPU, wasm | transcripcion fleurs-en: WER 8,33 % | 71,6x tiempo real | 784 MB |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque el modelo no realiza esas tareas. Los unicos datos de rendimiento son los de la tabla anterior.

## Requisitos de hardware

- VRAM estimada: 784 MB para yd-q8xf16 y 936 MB para fp16, medidos en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16 y fp8 (TensorRT para fp8); la RTX 4070 Ti es la referencia medida. No se detallan otras GPU en la informacion.
- Cabe en GPU de consumo: si, con margen amplio; las variantes medidas no superan 1 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm y NPU para int16. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 49,8x tiempo real en fp16 y 71,6x tiempo real en yd-q8xf16 sobre RTX 4070 Ti. No hay cifras de latencia absoluta ni de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-small.en-ONNX | no disponible | no disponible | WER 8,07-8,33 % en fleurs-en (segun precision) | MIT | ONNX en HF |
| distil-whisper/distil-small.en | no disponible | no disponible | no disponible en esta informacion | MIT | PyTorch en HF |
| Whisper small.en (OpenAI) | no disponible | no disponible | no disponible en esta informacion | MIT | PyTorch en HF |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre estas alternativas. La diferencia principal de esta publicacion frente al modelo base es el formato ONNX y la disponibilidad de varias precisiones cuantizadas en un mismo repositorio.

## Limitaciones y advertencias

- Solo transcribe ingles; el sufijo `.en` del modelo base descarta el resto de idiomas.
- Es un modelo de ASR, no un modelo de lenguaje: no responde preguntas, no razona ni genera texto libre.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados, jerga o nombres propios; el WER medido en fleurs-en es de aproximadamente 8 %.
- La destilacion respecto a Whisper small.en puede implicar perdida de precision en condiciones dificiles.
- Las cifras de velocidad y VRAM solo estan medidas para fp16 y yd-q8xf16 en una RTX 4070 Ti; para fp8 e int16 no hay datos de rendimiento publicados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026: no hay evidencia de uso en produccion ni validacion por terceros.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base distil-whisper/distil-small.en, tambien MIT segun la model card.
- No se publican los grafos float32 de referencia, lo que dificulta la reproducibilidad de las mediciones de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-small.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
