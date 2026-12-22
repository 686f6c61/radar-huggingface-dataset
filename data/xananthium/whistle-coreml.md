# Xananthium/whistle-coreml

## Resumen

Whistle Core ML es una conversión independiente del modelo de reconocimiento automático del habla (ASR) Whistle, desarrollado originalmente por Cactus Compute, empaquetada en formato Core ML para su ejecución local en dispositivos Apple (iPhone, iPad y Mac). El modelo cubre siete idiomas (inglés, español, alemán, francés, italiano, neerlandés y polaco) y está diseñado para transcripción de voz completamente en el dispositivo, sin conexión de red, sin cuentas de usuario y sin dependencias de Python ni de la librería Cactus.

La conversión, realizada por Xananthium bajo el proyecto Digital Disconnections, parte del checkpoint cuantizado original de Whistle y ofrece siete variantes de cuantización (desde CQ2/CQ4 nativo hasta FP32 completo), con tamaños que van de 20,55 MB a 152,02 MB. La arquitectura es de tipo encoder-decoder con ventana de audio de 8 segundos (800 × 80 características log-mel) y decodificación greedy con hasta 96 pasos. La licencia es Apache 2.0, lo que permite uso comercial.

Su relevancia radica en que demuestra que un modelo ASR multilingüe puede ejecutarse íntegramente en hardware Apple de consumo con latencias de decenas de milisegundos, lo que lo hace adecuado para aplicaciones de privacidad estricta donde el audio no puede salir del dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) para ASR; encoder acepta 800 × 80 características log-mel, decoder predice un token por llamada con máscara explícita, estado y cachés |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 segundos; hasta 96 pasos de decodificación |
| Tipos de cuantización | CQ2/CQ4 nativo, int4 blockwise, lut4 (paleta 4-bit), int8 blockwise, lut6 (paleta 6-bit), mixed (FP16 selectivo), full (FP32) |
| Idiomas soportados | Inglés, español, alemán, francés, italiano, neerlandés, polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage), tokenizer.json, mel.f32, engrams.cq2 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder típica de los sistemas ASR modernos basados en transformers. El encoder procesa ventanas de audio de 8 segundos representadas como 800 × 80 características log-mel (16 kHz mono), y el decoder genera tokens de forma autorregresiva, un token por llamada, con máscara explícita, estado y cachés gestionadas por el host nativo en Swift. La decodificación es greedy.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión a Core ML parte de un checkpoint ya cuantizado de Cactus Compute Whistle y preserva el vocabulario entrenado, empleando tablas de búsqueda empaquetadas en el lado del host. Se probaron además paletas de 2 y 3 bits, pero se descartaron porque producían repeticiones de tokens con frecuencia; solo se comparten los resultados y las recetas. Los cambios respecto al original incluyen cachés fijas, normalización revisada, preservación de códigos originales y cuantizaciones alternativas.

## Capacidades

- Reconocimiento automático del habla en siete idiomas: inglés, español, alemán, francés, italiano, neerlandés y polaco.
- Transcripción en tiempo real con refresco de texto parcial a partir de ventanas cortas de audio y finalización al detectar una pausa o al detener la grabación.
- Procesamiento completamente en el dispositivo (on-device), sin red, sin cuentas y sin runtime Python.
- Audio de micrófono mantenido en memoria; copia de transcripciones al portapapeles del sistema.
- Preprocesamiento log-mel y decodificación greedy gestionados por el host nativo en Swift.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.
- El idioma debe suministrarse explícitamente (no hay detección automática documentada).

## Casos de uso

- Transcripción de voz privada en aplicaciones iOS/macOS: el modelo procesa audio de micrófono íntegramente en memoria del dispositivo, sin enviar datos a servidores, lo que lo hace adecuado para apps de notas de voz, diarios o mensajería con requisitos de privacidad estrictos.
- Dictado en editores de texto nativos: la app refresca texto parcial desde ventanas cortas de audio y finaliza al detectar pausas, permitiendo dictado editable en tiempo real en iPhone, iPad o Mac.
- Subtitulado offline de grabaciones cortas: con ventana de 8 segundos y hasta 96 pasos de decodificación, puede transcribir clips de audio pregrabados sin conexión en siete idiomas europeos.
- Herramientas de accesibilidad: transcripción local para personas con dificultades auditivas en conversaciones presenciales, sin dependencia de servicios en la nube.
- Automatización de notas de reuniones en Mac: integrado en una app Swift, puede transcribir segmentos de audio capturados del sistema y volcar el texto al portapapeles o a un archivo local.
- Procesamiento por lotes en dispositivos Apple Silicon: con la variante CQ (20,55 MB) y tiempos de calentamiento de ~76 ms en M1 Ultra, es viable transcribir muchos clips cortos en pipelines locales de análisis de audio.
- Aplicaciones de campo sin conectividad: en entornos sin red (zonas rurales, aviación, industria), el modelo funciona sin conexión y sin cuentas, con el único requisito de iOS/iPadOS 18 o macOS 15.

## Benchmarks y rendimiento

Evaluación sobre 32 grabaciones humanas cortas por idioma (224 en total, 3.409 palabras de referencia), seleccionadas de FLEURS test split (hasta 8 segundos), con idioma suministrado y normalización Unicode y minúsculas. El modelo original Cactus 4.2.2 obtuvo 23,38 % WER en la misma selección; la variante CQ obtuvo 26,84 %.

| Variante | Formato de pesos | Tamaño (MB) | WER | Warm ms |
|---|---|---:|---:|---:|
| cq | CQ2 y CQ4 originales | 20,55 | 26,84 % | 76 |
| int4 | Blockwise 4-bit | 28,33 | 27,98 % | 74 |
| lut4 | Paleta 4-bit | 31,99 | 28,40 % | 139 |
| int8 | Blockwise 8-bit | 46,27 | 26,84 % | 70 |
| lut6 | Paleta 6-bit | 57,59 | 27,46 % | 145 |
| mixed | FP16 selectivo | 79,96 | 26,69 % | 73 |
| full | FP32 | 152,02 | 26,99 % | 102 |

WER por idioma (variante CQ):

| Inglés | Español | Alemán | Francés | Italiano | Neerlandés | Polaco |
|---:|---:|---:|---:|---:|---:|---:|
| 11,70 % | 10,00 % | 21,92 % | 37,65 % | 19,67 % | 35,02 % | 51,49 % |

Los tiempos "warm" miden la mediana de la segunda transcripción en cinco procesos nuevos sobre un M1 Ultra con Core ML solo CPU y un clip sintético en inglés de 4,18 segundos; excluyen carga y E/S de audio. La primera carga observada del modelo CQ fue de 4,04 segundos.

## Requisitos de hardware

- VRAM/RAM estimada: entre ~20 MB (variante CQ) y ~152 MB (variante full) de pesos; el consumo total incluye el runtime de Core ML y el audio en memoria.
- GPU recomendadas: no requiere GPU dedicada; usa CPU de Apple Silicon (mediciones sobre M1 Ultra con Core ML solo CPU).
- Compatibilidad consumer: diseñado para iPhone, iPad y Mac con Apple Silicon; no aplica a GPUs NVIDIA/AMD.
- Requisitos de sistema: iOS/iPadOS 18 o macOS 15 o posterior.
- Opciones de despliegue: Core ML nativo con host Swift (proyecto Xcode con WhistleMac y WhistleMobile); descarga vía `hf download Xananthium/whistle-coreml --include 'cq/*'`. No hay endpoint de inferencia alojado.
- Latencia y throughput: tiempos warm medianos de 70–145 ms según variante (M1 Ultra, CPU-only); carga inicial ~4,04 s para CQ.
- Tamaño del paquete: carpeta CQ completa 20,55 MB; ZIP de GitHub 16,51 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whistle Core ML (este) | ASR encoder-decoder, Core ML | 7 (en, es, de, fr, it, nl, pl) | 20,55–152,02 MB | Apache 2.0 | Hugging Face + GitHub |
| Cactus Compute Whistle (original) | ASR, checkpoint cuantizado | 7 | No disponible | Apache 2.0 (según modelo base) | Hugging Face |
| mrfakename/whistle-ONNX | ASR, port a ONNX | 7 | No disponible | No disponible | Hugging Face |
| Whisper (OpenAI) | ASR encoder-decoder | ~99 idiomas | 39 M–1,55 B parámetros | MIT | Hugging Face, múltiples runtimes |

El modelo original Whistle obtuvo 23,38 % WER frente al 26,84 % de la variante CQ en la misma selección de FLEURS, una diferencia de ~3,5 puntos atribuible a la conversión y cuantización. Frente a Whisper, este modelo sacrifica cobertura de idiomas (~99 frente a 7) a cambio de un tamaño mucho menor (decenas de MB frente a cientos de MB o GB) y ejecución nativa en Core ML sin Python. No se dispone de datos de benchmarks de Whisper en esta selección concreta para comparar directamente.

## Limitaciones y advertencias

- El WER varía mucho por idioma: polaco (51,49 %), francés (37,65 %) y neerlandés (35,02 %) presentan tasas altas; inglés (11,70 %) y español (10,00 %) son los más fiables.
- La ventana de 8 segundos y el límite de 96 pasos de decodificación pueden partir habla continua; es necesario segmentar el audio.
- El ruido puede producir texto espurio; se recomienda revisar la transcripción antes de usarla.
- El idioma debe proporcionarse explícitamente; no hay detección automática documentada.
- Solo se ha probado con grabaciones en Mac; el comportamiento con micrófono en vivo y el rendimiento en iPhone e iPad aún requieren validación en dispositivo.
- No se ofrece endpoint de inferencia alojado; el despliegue es exclusivamente local en Apple.
- Las variantes de 2 y 3 bits se descartaron por repetición de tokens; no se recomiendan.
- Requiere iOS/iPadOS 18 o macOS 15 o posterior, lo que excluye dispositivos con versiones anteriores.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones del modelo original Cactus Compute Whistle y del port ONNX de mrfakename incluidas en NOTICE.
- La evaluación FLEURS está bajo CC BY 4.0 (Alexis Conneau et al., 2022); no se incluye audio de evaluación en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xananthium/whistle-coreml
- Carpeta de la variante CQ: https://huggingface.co/Xananthium/whistle-coreml/tree/main/cq
- Proyecto Swift en GitHub: https://github.com/Digital-Disconnections-LTD/whistle-coreml
- Resultados de tests: https://github.com/Digital-Disconnections-LTD/whistle-coreml/blob/main/Results/README.md
- Código Swift: https://github.com/Digital-Disconnections-LTD/whistle-coreml/tree/main/Swift
- Código del conversor: https://github.com/Digital-Disconnections-LTD/whistle-coreml/tree/main/source
- ZIP de la release v0.1.0: https://github.com/Digital-Disconnections-LTD/whistle-coreml/releases/download/v0.1.0/whistle-coreml-cq.zip
- Modelo original Whistle (Cactus Compute): https://huggingface.co/Cactus-Compute/whistle
- Port ONNX de mrfakename: https://huggingface.co/mrfakename/whistle-ONNX
- Digital Disconnections: https://digitaldisconnections.com/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
