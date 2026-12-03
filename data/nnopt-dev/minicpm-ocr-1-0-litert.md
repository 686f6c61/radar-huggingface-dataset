# nnopt-dev/MiniCPM-OCR-1.0-LiteRT

## Resumen

MiniCPM-OCR-1.0-LiteRT es un port del modelo de OCR multimodal MiniCPM-OCR-1.0 de OpenBMB a formato LiteRT (TFLite) para ejecucion on-device en el SoC Snapdragon 8 Elite Gen 5 (SM8850) de Qualcomm, verificado sobre un Samsung Galaxy S26+ con Android 16. El trabajo de portabilidad y optimizacion lo ha realizado nnopt (job NN-EF0726), que publica los pesos compilados anticipadamente (AOT) para la NPU Hexagon HTP v81 junto con el runtime, los assets del tokenizer y los scripts de despliegue via adb.

El modelo original resuelve la tarea de reconocimiento optico de caracteres sobre imagenes, con pipeline image-text-to-text: recibe una imagen y un prompt de texto y genera texto. Este port mantiene la funcionalidad OCR del modelo base pero la empaqueta en 10 grafos TFLite ejecutables integramente en la NPU, con precision FP16 sobre el HTP y pesos bf16 almacenados en fp16.

La relevancia de esta ficha es practica: demuestra que un modelo OCR multimodal puede correr en un telefono comercial con 3.467 MB de memoria pico, 197 tokens/s de prefill y 31,1 tokens/s de decodificacion, alcanzando un 98,3% de acuerdo de siguiente token respecto al codigo de referencia. Es un caso de estudio de despliegue movil con NPU, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-OCR-1.0; port a LiteRT con 10 grafos AOT para SM8850) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en NPU (HTP); E/S de grafo en fp32; pesos bf16 almacenados en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (models/*.tflite, 10 grafos) + embed.bf16; runtime QNN obtenido aparte |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base MiniCPM-OCR-1.0 (tipo de transformer, numero de capas, dimension oculta, regimen de entrenamiento, volumen de tokens o uso de RLHF/DPO). Lo que si documenta la model card es el proceso de portabilidad: nnopt compilo anticipadamente 10 grafos TFLite especificos para el SoC SM8850, asignando todos los grafos del modelo a la NPU Hexagon HTP v81 y dejando en CPU las operaciones auxiliares (decodificacion JPEG, resize, tokenizer, lookup de embeddings y argmax). La verificacion se realizo contra el codigo de referencia del modelo original sobre entradas ocultas, con un umbral de acuerdo de siguiente token del 98,0% y un resultado de 98,3% en precision original. No se emplea decodificacion especulativa.

El runtime es LiteRT 2.3.1 mediante la API C CompiledModel con dispatch de Qualcomm, sobre QNN 2.50.0. Los pesos del checkpoint original (bf16) se almacenan en fp16 para la ejecucion en la NPU. El repositorio incluye los 10 grafos y los assets del tokenizer; el runtime QNN se descarga desde Maven Central bajo licencia de Qualcomm.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes: modalidad image + text -> text.
- Generacion de texto condicionada a imagen y prompt, con salida en JSON opcional segun los flags del runner (`--out out.json`).
- Ejecucion integra en NPU Hexagon (100% de los grafos del modelo en HTP), con soporte de hasta 256 tokens nuevos por invocacion en el ejemplo documentado.
- Metricas de ejecucion exportables (`--metrics metrics.json`): latencia, throughput y memoria.
- No se documentan capacidades de tool calling, function calling, agentes, vision general (mas alla de OCR) ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos en movil: el modelo procesa una imagen capturada con la camara y devuelve el texto reconocido, ejecutandose integramente en la NPU del telefono sin enviar la imagen a un servidor, lo que es adecuado para documentos sensibles.
- Escaneo de recibos y facturas en aplicaciones Android: con 3.467 MB de memoria pico y 31,1 tokens/s de decodificacion, cabe en un flujo de captura y extraccion de texto en primer plano sin bloquear la interfaz de forma apreciable.
- Accesibilidad: lectura en voz alta de texto impreso para usuarios con discapacidad visual, aprovechando la ejecucion local y la independencia de conectividad.
- Procesamiento por lotes offline: el runner acepta imagen y prompt por linea de comandos y escribe JSON de salida, lo que permite integrarlo en scripts de adb para procesar lotes de imagenes capturadas en el dispositivo.
- Prototipado de pipelines OCR en investigacion de sistemas: sirve como referencia reproducible (REPRO.md) para medir latencia, throughput y memoria de un OCR multimodal en hardware movil concreto.
- Validacion de portabilidad de modelos: util para equipos que evaluan si un modelo OCR de su stack puede migrarse a LiteRT y NPU Qualcomm, usando los 98,3% de acuerdo de siguiente token como criterio de fidelidad.

## Benchmarks y rendimiento

Resultados verificados por nnopt sobre Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Android 16):

| Metrica | Valor |
|---|---|
| Acuerdo de siguiente token | 98,3% (umbral 98,0%, precision original) |
| Prefill | 197 tokens/s |
| Decodificacion | 31,1 tokens/s |
| Time to first token | 4,04 s |
| Tiempo de carga | 1,65 s |
| Memoria pico | 3.467 MB |
| Grafos en NPU | 10 (100%) |
| Decodificacion especulativa | no |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850) y Android 16; los grafos estan compilados AOT para ese SoC concreto.
- NPU: Hexagon HTP v81 con QNN 2.50.0; el runtime se obtiene via `fetch.sh` desde Maven Central.
- Memoria: pico de 3.467 MB; se recomiendan unos 3,5 GB libres de almacenamiento y RAM.
- Almacenamiento: aproximadamente 3,9 GB para runner, LiteRT, librerias QNN, 10 grafos NPU y assets.
- Host: adb, curl y unzip para el despliegue; la reconstruccion de runner o assets (`build.sh`) requiere los pesos originales.
- Opciones de despliegue: LiteRT 2.3.1 con dispatch Qualcomm sobre la API C CompiledModel; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: 4,04 s hasta el primer token, 197 tokens/s en prefill y 31,1 tokens/s en decodificacion; carga en 1,65 s.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-LiteRT (este) | TFLite + embed.bf16 | Snapdragon 8 Elite Gen 5 (NPU Hexagon) | no disponible | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM-OCR-1.0 | no disponible | GPU generica | no disponible | Apache 2.0 | Hugging Face |
| Otros ports LiteRT de OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dependencia de hardware: los 10 grafos estan compilados AOT para el SoC SM8850; no funcionaran en otros chips sin recompilacion.
- Requiere Android 16 y un Galaxy S26+ (o dispositivo con el mismo SoC); no es un artefacto portable a cualquier telefono.
- Precision FP16 en NPU con pesos bf16 almacenados en fp16: puede introducir desviaciones respecto al modelo original, aunque el acuerdo medido es del 98,3%.
- El runtime QNN no se incluye en el repositorio y se descarga desde Maven Central bajo licencia de Qualcomm, lo que anade una dependencia externa y condiciones de uso propias.
- La licencia Apache 2.0 cubre el port y el modelo base; conviene revisar LICENSE y NOTICE del repositorio.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; al tratarse de OCR, los errores de reconocimiento en imagenes de baja calidad o dominios no vistos son un riesgo no cuantificado.
- El ejemplo documentado limita la generacion a 256 tokens nuevos; no se especifica la longitud de contexto real del modelo.
- La reconstruccion del runner o de los assets requiere los pesos originales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/MiniCPM-OCR-1.0-LiteRT
- Carpeta del port: https://huggingface.co/nnopt-dev/MiniCPM-OCR-1.0-LiteRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Plataforma nnopt: https://nnopt.dev
- Informe de verificacion: `report.html` dentro de la carpeta `sm8850-npu-fp16/`
- Reproducibilidad: `REPRO.md` dentro de la carpeta del port
