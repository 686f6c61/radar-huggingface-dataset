# Phoonnx/parlertts-wo-adia-unicode

## Resumen

parlertts-wo-adia-unicode es una voz de síntesis de voz (text-to-speech) en formato ONNX para la librería phoonnx, derivada del modelo CONCREE/Adia_TTS. La conversión la publica Phoonnx (proyecto asociado a TigreGotico Lda) y está pensada para integrarse en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. El modelo resuelve la síntesis de voz en wolof (`wo`), un idioma con escasa cobertura en sistemas TTS comerciales, y lo hace con una única hablante y una frecuencia de muestreo de 44100 Hz.

La arquitectura subyacente es Parler-TTS, concretamente una adaptación de parler-tts/parler-tts-mini-multilingual-v1.1, un modelo de TTS basado en transformer que acepta una descripción de voz en lenguaje natural como condicionamiento. El repositorio no contiene los pesos originales de entrenamiento, sino una exportación a ONNX en precisión fp32 (grafo de 5170,7 MB, repositorio de 5,2 GB). No se ha publicado ninguna copia en int8 porque la cuantización no superó el control de calidad del autor (ratio de longitud entre 0,40 y 1,71, fuera del rango aceptable de 0,8 a 1,25).

Es relevante ahora porque ofrece una vía práctica y con licencia Apache 2.0 para incorporar TTS en wolof a asistentes de voz autoalojados, sin depender de APIs propietarias. El rendimiento medido es modesto: un RTF mediano de 4,964 sobre un AMD Ryzen 5 7600 de 6 núcleos con 4 hilos, lo que implica que la síntesis tarda aproximadamente cinco veces la duración del audio generado en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parler-TTS (transformer con condicionamiento por descripcion de voz), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo fp32; int8 no publicado (fallo del control de calidad) |
| Idiomas soportados | wolof (`wo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo de 5170,7 MB) |
| Frecuencia de muestreo | 44100 Hz |
| Hablantes | 1 |
| Tokenizador de texto | SentencePiece (tokenizer.json), sin fonemizador |
| Tokenizador de descripcion | Flan-T5 (description_tokenizer.json, identico a google/flan-t5-large) |
| Modelo base | parler-tts/parler-tts-mini-multilingual-v1.1 |
| Modelo de origen | CONCREE/Adia_TTS |
| Libreria | phoonnx |
| Tamano del repositorio | 5,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parler-TTS, un sistema de síntesis de voz que combina un decodificador autorregresivo con un codec de audio y que recibe, además del texto a sintetizar, una descripción en lenguaje natural de la voz deseada. En esta conversión, el texto se procesa con un tokenizador SentencePiece sin fonemizador intermedio, conservando mayúsculas y puntuación, mientras que la descripción de voz se procesa con el tokenizador de Flan-T5. La model card advierte de que el repositorio no registra qué tokenizador se usó exactamente durante el entrenamiento para la descripción, por lo que recomienda que un hablante nativo de wolof valide la calidad de la voz.

No se dispone de información sobre el volumen de datos de entrenamiento, su composición ni sobre si se aplicaron técnicas de RLHF o DPO: la model card indica explícitamente que los datos de entrenamiento no están registrados en el repositorio de origen. La innovación técnica destacable de esta ficha no está en el entrenamiento, sino en la cadena de conversión: exportación a ONNX para inferencia en CPU dentro de phoonnx, con un control de calidad basado en comprobaciones de longitud y silencio sobre tres frases de FLORES-200 devtest (sin ASR). La conversión no modifica los pesos originales.

## Capacidades

- Síntesis de voz monolocutor en wolof a partir de texto escrito con mayúsculas y puntuación.
- Condicionamiento por descripción de voz en lenguaje natural mediante el tokenizador de Flan-T5.
- Inferencia en CPU mediante ONNX, sin necesidad de GPU.
- Integración con el ecosistema OVOS a través de `ovos-tts-plugin-phoonnx` y configuración en `mycroft.conf`.
- Generación de audio WAV a 44100 Hz mediante la API `synthesize_wav` de phoonnx.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento: es exclusivamente un modelo TTS.
- No dispone de capacidades multilingües más allá del wolof.

## Casos de uso

- Asistentes de voz autoalojados en OVOS: la voz se selecciona como `parlertts/adia/wo` en `mycroft.conf` y permite que un asistente doméstico responda en wolof sin enviar texto a servicios en la nube, lo que resulta adecuado por su licencia Apache 2.0 y su ejecución local en CPU.
- Accesibilidad para hablantes de wolof: lectura en voz alta de documentos, noticias o mensajes en este idioma, un caso poco cubierto por los motores TTS comerciales, usando la API de phoonnx para generar WAV directamente.
- Generación de contenido educativo: creación de material audio para aprendizaje de wolof o para alfabetización, aprovechando la preservación de puntuación y mayúsculas en la entrada de texto.
- Locución automatizada de avisos: síntesis de anuncios breves (transporte, salud pública, servicios municipales) en entornos con conectividad limitada, dado que el modelo corre en CPU y no requiere GPU.
- Integración en pipelines de preproducción de audio: generación de borradores de voz en wolof para doblaje o revisión editorial antes de una locución humana definitiva, con la salvedad de que el RTF de 4,964 exige planificación de tiempos.
- Prototipado de aplicaciones de voz para mercados africanos: validación temprana de experiencias conversacionales en wolof con un coste de infraestructura bajo, al poder desplegarse en un servidor sin acelerador dedicado.
- Investigación lingüística: generación de estímulos auditivos controlados en wolof para estudios de percepción del habla, con la advertencia de que la calidad debe validarla un oyente nativo.

## Benchmarks y rendimiento

La model card solo publica métricas de control de calidad de la conversión, no benchmarks comparativos con otros modelos TTS.

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado del control de calidad | pass | no publicado |
| Caracteres por segundo | 9,2 a 13,2 | - |
| Ratio de longitud int8/fp32 | - | 0,40 a 1,71 |
| Tamano del grafo | 5170,7 MB | - |
| RSS maximo | 7062,8 MB | - |
| RTF (mediana de 3, 4 hilos) | 4,964 | - |

Medido sobre un AMD Ryzen 5 7600 de 6 núcleos. El RTF se define como tiempo de síntesis dividido por la duración del audio. La copia int8 no se publica porque no superó el umbral de longitud aceptable (0,8 a 1,25).

No se han publicado resultados de benchmarks comparativos (MOS, WER, MCD) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU mediante ONNX.
- Memoria RAM: RSS máximo medido de 7062,8 MB (unos 7 GB) durante la inferencia en fp32.
- Almacenamiento: 5,2 GB para el repositorio, con un grafo ONNX de 5170,7 MB.
- GPU recomendadas: no disponibles ni necesarias según la información publicada; el autor midió sobre CPU (AMD Ryzen 5 7600).
- ¿Cabe en GPU de consumo? No hay datos de ejecución en GPU; el despliegue documentado es en CPU.
- Opciones de despliegue: phoonnx (`pip install --pre phoonnx`) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: RTF mediano de 4,964 con 4 hilos, es decir, aproximadamente 5 segundos de cómputo por cada segundo de audio generado; entre 9,2 y 13,2 caracteres por segundo procesados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/parlertts-wo-adia-unicode | Parler-TTS (ONNX) | wolof | texto + descripcion de voz | Apache 2.0 | ONNX fp32 | Hugging Face, 111 descargas |
| CONCREE/Adia_TTS | Parler-TTS | wolof | texto + descripcion de voz | Apache 2.0 | pesos originales | Hugging Face (modelo de origen) |
| parler-tts/parler-tts-mini-multilingual-v1.1 | Parler-TTS | multilingue | texto + descripcion de voz | no disponible en esta ficha | safetensors | Hugging Face |

La comparación con otros motores TTS en wolof (por ejemplo, sistemas comerciales o modelos multilingües de gran tamano) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El control de calidad se hizo sin ASR, solo con comprobaciones de longitud y silencio sobre tres frases de FLORES-200 devtest; no se ha validado la inteligibilidad con oyentes nativos.
- La model card recomienda explícitamente que un hablante de wolof compruebe la voz, ya que no consta qué tokenizador se usó para la descripción durante el entrenamiento.
- No se publica copia int8: la cuantización produjo ratios de longitud fuera del rango aceptable, por lo que el despliegue requiere fp32 y unos 7 GB de RAM.
- El RTF de 4,964 implica que la síntesis es más lenta que tiempo real en la CPU medida; no es adecuada para aplicaciones de baja latencia sin hardware adicional.
- Modelo monolocutor y monoidioma: no cubre otras lenguas ni voces alternativas.
- No hay información sobre sesgos, datos de entrenamiento ni evaluaciones de robustez frente a texto ruidoso o dominios especializados.
- Riesgo de alucinación acústica (audio ininteligible o artefactos) no cuantificado; conviene incluir validación humana en producción.
- Licencia Apache 2.0 permite uso comercial, pero exige atribución a CONCREE como entrenador del modelo original y a TigreGotico Lda por la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/parlertts-wo-adia-unicode
- Modelo de origen: https://huggingface.co/CONCREE/Adia_TTS
- Modelo base Parler-TTS: https://huggingface.co/parler-tts/parler-tts-mini-multilingual-v1.1
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
