# swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-8bit

## Resumen

Granite Speech 5.0 470M TurboCTC CoreML masked 8-bit es una conversion no oficial a Core ML del modelo de reconocimiento automatico del habla Granite Speech 5.0 470M TurboCTC de IBM, realizada por el usuario swaynehales. El modelo original es un sistema CTC de 470 millones de parametros basado en 16 bloques conformer, publicado por IBM bajo licencia Apache 2.0 en su release multilingue del 21 de octubre de 2026. Esta version adapta los pesos a 8 bits mediante palettization uniforme y anade una entrada de longitud valida (`valid_frames`) que reproduce las mascaras de atencion y padding del modelo original, corrigiendo un defecto de las conversiones previas sin mascara que perdian el punto final de la frase en 119 de 141 clips de un corpus de prueba.

El paquete resultante es un programa Core ML (`GraniteSpeech.mlpackage`) que requiere macOS 15 o superior y esta pensado para inferencia en dispositivo sobre Macs con Apple Silicon. El repositorio ocupa 0,7 GB y no incluye el frontend de extraccion de caracteristicas: el consumidor debe calcular las features log-mel con delta mediante el procesador de Hugging Face en Python o el `GraniteFeatureExtractor` de Granite-MLX en Swift. El modelo trabaja con ventanas fijas de 16.384 frames (327,68 segundos de audio a 50 frames por segundo), con padding a cero y una salida de 4.096 frames CTC a 80 ms por frame.

La relevancia de esta ficha radica en que permite ejecutar un ASR multilingue de IBM de forma local en hardware Apple sin depender de la nube, con un peso reducido y una fidelidad de transcripcion que, segun el autor, coincide con la inferencia oficial en 141 de 141 clips en cuanto al marcador final de frase. No obstante, requiere un cargador que soporte el `model_type` `granite_speech5_coreml_ctc_masked`, que la release fijada de Granite-MLX (`7ad6b19`) todavia no admite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 16 bloques conformer con CTC, submuestreo temporal 8x (100 Hz a 12,5 Hz), atencion por bloques sobre 128 frames, CTC auto-condicionado desde la capa intermedia |
| Parametros totales | 470 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 frames de entrada (327,68 s de audio a 50 frames/s); salida de 4.096 frames CTC a 80 ms por frame |
| Tipos de cuantizacion | 8 bits, palettization uniforme por canal agrupado, group size 1, umbral de peso 2048; activaciones en fp16 (ruta de mascara en fp32) |
| Idiomas soportados | multilingue: ingles, frances, aleman, espanol, portugues, italiano y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`GraniteSpeech.mlpackage`), minimo macOS 15 |

## Arquitectura y entrenamiento

El modelo base de IBM es un sistema de reconocimiento automatico del habla basado en CTC con 16 bloques conformer y una cabeza BPE multilingue de 16.384 tokens. Aplica un submuestreo temporal de 8x que reduce la tasa de frames de 100 Hz a 12,5 Hz, emplea atencion por bloques sobre ventanas de 128 frames y utiliza CTC auto-condicionado desde la capa intermedia. El modelo completo suma 470 millones de parametros y fue entrenado por IBM para transcripcion multilingue con puntuacion y capitalizacion nativas en los siete idiomas soportados.

Esta conversion concreta no reentrena el modelo: transforma el grafo y la precision de los pesos. La innovacion principal respecto a las conversiones previas del mismo autor es la incorporacion de una segunda entrada, `valid_frames` (int32, `[1]`), que indica el numero de frames reales antes del padding y permite reproducir las cuatro etapas de enmascaramiento de IBM: tras la proyeccion de entrada, sobre las claves de atencion, antes de cada convolucion depthwise y reduciendo la longitud a la mitad tras cada capa de submuestreo. La salida incluye un segundo tensor, `valid_output_frames` (int32, `[1]`), igual a `floor(valid_frames / 4)`, que delimita cuantos `frame_ids` son validos. El autor no proporciona detalles sobre el dataset de entrenamiento ni sobre el proceso de RLHF o DPO del modelo original en la informacion disponible; remite a la model card de IBM en la revision fijada para esos datos.

## Capacidades

- Reconocimiento automatico del habla multilingue en ingles, frances, aleman, espanol, portugues, italiano y japones.
- Transcripcion con puntuacion y capitalizacion nativas, incluido el marcador final de frase (punto o 。) en los clips evaluados.
- Procesamiento de audio de hasta 327,68 segundos por invocacion mediante ventanas fijas de 16.384 frames.
- Manejo correcto de audio de duracion variable gracias a la entrada de longitud valida (`valid_frames`) y a la salida `valid_output_frames`.
- Inferencia en dispositivo sobre Apple Silicon mediante Core ML, con unidades de computo recomendadas CPU y GPU (`cpu-gpu`).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion local en Macs con Apple Silicon: el modelo permite dictar o transcribir audio sin enviar datos a la nube, aprovechando el formato Core ML y la palettization de 8 bits para reducir el peso del paquete a 0,7 GB.
- Subtitulado de videos en siete idiomas: con ventanas de hasta 327 segundos se puede procesar cada segmento de un video y obtener texto con puntuacion y mayusculas, util para generar ficheros de subtitulos en pipelines de postproduccion.
- Actas y notas de reunion multilingues: la ventana larga permite transcribir una reunion completa en una sola invocacion, con soporte para participantes que hablen espanol, ingles, frances o aleman en el mismo audio.
- Atencion al cliente y centros de contacto: transcripcion en local de llamadas grabadas para analitica y control de calidad, sin salida de datos a terceros, adecuada para entornos con requisitos de privacidad.
- Accesibilidad y dictado por voz en aplicaciones macOS: integracion del paquete Core ML en apps nativas que necesiten entrada por voz en varios idiomas, con el extractor de features de Granite-MLX en Swift.
- Investigacion en ASR en dispositivo: banco de pruebas para medir el impacto de la palettization de 8 bits y del enmascaramiento por longitud valida frente a la inferencia oficial de IBM, comparando las transcripciones sobre corpus propios.
- Procesamiento por lotes de archivos de audio en servidores macOS: uso del ejemplo en Python con el procesador de Hugging Face para generar features y llamar al modelo Core ML en flujos automatizados de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una comparacion de fidelidad: la version con mascara coincide con la inferencia oficial de IBM en el marcador final de frase en 141 de 141 clips de su corpus, mientras que la version sin mascara en fp16 lo pierde en 119 de 141. No hay datos de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el paquete pesa 0,7 GB en disco con pesos de 8 bits; la memoria en ejecucion depende del grafo Core ML y del buffer de entrada de 16.384 x 320 features en fp16, no cuantificado en la informacion disponible.
- GPU recomendadas: Macs con Apple Silicon (familia M); el autor recomienda unidades de computo CPU y GPU (`cpu-gpu`) y no ha medido el rendimiento en Neural Engine.
- Compatibilidad con GPU de consumo: si, en Macs con Apple Silicon; no esta pensado para GPUs NVIDIA ni para hardware x86.
- Opciones de despliegue: Core ML en macOS 15 o superior; el ejemplo en Python del repositorio y el `GraniteFeatureExtractor` de Granite-MLX en Swift para el frontend. La release fijada de Granite-MLX (`7ad6b19`) no carga todavia este `model_type`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC CoreML masked 8-bit (este) | 470 M | 327,68 s (16.384 frames) | 7 idiomas | Apache 2.0 | Core ML, 8 bits |
| Granite Speech 5.0 470M TurboCTC (IBM, original) | 470 M | 327,68 s (16.384 frames) | 7 idiomas | Apache 2.0 | safetensors (formato original) |
| Granite Speech 5.0 470M TurboCTC CoreML sin mascara (mismo autor) | 470 M | 327,68 s (16.384 frames) | 7 idiomas | Apache 2.0 | Core ML, fp16 |
| Granite Speech 5.0 470M TurboCTC-nc (IBM) | 470 M | no disponible | solo ingles | CC-BY-NC-SA-4.0 | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros sistemas ASR comparables con datos verificables. La diferencia clave entre las variantes Core ML es el enmascaramiento por longitud valida y la precision de pesos; la variante `-nc` de IBM es un modelo distinto, solo en ingles y con licencia no comercial, que no se uso en esta conversion.

## Limitaciones y advertencias

- Conversion no oficial: IBM no ha revisado ni respaldado este repositorio; todos los creditos del modelo pertenecen a IBM Granite.
- Requiere un cargador que soporte el `model_type` `granite_speech5_coreml_ctc_masked`; la release fijada de Granite-MLX (`7ad6b19`) solo acepta `granite_speech5_coreml_ctc` y pasa una sola entrada, por lo que no carga este paquete.
- Guard obligatorio para el consumidor: hay que pasar el numero real de frames y comprobar que 1 <= T <= 16384 antes de la llamada, troceando audio mas largo. Fuera de ese rango el numero de salidas no es fiable: `valid_frames` 20000 devuelve `valid_output_frames` 5000, mas que los 4096 frames de salida.
- El frontend de extraccion de features no esta en el grafo: debe calcularse con el procesador de Hugging Face en Python o con `GraniteFeatureExtractor` en Swift.
- Solo funciona en macOS 15 o superior con Core ML; no es portable a otros runtimes ni a GPUs no Apple.
- La palettization de 8 bits puede introducir degradacion de transcripcion respecto al modelo original en fp16; el autor solo documenta la coincidencia en el marcador final de frase, no el WER global.
- Riesgo de alucinacion y errores en audio con ruido, acentos no cubiertos o idiomas fuera de los siete soportados.
- No se han publicado sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la redistribucion debe incluir copia de la licencia y aviso de cambios, tal como hace el repositorio con `LICENSE` y `MODIFICATIONS.md`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-masked-8bit
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Revision fijada del modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/tree/91dcb0605daf65f88dbb04fef015c423241d941d
- Model card de IBM en la revision fijada: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/blob/91dcb0605daf65f88dbb04fef015c423241d941d/README.md
- Modelo IBM solo en ingles con licencia no comercial: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc-nc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
