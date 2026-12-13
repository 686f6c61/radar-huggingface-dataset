# OpenVoiceOS-Model-Exports/precise-cough-cv-loom

## Resumen

Precise `cough_cv` para loom es un modelo de deteccion de palabra clave (wake-word) de dominio muy especifico: detecta tos. Se distribuye como exportacion a formato GGUF del modelo original de Mycroft Precise-lite `cough_cv`, alojado en el repositorio OpenVoiceOS/precise-lite-models, y esta empaquetado para su ejecucion con el runtime `loom-py-rt` del ecosistema OpenVoiceOS. No es un modelo de lenguaje: es un clasificador binario de audio que distingue entre "no activacion" y "activacion" (tos) a partir de ventanas de muestras de audio.

El modelo se compone de tres grafos GGUF complementarios. Uno extrae caracteristicas MFCC (13 coeficientes) a partir de ventanas de 1600 muestras; otro clasifica los ultimos 29 frames de esas caracteristicas; y un tercero, de ventana completa, entrega la misma puntuacion en una sola llamada a partir de 24000 muestras (1,5 s) de audio. La separacion en grafos permite al plugin `ovos-ww-plugin-loom` puntuar de forma incremental, frame a frame, reduciendo el coste por salto.

Su relevancia es acotada pero clara para quien construye asistentes de voz: permite integrar un detector de tos como wake-word dentro de pipelines de OpenVoiceOS con un runtime ligero y portable, y el autor documenta paridad numerica con onnxruntime sobre el ONNX original usando MFCC de sonopy. El modelo es diminuto (2264 parametros en safetensors) y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de clasificacion de audio (Precise-lite) exportada como grafos GGUF; extraccion MFCC + clasificador de frames |
| Parametros totales | 2264 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24000 muestras (1,5 s) en el grafo full-window, o 1600 muestras por frame con 29 frames de historial |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como GGUF; no se documentan variantes de cuantizacion) |
| Idiomas soportados | no disponible (el modelo no procesa texto; la deteccion de tos es independiente del idioma) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia; hay que revisar sus terminos antes de usar) |
| Formato de pesos | GGUF (`precise_frame.gguf`, `cough_cv_classifier.gguf`, `cough_cv_fullwindow.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Mycroft Precise-lite, un modelo compacto de deteccion de palabra clave pensado para ejecucion en tiempo real en dispositivos con recursos limitados. En esta exportacion se descompone en tres grafos: `precise_frame.gguf` recibe 1600 muestras en coma flotante y produce 13 valores MFCC (expuestos como `m.embed`); `cough_cv_classifier.gguf` recibe los ultimos 29 frames de 13 coeficientes aplanados y devuelve dos puntuaciones [no activacion, activacion] mediante `m.speech2class.infer`; y `cough_cv_fullwindow.gguf` recibe 24000 muestras (1,5 s) y devuelve directamente el par de puntuaciones.

El flujo de inferencia recomendado consiste en generar un frame por cada 800 muestras nuevas a partir de las ultimas 1600 muestras y puntuar los ultimos 29 frames con el clasificador. El grafo de ventana completa ofrece la misma puntuacion en una sola llamada, con mayor coste por salto. El autor indica que las puntuaciones coinciden con onnxruntime sobre el ONNX de origen empleando el MFCC de sonopy, y que `parity.json` recoge las diferencias medidas. No se documentan en la informacion disponible el volumen de datos de entrenamiento, su composicion ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Deteccion binaria de tos como evento de activacion (wake-word) sobre flujo de audio.
- Extraccion de caracteristicas MFCC (13 coeficientes) integrada en el grafo `precise_frame.gguf`.
- Puntuacion incremental frame a frame (un frame por cada 800 muestras nuevas, con historial de 29 frames).
- Puntuacion de ventana completa en una sola llamada (24000 muestras, 1,5 s) mediante `cough_cv_fullwindow.gguf`.
- Integracion con el plugin `ovos-ww-plugin-loom`, que consume los grafos separados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de audio.
- Capacidades multilingues: no aplica, al no procesar texto ni voz reconocible como lenguaje.

## Casos de uso

- Asistente de voz con activacion por tos: en un dispositivo OpenVoiceOS, el plugin `ovos-ww-plugin-loom` puede usar los grafos separados para detectar tos de forma continua con coste por salto bajo, disparando una accion (por ejemplo, ofrecer agua o un recordatorio) cuando se supera el umbral de la clase "wake".
- Monitorizacion de salud en el hogar: procesar audio ambiente de una habitacion y registrar episodios de tos a lo largo del dia; el modelo es lo bastante pequeno (2264 parametros) para ejecutarse en hardware embebido junto al resto del pipeline de voz.
- Prototipado de wake-words personalizadas: usar `cough_cv` como referencia funcional y plantilla de exportacion (carpeta `export/` con el script del extractor) para producir grafos GGUF de otros eventos acusticos con el mismo flujo MFCC + clasificador.
- Investigacion en deteccion de eventos acusticos: comparar la paridad entre la implementacion GGUF y onnxruntime documentada en `parity.json` para validar pipelines de inferencia alternativos.
- Sistemas de accesibilidad: activar funciones del asistente mediante tos para usuarios con movilidad reducida, aprovechando que la deteccion no depende del idioma ni del contenido linguistico.
- Filtrado y preprocesado de audio: usar las puntuaciones del clasificador como senal auxiliar para segmentar o etiquetar grabaciones antes de pasarlas a un modelo de reconocimiento de voz mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es cualitativo y de paridad: el autor afirma que las puntuaciones coinciden con onnxruntime sobre el ONNX de origen usando el MFCC de sonopy, con las diferencias medidas recogidas en `parity.json`.

## Requisitos de hardware

- VRAM estimada: practicamente despreciable; con 2264 parametros y tres grafos GGUF de audio, el modelo cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Caben en GPU consumer: si, en todas; tambien en dispositivos embebidos y Raspberry Pi.
- Opciones de despliegue: runtime `loom-py-rt` (libreria `loom`) y el plugin `ovos-ww-plugin-loom`; el modelo original puede ejecutarse con onnxruntime sobre el ONNX de Precise-lite.
- Latencia y throughput: no disponibles de forma numerica; el diseno por frames (un frame por cada 800 muestras nuevas) esta pensado para inferencia incremental de bajo coste por salto, y el grafo full-window tiene mayor coste por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Precise `cough_cv` (loom) | 2264 | Audio (1600 o 24000 muestras) | GGUF | other (sin fichero de licencia en origen) | Hugging Face, OpenVoiceOS-Model-Exports |
| Mycroft Precise-lite `cough_cv` (original) | no disponible | Audio | ONNX | no disponible (repositorio de origen sin licencia) | OpenVoiceOS/precise-lite-models |
| Mycroft Precise (completo) | no disponible | Audio | TensorFlow/ONNX | no disponible en la informacion | Repositorio Mycroft |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio unico: solo detecta tos; no es un modelo de lenguaje ni un reconocedor de voz general.
- Licencia ambigua: la model card indica `license: other` y advierte de que el repositorio de origen no tiene fichero de licencia, por lo que hay que revisar sus terminos antes de cualquier uso, incluido el comercial.
- Riesgo de falsos positivos y negativos: al ser un clasificador binario de audio, eventos acusticos similares (carraspeos, golpes, ruido) pueden activar la clase "wake"; no se documentan tasas de error.
- Sin datos de sesgo ni de robustez: no se especifican condiciones de entrenamiento (idiomas, acentos, ruido de fondo) ni evaluaciones de robustez.
- Dependencia de un runtime especifico: la exportacion esta pensada para `loom-py-rt`; fuera de ese ecosistema hay que recurrir al ONNX original.
- Sin garantias de mantenimiento: el repositorio registra 0 descargas y 0 likes, y las fechas de creacion y actualizacion son muy proximas, lo que sugiere una exportacion sin validacion comunitaria.
- Sin datos de cuantizacion documentados: no se indican variantes de precision de los pesos GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-cough-cv-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Mycroft Precise (repositorio original): https://github.com/MycroftAI/mycroft-precise
- Plugin de OpenVoiceOS para loom: `ovos-ww-plugin-loom` (no se proporciona URL en la informacion disponible)
