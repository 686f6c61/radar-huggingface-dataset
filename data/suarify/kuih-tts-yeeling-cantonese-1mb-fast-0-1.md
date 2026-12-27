# Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1

## Resumen

Yeeling Cantonese Kuih TTS 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en cantonés (código de idioma `yue`). Deriva de Yeeling Cantonese 1 MB v0.2, concretamente del paso 1.500 del decodificador, y de la variante de 9 MB (`Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1`). El peso principal del grafo ONNX ocupa 987.449 bytes, con audio de salida a 24 kHz mono.

La versión Fast 0.1 mantiene los pesos del hablante, pero sustituye el banco armónico explícito por una suma en forma cerrada, precomputa la normalización de solapamiento y simplifica la interpolación del limitador. Acepta texto en chino tradicional o simplificado y está pensada para despliegues ligeros de TTS en cantonés, un idioma con escasa cobertura en herramientas comerciales de síntesis de voz.

Su relevancia radica en el tamaño extremadamente reducido del grafo y en la licencia Apache-2.0, que permite uso comercial y no comercial, así como en su orientación a ejecución en dispositivos con recursos limitados mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (generador neuronal de audio en ONNX con banco armónico sustituido por suma en forma cerrada) |
| Parametros totales | no disponible (peso ONNX de 987.449 bytes) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto publicado es un grafo ONNX ya compacto) |
| Idiomas soportados | cantonés (`yue`); entrada en chino tradicional o simplificado |
| Licencia | Apache-2.0 (con posibles licencias de terceros declaradas por el autor para recursos auxiliares) |
| Formato de pesos | ONNX (`.onnx`) |
| Frecuencia de muestreo | 24 kHz mono |
| Libreria | ONNX |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la model card más allá de indicar que se trata de un grafo ONNX derivado de Yeeling Cantonese 1 MB v0.2 (paso 1.500 del decodificador), a su vez adaptado del modelo fuente de 9 MB. La innovación de la variante Fast 0.1 consiste en tres cambios sobre el grafo fuente: reemplazo del banco armónico explícito por una suma en forma cerrada, normalización de solapamiento precomputada e interpolación simplificada del limitador. No se especifica si el modelo emplea difusión, flow matching, autoregresión o síntesis paramétrica.

El entrenamiento se completó en 1.500 pasos del decodificador. El audio del profesor proviene de OmniVoice (`k2-fsa/OmniVoice`) y se utilizó SenseVoiceSmall (FunAudioLLM) como modelo de comprobación. Los datos de texto proceden del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). Para la conversión a jyutping se usa ToJyutping y para la conversión de escritura, OpenCC. La pérdida de validación reportada es el error cuadrático medio normalizado de características de decodificador sobre ventanas reservadas. Se incluye además un proxy de tono (media de diferencias absolutas medianas en semitonos sobre tramas sonoras, tras normalización temporal lineal), que el propio autor advierte que no basta para establecer corrección tonal ni naturalidad percibida.

## Capacidades

- Síntesis de voz (TTS) en cantonés a partir de texto en chino tradicional o simplificado.
- Audio de salida a 24 kHz, mono.
- Control de prosodia básico mediante los parámetros `--pitch` (semitonos), `--range` (escala del movimiento tonal) y `--speed` (velocidad de lectura).
- Ejecución local mediante ONNX Runtime con un único grafo ligero.
- No se documenta capacidad multilingüe (solo cantonés).
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal ni visión.

## Casos de uso

- Audiolibros y narración en cantonés: el modelo puede generar lectura de textos largos en bucle, con control de `--pitch` y `--range` para ajustar la entonación por fragmento.
- Sistemas de megafonía y anuncios en transporte público o comercios de Hong Kong y Guangdong: el tamaño reducido del grafo permite embeberlo en dispositivos de bajo consumo para anuncios pregrabados o dinámicos.
- Interfaces de asistencia por voz en cantonés para kioscos o aplicaciones móviles: se usa como capa TTS tras un reconocedor de voz, con salida 24 kHz lista para reproducción.
- Aplicaciones educativas para aprendizaje de jyutping y pronunciación cantonesa: el flujo incluye ToJyutping para convertir texto a jyutping, por lo que puede encajar en ejercicios con repetición controlada por velocidad.
- Prototipado de agentes conversacionales en cantonés: el coste de inferencia bajo y la licencia Apache-2.0 facilitan experimentar con pipelines de ASR + LLM + TTS sin depender de servicios en la nube.
- Generación de contenido accesible en cantonés para personas con discapacidad visual: conversión de artículos o avisos a audio local, con posibilidad de ejecución offline.
- Integración en documentación técnica o manuales de producto destinados al mercado cantonesoparlante: conversión por lotes de texto simplificado o tradicional a ficheros de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta menciona únicamente una validación técnica: 60 comprobaciones de síntesis produjeron salida finita, no silenciosa y por debajo del nivel máximo, y las longitudes de la demo coincidieron con la fuente compacta. El autor advierte explícitamente que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad dependiente del dispositivo.

## Requisitos de hardware

- Ejecución factible en CPU: el grafo ONNX ocupa 987.449 bytes y la salida es a 24 kHz mono, por lo que el consumo de VRAM no aplica en modo CPU.
- Para ejecución en GPU, se puede mover el grafo a CUDA o DirectML mediante ONNX Runtime; no hay estimaciones de VRAM publicadas, pero el tamaño del modelo sugiere que cabe holgadamente en cualquier GPU con varios MB libres.
- No se requiere GPU de gama alta; el despliegue objetivo son entornos ligeros (móviles, Raspberry Pi, navegador), aunque no se detallan cifras de latencia por dispositivo.
- Opciones de despliegue: ONNX Runtime en Python (`requirements.txt` del repositorio), y posible conversión a otros backends que acepten ONNX. No se documenta compatibilidad con vLLM, llama.cpp u Ollama, que no son aplicables a un modelo TTS en ONNX.
- Latencia y throughput estimados: no disponibles. El autor indica que la demo en navegador gestiona el streaming por separado y que la velocidad depende del dispositivo.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para modelos TTS en cantonés de tamaño equivalente dentro de la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yeeling Cantonese Kuih TTS 1MB Fast 0.1 | no disponible (987.449 bytes ONNX) | no disponible | sin benchmarks publicados | Apache-2.0 | ONNX via Hugging Face |
| Yeeling Cantonese 1 MB v0.2 (fuente del que deriva) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |
| Alternativas comerciales o investigación en TTS cantonés | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo en fase temprana (versión 0.1, creado el 24 de diciembre de 2026) con cero descargas y cero likes en el repositorio; carece de validación externa.
- Entrenado con solo 1.500 pasos del decodificador y sin benchmarks publicados; la corrección tonal del cantonés no está verificada por métricas perceptivas, según reconoce el propio autor.
- El proxy de tono utilizado (diferencias medianas en semitonos) no establece la correctitud de los tonos ni la naturalidad.
- La validación se limita a 60 comprobaciones de que la salida es finita, no silenciosa y bajo el nivel máximo; no mide precisión de pronunciación ni equivalencia perceptiva.
- Licencia Apache-2.0 sobre pesos y código, pero los recursos auxiliares (léxicos, corpus CC-BY-4.0, posibles fuentes con CC BY-SA 4.0 como Wiktionary o léxicos Hokkien) pueden imponer atribución y otras obligaciones; conviene revisar `LICENSE` y `NOTICE` en el repositorio de GitHub.
- Requiere descargar el repositorio completo y disponer de los recursos de runtime y pronunciación adicionales, que no están incluidos en el grafo de ~1 MB.
- Solo soporta cantonés; no hay cobertura de otros idiomas ni de mezcla de idiomas.
- No se documentan sesgos, pero al entrenarse con un corpus de escenarios cotidianos cantonés y audio sintético de un modelo profesor, puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinación aplica a la calidad de la pronunciación y prosodia, no a contenido factual, dado que la entrada es texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1
- Modelo fuente de 9 MB: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio GitHub del proyecto Kuih TTS: https://github.com/suarify/kuih-tts
- Corpus de texto de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (referenciado en la model card)
- Modelo profesor OmniVoice: `k2-fsa/OmniVoice` (referenciado en la model card)
- Modelo de comprobación SenseVoiceSmall: `FunAudioLLM` (referenciado en la model card)
