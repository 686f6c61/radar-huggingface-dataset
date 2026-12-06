# Phoonnx/glowtts-it_it-riccardo_fasol

## Resumen

Glow-TTS it_IT Riccardo Fasol es un modelo de sintesis de voz (text-to-speech) en italiano empaquetado en formato ONNX por Phoonnx para su libreria de inferencia TTS. El modelo original procede del proyecto Larynx de Rhasspy, una iniciativa de codigo abierto orientada a voces de calidad para asistentes de voz locales, y fue entrenado con la arquitectura Glow-TTS sobre el hablante italiano identificado como "riccardo_fasol". Phoonnx se limita a convertir los pesos originales a ONNX y a integrarlos en su ecosistema de gestion de voces, de modo que puedan ejecutarse en Python y en el asistente OVOS.

La relevancia de este modelo es acotada: no es un TTS generativo de gran escala ni compite con sistemas neuronales modernos de sintesis, sino una voz concreta de un pipeline clasico de dos etapas (espectrograma generado por Glow-TTS y vocoder HiFi-GAN) pensada para despliegue local, bajo consumo y sintesis determinista. Su utilidad practica esta en integrar una voz italiana en asistentes de voz offline, dispositivos embebidos o aplicaciones que no pueden depender de servicios en la nube.

El repositorio ocupa aproximadamente 0,1 GB, tiene 92 descargas y ningun "like", y se publico en noviembre de 2026. La model card no registra licencia concreta ("other" y "no licence is recorded"), lo que constituye el principal obstaculo para su uso comercial sin verificacion previa del release upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | other; la model card indica que no hay licencia registrada y recomienda consultar el release upstream |
| Formato de pesos | ONNX (repositorio empaquetado para phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que transforma fonemas en espectrogramas mel de forma paralela, sin necesidad de atencion autoregresiva ni de alineamientos externos. La alineacion entre texto y audio se aprende mediante busqueda monotona (monotonic alignment search) durante el entrenamiento, lo que permite sintesis rapida y estable en comparacion con arquitecturas autoregresivas como Tacotron 2. La segunda etapa del pipeline es un vocoder HiFi-GAN, en este caso la variante `hifigan-multi-vctk-small`, que convierte el espectrograma en forma de onda de audio.

No se dispone de informacion sobre el numero de horas de audio, la composicion del corpus de entrenamiento, el hablante de origen ni si se aplicaron tecnicas de post-entrenamiento como fine-tuning o ajuste perceptual. El modelo original fue publicado por Rhasspy dentro del release v1.0 de Larynx, y Phoonnx lo ha reempaquetado en ONNX sin cambios documentados en los pesos. La unica innovacion reseñable del empaquetado es la integracion del front-end de texto mediante `scriptconv` y el fonemizador gruut, que normaliza el texto italiano y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Sintesis de voz en italiano (it-IT) a partir de texto plano, con salida en fichero WAV.
- Conversion texto a fonemas mediante gruut (alfabeto IPA) como paso previo a la sintesis.
- Generacion de espectrogramas mel con Glow-TTS y conversion a audio con el vocoder HiFi-GAN.
- Inferencia local en CPU o GPU mediante ONNX Runtime, sin dependencia de servicios externos.
- Integracion con el asistente de voz OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Gestion de voces mediante `TTSModelManager`, que descarga automaticamente el vocoder asociado a la voz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No dispone de modo "thinking" ni de capacidades multimodales.
- No se documentan capacidades de control de prosodia, emocion, velocidad o estilo mas alla de los parametros internos del sintetizador.

## Casos de uso

- Asistentes de voz offline en italiano: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y permite respuestas habladas en local sin enviar texto a la nube, adecuado para domotica y asistentes personales con requisitos de privacidad.
- Lectura de notificaciones y alertas en dispositivos embebidos: al ejecutarse sobre ONNX Runtime y ocupar un repositorio de 0,1 GB, puede desplegarse en Raspberry Pi o hardware de bajos recursos para anuncios de sistema.
- Accesibilidad para personas con discapacidad visual: sintesis de textos largos en italiano en aplicaciones de escritorio o moviles que necesitan una voz local y determinista, sin coste por caracter.
- Generacion de audiolibros o podcasts de bajo coste: el pipeline por frases permite procesar parrafos completos y concatenar los WAV resultantes, aunque la calidad no alcanza la de sistemas neuronales modernos.
- Prototipado de interfaces conversacionales en italiano: util para equipos que desarrollan un producto de voz y necesitan una voz de referencia gratuita y local antes de invertir en un TTS comercial.
- Pruebas automatizadas de pipelines de audio: la salida determinista y el formato WAV facilitan la verificacion de integraciones de TTS en CI, sin depender de APIs externas.
- Traduccion y doblaje de contenido de bajo presupuesto: combinado con un sistema de traduccion automatica, puede generar pistas de audio en italiano para videos internos o demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (mean opinion score), MCD (mel cepstral distortion) ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura Glow-TTS + HiFi-GAN small, es esperable que quepa en menos de 2 GB de memoria, aunque no se documenta.
- GPU recomendadas: no disponible. Al ejecutarse sobre ONNX Runtime, puede usar CPU o GPU compatibles con dicho runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano del modelo, aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS it_IT Riccardo Fasol (este) | Glow-TTS + HiFi-GAN | Italiano | other (sin licencia registrada) | ONNX | Hugging Face, 92 descargas |
| Otras voces Larynx de Rhasspy | Glow-TTS + HiFi-GAN | Multiples idiomas | Segun release upstream | Tar.gz original, ONNX via Phoonnx | GitHub Rhasspy, coleccion Phoonnx |
| Piper (sucesor de Larynx) | VITS | Multiples idiomas | MIT (segun proyecto) | ONNX | GitHub y Hugging Face |
| Coqui TTS (XTTS v2) | GPT condicionado + vocoder | Multilingue (incluye italiano) | Coqui Public Model License | PyTorch | Hugging Face y GitHub |

La comparacion con Piper y XTTS v2 se ofrece como referencia de categoria, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta registrada en el repositorio ("other", sin licencia documentada); es imprescindible verificar el release original de Rhasspy antes de cualquier uso comercial.
- El modelo solo soporta italiano (it-IT); no es multilingue y no acepta texto en otros idiomas.
- La entrada debe pasar por el fonemizador gruut; un texto mal normalizado o con caracteres no soportados puede producir una sintesis incorrecta o fallida.
- Al ser un modelo acustico de dos etapas, la calidad final depende del vocoder `hifigan-multi-vctk-small`, entrenado en un corpus multi-hablante en ingles (VCTK), lo que puede introducir artefactos o un timbre no nativo en italiano.
- No se documentan sesgos especificos, pero al derivar de un unico hablante, la voz reproduce las caracteristicas de ese hablante y no representa la diversidad de acentos o generos del italiano.
- Riesgo de alucinacion en el sentido de prosodia incorrecta o pronunciacion erronea de palabras fuera del vocabulario de entrenamiento; no hay mecanismo de verificacion.
- No se dispone de informacion sobre el corpus de entrenamiento, por lo que no puede evaluarse la cobertura fonetica ni la calidad en dominios especializados (medico, legal, nombres propios).
- El proyecto phoonnx esta en fase preliminar (instalacion con `pip install --pre`), lo que implica posible inestabilidad de la API.
- El numero de descargas (92) y la ausencia de "likes" sugieren una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-it_it-riccardo_fasol
- Release original de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/it-it_riccardo_fasol-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
