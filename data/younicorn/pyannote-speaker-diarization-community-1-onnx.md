# Younicorn/pyannote-speaker-diarization-community-1-ONNX

## Resumen

Repositorio de grafos ONNX derivado de `pyannote/speaker-diarization-community-1`, el pipeline de diarizacion de hablantes (segmentacion de quien habla y cuando) en audio de pyannote. Lo publica el usuario Younicorn como conversion comunitaria cuantizada del modelo original, con todas las precisiones del pipeline en un unico repositorio de 0,2 GB bajo la ruta `onnx/{componente}_{precision}.onnx`.

El valor pratico es la portabilidad: al ser grafos ONNX con pesos externos (`*.onnx_data`), cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU y WASM en navegador) puede cargarlos sin depender del stack de PyTorch ni de la libreria `pyannote-audio`. La precision de salida respecto al grafo float32 de referencia se mantiene en 0,991 de similitud coseno para fp16, int16 e int8, y 0,977 para q8.

Es relevante ahora porque permite integrar diarizacion en aplicaciones cliente y edge (navegador, NPU, TensorRT) con un consumo de memoria de entre 28 MB y 413 MB segun la precision, y porque la precision int8 mide 37,2 ejecuciones por segundo en CPU sobre un Intel i7-8700K. La licencia es cc-by-4.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de diarizacion de hablantes de pyannote exportado a ONNX; incluye componentes de segmentacion, VAD y deteccion de cambio de hablante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Variantes y metricas medidas por el autor (RTX 4070 Ti de 12 GB con CUDA y Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Fidelidad al fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 32 MB | GPU, CPU, WebGPU, WASM | referencia | 8,3 runs/s (GPU) | 413 MB |
| fp16 | 16 MB | GPU, CPU, WebGPU, WASM | 0,991 | 6,8 runs/s (GPU) | 363 MB |
| int16 | 13 MB | NPU, CPU, WebNN, WASM | 0,991 | no disponible | no disponible |
| int8 | 6 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,991 | 37,2 runs/s (CPU) | 28 MB |
| q8 | 8 MB | CPU, WASM | 0,977 | 0,6 runs/s | 121 MB |

## Arquitectura y entrenamiento

No hay informacion en el repositorio sobre la arquitectura interna, los datos de entrenamiento ni el procedimiento de entrenamiento del modelo base; el autor solo declara que se trata de una exportacion a ONNX de `pyannote/speaker-diarization-community-1`. El pipeline incluye componentes de segmentacion de hablante, deteccion de actividad de voz (VAD), deteccion de cambio de hablante y un `embedding_model` para caracterizar a cada hablante, segun las etiquetas y las notas del repositorio.

La innovacion relevante de este repositorio es la cuantizacion: variantes que perdian calidad o no aportaban mejora fueron eliminadas y no se listan. El grafo float32, referencia a partir de la cual se generan las demas precisiones, se publica tambien. La fidelidad declarada se mide como similitud coseno de las salidas frente al float32 con entradas reales.

## Capacidades

- Diarizacion de hablantes: identifica quien habla y cuando a partir de audio.
- Deteccion de actividad de voz (VAD).
- Deteccion de cambio de hablante (speaker-change detection).
- Segmentacion de audio en turnos de habla.
- Extraccion de embeddings de hablante mediante el componente `embedding_model` (disponible en fp32, fp16, int16 y q8; no en int8).
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de entrada de audio para pipelines de reconocimiento automatico del habla (pipeline declarado: `automatic-speech-recognition`).
- Capacidades multilingues, tool calling y agentes: no disponibles.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: el pipeline asigna turnos a cada participante antes de pasar el audio por un ASR, de modo que la transcripcion final queda etiquetada por hablante.
- Diarizacion en el navegador: con `onnxruntime-web` 1.30 o superior y el proveedor WebGPU (o WASM), se puede ejecutar `fp16` en cliente sin backend, util para procesar audio en local y evitar subir grabaciones a un servidor.
- Procesado de llamadas de atencion al cliente: la deteccion de cambio de hablante y el VAD permiten separar agente y cliente en grabaciones, lo que facilita el analisis de calidad y el calculo de tiempos de intervencion.
- Analisis forense y de medios: segmentar entrevistas, ruedas de prensa o grabaciones judiciales para saber cuantas personas hablan y en que intervalos.
- Despliegue en edge o NPU: las variantes `int16` y `int8` estan pensadas para NPU, WebNN y TensorRT, lo que permite integrar diarizacion en dispositivos con presupuesto de memoria reducido (28 MB en int8 a carga ligera).
- Servicio de alto rendimiento en CPU: la variante `int8` con 37,2 runs/s en i7-8700K sirve para procesar lotes de grabaciones en infraestructura sin GPU.
- Etiquetado de datasets de voz: generar anotaciones de hablante para corpus de audio antes de entrenar modelos de reconocimiento del habla o de separacion de fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (DER, MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica metricas de fidelidad frente al grafo float32 y de velocidad/memoria por precision, recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. La memoria del proceso a carga ligera va de 28 MB (int8) a 413 MB (fp32), segun el autor. Estas cifras corresponden a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti de 12 GB; para CUDA se usan `fp32` y `fp16`. Cabe en cualquier GPU consumer moderna con soporte CUDA, ya que el modelo base no requiere apenas VRAM.
- Cabe en consumer GPU: si, en cualquier GPU con CUDA; tambien en CPU y en navegador via WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior (WebGPU y WASM), TensorRT (variante int8), NPU y WebNN (int16 e int8).
- Latencia y throughput: 8,3 runs/s en GPU con fp32 (una ejecucion equivale a una llamada de todos los componentes sobre una entrada grabada); 37,2 runs/s en CPU con int8; 0,6 runs/s con q8; 6,8 runs/s en GPU con fp16.
- Nota de compatibilidad: la importacion `onnxruntime-web/webgpu` (1.30 o superior) con `executionProviders: ["webgpu"]` es necesaria para usar el proveedor WebGPU propio; la importacion `onnxruntime-web` clasica mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos `fp16`.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/pyannote-speaker-diarization-community-1-ONNX | ONNX | fp32, fp16, int16, int8, q8 | cc-by-4.0 | Hugging Face, 214 descargas |
| pyannote/speaker-diarization-community-1 | no disponible | no disponible | cc-by-4.0 | Hugging Face (modelo base) |
| Otras diarizaciones ONNX de pyannote | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de tamanos de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Fidelidad inferior en `q8` (0,977) que en `fp16`, `int16` e `int8` (0,991), y velocidad mucho menor en q8 (0,6 runs/s).
- La variante `int8` no incluye el `embedding_model`; el autor recomienda usar el `fp16` para ese componente.
- Las cifras de memoria son de carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen mas.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasa de error (DER) del pipeline en este repositorio.
- La cobertura del modelo base (casos con solapamiento de voz, ruido, cambio de hablante demasiado rapido) no se documenta en la informacion disponible.
- La licencia cc-by-4.0 obliga a atribuir la autoria de pyannote en usos derivados.
- No usar el proveedor WebGPU antiguo de `onnxruntime-web` con grafos `fp16`: puede producir salidas incorrectas.
- Los grafos usan pesos externos (`*.onnx_data`), por lo que hay que distribuir ambos ficheros juntos.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/pyannote-speaker-diarization-community-1-ONNX
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
