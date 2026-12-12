# Younicorn/Nemotron-3-Diarization-ONNX

## Resumen

Nemotron-3-Diarization-ONNX es una conversión a formato ONNX del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes (identificación de "quién habla y cuándo" en un audio) desarrollado originalmente por NVIDIA. Esta versión, publicada por el usuario Younicorn, no introduce cambios en la arquitectura ni en los pesos más allá de la cuantización: su valor está en empaquetar todas las precisiones del modelo en un único repositorio con grafos ONNX listos para cargar desde cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, TensorRT, NPU).

El repositorio incluye seis variantes de precisión (fp16, int16, int8, q4f16, q8 y q8f16) con pesos externos en ficheros `.onnx_data`. Los grafos en float32, que sirven de referencia para medir la fidelidad de las variantes cuantizadas, no se publican. El modelo base es un sistema especializado en diarización, no un modelo generativo de lenguaje, por lo que sus capacidades se limitan al procesamiento de audio y a la segmentación por hablante.

La relevancia de esta ficha radica en que ofrece una vía de despliegue en producción del modelo de NVIDIA sin dependencia del stack de PyTorch, con opciones que van desde GPU de consumo (RTX 4070 Ti, 12 GB) hasta CPU y NPU, y con ficheros que oscilan entre 58 MB (q4f16) y 199 MB (fp16). La licencia openmdw-1.1 se hereda del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de diarización de hablantes; la model card no detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, int16 (A16W8), int8 (W8A8 estático), q4f16, q8 (int8 dinámico), q8f16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (heredada de nvidia/Nemotron-3-Diarization) |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Se trata de un sistema de diarización de hablantes, una tarea de audio que consiste en segmentar una grabación en intervalos atribuidos a distintos interlocutores. El autor de la conversión no aporta información sobre el número de tokens, la composición del dataset ni si hubo etapas de RLHF o ajuste fino; esos datos corresponderían a la model card de nvidia/Nemotron-3-Diarization, que no se ha proporcionado.

La innovación técnica de este repositorio es la exportación a ONNX con múltiples precisiones y la medición de fidelidad respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales. Las variantes que perdían calidad fueron descartadas y no se listan. Las precisiones int16, int8, q8 y q8f16 están pensadas para NPU, TensorRT, CPU y wasm respectivamente, mientras que fp16 y q4f16 cubren GPU y WebGPU.

## Capacidades

- Diarización de hablantes: identificación de quién habla en cada segmento de un audio.
- Procesamiento de audio en formato ONNX, ejecutable desde Python, C++, C#, transformers.js y otros runtimes compatibles.
- Ejecución en GPU (fp16, q4f16), WebGPU (fp16, q4f16), NPU (int16, int8), TensorRT (int8), CPU (int8, q8) y wasm (q8f16).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo especializado en audio.
- No se documentan capacidades multilingües ni modo thinking.

## Casos de uso

- Transcripción con etiquetado de hablante: combinar la salida de diarización con un sistema ASR para producir transcripciones tipo "Hablante 1: ...", útil en actas de reuniones y entrevistas.
- Análisis de reuniones y llamadas: segmentar automáticamente intervenciones para medir tiempos de habla por participante o generar resúmenes por interlocutor.
- Subtitulado de contenido audiovisual: identificar cambios de hablante en podcasts, entrevistas o vídeos para mejorar la legibilidad de los subtítulos.
- Investigación en ciencias sociales: procesar corpus de entrevistas y contar turnos de palabra de forma automatizada.
- Atención al cliente (analítica): separar las voces de agente y cliente en grabaciones de call center para auditoría de calidad y cumplimiento.
- Despliegue en edge o web: gracias a las variantes q4f16 (58 MB) y q8f16 (107 MB), puede ejecutarse en navegador con WebGPU o wasm sin backend de servidor.
- Integración en pipelines ONNX Runtime existentes: al ser grafos ONNX estándar, se insertan en aplicaciones C++, C# o Python que ya usen ONNX Runtime sin añadir PyTorch.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de la tarea (WER, MASE u otras) para este repositorio. Solo se aporta la fidelidad de cada precisión respecto al grafo float32, medida como similitud coseno sobre entradas reales:

| Precisión | Tamaño | Fidelidad a float32 | Ejecuta en |
|---|---|---|---|
| fp16 | 199 MB | 1.000 | GPU, WebGPU |
| int16 | 105 MB | 0.999 | NPU |
| int8 | 105 MB | 0.998 | NPU, TensorRT, CPU |
| q4f16 | 58 MB | 0.931 | GPU, WebGPU |
| q8 | 101 MB | 0.991 | CPU |
| q8f16 | 107 MB | 1.000 | GPU, wasm |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. La model card indica que la velocidad y el uso de VRAM se darían solo donde se midieron en las condiciones propias de cada precisión, pero las columnas correspondientes aparecen vacías en la información disponible. No se han publicado resultados de benchmarks de la tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el mayor fichero es fp16 con 199 MB, por lo que el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia de medición; cualquier GPU con soporte CUDA y ONNX Runtime sirve para fp16 y q4f16.
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual, incluidas las de gama baja, dado el tamaño de los grafos (58-199 MB).
- CPU: variantes int8 y q8 (101-105 MB) para ejecución sin GPU.
- NPU: variantes int16 e int8.
- Navegador: fp16 y q4f16 con WebGPU; q8f16 con wasm.
- TensorRT: variante int8.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, wasm, NPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa fiable con alternativas de diarización (por ejemplo, pyannote o NeMo). La información proporcionada no incluye parámetros, contexto ni métricas de tarea de este modelo ni de sus competidores.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nemotron-3-Diarization-ONNX | no disponible | no disponible | openmdw-1.1 | ONNX |
| Alternativas de diarización | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de audio, puede presentar sesgos de rendimiento según acento, género, edad o calidad de la grabación, pero no se aportan datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede haber errores de atribución de hablante en solapamientos de voz o audio ruidoso; no se documenta la tasa de error.
- No se especifican idiomas soportados ni limitaciones de contexto o duración de audio.
- La licencia openmdw-1.1 se hereda del modelo base; conviene revisar sus términos en el enlace de la licencia antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es una conversión de terceros no oficial, sin validación comunitaria conocida.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad.
- No se aportan datos de latencia ni de throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Nemotron-3-Diarization-ONNX
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia (referenciada en la model card): https://huggingface.co/nvidia/Nemotron-3-Diarization
