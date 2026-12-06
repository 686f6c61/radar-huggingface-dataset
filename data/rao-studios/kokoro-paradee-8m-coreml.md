# rao-studios/kokoro-paradee-8m-coreml

## Resumen

Kokoro Paradee 8M CoreML es un paquete de voz sintetica para inferencia local en macOS, publicado por Rao Studios bajo licencia Apache 2.0. Se trata de una destilacion del modelo de sintesis de voz Kokoro-82M de hexgrad, reducida a 8 millones de parametros por MithrilMan en el proyecto teacher-in-the-loop, y posteriormente convertida a Core ML (float32, ML programs) por el equipo de Ambient de Rao Studios. El resultado es un modelo TTS de un unico hablante en ingles (`af_heart`) que genera audio a 24 kHz sin enviar datos a ningun servidor.

El modelo no es un transformer de lenguaje al uso, sino un sistema acustico de dos etapas (ParadeeText y ParadeeAcoustic) que predice, para cada fonema, cuantos frames de 25 ms ocupa. Esto permite alinear con exactitud la duracion de cada palabra y sincronizar texto y audio en aplicaciones de narracion. Se distribuye como un conjunto de modelos Core ML compilados, lexicones de pronunciacion (gold y silver para ingles estadounidense y britanico) y un modelo G2P BART para palabras desconocidas.

Su relevancia es practica: demuestra que un TTS de calidad aceptable puede ejecutarse integramente en CPU en un Mac, sin GPU dedicada ni conexion de red, con un peso total de repositorio inferior a 1 GB (el modelo acustico pesa unos 18,8 MB y el de texto unos 12 MB). Es la voz que usa la aplicacion Adverb de Rao Studios para narrar videos y assets de movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paradee (familia de destilacion de Kokoro); dos etapas: ParadeeText y ParadeeAcoustic, mas G2PEncoder/G2PDecoder (BART) para fonemizacion |
| Parametros totales | 8M (modelo estudiante Paradee); pesos acusticos ~18,8 MB y de texto ~12 MB en float32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; admite lineas de cualquier longitud, sin ventanas fijas |
| Tipos de cuantizacion | float32 (ML programs); no se distribuyen variantes cuantizadas |
| Idiomas soportados | ingles (voz `af_heart`, acento estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`mlmodelc` compilado, `model.mil` + `weight.bin`); JSON para lexicones y vocabulario |

## Arquitectura y entrenamiento

El modelo es una destilacion teacher-in-the-loop de Kokoro-82M v1.0, concretamente de su voz `af_heart`. El estudiante Paradee de 8M parametros fue entrenado por MithrilMan (repositorio `teacher-in-the-loop`, commit `115a6c04`), y Rao Studios lo convirtio a Core ML sobre el grafo Paradee v1.0 de FluidInference, eliminando el filtro de phase-lock y verificando la paridad numerica contra el modelo PyTorch antes de publicar. No hubo reentrenamiento ni edicion de pesos en esta publicacion: solo compilacion a Core ML y adicion de licencia y model card.

La inferencia se organiza en dos modulos. ParadeeText procesa los identificadores de fonemas; ParadeeAcoustic genera la forma de onda y reporta la duracion de cada fonema en frames de 25 ms. La fonemizacion se realiza en Swift: primero se consultan los lexicones `us_gold`, `us_silver`, `gb_gold` y `gb_silver`, y para palabras desconocidas se usa un modelo BART G2P (G2PEncoder/G2PDecoder) con una cache de 178.000 palabras. No se emplea espeak. El front end y el G2P provienen de FluidInference/kokoro-82m-coreml.

## Capacidades

- Sintesis de voz en ingles con una unica voz (`af_heart`) a 24 kHz.
- Generacion de audio de cualquier longitud de linea, sin ventanas fijas de contexto.
- Prediccion de duraciones por fonema en frames de 25 ms, lo que permite alinear texto y audio con exactitud a nivel de palabra.
- Control de velocidad de habla bajo peticion (habla mas rapida).
- Fonemizacion integrada para ingles estadounidense y britanico mediante lexicones y G2P neuronal para palabras fuera de lexico.
- Inferencia completamente local en CPU, sin llamadas de red.
- Integracion con la aplicacion Adverb (macOS) y con Ambient.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Narracion de videos en macOS: Adverb usa el modelo para locutar cada voz en off y sincronizar la aparicion del texto en pantalla con la primera palabra, gracias a las duraciones por fonema que reporta el modelo.
- Generacion de assets de movimiento con voz: el paquete se integra en el flujo de creacion de un mes de assets de movimiento de Rao Studios, donde cada pieza necesita una locucion consistente y sin latencia de red.
- Aplicaciones de accesibilidad offline: lectura en voz alta de documentos o interfaces en un Mac sin conexion, con tiempos de palabra exactos para resaltar el texto leido.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz TTS local para probar asistentes o agentes sin depender de APIs externas ni costes por caracter.
- Sincronizacion labial y subtitulado automatico: las duraciones por fonema permiten generar marcas de tiempo por palabra para animacion o subtitulos en pipelines de postproduccion.
- Educacion y aprendizaje de ingles: lectura de textos con velocidad ajustable y acento estadounidense consistente, util para materiales de practica de pronunciacion.
- Integracion en apps de terceros para macOS: al ser Core ML y Apache 2.0, puede embeberse en aplicaciones Swift que requieran TTS on-device sin enviar texto del usuario a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, similitud de hablante) ni comparaciones numericas con el modelo profesor Kokoro-82M. Solo se menciona que se verifico la paridad numerica contra el modelo PyTorch antes de publicar, sin cifras asociadas.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante Core ML (ML programs en float32). El peso conjunto de los modelos acustico y de texto ronda los 31 MB, mas lexicones y cache que elevan el repositorio a menos de 1 GB.
- GPU recomendadas: no requiere GPU. Esta disenado para CPU en Mac; no se documenta soporte de aceleracion por GPU o Neural Engine en la informacion disponible.
- Cabe en cualquier Mac consumer: el requisito es macOS con soporte de Core ML; no se especifica version minima.
- Opciones de despliegue: Core ML de forma nativa (integracion en apps Swift), con el front end de fonemizacion en Swift. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / longitud | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro Paradee 8M CoreML (este) | 8M | lineas de cualquier longitud | en | Apache 2.0 | Core ML |
| hexgrad/Kokoro-82M | 82M | no disponible | multiple | Apache 2.0 | PyTorch/safetensors |
| FluidInference/kokoro-82m-coreml | 82M | no disponible | en | Apache 2.0 | Core ML |
| MithrilMan/teacher-in-the-loop | 8M | no disponible | en | Apache 2.0 | PyTorch |

La comparativa se limita a la linea genealogica del modelo, ya que la informacion disponible no incluye datos de rendimiento de alternativas externas. Frente a Kokoro-82M, este paquete reduce el tamano en un orden de magnitud (8M frente a 82M) a costa de una unica voz y de un ambito linguistico restringido al ingles. Frente a la version Core ML de FluidInference, incorpora el estudiante destilado y el front end G2P, pero no se dispone de datos que permitan comparar calidad subjetiva.

## Limitaciones y advertencias

- Una sola voz (`af_heart`) y un solo idioma (ingles); no hay soporte multilingue ni cambio de hablante.
- Al ser una destilacion de 8M parametros, es esperable una calidad inferior a la del profesor Kokoro-82M, aunque no se aportan metricas que lo cuantifiquen.
- El modelo solo se distribuye en float32 para Core ML; no hay variantes cuantizadas ni formatos alternativos (GGUF, safetensors) en el repositorio.
- Depende del ecosistema Apple: Core ML y macOS. No es portable a Linux o Windows sin reconversion.
- La fonemizacion depende de lexicones y de un G2P neuronal; palabras muy tecnicas o nombres propios pueden pronunciarse de forma incorrecta.
- No se documentan sesgos especificos, pero al derivar de una unica voz de Kokoro hereda las caracteristicas de ese hablante sintetico.
- Riesgo de alucinacion acustica no evaluado en la informacion disponible; no hay estudios de robustez ante texto anomalo.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo `LICENSE-teacher-in-the-loop`.
- No se especifican requisitos minimos de macOS ni latencias, lo que dificulta planificar produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rao-studios/kokoro-paradee-8m-coreml
- Modelo base (estudiante): https://huggingface.co/MithrilMan/teacher-in-the-loop
- Profesor Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Front end y G2P de referencia: https://huggingface.co/FluidInference/kokoro-82m-coreml
- Aplicacion Adverb: https://github.com/rao-studios/Adverb
- Ambient: https://ambient.rao.nyc
