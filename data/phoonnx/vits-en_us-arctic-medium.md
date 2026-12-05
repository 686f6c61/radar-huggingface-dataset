# Phoonnx/vits-en_us-arctic-medium

## Resumen

vits-en_us-arctic-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo convierte texto en ingles estadounidense en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA en lugar de texto crudo, lo que simplifica el front-end y reduce la variabilidad de la entrada.

El modelo procede del repositorio upstream rhasspy/piper-voices, en la ruta en/en_US/arctic/medium, y se distribuye bajo licencia MIT. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que corresponde a un modelo de voz de tamano medio (categoria "medium" en la nomenclatura de Piper) optimizado para inferencia en CPU y en dispositivos de recursos limitados.

Su relevancia actual reside en que permite integrar sintesis de voz local, sin dependencia de servicios en la nube, en asistentes de voz open source como OVOS (Open Voice OS), mediante el plugin ovos-tts-plugin-phoonnx. No es un modelo de lenguaje ni un modelo multimodal: es un sintetizador acustico especializado, y su evaluacion debe hacerse en terminos de calidad de audio, latencia y facilidad de despliegue, no de razonamiento o generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no documenta variantes) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Autor upstream | Rhasspy (piper-voices) |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional condicionado por texto, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdida adversarial condicionada. El resultado es un modelo que genera formas de onda directamente a partir de la representacion fonetica, sin necesidad de un vocoder neuronal separado en tiempo de inferencia. La variante "medium" de Piper corresponde a un compromiso entre calidad y velocidad, pensado para ejecucion en CPU.

El modelo no procesa texto en bruto: phoonnx delega la normalizacion y la conversion a fonemas en la libreria scriptconv, que emplea EspeakPhonemizer del modulo scriptconv_copyleft.phonemizers.mul (extra scriptconv[espeak]). Esto implica que la calidad de la sintesis depende de la correcta instalacion de espeak-ng o del port espyak; el autor advierte que algunos fonemas de espyak difieren de los de espeak-ng y pueden provocar pronunciaciones incorrectas en ciertas palabras.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset (el nombre "arctic" sugiere el corpus Arctic, pero no se confirma en la model card), ni sobre el uso de técnicas de alineamiento o fine-tuning adicionales. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control fino de la pronunciacion si se generan los fonemas manualmente.
- Ejecucion local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con OVOS a traves del plugin ovos-tts-plugin-phoonnx, seleccionable en mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js, con demo en vivo en tigregotico.pt/demo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de codigo: es exclusivamente un modelo TTS.
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada a en-US; no se documentan otras variantes en este repositorio.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se instala como plugin de TTS y se selecciona con la voz `piper/en_US-arctic-medium` en `mycroft.conf`, permitiendo respuestas habladas sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en sistemas embebidos: al ejecutarse en CPU con pesos ONNX de ~0,1 GB, cabe en dispositivos tipo Raspberry Pi y puede sintetizar mensajes cortos bajo demanda.
- Accesibilidad para aplicaciones de escritorio: integracion via phoonnx en Python para leer en voz alta contenido de interfaz, documentos o correos, con control de pronunciacion mediante fonemas IPA.
- Prototipado rapido de interfaces conversacionales: el pipeline `TTSModelManager` permite cargar la voz y generar WAV en pocas lineas, util para validar flujos de dialogo antes de invertir en voces de mayor calidad.
- Síntesis en el navegador con phoonnx.js: la demo en vivo permite generar audio en cliente sin backend, adecuada para aplicaciones web de lectura o tutoriales interactivos.
- Generacion de audiolibros o contenido narrado de bajo coste: para textos en ingles estadounidense y con requisitos de calidad moderados, el modelo ofrece una alternativa local sin cuotas de API.
- Pruebas automatizadas de pipelines de voz: al ser determinista en la entrada fonetica, sirve para validar la integracion de TTS en sistemas de test de asistentes sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (Mean Opinion Score), MCD (Mel-Cepstral Distortion) ni comparaciones con otras voces de Piper. Tampoco se documentan latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso general; el modelo esta pensado para CPU mediante ONNX Runtime. En GPU, el consumo seria minimo (por debajo de 1 GB), aunque no se documenta soporte GPU especifico.
- GPU recomendadas: no disponibles; el modelo no requiere GPU.
- Cabe en cualquier GPU consumer e integrada, asi como en CPU de escritorio y en placas tipo Raspberry Pi, dado el tamano de ~0,1 GB.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles. La latencia dependera del hardware y de la longitud de la frase; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-arctic-medium (este) | VITS | en-US | ~0,1 GB | MIT | ONNX | Hugging Face, via phoonnx |
| Otras voces Piper en_US (p. ej. lessac, ryan) | VITS | en-US | variable (low/medium/high) | MIT (segun upstream) | ONNX | rhasspy/piper-voices |
| Coqui TTS (modelos VITS) | VITS / otros | multiidioma | variable | MPL-2.0 / otras | varios | Coqui TTS |
| Kokoro TTS | arquitectura propia | en y otros | variable | Apache-2.0 | ONNX/PyTorch | Hugging Face |

La comparacion con otras voces Piper es la mas directa: comparten arquitectura y formato, y se diferencian por la voz y la calidad (low, medium, high). No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es adecuado para otros idiomas sin un modelo distinto.
- La calidad de pronunciacion depende de espeak-ng; el uso del port espyak puede producir errores en algunas palabras, segun advierte el autor.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre un corpus concreto (probablemente Arctic) puede presentar sesgos de acento o prosodia limitados a ese dominio.
- Riesgo de alucinacion acustica: como todo modelo generativo de voz, puede producir artefactos o pronunciaciones anomalas en entradas fuera de distribucion (simbolos, siglas, numeros mal normalizados).
- La licencia MIT del upstream permite uso comercial, pero conviene verificar los terminos del corpus de entrenamiento original, no documentados en la model card.
- El modelo no incluye front-end de normalizacion de texto: requiere scriptconv y espeak-ng instalados, lo que anade dependencias al despliegue.
- No hay benchmarks publicados, por lo que la calidad objetiva frente a alternativas no puede evaluarse con datos de la ficha.
- El repositorio tiene muy pocas descargas (118) y ningun "like", lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-arctic-medium
- Upstream Piper voices (en_US/arctic/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/arctic/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
