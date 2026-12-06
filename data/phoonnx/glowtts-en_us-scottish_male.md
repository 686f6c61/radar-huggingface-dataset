# Phoonnx/glowtts-en_us-scottish_male

## Resumen

GlowTTS-en_us-scottish_male es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo genera espectrogramas a partir de fonemas IPA en ingles estadounidense con una voz masculina de acento escoces, y requiere un vocoder externo (hifigan-multi-vctk-small) para convertir el espectrograma en audio.

Se trata de un modelo de voz concreto, no de un modelo de lenguaje: su funcion es la sintesis de habla a partir de texto, con una unica voz y un unico idioma (en-US). El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el tamano compacto tipico de los modelos Glow-TTS orientados a despliegue en entornos con recursos limitados.

Su relevancia actual radica en su integracion con el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx, lo que permite incorporar sintesis de voz local en asistentes y dispositivos sin depender de servicios en la nube. La licencia no esta registrada en el repositorio, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, generacion de espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder asociado | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que transforma directamente una secuencia de fonemas en un espectrograma mel, sin necesidad de un modelo de alineamiento externo ni de atencion autoregresiva. La alineacion entre texto y audio se resuelve mediante busqueda de alineamiento monotono (MAS, monotonic alignment search), lo que permite un entrenamiento paralelo y una inferencia rapida y determinista. El modelo produce espectrogramas que posteriormente son convertidos a forma de onda por el vocoder HiFi-GAN (en este caso, la variante hifigan-multi-vctk-small).

El modelo original procede del proyecto Larynx de Rhasspy (version 1.0), entrenado sobre corpus de voz en ingles con acento escoces masculino. Phoonnx no ha reentrenado el modelo: se limita a exportarlo a ONNX y empaquetarlo junto con la configuracion de fonemizacion gruut. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino, ya que la model card no los detalla.

La innovacion tecnica destacable es la cadena de procesamiento completo: scriptconv normaliza el texto y lo convierte a fonemas IPA mediante GruutPhonemizer, el modelo Glow-TTS genera el espectrograma y el vocoder HiFi-GAN produce el audio final. Todo el pipeline se ejecuta en local mediante ONNX Runtime.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con vocoder HiFi-GAN.
- Fonemizacion de entrada mediante gruut en alfabeto IPA.
- Voz masculina con acento escoces (una unica voz empaquetada).
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion local en Python mediante la libreria phoonnx y ONNX Runtime.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de capacidades multilingues: solo en-US.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y proporciona respuestas habladas sin conexion a internet, adecuado para dispositivos con privacidad estricta.
- Lectura de notificaciones y alertas en sistemas embebidos: su tamano reducido (0,1 GB) y la ejecucion via ONNX Runtime permiten integrarlo en Raspberry Pi y dispositivos de bajo consumo para anuncios de voz.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en aplicaciones de escritorio o lectores de pantalla que requieran una voz masculina con acento escoces concreto.
- Generacion de audio para prototipos y demos: creacion rapida de locuciones en ingles para maquetas de aplicaciones, videos de prueba o entornos de desarrollo sin coste de API.
- Sistemas de megafonia o avisos automatizados: sintesis de mensajes pregrabados en ingles para entornos controlados donde se requiera una voz consistente y determinista.
- Investigacion en TTS y evaluacion de pipelines: servir como referencia de un modelo Glow-TTS empaquetado en ONNX para comparar latencia, calidad y flujo de fonemizacion frente a otros modelos.
- Integracion en pipelines de agentes conversacionales: combinado con un LLM que genere texto, el modelo aporta la capa de salida de voz en un asistente totalmente local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) y la naturaleza de Glow-TTS, la huella de memoria es reducida y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente si en cualquier GPU moderna, aunque no hay datos oficiales de rendimiento en GPU.
- Opciones de despliegue: libreria phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Vocoder | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/glowtts-en_us-scottish_male | Glow-TTS | en-US | hifigan-multi-vctk-small | ONNX | other (sin registrar) | Hugging Face |
| Otros modelos Glow-TTS de la coleccion Phoonnx | Glow-TTS | en-US (distintas voces) | HiFi-GAN | ONNX | other | Hugging Face |
| VITS / Piper (Rhasspy) | VITS | multiidioma | integrado | ONNX | MIT (segun proyecto) | Hugging Face / GitHub |

La comparativa se limita a alternativas del mismo ecosistema, ya que no se dispone de datos de rendimiento para comparar metricas objetivas (MOS, latencia) con otros modelos TTS.

## Limitaciones y advertencias

- Una unica voz y un unico idioma (en-US con acento escoces masculino); no es multilingue ni permite cambio de hablante.
- La licencia aparece como "other" sin registro explicito; la model card advierte de que se consulte la release upstream antes de usarlo. No se garantiza el uso comercial.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Depende de un vocoder externo (hifigan-multi-vctk-small) que phoonnx descarga junto con la voz; un fallo en esa descarga impide la sintesis.
- La calidad de la sintesis depende de la fonemizacion gruut; textos con siglas, numeros o nombres propios pueden pronunciarse de forma incorrecta.
- Riesgo de alucinacion acustica: el modelo puede generar artefactos o prosodia incorrecta en frases largas o con puntuacion atipica.
- No hay datos publicados de benchmarks, latencia ni calidad subjetiva (MOS), lo que dificulta evaluar su idoneidad en produccion.
- El modelo no ha sido reentrenado por Phoonnx; cualquier sesgo presente en el corpus original de Larynx se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-scottish_male
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Release upstream de Larynx (Rhasspy): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_scottish_english_male-glow_tts.tar.gz
