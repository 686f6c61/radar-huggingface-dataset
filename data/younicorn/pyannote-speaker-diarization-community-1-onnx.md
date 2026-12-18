# Younicorn/pyannote-speaker-diarization-community-1-ONNX

## Resumen

`Younicorn/pyannote-speaker-diarization-community-1-ONNX` es una exportación a formato ONNX del pipeline de diarización de hablantes y detección de cambios de turno `pyannote/speaker-diarization-community-1`, publicado por el usuario Younicorn. El repositorio agrupa todos los grafos del pipeline original (detección de actividad de voz, segmentación y detección de cambios de hablante, y embeddings de hablante) en varias precisiones numéricas —`fp32`, `fp16`, `int16`, `int8` y `q8`— para poder ejecutarlos con ONNX Runtime en Python, C++, C#, en el navegador (WebGPU y WASM) o en NPU.

El objetivo no es un modelo nuevo, sino hacer portable y ligero el pipeline original: el grafo de referencia en `fp32` ocupa 32 MB y la variante `int8` solo 6 MB, con una fidelidad de coseno de 0,945 respecto a `fp32`. El repositorio completo pesa 0,2 GB. Es relevante ahora porque permite desplegar diarización de hablantes (identificar "quién habla y cuándo") en entornos sin GPU dedicada, en el navegador o en dispositivos de borde, sin depender del ecosistema Python de `pyannote-audio`.

No es un modelo de lenguaje: no genera texto ni mantiene conversaciones. Es un conjunto de modelos de audio que segmenta grabaciones en intervalos etiquetados por hablante, y su etiqueta de pipeline "automatic-speech-recognition" refleja la clasificación de Hugging Face, no capacidades de ASR propiamente dichas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion de hablantes de pyannote-audio (VAD, segmentacion/deteccion de cambio de hablante y embeddings de hablante) exportado a grafos ONNX |
| Parametros totales | no disponible (el repositorio publica tamanos por grafo, no recuento de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; opera sobre ventanas de audio, no sobre tokens) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8) y q8 dinamico |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 0,2 GB |
| Tamano por grafo | fp32: 32 MB; fp16: 16 MB; int16: 13 MB; int8: 6 MB; q8: 8 MB |
| Libreria | onnx |
| Descargas / likes | 148 / 0 |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo base, `pyannote/speaker-diarization-community-1`, es un pipeline de diarización de hablantes de la familia pyannote-audio que combina detección de actividad de voz (VAD), segmentación en turnos con detección de cambio de hablante y un modelo de embeddings de hablante para agrupar segmentos en hablantes. Esta ficha no dispone de datos sobre la arquitectura interna exacta de cada componente (capas, dimensión de embeddings, función de pérdida) ni sobre el conjunto de entrenamiento del modelo original, por lo que no se detallan.

La aportación del repositorio de Younicorn es la conversión a ONNX y la cuantización en varias precisiones, con mediciones de fidelidad y rendimiento sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se define como la similitud de coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico):

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 32 MB | GPU, CPU, WebGPU, WASM | referencia | 8,3 runs/s (GPU) | 413 MB |
| fp16 | 16 MB | GPU, CPU, WebGPU, WASM | 0,991 | 6,8 runs/s (GPU) | 363 MB |
| int16 | 13 MB | NPU, CPU, WebNN, WASM | 0,991 | no disponible | no disponible |
| int8 | 6 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,945 | 8,4 runs/s (CPU) | 90 MB |
| q8 | 8 MB | CPU, WASM | 0,977 | 0,6 runs/s | 121 MB |

Un "run" corresponde a una llamada de todos los componentes del pipeline sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; los lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. No existe variante `embedding_model` en `int8`: en ese caso debe usarse la de `fp16`. Las variantes que perdían calidad o no aportaban mejora fueron eliminadas.

## Capacidades

- Diarización de hablantes: segmenta una grabación en intervalos etiquetados por hablante.
- Detección de actividad de voz (VAD): identifica tramos con voz frente a silencio o ruido.
- Detección de cambio de hablante: delimita los turnos de cada participante.
- Extracción de embeddings de hablante para agrupar segmentos del mismo locutor.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Aceleración en GPU con CUDA, en NPU, en TensorRT y en WebGPU; ejecución en CPU y WASM.
- En navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o posterior; la importación `onnxruntime-web/webgpu` es la que ofrece el proveedor WebGPU actual (la importación simple `onnxruntime-web` conserva el proveedor antiguo, con el que algunos grafos `fp16` dan salidas incorrectas).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio generativo: es un pipeline de análisis de audio.

## Casos de uso

- Transcripción con separación de interlocutores: se ejecuta el pipeline sobre la grabación para obtener intervalos por hablante y se combinan con la salida de un ASR (por ejemplo, Whisper) para producir transcripciones etiquetadas como "Hablante 1: ...". La variante `int8` (6 MB, 8,4 runs/s en CPU) permite hacerlo en servidores sin GPU.
- Actas automáticas de reuniones: el pipeline identifica cuántos participantes hay y cuándo interviene cada uno, lo que permite generar resúmenes y atribuir frases en herramientas de notas de reunión.
- Análisis de llamadas de atención al cliente: separar agente y cliente en grabaciones de call center para medir tiempos de habla, solapamientos e interrupciones, con el grafo `fp16` (fidelidad 0,991) como compromiso entre calidad y memoria (363 MB).
- Diarización en el navegador: con onnxruntime-web 1.30 y el proveedor WebGPU, o con WASM, se puede procesar audio localmente en una aplicación web sin enviar la grabación a un servidor, usando los grafos `fp16` o `int8`.
- Investigación en ciencias sociales y periodismo: segmentar entrevistas y grupos focales para cuantificar la participación de cada interlocutor antes de la transcripción manual.
- Sistemas de borde y dispositivos con NPU: la variante `int16` (13 MB, fidelidad 0,991) está pensada para NPU, WebNN y WASM, lo que facilita integrar la diarización en cámaras, grabadoras o dispositivos empotrados.
- Preprocesado para pipelines de ASR y traducción: dividir audio largo en turnos por hablante antes de pasarlo a un modelo de reconocimiento de voz, mejorando la atribución y facilitando el procesamiento por segmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (DER, tasa de error de diarización) en la información disponible. El autor solo publica métricas de fidelidad frente al grafo `fp32` y de rendimiento en ONNX Runtime, recogidas en la tabla de la sección de arquitectura:

| Metrica | fp32 | fp16 | int16 | int8 | q8 |
|---|---|---|---|---|---|
| Fidelidad (coseno vs fp32) | 1,000 | 0,991 | 0,991 | 0,945 | 0,977 |
| Velocidad | 8,3 runs/s (GPU) | 6,8 runs/s (GPU) | no disponible | 8,4 runs/s (CPU) | 0,6 runs/s |
| Memoria del proceso | 413 MB | 363 MB | no disponible | 90 MB | 121 MB |

Las mediciones se hicieron con una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones destinadas a ella.

## Requisitos de hardware

- VRAM: no se publica consumo de VRAM; la memoria del proceso medida va de 90 MB (`int8` en CPU) a 413 MB (`fp32` en GPU).
- GPU recomendadas: el autor midió con una RTX 4070 Ti (12 GB); por el tamaño de los grafos (6-32 MB), cualquier GPU con CUDA debería ser suficiente, aunque no hay datos de otras GPU.
- CPU: el pipeline funciona en CPU; `int8` alcanza 8,4 runs/s y `q8` 0,6 runs/s en un Intel i7-8700K. Cabe en cualquier equipo de consumo.
- NPU y WebNN: soportadas por la variante `int16`; TensorRT por `int8`.
- Navegador: WebGPU y WASM con onnxruntime-web 1.30 o posterior.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un pipeline de audio).
- Latencia y throughput: 8,3 runs/s en GPU (`fp32`) y 8,4 runs/s en CPU (`int8`); un run es una llamada de todos los componentes sobre entradas grabadas. No hay datos de latencia por segundo de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/pyannote-speaker-diarization-community-1-ONNX | Pipeline de diarizacion en ONNX (5 precisiones) | 6-32 MB por grafo; repo 0,2 GB | no aplica (audio) | cc-by-4.0 | Hugging Face, 148 descargas |
| pyannote/speaker-diarization-community-1 | Pipeline original de diarizacion (pyannote-audio) | no disponible | no aplica (audio) | cc-by-4.0 | Hugging Face (modelo base) |
| pyannote/speaker-diarization-3.1 | Pipeline de diarizacion de la generacion anterior | no disponible | no aplica (audio) | no disponible en esta informacion | Hugging Face |

La ventaja diferencial de la version ONNX es la portabilidad (navegador, C++, C#, NPU) y el tamano reducido de los grafos cuantizados; el modelo base conserva la referencia de calidad y la licencia cc-by-4.0. No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- La fidelidad de `int8` es 0,945 y la de `q8` es 0,977 respecto a `fp32`; para aplicaciones sensibles a la precision conviene usar `fp16` o `int16` (0,991) o el propio `fp32`.
- No existe variante `embedding_model` en `int8`; hay que usar la de `fp16` en su lugar.
- En navegador, algunos grafos `fp16` dan salidas incorrectas con el proveedor WebGPU antiguo de la importacion simple `onnxruntime-web`; es necesario onnxruntime-web 1.30 o posterior con `onnxruntime-web/webgpu`.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se publican datos de sesgos, idiomas soportados ni evaluaciones de calidad de diarizacion (DER) en la informacion disponible.
- La licencia cc-by-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales, pero conviene verificar las condiciones del modelo base `pyannote/speaker-diarization-community-1`.
- El repositorio tiene muy poca traccion (148 descargas, 0 likes) y fue creado en diciembre de 2026; no hay historial de mantenimiento.
- El pipeline esta etiquetado como "automatic-speech-recognition" en Hugging Face, lo que puede llevar a confusion: no realiza reconocimiento de voz, solo diarizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/pyannote-speaker-diarization-community-1-ONNX
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- Perfil del autor: https://huggingface.co/Younicorn
