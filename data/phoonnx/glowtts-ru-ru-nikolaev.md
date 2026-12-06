# Phoonnx/glowtts-ru-ru-nikolaev

## Resumen

Glow-TTS ru-RU Nikolaev es un modelo de sintesis de voz (text-to-speech) para ruso, empaquetado en formato ONNX por Phoonnx a partir del modelo original publicado por Rhasspy dentro del proyecto Larynx v1.0. No es un modelo de lenguaje generativo ni un transformer autoregresivo: es un sistema TTS de dos etapas compuesto por un modelo acustico Glow-TTS que convierte fonemas en espectrogramas y un vocoder HiFi-GAN que transforma esos espectrogramas en audio. El repositorio pesa aproximadamente 0,1 GB y esta pensado para inferencia ligera en CPU o GPU de gama baja.

Su relevancia actual es practica: permite dotar de voz rusa a asistentes de voz open source como OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, sin depender de servicios en la nube. El modelo trabaja con fonemas gruut en alfabeto IPA como entrada de texto, lo que exige un front-end de normalizacion y fonemizacion (scriptconv) antes de la sintesis.

La ficha se basa unicamente en la model card y los metadatos del repositorio de Hugging Face; no se han publicado resultados de benchmarks ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; no disponible la longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small (Phoonnx) |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que aprende una asignacion biyectiva entre fonemas y espectrogramas mel, con alineamiento monotono aprendido (sin necesidad de atencion autoregresiva ni de alineamientos externos). Genera el espectrograma de forma paralela, lo que reduce la latencia frente a modelos autoregresivos tipo Tacotron. En este repositorio, el modelo acustico se distribuye como grafo ONNX y se complementa con el vocoder HiFi-GAN `hifigan-multi-vctk-small`, que convierte el espectrograma en forma de onda.

El modelo procede del proyecto Larynx v1.0 de Rhasspy, que entreno voces multilingues sobre corpus publicos y fonemizacion gruut. No se dispone en la informacion proporcionada de datos sobre el numero de tokens, composicion del dataset, horas de audio de entrenamiento ni si se aplicaron tecnicas de RLHF o ajuste fino perceptual. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, que no aplican a este tipo de arquitectura.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto plano, con salida en fichero WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Normalizacion de texto previa a la sintesis (numeros, abreviaturas) a traves del front-end scriptconv.
- Generacion de espectrogramas mel y sintesis de audio mediante vocoder HiFi-GAN.
- Integracion como plugin TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es un modelo multilingue: solo ruso.
- No dispone de modo thinking ni capacidades de generacion de codigo o matematicas.

## Casos de uso

- Asistentes de voz domoticos en ruso: integrar el modelo como modulo TTS en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`, configurando la voz `larynx/ru-ru-nikolaev-glow_tts` en `mycroft.conf`. Su tamano reducido (~0,1 GB) permite ejecutarlo en dispositivos de borde.
- Lectura de notificaciones y alertas: sintetizar mensajes cortos generados por un sistema de monitorizacion o domotica en ruso, con latencia baja gracias a la generacion paralela de espectrogramas de Glow-TTS.
- Accesibilidad: convertir texto de interfaces, documentos o correos en audio para usuarios rusoparlantes con discapacidad visual, desplegando el modelo en local sin enviar datos a terceros.
- Audiolibros y contenido narrado de frases cortas: generar locuciones para fragmentos de texto en pipelines por lotes, aceptando la necesidad de dividir el texto en frases por la ausencia de contexto largo documentado.
- Prototipado de interfaces conversacionales: validar flujos de voz en ruso en entornos de desarrollo antes de invertir en voces comerciales o modelos mas grandes.
- Investigacion en TTS: usar el modelo como referencia reproducible de Glow-TTS + HiFi-GAN en ONNX para comparar latencia, calidad y consumo frente a otros sistemas en CPU.
- Generacion de avisos en kioscos o sistemas embebidos: sintetizar mensajes predefinidos en dispositivos con recursos limitados, dado el reducido peso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repositorio (~0,1 GB en ONNX) es previsible que quepa en GPUs con 2-4 GB, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. Por la naturaleza del modelo (Glow-TTS + HiFi-GAN small), es adecuado para CPU y GPUs de gama baja; no requiere A100 ni H100.
- GPU de consumo: probablemente compatible con GTX 1050, GTX 1650, RTX 3050 o superiores, y con inferencia en CPU, si bien no hay datos oficiales de compatibilidad.
- Opciones de despliegue: `phoonnx` (Python) con el extra `scriptconv[gruut]`; plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS ru-RU Nikolaev (este) | Glow-TTS + HiFi-GAN, ONNX | ruso | ~0,1 GB | other (sin registrar) | Hugging Face (Phoonnx) |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + vocoder | varios idiomas | variable | depende de la voz upstream | GitHub Rhasspy (releases) |
| Piper (rhasspy/piper) | VITS, ONNX | multilingue | variable | MIT (proyecto) | Hugging Face / GitHub |

La comparativa se limita a alternativas del mismo ecosistema porque no se dispone de datos de rendimiento del modelo. Piper es el sucesor practico de Larynx en el ecosistema Rhasspy y suele ofrecer mejor calidad con formatos ONNX similares; la eleccion entre ambos depende del idioma y de la voz concreta, no de benchmarks publicados en esta ficha.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release upstream antes de usarlo. No se garantiza el uso comercial.
- Sesgos: no documentados; al entrenarse sobre un corpus concreto, la voz puede reflejar caracteristicas del hablante y del dataset original (voz Nikolaev), sin diversidad de acentos ni generos.
- Riesgo de alucinacion: en TTS se traduce en prosodia incorrecta, pronunciacion erronea de palabras fuera del lexico o artefactos acusticos, especialmente con texto no normalizado.
- Limitaciones de idioma: solo ruso (ru-RU); no soporta otros idiomas ni cambio de voz.
- Dependencia del front-end: requiere fonemizacion gruut y normalizacion scriptconv; texto mal normalizado produce fonemas incorrectos.
- Longitud de entrada: no se documenta la longitud maxima de frase; conviene dividir textos largos en fragmentos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (MOS) ni de latencia en la informacion disponible.
- Modelo heredado: Larynx v1.0 es un proyecto antiguo; para nuevos desarrollos conviene evaluar Piper u otras alternativas mantenidas.
- Uso en produccion: verificar la licencia upstream, la calidad de la voz en el dominio concreto y el coste de CPU antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-ru-ru-nikolaev
- Upstream Larynx v1.0 (release): https://github.com/rhasspy/larynx/releases/download/v1.0/ru-ru_nikolaev-glow_tts.tar.gz
- Repositorio Larynx: https://github.com/rhasspy/larynx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
