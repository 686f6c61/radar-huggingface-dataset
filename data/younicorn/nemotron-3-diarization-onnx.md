# Younicorn/Nemotron-3-Diarization-ONNX

## Resumen

Nemotron-3-Diarization-ONNX es la exportación a formato ONNX del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes y clasificación de tramas de audio basado en una arquitectura Streaming Sortformer. Lo publica el usuario Younicorn, no NVIDIA, y su aportación consiste en ofrecer todos los grafos ONNX en distintas precisiones (fp16, q8f16, int16, int8, q8 y q4f16) dentro de un único repositorio de 0,7 GB, con los pesos externos en ficheros `*.onnx_data`.

El modelo resuelve dos tareas relacionadas: la detección de actividad de voz (VAD) y el etiquetado de hablantes (speaker tagging) en flujos de audio, con capacidad de procesamiento en streaming gracias al componente Sortformer. Al estar en ONNX, puede ejecutarse desde cualquier runtime compatible (Python, C++, C#, transformers.js) y también en navegador mediante onnxruntime-web 1.30 o superior con WebGPU o WASM.

Su relevancia actual radica en la disponibilidad de variantes cuantizadas muy ligeras (desde 58 MB en q4f16) que permiten desplegar diarización en CPU, NPU o incluso en el navegador, manteniendo una fidelidad alta respecto al grafo float32 de referencia (coseno de 0,991 a 1,000 en casi todas las precisiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (clasificacion de tramas de audio para diarizacion y VAD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q4f16 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | openmdw-1.1 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-3-Diarization emplea una arquitectura Streaming Sortformer orientada a la clasificacion de tramas de audio, con etiquetas que indican `audio-frame-classification`, `speaker-diarization`, `streaming-sortformer`, `speaker-tagging` y `voice-activity-detection`. El pipeline declarado en Hugging Face es `voice-activity-detection`. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens de audio procesados ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO.

La aportacion concreta de esta ficha (el repositorio de Younicorn) es la exportacion a ONNX de todos los componentes del modelo en seis precisiones, con pesos externos separados. Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas, y los grafos float32 de referencia no se publican. La fidelidad se mide como similitud coseno frente a las salidas del grafo float32 sobre entradas reales.

## Capacidades

- Deteccion de actividad de voz (VAD) sobre flujos de audio.
- Diarizacion de hablantes: identificacion de quien habla en cada segmento.
- Etiquetado de hablantes (speaker tagging) en tiempo real o en streaming.
- Clasificacion de tramas de audio mediante el componente Streaming Sortformer.
- Ejecucion en multiples entornos: GPU (CUDA), CPU, NPU, WebGPU y WASM.
- Compatibilidad con cualquier programa ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en navegador con onnxruntime-web 1.30 o superior.
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling, al tratarse de un modelo de audio.

## Casos de uso

- Transcripcion de reuniones con separacion de interlocutores: el modelo etiqueta cada tramo de audio con el hablante correspondiente, lo que permite asociar cada frase transcrita a su interlocutor en actas y resumenes automaticos.
- Subtitulado y analisis de llamadas de atencion al cliente: al detectar turnos de habla y pausas, se puede medir tiempos de respuesta del agente, solapamientos y silencios en grabaciones de call center.
- Procesamiento en el navegador de grabaciones de voz: gracias a las variantes q8f16 y fp16 con WebGPU/WASM, una aplicacion web puede diarizar audio localmente sin enviar datos a servidores, util en entornos con requisitos de privacidad.
- Sistemas de videoconferencia con indicacion de hablante activo: el streaming Sortformer permite marcar en tiempo real que participante esta hablando, con latencia baja en GPU (hasta 84,7 ejecuciones por segundo en fp16).
- Indexacion y busqueda de archivos de audio: al etiquetar hablantes y segmentos de voz, se pueden construir indices que permitan buscar "quien dijo que" en grabaciones de podcasts, entrevistas o archivos historicos.
- Despliegue en dispositivos con recursos limitados: las variantes int8 (105 MB, 22,6 ejecuciones por segundo en CPU) y q8 (101 MB) permiten ejecutar diarizacion en equipos sin GPU o en NPU, con un consumo de memoria de 120-131 MB.
- Analisis forense o de compliance de grabaciones: la combinacion de VAD y etiquetado de hablantes facilita localizar intervenciones concretas y verificar la presencia de determinados hablantes en un audio.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se publican resultados de benchmarks academicos (MMLU, HumanEval, DER, etc.) en la informacion disponible.

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 199 MB | GPU, CPU, WebGPU, WASM | 1.000 | 84,7 runs/s (GPU) | 409 MB |
| q8f16 | 107 MB | GPU, CPU, WebGPU, WASM | 1.000 | 74,2 runs/s (GPU) | 323 MB |
| int16 | 105 MB | NPU, CPU, WebNN, WASM | 0.999 | no disponible | no disponible |
| int8 | 105 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.998 | 22,6 runs/s (CPU) | 131 MB |
| q8 | 101 MB | CPU, WASM | 0.991 | 21,8 runs/s | 120 MB |
| q4f16 | 58 MB | GPU, CPU, WebGPU, WASM | 0.931 | 75,8 runs/s (GPU) | 277 MB |

Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 120 MB (q8 en CPU) y 409 MB (fp16 en GPU) de memoria de proceso en carga ligera, segun la tabla de la model card.
- GPU recomendadas: la medicion de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA puede ejecutar las variantes fp16, q8f16 y q4f16. Las variantes int8 e int16 estan pensadas para NPU, TensorRT, CPU, WebNN y WASM.
- Cabe en GPU de consumo: si, la RTX 4070 Ti es una GPU de consumo y ejecuta fp16 a 84,7 runs/s con 409 MB. Las variantes cuantizadas caben en cualquier GPU moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30 o superior para navegador (WebGPU y WASM), TensorRT y WebNN para las variantes int8/int16, NPU para int8 e int16.
- Latencia y throughput estimados: 84,7 runs/s en GPU con fp16, 74,2 runs/s con q8f16, 75,8 runs/s con q4f16, y 22,6 runs/s en CPU con int8, 21,8 runs/s con q8. No se midieron velocidades para int16.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento, licencia y disponibilidad) para realizar una comparativa fiable. La model card no cita alternativas ni publica comparaciones frente a otros sistemas de diarizacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Diarization-ONNX | no disponible | no disponible | fidelidad 0,931-1,000 vs float32; 84,7 runs/s en GPU (fp16) | openmdw-1.1 | Hugging Face (Younicorn) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Se trata de un modelo de audio (diarizacion y VAD), no de un modelo de lenguaje: no genera texto, codigo ni razonamiento.
- No se documentan sesgos conocidos, pero al ser un modelo de audio entrenado por NVIDIA, puede heredar sesgos del dataset de entrenamiento no descritos en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, aunque el etiquetado de hablantes puede producir errores de asignacion en audios con solapamiento de voces, ruido o hablantes con timbres similares; no se cuantifica la tasa de error de diarizacion (DER) en la informacion disponible.
- Limitaciones de contexto o idioma: no se especifica la duracion maxima de audio procesable ni si el modelo es independiente del idioma; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: la licencia openmdw-1.1 es la del modelo base nvidia/Nemotron-3-Diarization; el uso comercial y las condiciones concretas deben consultarse en el enlace de licencia del modelo base, ya que no se detallan en esta ficha.
- En navegador, la implementacion WebGPU de onnxruntime-web 1.30 o superior es necesaria: la importacion antigua de onnxruntime-web no carga las capas de 8 bits (q8f16) y algunas variantes fp16 producen salidas incorrectas.
- La variante q4f16 reduce la fidelidad a 0,931, por lo que puede no ser adecuada en aplicaciones sensibles a la precision del etiquetado.
- El repositorio es una exportacion de terceros (Younicorn), no oficial de NVIDIA; conviene validar las salidas frente al modelo base antes de usarlo en produccion.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede comprobarse frente a las metricas declaradas por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Nemotron-3-Diarization-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia openmdw-1.1: https://huggingface.co/nvidia/Nemotron-3-Diarization
