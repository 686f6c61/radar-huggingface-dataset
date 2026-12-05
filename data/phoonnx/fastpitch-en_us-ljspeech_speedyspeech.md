# Phoonnx/fastpitch-en_us-ljspeech_speedyspeech

## Resumen

FastPitch en_us ljspeech speedyspeech es un modelo de sintesis de voz (text-to-speech) empaquetado en formato ONNX por Phoonnx a partir del modelo original de Coqui (`tts_models--en--ljspeech--speedy-speech`, publicado en la release v0.6.1 de Coqui TTS). El modelo esta pensado para convertir texto en ingles estadounidense en mel-espectrogramas, que posteriormente son convertidos a audio por el vocoder Vocos de BSC-LT a 22 kHz. La relevancia de este empaquetado esta en la portabilidad: al estar exportado a ONNX, puede ejecutarse sin el framework de entrenamiento original, lo que facilita su integracion en aplicaciones ligeras y en entornos embebidos.

El modelo sigue la arquitectura FastPitch, un transformer no autorregresivo que predice duraciones de fonemas y genera espectrogramas de forma paralela, lo que reduce la latencia frente a modelos autorregresivos tipo Tacotron. El texto de entrada se procesa mediante el fonemizador gruut, que convierte el texto en fonemas IPA antes de alimentar el modelo. El repositorio tiene un tamano de 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos se distribuyen mediante el gestor de modelos de phoonnx en lugar de estar alojados directamente en el repo.

La licencia Apache 2.0 permite uso comercial y modificacion, lo que lo hace atractivo para integrarlo en productos. No obstante, se trata de un modelo de un solo hablante entrenado sobre el corpus LJSpeech, por lo que su calidad y expresividad estan acotadas al dominio de lectura de ese dataset. Este empaquetado concreto acumula 139 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (transformer no autorregresivo para TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no declara variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutado via libreria phoonnx) |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de sintesis de voz no autorregresiva basada en transformer. A diferencia de Tacotron 2, que genera el espectrograma frame a frame de forma secuencial, FastPitch predice en paralelo las duraciones de cada fonema y el mel-espectrograma completo, lo que permite una inferencia mas rapida y estable. El modelo recibe fonemas IPA generados por gruut y produce un mel-espectrograma que el vocoder Vocos (BSC-LT/vocos-mel-22khz, Apache 2.0) transforma en audio a 22 kHz.

El modelo original fue entrenado por Coqui sobre el corpus LJSpeech, un dataset de un solo hablante femenino en ingles estadounidense con alrededor de 24 horas de audio de lectura de libros de dominio publico. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens, la composicion del dataset mas alla de LJSpeech, ni sobre si se aplicaron tecnicas de RLHF o DPO (habituales en TTS). La innovacion principal de este empaquetado es la conversion a ONNX y su integracion en la libreria phoonnx, que gestiona la descarga del vocoder asociado y expone una API de sintesis directa a WAV.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de mel-espectrogramas que se convierten a audio de 22 kHz mediante el vocoder Vocos.
- Ejecucion en formato ONNX, sin dependencia del framework de entrenamiento original de Coqui.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Voz unica de un solo hablante (no soporta clonacion ni multiples voces).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo de sintesis.

## Casos de uso

- Lectura de articulos y documentos: el modelo convierte texto plano en audio de forma rapida gracias a la generacion paralela de FastPitch, adecuado para lectores de pantalla y aplicaciones de accesibilidad en ingles.
- Asistentes de voz embebidos: al ejecutarse en ONNX y con un vocoder ligero, puede desplegarse en dispositivos con recursos limitados para respuestas habladas en asistentes domoticos.
- Integracion en OVOS (Open Voice OS): el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `coqui/en-ljspeech-speedy-speech` en `mycroft.conf` para dotar de voz a un asistente personal.
- Generacion de audiolibros de dominio publico: el modelo esta entrenado sobre LJSpeech (lectura de libros), por lo que su dominio natural es la narracion de texto literario en ingles.
- Prototipado rapido de interfaces de voz: la API de phoonnx permite sintetizar a WAV en pocas lineas de Python, util para validar flujos de voz antes de invertir en modelos mas grandes.
- Pruebas de pipelines de TTS en CI: al ser un modelo pequeno y determinista en formato ONNX, sirve como referencia para tests automatizados de sintesis sin depender de servicios en la nube.
- Educacion y aprendizaje de ingles: la salida de audio clara y de un solo hablante puede emplearse para practicar pronunciacion de texto en ingles estadounidense.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tipo de arquitectura (FastPitch + Vocos) y el tamano del repo (0.0 GB en metadatos), se espera un consumo bajo, pero no se confirma con datos.
- GPU recomendadas: no disponible. Al ejecutarse en ONNX, puede correr en CPU y en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el perfil ligero de FastPitch y Vocos, aunque no se confirma con cifras.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/fastpitch-en_us-ljspeech_speedyspeech | FastPitch + Vocos | en-US | no disponible | Apache 2.0 | ONNX | Hugging Face (139 descargas) |
| Coqui tts_models--en--ljspeech--speedy-speech (original) | FastPitch | en-US | no disponible | Apache 2.0 | Checkpoint Coqui TTS | GitHub releases de Coqui |
| BSC-LT/vocos-mel-22khz | Vocoder (no TTS completo) | no aplica | no disponible | Apache 2.0 | no disponible | Hugging Face |

La comparativa se limita al modelo original de Coqui y al vocoder asociado, ya que no se dispone de datos de otros modelos TTS comparables en la informacion proporcionada. No se dispone de cifras de rendimiento (MOS, latencia) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite clonacion de voz ni seleccion de voces multiples.
- Entrenado exclusivamente sobre LJSpeech (lectura de libros de dominio publico en ingles estadounidense), por lo que puede degradarse con texto fuera de dominio, jerga tecnica, nombres propios o registros conversacionales.
- Solo soporta ingles estadounidense; no hay soporte multilingue declarado.
- Riesgo de errores de pronunciacion en palabras ambiguas u homografos, dependiente del fonemizador gruut.
- No se han publicado benchmarks ni evaluaciones de calidad (MOS) en la informacion disponible, lo que dificulta estimar su calidad subjetiva frente a alternativas.
- El repo de Hugging Face tiene 0.0 GB segun metadatos, lo que sugiere que los pesos no estan alojados directamente; la disponibilidad depende de la infraestructura de phoonnx y del upstream de Coqui.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del vocoder (BSC-LT/vocos-mel-22khz, tambien Apache 2.0) y del dataset LJSpeech antes de un despliegue en produccion.
- Al ser un empaquetado de terceros (Phoonnx) sobre un modelo de Coqui, la mantenibilidad depende de ambos proyectos; Coqui ceso su actividad, lo que puede afectar al soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/fastpitch-en_us-ljspeech_speedyspeech
- Upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--speedy-speech.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion FastPitch de Phoonnx: https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60
- Vocoder Vocos: https://huggingface.co/BSC-LT/vocos-mel-22khz
