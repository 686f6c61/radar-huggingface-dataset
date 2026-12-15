# Younicorn/pyannote-speaker-diarization-community-1-ONNX

## Resumen

`Younicorn/pyannote-speaker-diarization-community-1-ONNX` es una conversion a ONNX del sistema de diarizacion de hablantes `pyannote/speaker-diarization-community-1`, publicada por el usuario Younicorn. El repositorio no contiene un modelo de lenguaje, sino los grafos ONNX de los distintos componentes del pipeline de diarizacion (segmentacion, embeddings y decodificador) en varias precisiones, con pesos externos en ficheros `*.onnx_data`. El objetivo es permitir la ejecucion del pipeline en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, NPU) sin depender del ecosistema PyTorch.

La relevancia practica esta en la portabilidad y el reducido tamano: el repositorio ocupa 0,2 GB y los grafos individuales van de 6 MB (`int8`) a 32 MB (`fp32`), lo que permite desplegar diarizacion de hablantes en entornos de borde, navegador o CPU sin GPU dedicada. La precision se documenta mediante similitud coseno frente al grafo `fp32` de referencia, con valores entre 0,945 (`int8`) y 0,991 (`fp16` e `int16`). La licencia es cc-by-4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pipeline de diarizacion de hablantes pyannote (componentes multiples convertidos a grafos ONNX); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de audio) |
| Tipos de cuantizacion | fp16, fp32, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico) |
| Idiomas soportados | no disponibles (independiente del idioma; opera sobre audio) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 16 MB | GPU, CPU, WebGPU, WASM | 0,991 | 6,8 runs/s (GPU) | 363 MB |
| fp32 | 32 MB | GPU, CPU, WebGPU, WASM | referencia | 8,3 runs/s (GPU) | 413 MB |
| int16 | 13 MB | NPU, CPU, WebNN, WASM | 0,991 | no medido | no medido |
| int8 | 6 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,945 | 8,4 runs/s | 90 MB |
| q8 | 8 MB | CPU, WASM | 0,977 | 0,6 runs/s | 121 MB |

## Arquitectura y entrenamiento

El repositorio es una conversion de formato, no un entrenamiento nuevo. Los grafos ONNX derivan de `pyannote/speaker-diarization-community-1`, un pipeline de diarizacion de hablantes compuesto por varios modulos (segmentacion de voz, extraccion de embeddings de hablante y decodificacion/clustering). Cada componente se exporta como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes en `*.onnx_data`.

No se documenta en la model card informacion sobre datos de entrenamiento, numero de tokens o horas de audio, composicion del dataset, ni tecnicas de ajuste como RLHF o DPO. Tampoco se detalla la innovacion tecnica del pipeline base mas alla de su condicion de modelo comunitario de pyannote. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas por el autor, y se publica tambien el grafo `fp32` como referencia. El autor advierte que la precision `int8` no incluye el componente `embedding_model`, por lo que en ese caso debe usarse el `fp16`.

## Capacidades

- Diarizacion de hablantes: identifica quien habla y cuando a lo largo de una grabacion de audio.
- Segmentacion de voz y extraccion de embeddings de hablante como componentes del pipeline.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU, TensorRT.
- Soporte de cuantizacion estatica y dinamica para despliegue en CPU y dispositivos de borde.
- No es un modelo generativo: no realiza generacion de texto, codigo, matematicas, vision ni tool calling.
- No dispone de modo de razonamiento ni capacidades de agentes.
- Independiente del idioma en la medida en que opera sobre caracteristicas acusticas, aunque la model card no declara idiomas soportados.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablantes: el pipeline asigna cada segmento de audio a un hablante, lo que permite generar actas o transcripciones atribuidas por participante en herramientas de reunion.
- Analisis de llamadas de atencion al cliente: separar las intervenciones de agente y cliente para medir tiempos de habla, turnos y adherencia a guiones en grabaciones de contact center.
- Investigacion cualitativa y entrevistas: diarizar entrevistas o grupos focales para segmentar automaticamente las intervenciones antes de la transcripcion manual o automatica.
- Despliegue en navegador o borde: gracias a las variantes `q8` (8 MB) y `int8` (6 MB) y al soporte WASM/WebGPU, puede ejecutarse en el cliente sin enviar audio a servidores, lo que reduce costes y mejora la privacidad.
- Procesado por lotes en CPU: la variante `int8` alcanza 8,4 runs/s con 90 MB de memoria, adecuada para diarizar archivos en servidores sin GPU.
- Integracion en pipelines C++/C#: al ser ONNX con pesos externos, se integra en aplicaciones de escritorio o sistemas embebidos que no usan Python.
- Sistemas de moderacion o cumplimiento: detectar numero de hablantes y participacion en grabaciones para auditoria o verificacion de consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la fidelidad (similitud coseno) de cada grafo respecto al `fp32`, recogida en la tabla de especificaciones, junto con velocidad y memoria medidas en RTX 4070 Ti e i7-8700K.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con GPU, la memoria del proceso es de 363 MB en `fp16` y 413 MB en `fp32` (medida en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas).
- GPU recomendadas: cualquier GPU con CUDA; el autor midio en una RTX 4070 Ti de 12 GB. No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con margen amplio, dado que el proceso ronda los 400 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU, TensorRT para `int8`.
- Latencia y throughput: `fp16` 6,8 runs/s (GPU), `fp32` 8,3 runs/s (GPU), `int8` 8,4 runs/s, `q8` 0,6 runs/s (CPU). No se midieron `int16` ni memoria de `int16`/`q8` en todas las condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/pyannote-speaker-diarization-community-1-ONNX | no disponible | no aplica | fidelidad 0,945-0,991 a fp32; 0,6-8,4 runs/s segun precision | cc-by-4.0 | ONNX en Hugging Face |
| pyannote/speaker-diarization-community-1 (base) | no disponible | no aplica | no disponible en la informacion | cc-by-4.0 | PyTorch en Hugging Face |
| Otras alternativas de diarizacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con otros sistemas de diarizacion.

## Limitaciones y advertencias

- La variante `int8` no incluye `embedding_model`; debe combinarse con el `fp16` para completar el pipeline.
- Las mediciones de velocidad y memoria se realizaron en una unica configuracion (RTX 4070 Ti e i7-8700K con ONNX Runtime 1.29) y en carga ligera; no son extrapolables a otros entornos.
- La model card no documenta sesgos, tasa de error de diarizacion (DER) ni comportamiento con audio ruidoso, solapamiento de hablantes o numero elevado de participantes.
- No se declaran idiomas soportados; el rendimiento por idioma o acento no esta documentado.
- Licencia cc-by-4.0: permite uso comercial con atribucion; es responsabilidad del usuario cumplir las condiciones de atribucion y las del modelo base.
- Al ser una conversion de terceros (usuario Younicorn), no procede del equipo de pyannote; conviene validar la equivalencia funcional frente al modelo base antes de usarlo en produccion.
- No es un modelo de lenguaje: no debe esperarse generacion de texto ni razonamiento; su salida son segmentos etiquetados por hablante.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/pyannote-speaker-diarization-community-1-ONNX
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
