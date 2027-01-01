# Younicorn/pyannote-speaker-diarization-community-1-ONNX

## Resumen
Repositorio de exportación a ONNX del pipeline `pyannote/speaker-diarization-community-1`, publicado por el usuario Younicorn. Incluye grafos ONNX de todos los componentes del pipeline de diarización de hablantes (detección de voz, cambio de hablante, modelo de embedding y decodificador combinado) en cinco precisiones: `fp32`, `fp16`, `int16`, `int8` y `q8`. El objetivo es permitir la ejecución del pipeline sin dependencias de PyTorch, directamente con ONNX Runtime en Python, C++, C#, WebGPU o WASM.

El pipeline original resuelve la segmentación de audio en turnos de habla anotados con etiquetas de hablante, una tarea previa y complementaria al reconocimiento automático del habla. Con un repositorio de 0,2 GB y pesos cuantizados de 6 a 32 MB por componente, el modelo está pensado para despliegues ligeros en CPU, en el navegador o en dispositivos con aceleración NPU. La precisión `int8` reduce el tamaño de 32 MB a 6 MB manteniendo una fidelidad de 0,991 (similitud coseno respecto al grafo `fp32`) y alcanza 37,2 ejecuciones por segundo en una CPU Intel i7-8700K.

El repositorio se actualizó el 31 de diciembre de 2026 y acumula 286 descargas. La licencia es CC-BY-4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline pyannote-audio (componentes de VAD, cambio de hablante, embedding y decodificador) exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (el pipeline es independiente del idioma del audio) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El repositorio no reentrena el modelo: exporta a ONNX los componentes de `pyannote/speaker-diarization-community-1`, un pipeline que combina detección de actividad de voz, detección de cambio de hablante, un modelo de embedding de hablante y un decodificador que agrupa los segmentos en hablantes. Cada componente se ofrece como grafo independiente en `onnx/{componente}_{precisión}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes.

La cuantización se validó con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA y una Intel i7-8700K. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. La precisión `int8` es estática (W8A8); `int16` usa activaciones int16 con pesos int8 (A16W8); `q8` es int8 dinámico. El componente `embedding_model` no está disponible en `int8`, por lo que debe tomarse la versión `fp16`. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO.

## Capacidades
- Diarización de hablantes: segmenta audio en turnos de habla etiquetados por hablante.
- Detección de actividad de voz (VAD).
- Detección de cambio de hablante.
- Generación de embeddings de hablante (salvo en la precisión `int8`, donde debe usarse `fp16`).
- Ejecución mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o posterior mediante WebGPU y WASM.
- Ejecución en NPU con las precisiones `int16` e `int8` (WebNN en el segundo caso).
- Salida de alta fidelidad respecto al grafo `fp32`: 0,991 para `fp16`, `int16` e `int8`; 0,992 para `q8`.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni multilingüismo explícito.

## Casos de uso
- Transcripción con etiquetas de hablante en reuniones: ejecutar el pipeline ONNX antes de un ASR para asignar cada segmento a un hablante y construir actas con intervenciones separadas.
- Atención al cliente en servidores sin GPU: la variante `int8` ocupa 6 MB y procesa 37,2 ejecuciones por segundo en una CPU i7-8700K, adecuada para diarizar llamadas grabadas en lotes.
- Diarización en el navegador: con onnxruntime-web 1.30 y el proveedor WebGPU se puede procesar audio localmente sin enviar grabaciones a un servidor, útil en aplicaciones de privacidad.
- Investigación en ciencias sociales: separar intervenciones de entrevistas o grupos focales en equipos de sobremesa con una RTX 4070 Ti (8,3 ejecuciones por segundo en `fp32`).
- Integración en pipelines C++ o C#: los grafos ONNX con pesos externos se cargan directamente en aplicaciones de escritorio sin dependencia de PyTorch.
- Despliegue en dispositivos con NPU: las precisiones `int16` e `int8` están orientadas a NPU y WebNN, lo que permite diarización en hardware de bajo consumo.
- Anonimización de grabaciones: etiquetar y separar voces antes de aplicar redacción o seudonimización en flujos de cumplimiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad y velocidad de las cuantizaciones respecto al grafo `fp32`:

| Precision | Tamano | Ejecucion | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 32 MB | GPU, CPU, WebGPU, WASM | referencia | 8,3 ejecuciones/s (GPU) | 413 MB |
| `fp16` | 16 MB | GPU, CPU, WebGPU, WASM | 0,991 | 6,8 ejecuciones/s (GPU) | 363 MB |
| `int16` | 13 MB | NPU, CPU, WebNN, WASM | 0,991 | no medido | no medido |
| `int8` | 6 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,991 | 37,2 ejecuciones/s (CPU) | 28 MB |
| `q8` | 8 MB | CPU, WASM | 0,992 | 3,6 ejecuciones/s | 108 MB |

Una ejecución corresponde a una llamada de todos los componentes del pipeline sobre entradas grabadas. Las mediciones se realizaron con ONNX Runtime 1.29 en una RTX 4070 Ti con CUDA y una Intel i7-8700K.

## Requisitos de hardware
- VRAM estimada: el grafo `fp32` consume 413 MB de memoria de proceso en carga ligera; `fp16`, 363 MB; `q8`, 108 MB; `int8`, 28 MB. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) como referencia de medición con CUDA; cualquier GPU con soporte CUDA válido para ONNX Runtime.
- Cabe en GPU de consumo: sí, con RTX 4070 Ti se midieron 8,3 ejecuciones/s en `fp32` y 6,8 en `fp16`. No se han publicado mediciones para GPUs de gama inferior.
- Ejecución en CPU: `int8` alcanza 37,2 ejecuciones/s y `q8` 3,6 ejecuciones/s en una Intel i7-8700K.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]` para WebGPU; WASM para navegador; TensorRT mediante la variante `int8`; WebNN para NPU con `int16` e `int8`.
- Latencia y throughput: los valores por segundo indicados corresponden a una ejecución completa del pipeline (todos los componentes) sobre entradas grabadas; no se detalla la duración de dichas entradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/pyannote-speaker-diarization-community-1-ONNX | no disponible | no disponible | cc-by-4.0 | ONNX (fp32, fp16, int16, int8, q8) | Hugging Face, 286 descargas |
| pyannote/speaker-diarization-community-1 | no disponible | no disponible | cc-by-4.0 | PyTorch (modelo base) | Hugging Face |
| Otras alternativas de diarización | no disponible | no disponible | no disponible | no disponible | no disponible |

El repositorio es una exportación del modelo base, por lo que comparte su licencia y sus capacidades, y añade la portabilidad a ONNX Runtime y el conjunto de cuantizaciones. No se dispone en la información proporcionada de resultados comparativos frente a otros pipelines de diarización.

## Limitaciones y advertencias
- La fidelidad de las cuantizaciones no es exacta: 0,991 en `fp16`, `int16` e `int8`, y 0,992 en `q8`, medidas como similitud coseno sobre entradas reales frente al grafo `fp32`.
- El componente `embedding_model` no existe en `int8`; debe combinarse con la variante `fp16`, lo que incrementa el tamaño total del despliegue.
- Con el import `onnxruntime-web` clásico, el proveedor WebGPU antiguo puede producir salidas erróneas en algunos grafos `fp16`; es necesario importar `onnxruntime-web/webgpu` con la versión 1.30 o posterior.
- El repositorio no documenta idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación: no aplica como tal al ser un pipeline de segmentación, pero los errores de asignación de hablante en audio solapado o con ruido no están cuantificados en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución; debe conservarse la atribución tanto al repositorio exportado como al modelo base `pyannote/speaker-diarization-community-1`.
- La memoria de proceso medida corresponde a carga ligera; en producción con lotes grandes o pools por defecto de ONNX Runtime el consumo será mayor.
- No se han publicado mediciones de rendimiento para `int16` ni comparativas de calidad de diarización (tasa de error de hablante) frente a otros sistemas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/pyannote-speaker-diarization-community-1-ONNX
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
