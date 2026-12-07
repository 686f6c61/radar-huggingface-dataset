# nnopt-dev/MiniCPM-OCR-1.0-LiteRT

## Resumen

MiniCPM-OCR-1.0-LiteRT es un port del modelo openbmb/MiniCPM-OCR-1.0 compilado por nnopt-dev para ejecutarse íntegramente en la NPU Hexagon del Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), el chip que equipa el Samsung Galaxy S26+. No es un modelo nuevo: es el mismo modelo OCR multimodal de OpenBMB (image + text -> text) exportado a 10 grafos LiteRT/TFLite en FP16 y acompañado de un runner de Android precompilado que gestiona el preprocesado en CPU y la inferencia en NPU. El objetivo es claro: llevar OCR multimodal de calidad a un teléfono de consumo sin depender de la nube.

La relevancia de este repositorio es doble. Por un lado, demuestra que un modelo de visión-lenguaje orientado a OCR puede caber y ejecutarse en un móvil con aceleración NPU real (100% de los grafos en Hexagon HTP v81), con métricas verificadas: 98,3% de acuerdo en el siguiente token frente al código de referencia, 197 tokens/s de prefill, 31,1 tokens/s de decode y 3.467 MB de pico de memoria. Por otro, sirve de plantilla reproducible para quien quiera portar modelos similares a hardware móvil concreto.

El repositorio ocupa 4,0 GB e incluye los pesos (10 grafos .tflite y embeddings bf16 almacenados en fp16) más el runner; el runtime QNN 2.50.0 de Qualcomm se descarga aparte desde Maven Central. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base MiniCPM-OCR-1.0; exportado a 10 grafos LiteRT/TFLite para NPU Hexagon |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en HTP (E/S de grafo en FP32, pesos bf16 almacenados como fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .tflite (10 grafos) + embed.bf16 (embeddings de tokens) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base, solo su proceso de exportación. Lo que sí se detalla es el pipeline de despliegue: diez grafos LiteRT precompilados AOT para el SM8850, con toda la inferencia del modelo en la NPU Hexagon HTP v81 y el trabajo auxiliar (decodificación JPEG, redimensionado, tokenizador, búsqueda de embeddings y argmax) en CPU. Los pesos del checkpoint original en bf16 se almacenan como fp16 para la HTP, con E/S de grafo en fp32. El runner usa LiteRT 2.3.1 mediante la API C de CompiledModel con el dispatch de Qualcomm y QNN 2.50.0.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO). Tampoco se menciona decodificación especulativa: la model card indica explícitamente "no speculative decoding". La innovación destacable es la propia portabilidad: un modelo OCR multimodal ejecutándose enteramente en NPU móvil con verificación contra el código de referencia del modelo original.

## Capacidades

- OCR multimodal: recibe una imagen y un prompt de texto y devuelve texto (image + text -> text).
- Respuesta a preguntas sobre imágenes ("ask about an image"), no solo extracción literal de texto.
- Ejecución on-device en NPU, sin conexión a servicios externos durante la inferencia.
- Generación de hasta un número configurable de tokens nuevos (por ejemplo, 256 en el ejemplo de la model card).
- Salida estructurada en JSON (out.json) más métricas de ejecución (metrics.json).
- No se documentan tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de documentos en el móvil: el modelo procesa una foto capturada con la cámara y devuelve el texto extraído, ejecutándose en la NPU del Galaxy S26+ con un TTFT de 4,04 s y 31,1 tokens/s de decode, adecuado para escaneos de una página.
- Extracción de datos de facturas y tickets: con un prompt que pida campos concretos (importe, fecha, emisor), el modelo responde en formato JSON directamente consumible por una app de contabilidad, sin enviar la imagen a la nube.
- Accesibilidad: lectura en voz alta de texto impreso (carteles, menús, etiquetas) para usuarios con discapacidad visual, aprovechando que todo el cómputo ocurre en el dispositivo y no requiere conectividad.
- Procesamiento de documentos sensibles: al no salir la imagen del teléfono, encaja en escenarios con requisitos de privacidad (sanidad, banca, legal) donde subir documentos a un servicio externo no es aceptable.
- Automatización de flujos en campo: apps de logística o inspección que fotografían albaranes o matrículas y necesitan la transcripción inmediata en el propio dispositivo, con 3.467 MB de pico de memoria, compatible con el resto de apps del teléfono.
- Referencia para portabilidad de modelos: equipos que quieran llevar su propio modelo OCR a hardware Snapdragon pueden usar este repositorio como plantilla reproducible (fetch.sh, deploy.sh, run.sh, build.sh) y validar resultados con el kit de verificación de nnopt.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Samsung Galaxy S26+ real (Android 16, Snapdragon 8 Elite Gen 5):

| Metrica | Valor |
|---|---|
| Acuerdo en siguiente token vs. referencia | 98,3% (umbral mínimo 98,0%) |
| Prefill | 197 tokens/s |
| Decode | 31,1 tokens/s |
| Time to first token | 4,04 s |
| Tiempo de carga | 1,65 s |
| Memoria pico | 3.467 MB |
| Grafos en NPU | 10 (NPU 100%) |
| Decodificación especulativa | no |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Dispositivo: smartphone con Snapdragon SM8850 (Samsung Galaxy S26+), Android 16.
- NPU: Hexagon HTP v81, con todos los grafos del modelo ejecutándose en ella.
- Almacenamiento y RAM: aproximadamente 3,5 GB libres; pico de memoria medido de 3.467 MB.
- Runtime: LiteRT 2.3.1 (CompiledModel C API, dispatch Qualcomm) y QNN 2.50.0, descargado por fetch.sh desde Maven Central.
- Herramientas en el host: adb, curl y unzip.
- No cabe en GPU de consumo ni en servidores convencionales: los grafos están compilados AOT específicamente para el SM8850, por lo que no son portables a otras GPUs o NPUs sin recompilar.
- Opciones de despliegue: runner de Android incluido (deploy.sh + run.sh); reconstruir el runner o los assets requiere los pesos originales del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-OCR-1.0-LiteRT (este) | Port LiteRT para NPU SM8850 | no disponible | Apache 2.0 | Hugging Face, pesos incluidos (4,0 GB) |
| openbmb/MiniCPM-OCR-1.0 | Modelo base multimodal | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos OCR on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Hardware muy específico: los 10 grafos están compilados AOT para el Snapdragon SM8850; no funcionan en otros chips sin recompilación.
- Requiere Android 16, adb y aproximadamente 3,5 GB libres de almacenamiento y RAM.
- El runtime QNN de Qualcomm no se incluye en el repositorio: se descarga desde Maven Central bajo la licencia de Qualcomm, no bajo Apache 2.0.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma del modelo base; conviene evaluarlos antes de usarlo en producción.
- El modelo está orientado a OCR y respuesta sobre imágenes; no se documentan capacidades de agente, tool calling ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse el NOTICE y la licencia del modelo base de OpenBMB.
- Los resultados de rendimiento (98,3% de acuerdo, 31,1 tokens/s) provienen de un único dispositivo y una única verificación; pueden variar con la carga térmica y el estado del teléfono.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/MiniCPM-OCR-1.0-LiteRT
- Carpeta del port: https://huggingface.co/nnopt-dev/MiniCPM-OCR-1.0-LiteRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- nnopt: https://nnopt.dev
