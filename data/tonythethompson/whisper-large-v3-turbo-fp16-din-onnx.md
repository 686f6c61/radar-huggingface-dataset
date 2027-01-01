# tonythethompson/whisper-large-v3-turbo-fp16-din-onnx

## Resumen

`tonythethompson/whisper-large-v3-turbo-fp16-din-onnx` es un paquete de pesos ONNX en precisión FP16 derivado de `openai/whisper-large-v3-turbo`, el modelo de reconocimiento automático del habla (ASR) de OpenAI. Lo publica el usuario tonythethompson y no es un entrenamiento nuevo: es una exportación reproducible del modelo original realizada con la herramienta NVIDIA/din-deploy (revisión `6bd9a2a9`), pensada para ejecutarse con ONNX Runtime y, opcionalmente, con TensorRT-RTX.

El interés práctico está en el formato: el grafo usa el operador estándar `ai.onnx::Attention` (cero operadores contrib), opset 22/23 e interfaz de entrada/salida en FP16, lo que permite desplegarlo sin dependencias propietarias de exportación y con soporte de caché KV persistente entre pasos del decodificador. El repositorio ocupa 5,8 GB y se publica bajo licencia MIT, igual que los pesos upstream.

La model card incluye mediciones propias de latencia y precisión sobre una RTX 5070 con TensorRT-RTX 1.8.1, con velocidades de 38x a 51x tiempo real y un WER de 0,0 % en una muestra en español. Son datos del autor, no una evaluación independiente, y deben tomarse como indicativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a grafo ONNX |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo tiene 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | FP16 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible en la metadata del repo; el modelo base es multilingue |
| Licencia | MIT (pesos y artefactos ONNX); codigo exportador Apache-2.0 |
| Formato de pesos | ONNX (opset 22/23, I/O en FP16, operador estandar `ai.onnx::Attention`, 0 ops contrib) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder para transcripcion de audio. Esta publicacion no incluye entrenamiento adicional: es una conversion de formato a ONNX en FP16 que conserva los pesos del modelo base en la revision `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO.

La innovacion tecnica de este paquete esta en el grafo exportado y en su integracion con el runtime: soporte de caché KV en dispositivo (`UsesDeviceKvCache=True`) y caché cruzada sin copia (`UsesZeroCopyCrossKv=True`) mediante `OrtIoBinding`, lo que evita recopiar tensores entre paso y paso del decodificador. La exportacion usa exclusivamente el operador estandar de atencion de ONNX, lo que reduce la dependencia de kernels propietarios y facilita su inspeccion y portabilidad.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio, con salida de transcripcion y marcas de tiempo propias de Whisper.
- Generacion autoregresiva en el decodificador con caché KV persistente entre pasos, segun las metricas publicadas por el autor.
- Ejecucion con ONNX Runtime y aceleracion opcional mediante TensorRT-RTX.
- Capacidad multilingue heredada del modelo base (los idiomas concretos no estan listados en la metadata del repo).
- Salida en FP16 de extremo a extremo en el grafo.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo procesa clips de audio y devuelve texto con marcas de tiempo; con 38x-51x tiempo real medidos en el hardware del autor, un clip de 24 s se transcribe en torno a 0,6 s, adecuado para pipelines batch y cuasi en tiempo real.
- Subtitulado automatizado de video: la salida con timestamps de Whisper permite generar ficheros de subtitulos directamente, y el formato ONNX facilita integrarlo en servicios escritos en Python, C# o C++ sin depender de la libreria de tranformers.
- Servicio de dictado en aplicaciones de escritorio: el tamaño de 5,8 GB en FP16 permite cargar el grafo en GPUs de consumo y ofrecer dictado local con baja latencia.
- Transcripcion de audio de atencion al cliente para analitica: el despliegue con ONNX Runtime y caché KV en dispositivo reduce el coste por minuto de audio en entornos con GPU NVIDIA, permitiendo procesar volumenes altos en lotes.
- Investigacion en ASR: al ser un grafo ONNX con operadores estandar, sirve como referencia para estudiar el particionado, la cuantizacion o la aceleracion con TensorRT sin partir del checkpoint original.
- Pipelines de datos para entrenamiento de modelos de voz: la transcripcion masiva de corpus de audio para generar etiquetas puede hacerse con el paquete ONNX en entornos donde solo se dispone de un runtime ONNX.
- Evaluacion comparativa de runtimes: las propias metricas de la model card (WER/CER, throughput, latencia del decodificador) muestran un caso de uso orientado a cualificar y comparar configuraciones de despliegue en hardware concreto.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en una RTX 5070 con TensorRT-RTX 1.8.1 y ping-pong KV mediante `OrtIoBinding`. No hay comparativas con otros modelos.

| Clip | Duracion / tokens | Tiempo total en caliente | Throughput | Decodificador | WER / CER |
|---|---:|---:|---:|---:|---:|
| EN (ingles) | 10,005 s / 11 tok | 193,6 ms | 51,67x tiempo real | 51,6 ms (213,4 tok/s) | 9,1 % / 8,6 % |
| ES (espanol) | 24,488 s / 113 tok | 634,2 ms | 38,61x tiempo real | 457,9 ms (246,8 tok/s) | 0,0 % / 0,0 % |

El autor anota que la referencia en ingles incluye una vacilacion (`assemb-`), mientras que la hipotesis es voz limpia. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 5,8 GB en FP16, por lo que la huella de pesos en GPU sera del orden de esa cifra mas el overhead de activaciones y de caché KV del decodificador.
- GPU recomendadas: el autor reporta resultados en una RTX 5070 con TensorRT-RTX; como GPU de datacenter, H100, L40S o A100 son opciones razonables para inferencia con ONNX Runtime.
- GPU de consumo: el modelo en FP16 cabe en tarjetas de 16 GB o mas (por ejemplo RTX 4080/4090/5070); en tarjetas de 8-12 GB sera necesario recurrir a una cuantizacion no incluida en este repositorio.
- Opciones de despliegue: ONNX Runtime con la libreria `onnxruntime`; aceleracion con TensorRT-RTX (probado con la version 1.8.1); el grafo usa el operador estandar `ai.onnx::Attention`, lo que permite ejecutarlo con el proveedor CUDA de ONNX Runtime. No se documentan integraciones con Ollama, llama.cpp o TGI, que no aplican a Whisper en ONNX de la misma manera.
- Latencia y throughput: 193,6 ms para un clip de 10 s y 634,2 ms para un clip de 24,5 s en la RTX 5070, con decodificador a 213-247 tok/s y 38,6-51,7 veces tiempo real.
- Flags de runtime reportados: `UsesDeviceKvCache=True`, `UsesZeroCopyCrossKv=True`, `nonFinite=False`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Este paquete (ONNX FP16) | no disponible en la ficha; base de 809 M no confirmado en la informacion | no disponible | 38-51x tiempo real en RTX 5070 segun el autor | MIT (pesos) | Hugging Face, repo ONNX |
| openai/whisper-large-v3-turbo (original) | 809 M segun el conocimiento general, no confirmado en la informacion | ventana de 30 s no confirmada | no disponible en la informacion | MIT | Hugging Face, libreria transformers |
| whisper-large-v3 (sin turbo) | no disponible en la informacion | no disponible | no disponible en la informacion | MIT | Hugging Face |
| Distil-Whisper (variantes destiladas) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | Hugging Face |

La diferencia principal frente al checkpoint original de OpenAI no es la calidad del modelo, sino el formato: este paquete sirve para entornos que quieren ejecutar con ONNX Runtime o TensorRT sin pasar por PyTorch, a cambio de perder la integracion directa con `transformers`.

## Limitaciones y advertencias

- Los benchmarks son mediciones del autor en una sola configuracion (RTX 5070, TensorRT-RTX 1.8.1) y con dos clips; no constituyen una evaluacion independiente ni representativa de todos los dominios.
- El WER del 9,1 % en la muestra en ingles indica errores de transcripcion en al menos ese clip, aunque la referencia contenga una vacilacion; en produccion conviene validar sobre el dominio objetivo.
- Es un modelo ASR: no ofrece razonamiento, generacion de codigo, tool calling ni capacidades de agentes.
- No se han documentado sesgos, limitaciones de idioma ni cobertura de acentos en la metadata; el modelo base es multilingue pero los idiomas concretos no estan listados.
- Riesgo de alucinacion de texto en pasajes de silencio o audio ruidoso, comportamiento conocido de la familia Whisper; no se documentan en la informacion proporcionada mitigaciones especificas.
- La licencia MIT permite uso comercial, pero debe atenderse a las notas `NOTICE.md` y a la atribucion del exportador NVIDIA/din-deploy (Apache-2.0).
- El repositorio solo publica FP16; no hay variantes cuantizadas (INT8, GGUF, etc.) en esta publicacion, lo que limita el despliegue en GPUs con poca VRAM.
- La fecha de creacion y actualizacion es anterior a la fecha de la ficha y el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tonythethompson/whisper-large-v3-turbo-fp16-din-onnx
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Exportador: https://github.com/NVIDIA/din-deploy (revision `6bd9a2a9d7d671b72a37b502ad64ab28fe31cce4`)
- Revision upstream: `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`
- Ficheros de licencia citados en la model card: `LICENSE.MIT`, `LICENSE.Apache-2.0`, `NOTICE.md` (en el propio repositorio)
