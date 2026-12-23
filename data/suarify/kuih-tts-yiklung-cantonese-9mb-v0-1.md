# Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1

## Resumen

kuih-tts-yiklung-cantonese-9mb-v0.1 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify, distribuido en formato ONNX cuantizado a int8 con un peso de 9,27 MB. Genera audio de 24 kHz mono a partir de texto en hanzi (tradicional o simplificado) y esta orientado exclusivamente al cantonés (codigo de idioma `yue`), sin soporte para ingles, malayo, mandarin ni hokkien.

El modelo se construyo mediante destilacion: un profesor OmniVoice (`k2-fsa/OmniVoice`, idioma `yue`) clono una voz de referencia sobre 2.000 frases cotidianas en cantonés del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0), y posteriormente se filtro con SenseVoiceSmall (`iic/SenseVoiceSmall`) dejando 1.842 clips con tasa de error de caracteres inferior o igual a 0,35 (mediana 0,10). El estudiante es una adaptacion de las etapas de texto y de sonido de Yiklun, con control de velocidad, tono y rango de entonacion.

Su relevancia radica en el tamano extremadamente reducido (inferior a 10 MB) combinado con un front-end especifico para cantonés que convierte hanzi a jyutping y despues a IPA, lo que permite desplegar TTS en cantonés en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etapas de texto y de sonido derivadas de Yiklun, exportadas a ONNX) |
| Parametros totales | No disponible (peso int8 de 9,27 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Cantonés (`yue`) exclusivamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilacion profesor-estudiante en dos etapas. El profesor OmniVoice base con idioma `yue` clono la voz de referencia de Yiklun sobre 2.000 lineas cotidianas en cantonés. Cada clip se verifico con SenseVoiceSmall en idioma `yue` mediante transcripcion automatica, conservandose 1.842 clips con tasa de error de caracteres (CER) inferior o igual a 0,35 y mediana de 0,10. El estudiante reutiliza la etapa de texto y la etapa de sonido de Yiklun y se ajusto con esos clips: la etapa de texto con parada temprana (mejor paso en 2.500) y la etapa de sonido durante 60 minutos, con `held_spec_loss` que paso de 3,62 a 2,38.

El front-end de cantonés (`frontend/cantonese_layer.py`) realiza la conversion hanzi a jyutping con ToJyutping tras una conversion de escritura con OpenCC (s2hk), y de jyutping a IPA dentro del vocabulario del modelo. Los tonos se colocan despues de cada silaba: los tonos cantoneses 1, 2 y 4 reutilizan las marcas de tono del mandarin con forma de tono similar (55, 25, 21), mientras que los tonos 3, 5 y 6 emplean tres marcas nuevas (₃ ₅ ₆, ids 26-28). La entrada al modelo usa `input_ids` (int64, forma [1,T]) con el vocabulario de Kokoro v1.1, y admite controles `speed`, `pitch` (en semitonos) y `range` (movimiento de tono).

## Capacidades

- Sintesis de voz en cantonés a partir de texto en hanzi tradicional o simplificado.
- Salida de audio a 24 kHz mono.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango de entonacion (`range`).
- Conversion automatica hanzi a jyutping y a IPA mediante front-end propio.
- Voz masculina concreta (voz de Yiklun).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- No soporta otros idiomas distintos del cantonés.

## Casos de uso

- Avisos y anuncios en transporte publico en Hong Kong: el modelo permite generar locuciones en cantonés para estaciones, andenes o megafonia a partir de texto dinamico, con un peso de 9 MB apto para dispositivos empotrados.
- Asistentes de voz en aplicaciones moviles o de escritorio: al ser un ONNX int8 de menos de 10 MB, puede integrarse en apps ligeras para leer respuestas en cantonés sin depender de la nube.
- Lectura de notificaciones y mensajes: convertir mensajes de texto en hanzi a audio en cantonés para accesibilidad o conduccion manos libres.
- Prototipado de interfaces conversacionales en cantonés: generar clips de prueba para diseno de UX de voz antes de contratar locuciones profesionales.
- Sistemas de informacion en comercios y restauraciones: anuncios de pedidos, turnos o promociones en cantonés con control de velocidad y tono para adaptar la locucion al entorno.
- Investigacion en TTS de bajo recurso: base reproducible para experimentos de destilacion y evaluacion de CER en cantonés, dado que el pipeline de entrenamiento esta documentado.
- Generacion de material didactico para aprendizaje de cantonés: sintetizar frases de ejemplo con control de velocidad para practicar pronunciacion y tonos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se esta ejecutando una evaluacion con SenseVoice sobre 125 lineas de cantonés reservadas (CER) y que los resultados se anadiran, pero no se aportan cifras. Tampoco se ha realizado una comprobacion auditiva por parte del autor.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el peso del modelo es de 9,27 MB en int8, por lo que la huella en memoria es minima.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con `onnxruntime`.
- Cabe en cualquier GPU de consumo e incluso en dispositivos empotrados sin GPU.
- Opciones de despliegue: `onnxruntime` (con `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`), directamente en Python con el script `synth.py` incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-9mb-v0.1 | TTS | 9,27 MB (int8) | Cantonés | CC-BY-4.0 | ONNX |
| OmniVoice (`k2-fsa/OmniVoice`) | TTS (profesor) | No disponible | Multiidioma (`yue` entre otros) | No disponible | No disponible |
| Yiklun (base del estudiante) | TTS | No disponible | Varios (rojak, hokkien) | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo habla cantonés; no produce ingles, malayo, mandarin ni hokkien.
- La calidad no ha sido verificada auditivamente por el autor ("Not yet ear-checked by the owner").
- No hay resultados de CER publicados todavia; el rendimiento real es desconocido.
- El filtrado de datos se baso en transcripcion automatica con umbral de CER de 0,35, por lo que pueden persistir errores de pronunciacion en el conjunto de entrenamiento.
- La licencia CC-BY-4.0 exige atribucion; es compatible con uso comercial si se cumple la atribucion.
- Los datos de entrenamiento derivan de un corpus CC-BY-4.0 y de modelos de terceros (OmniVoice, SenseVoiceSmall), cuyas licencias deben respetarse en redistribuciones.
- Al ser un modelo de voz unica, no permite cambiar de hablante.
- No hay informacion sobre sesgos del modelo ni sobre comportamiento fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- OmniVoice (profesor): https://huggingface.co/k2-fsa/OmniVoice
- SenseVoiceSmall (verificador): https://huggingface.co/iic/SenseVoiceSmall
- Corpus de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav (y sucesivas hasta 10_HK.wav)
