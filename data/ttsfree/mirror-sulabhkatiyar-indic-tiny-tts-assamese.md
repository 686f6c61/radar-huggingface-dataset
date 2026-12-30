# ttsfree/mirror-sulabhkatiyar-indic-tiny-tts-assamese

## Resumen

Réplica (mirror) sin modificar del modelo de síntesis de voz `sulabhkatiyar/indic-tiny-tts-assamese`, un sistema TTS de tamano reducido para asamés desarrollado por Sulabh Katiyar. El repositorio, publicado por ttsfree, conserva los ficheros de ejecución que consume la aplicación TTSFree4U para garantizar que las voces sigan funcionando si el repositorio de origen se mueve o desaparece. El modelo genera audio a 24 kHz a partir de texto en asamés con dos voces (femenina y masculina).

Tecnicamente es un TTS en dos etapas: un modelo acústico basado en Matcha-TTS (encoder de texto y decoder de flujo, exportados a ONNX) que predice mel-espectrogramas, seguido de un vocoder Vocos (`charactr/vocos-mel-24khz`) que los convierte en forma de onda. El modelo acústico se entrenó desde cero sobre el subconjunto asamés del corpus Rasa de AI4Bharat.

Su relevancia es acotada pero clara: es una alternativa abierta y ligera (pesos en safetensors y grafos ONNX int8) para síntesis de voz en un idioma de bajos recursos como el asamés, con licencia CC BY 4.0 y sin dependencia de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: modelo acústico Matcha-TTS (encoder de texto + decoder de flujo probabilístico, tipo flow matching) y vocoder Vocos (mel a forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de voz; trabaja por fragmentos de texto) |
| Tipos de cuantizacion | Grafos ONNX int8 (via bbnb-news/native-voices); pesos acústicos en safetensors sin cuantizar disponibles |
| Idiomas soportados | Asamés (entrada en escritura asamés; entrada romanizada opcional y desactivada por defecto) |
| Licencia | CC BY 4.0 (pesos del modelo acústico); MIT (vocoder Vocos y codigo Python); CC BY-SA 4.0 en tablas de entrada romanizada |
| Formato de pesos | `model.safetensors`, `vocoder.safetensors`, `onnx/text_encoder.onnx`, `onnx/flow_decoder.onnx`, `onnx/vocoder.onnx` |

## Arquitectura y entrenamiento

El modelo acústico sigue la arquitectura Matcha-TTS: un encoder que procesa el texto normalizado y un decoder de flujo que genera mel-espectrogramas, exportados ambos como grafos ONNX (`text_encoder.onnx` y `flow_decoder.onnx`). El vocoder es una copia sin cambios de `charactr/vocos-mel-24khz` (MIT, entrenado sobre LibriTTS), también en ONNX. Existe ademas una variante con grafos int8 publicada por `bbnb-news/native-voices` (CC BY 4.0).

Los pesos del modelo acústico se entrenaron desde cero sobre la parte asamés del corpus Rasa de AI4Bharat (CC BY 4.0), con dos voces (femenina y masculina). El preprocesado incluyó: remuestreo de 48 kHz a 24 kHz, eliminación de grabaciones con estilo emocional y de clips fuera del rango 0,5 s - 20 s, normalización de texto (NFC, números escritos con palabras), descarte de filas cuyo texto no se podía leer en escritura asamés y filtrado de clips que fallaban una comprobación automática de reconocimiento de voz (1,78 % descartado en la voz femenina y 4,98 % en la masculina). El pipeline de normalización textual incluye lexicones derivados de IndicXlit (MIT), CMUdict (BSD), tablas de numeros de indic-numtowords (MIT) y tablas romanizadas opcionales basadas en Dakshina y Aksharantar (CC BY-SA 4.0).

## Capacidades

- Síntesis de voz (texto a audio) en asamés a 24 kHz con dos voces, femenina y masculina.
- Normalizacion de texto en asamés: NFC, expansion a palabras de numeros y transliteracion de palabras latinas documentadas en el lexicon.
- Entrada romanizada opcional (desactivada por defecto; requiere activar la opcion en el paquete).
- Inferencia en CPU mediante grafos ONNX int8, sin GPU.
- Replica byte a byte de los ficheros del repositorio original con hashes SHA-256 verificados.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es exclusivamente un modelo de voz.

## Casos de uso

- Lectura de contenidos en asamés: convertir articulos, noticias o documentacion a audio para audiolibros o archivos accesibles, aprovechando que el modelo esta disenado para escritura asamés y normaliza numeros.
- Pendrive o dispositivo offline de aprendizaje: ejecutar los grafos ONNX int8 en CPU (por ejemplo, en un Raspberry Pi) para que estudiantes aprendan asamés sin conexion.
- Sistemas de megafonia y avisos publicos: generar avisos pregrabados en asamés para entornos sanitarios, transporte o administracion local donde se necesita una voz rapi,e.
- Preprocesado de datos de voz: generar audio sintetico etiquetado para aumentacion de datos de investigacion en un idioma de bajos recursos, con licencia CC BY 4.0 que permite redistribucion con atribucion.
- Pruebas de regresion de pipelines TTS: usar el modelo y el vocoder como referencia pequena y determinista en tests automaticos de sistemas de voz multilingues.
- Prototipado de interfaces de accesibilidad: integrar la síntesis en aplicaciones orientadas a personas con discapacidad visual que lean textos en asamés a traves de un servicio web ligero.
- Espejo como respaldo operativo: la propia replica sirve para garantizar la continuidad de una aplicacion de terceros (TTSFree4U) si el repositorio original se elimina o cambia; util para quien dependa de la disponibilidad de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeno (el repositorio espejo ocupa 0,0 GB de espacio visible, solo metadatos y un lexicon), por lo que en práctica cabe en memoria de CPU.
- Ejecucion en CPU: los grafos ONNX int8 de `bbnb-news/native-voices` estan pensados para inferencia nativa en CPU.
- GPU recomendadas: no disponible; cualquier GPU consumer o profesional puede ejecutar ONNX Runtime, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (grafos `onnx/text_encoder.onnx`, `onnx/flow_decoder.onnx` y `onnx/vocoder.onnx`) y el paquete Python `indic_tiny_tts` incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (indic-tiny-tts-assamese) | TTS acustico + vocoder Vocos | Asamés | no disponible (descrito como "tiny") | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face, espejo ttsfree |
| Modelos TTS de AI4Bharat (por ejemplo, Indic-TTS) | TTS para lenguas indias | Multiples lenguas indias, incluido asamés | no disponible | variada segun modelo | Hugging Face / AI4Bharat |
| Vocos `charactr/vocos-mel-24khz` | Solo vocoder, requiere mel-spectrograma | Ingles (LibriTTS) | no disponible | MIT | Hugging Face |
| Matcha-TTS | TTS de referencia (arquitectura base) | Ingles y otros | no disponible | MIT (codigo) | GitHub |

La comparacion de rendimiento con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una replica de solo mantenimiento: el autor del repositorio (ttsfree) no ha entrenado el modelo y no garantiza actualizaciones.
- Solo cubre un idioma (asamés) y dos voces; no hay datos de calidad, inteligibilidad ni naturalidad publicados.
- Riesgo de pronunciacion incorrecta en palabras fuera del lexicon, cifras, abreviaturas o texto romanizado no documentado.
- La entrada romanizada usa datos CC BY-SA 4.0: si se activa, el uso compartido puede requerir atribucion y comparticion bajo la misma licencia.
- Obligaciones de atribucion: CC BY 4.0 exige citar el modelo y el corpus Rasa; ademas hay que mantener las atribuciones de Vocos, IndicXlit, CMUdict, indic-numtowords, Dakshina y Aksharantar.
- Advertencia expresa de no suplantar a los hablantes originales del dataset Rasa; los nombres de voz los asigna TTSFree4U.
- Las etiquetas de idioma del repositorio espejo aparecen como "no disponibles"; la compatibilidad con asamés se deduce de la model card del origen.
- Sin informacion sobre sesgos, robustez ante ruido o comportamiento en produccion; se recomienda validar en propio entorno antes de desplegar.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-sulabhkatiyar-indic-tiny-tts-assamese
- Repositorio de origen: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Paper Rasa (INTERSPEECH 2024): citado en la model card; enlace no disponible
- Vocos (charactr): https://huggingface.co/charactr/vocos-mel-24khz
- Vocos (codigo): https://github.com/gemelo-ai/vocos
- Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- Grafos int8 (bbnb-news/native-voices): https://huggingface.co/bbnb-news/native-voices
- IndicXlit: https://github.com/AI4Bharat/IndicXlit
- CMUdict: https://github.com/cmusphinx/cmudict
- Dakshina dataset: https://github.com/google-research-datasets/dakshina
- Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
