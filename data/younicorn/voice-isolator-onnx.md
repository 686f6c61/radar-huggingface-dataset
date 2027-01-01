# Younicorn/voice-isolator-ONNX

## Resumen

`Younicorn/voice-isolator-ONNX` es una conversión a formato ONNX del modelo de voz `inworld/voice-isolator`, publicado por el usuario Younicorn (no vinculado al autor original). Su propósito es el aislamiento de voz y la supresión de ruido en audio de banda completa a 48 kHz, con soporte para procesamiento en streaming. La contribución principal radica en empaquetar todas las precisiones (fp32, fp16 y q8f16) en un único repositorio con grafos ONNX y pesos externos, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo está cuantizado a 8 bits en pesos con cómputo en float16 (q8f16), lo que reduce el tamaño a 71 MB con una fidelidad del 1.000 respecto al grafo float32 de referencia. Es relevante ahora porque permite desplegar aislamiento de voz en entornos muy restringidos —navegador con WebGPU/WASM, CPU o GPU de consumo— sin sacrificar calidad medible frente al modelo original en float32.

La licencia Apache 2.0 y la compatibilidad con ONNX Runtime hacen de esta versión una alternativa práctica para integración en aplicaciones web y pipelines de audio en tiempo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (float32), fp16 (float16), q8f16 (pesos 8-bit, cómputo float16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `inworld/voice-isolator` ni de esta conversión. Se sabe que es un modelo audio-a-audio orientado a aislamiento de voz, con procesamiento de banda completa a 48 kHz y capacidad de streaming, pero no se especifica si la arquitectura subyacente es un transformer, una red convolucional, un modelo híbrido o de otro tipo.

Tampoco se documentan los datos de entrenamiento, el número de tokens o frames empleados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (habitualmente inaplicables a modelos de audio de este tipo). La innovación técnica documentada es la conversión a ONNX en múltiples precisiones con pesos externos, manteniendo fidelidad 1.000 frente al grafo float32 de referencia en los casos fp16 y q8f16.

## Capacidades

- Aislamiento de voz: separa la voz humana del ruido de fondo en audio de banda completa a 48 kHz.
- Supresión de ruido: reduce ruido ambiente y artefactos en señales de voz.
- Procesamiento en streaming: apto para aplicaciones en tiempo real.
- Audio-a-audio: procesa señal de audio y devuelve audio procesado.
- Compatibilidad nativa con ONNX Runtime: carga directa en Python, C++, C#, transformers.js.
- Ejecución en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Ejecución en GPU (CUDA) y CPU.
- Multilingüe a nivel de señal: no depende del idioma, aunque no se documentan idiomas concretos.
- Tool calling / function calling: no disponible (no aplica a este tipo de modelo).
- Capacidades de agente o razonamiento multi-paso: no disponibles (no aplica).

## Casos de uso

- Videollamadas en navegador: el grafo q8f16 de 71 MB puede ejecutarse con onnxruntime-web 1.30 vía WebGPU o WASM, permitiendo atenuar ruido ambiental en el cliente sin subir audio a un servidor. La compatibilidad con streaming a 48 kHz lo hace adecuado para audio full-band.
- Reuniones y transcripción en tiempo real: previo a un sistema de reconocimiento de voz, el modelo aísla la voz para mejorar la tasa de acierto en entornos con ruido (oficinas, teletrabajo). La latencia baja de la versión q8f16 (0,61 runs/s en el hardware de referencia) lo hace viable en streaming.
- Edición y limpieza de audio en pipelines offline: en procesos por lotes de podcasting o vídeo, la versión fp32 (257 MB) ofrece la referencia de calidad máxima, mientras fp16 y q8f16 sirven para procesado masivo con menor huella de memoria.
- Aplicaciones móviles y de escritorio: los grafos ONNX con pesos externos pueden integrarse en aplicaciones C++ o C# (por ejemplo, Windows o Linux) sin necesidad de dependencias de Python, reduciendo el coste de despliegue.
- Separación de voz para creadores de contenido: grabaciones de bajo presupuesto con ruido de fondo pueden mejorarse en local en un portátil con GPU de consumo, gracias a que q8f16 cabe en 5.379 MB de memoria de proceso.
- Preprocesado en sistemas de asistencia por voz: integrar el aislamiento como paso previo a ASR y TTS en asistentes de voz embebidos, ejecutándose en CPU con fp32 (compatible con CPU) o en GPU con q8f16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de audio. La model card sí reporta métricas propias medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Fidelidad (coseno vs float32) | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| fp32 | 257 MB | GPU, CPU, WebGPU, WASM | referencia | 0,12 runs/s (GPU) | 7.751 MB |
| fp16 | 170 MB | GPU, WebGPU | 1.000 | 0,57 runs/s | 5.515 MB |
| q8f16 | 71 MB | GPU, WebGPU | 1.000 | 0,61 runs/s | 5.379 MB |

Notas de la model card: una "run" es una llamada a todos los componentes sobre entradas grabadas; la memoria corresponde a carga ligera y la velocidad o memoria vacías no se midieron en las condiciones de esa precisión. Las variantes que perdían calidad o no ganaban nada fueron eliminadas.

## Requisitos de hardware

- VRAM/memoria en proceso: 7.751 MB para fp32, 5.515 MB para fp16, 5.379 MB para q8f16 (medidos a carga ligera; lotes mayores o el pool por defecto de ONNX Runtime consumen más).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) como hardware de referencia; cualquier GPU CUDA con al menos ~8 GB de memoria es suficiente para fp32 y aún más holgada para fp16/q8f16.
- GPU de consumo: sí, cabe en tarjetas de consumo tipo RTX 4070 Ti con amplio margen; en modelos con menos de 8 GB es más seguro usar fp16 o q8f16.
- CPU: fp32 y q8f16 son compatibles con CPU (Intel i7-8700K como referencia); fp16 está restringido a GPU y WebGPU.
- Navegador: WebGPU requiere onnxruntime-web 1.30 o superior importando `onnxruntime-web/webgpu`; WASM funciona desde la importación estándar. La importación clásica `onnxruntime-web` no carga q8f16 y puede dar salidas erróneas con algunos grafos fp16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) y onnxruntime-web 1.30+ para navegador.
- Latencia/throughput: a la referencia de un RTX 4070 Ti, entre 0,57 y 0,61 runs/s para fp16 y q8f16, y 0,12 runs/s para fp32; cada run ejecuta todos los componentes sobre una entrada grabada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría elaborada a partir de la información proporcionada. La única referencia directa es el modelo base del que deriva:

| Modelo | Formato | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| inworld/voice-isolator (original) | pesos del autor original | no disponible | apache-2.0 | Modelo base; su arquitectura y pesos originales no se detallan en la fuente. |
| Younicorn/voice-isolator-ONNX (esta ficha) | ONNX con pesos externos | 0,5 GB de repositorio (fp32: 257 MB; fp16: 170 MB; q8f16: 71 MB) | apache-2.0 | Empaqueta tres precisiones; soporta GPU, CPU, WebGPU y WASM. |

No se han identificado en la documentación otros modelos comparables (por ejemplo, de aislamiento de voz en ONNX) que se hayan puntuado o listado en esta información.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos, pero, como modelo de audio orientado a voz, puede degradarse en voces atípicas, idiomas no mayoritarios, señales patológicas o entornos con música y ruido estructurado; no se aparta información al respecto.
- Alucinación: no aplica en el sentido de modelos de lenguaje, pero en audio puede haber artefactos o supresión agresiva que altere la voz; no se documentan métricas de este tipo.
- Contexto e idioma: la model card no documenta idiomas soportados ni ventana de contexto temporal máxima; se desconoce la duración máxima por chunk o por ventana.
- Integración en navegador: usar la importación clásica `onnxruntime-web` impide cargar q8f16 y puede producir salidas erróneas con algunos grafos fp16; es necesario onnxruntime-web 1.30+ con el proveedor WebGPU o WASM.
- Memoria: las cifras de memoria son de carga ligera; lotes grandes o el pool por defecto de ONNX Runtime aumentan el consumo de forma notable.
- Licencia: apache-2.0, igual que el modelo base, permite uso comercial con las obligaciones habituales de atribución.
- Advertencia de procedencia: este repositorio es una conversión no oficial; el autor original de los pesos es Inworld AI, y la calidad depende de la fidelidad de la conversión (reportada como 1.000 en fp16 y q8f16).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/voice-isolator-ONNX
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Documentación de onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web (mencionada en la model card como versión 1.30 o superior)
