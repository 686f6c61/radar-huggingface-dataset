# Phoonnx/glowtts-it-it-riccardo_fasol

## Resumen

Glow-TTS en italiano (variante `it-it-riccardo_fasol`) empaquetado en formato ONNX para la librería phoonnx. El modelo original procede de Rhasspy Larynx v1.0, un proyecto de síntesis de voz pensado para asistentes de voz offline, y aquí se redistribuye dentro del ecosistema phoonnx/OVOS para su uso en Python y en el asistente Mycroft/OVOS. Resuelve la síntesis de voz en italiano a partir de texto fonemizado, generando un espectrograma que luego convierte en audio mediante un vocoder HiFi-GAN.

La arquitectura es Glow-TTS, un modelo de síntesis texto-a-espectrograma basado en normalizing flows con alineamiento monotónico, no un transformer autoregresivo. El paquete pesa unos 0,1 GB e incluye los pesos ONNX del modelo acústico y la referencia al vocoder `hifigan-multi-vctk-small`, que phoonnx descarga junto con la voz. La entrada de texto no es texto plano directo, sino fonemas gruut en alfabeto IPA, procesados por la librería scriptconv.

Es relevante para desarrolladores que necesitan TTS ligero, offline y en italiano dentro de pipelines de asistentes de voz o sistemas embebidos, donde un modelo grande de TTS no es viable. No obstante, la licencia no está registrada y la información pública sobre el modelo es mínima, lo que exige verificar el upstream antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flows, texto a espectrograma) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX (tamaño del repo 0,1 GB) |
| Idiomas soportados | italiano (`it-IT`) |
| Licencia | other (sin licencia registrada en la model card; consultar upstream) |
| Formato de pesos | ONNX (empaquetado para phoonnx) |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que transforma una distribución latente en un espectrograma mel, con un mecanismo de alineamiento monotónico que aprende la correspondencia entre fonemas y frames de audio sin necesidad de un alineador externo. A diferencia de los TTS autoregresivos tipo Tacotron, permite síntesis paralela, lo que reduce la latencia de inferencia. El modelo acústico produce el espectrograma y el vocoder HiFi-GAN (`hifigan-multi-vctk-small`) lo convierte en forma de onda.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo ajuste por RLHF o DPO (no aplicable en un TTS de este tipo). El modelo original proviene de Rhasspy Larynx v1.0 y fue entrenado por Rhasspy; esta ficha redistribuye los pesos convertidos a ONNX para phoonnx. La innovación técnica destacable es el empaquetado ONNX con integración de la cadena de texto (normalización y fonemización vía scriptconv con GruutPhonemizer) y la descarga automática del vocoder asociado.

## Capacidades

- Síntesis de voz en italiano (`it-IT`) a partir de texto, con salida en WAV.
- Fonemización mediante gruut en alfabeto IPA a través de scriptconv.
- Generación de espectrograma mel y conversión a audio con vocoder HiFi-GAN.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso en Python a través de `TTSModelManager` de phoonnx.
- Ejecución offline y local (pesos ONNX, sin dependencia de servicios en la nube).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-step: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline en italiano: integrar la voz en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx` para dotar de habla italiana a un asistente local sin conexión.
- Lectura de notificaciones y avisos en aplicaciones domésticas: el modelo sintetiza frases cortas en italiano con baja latencia gracias a la generación paralela de Glow-TTS.
- Sistemas de accesibilidad: convertir texto de pantalla o documentos a voz para usuarios italohablantes con discapacidad visual, ejecutándose en local.
- Kioscos y terminales interactivos: respuestas habladas en italiano en puntos de información, con pesos ligeros (0,1 GB) que caben en dispositivos de recursos limitados.
- Pruebas y prototipado de pipelines TTS: usar la voz como referencia para validar la cadena scriptconv + phoonnx + vocoder antes de desplegar otras voces.
- Generación de audio para contenidos educativos o de formación en italiano: narración de textos con una voz concreta (Riccardo Fasol) de forma reproducible y sin coste por petición.
- Integración en aplicaciones Python de escritorio: sintetizar audio a un archivo WAV mediante `voice.synthesize_wav` dentro de una aplicación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo (0,1 GB) sugiere un modelo acústico pequeño que puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (p. ej. RTX 3060 o superior) sería suficiente, aunque el modelo está pensado para ejecución en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), ejecución ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-it-it-riccardo_fasol (este) | Glow-TTS + HiFi-GAN | it-IT | ONNX (phoonnx) | other (sin registrar) | Hugging Face (92 descargas) |
| Otras voces Glow-TTS de la colección Phoonnx | Glow-TTS + HiFi-GAN | varios | ONNX (phoonnx) | other | Hugging Face |
| Piper (Rhasspy) | VITS | varios | ONNX | MIT (mayoritariamente) | Hugging Face / GitHub |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. Piper es la alternativa más directa del mismo ecosistema Rhasspy, con licencias habitualmente más claras, pero no se dispone de datos de rendimiento comparativo en esta ficha.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada: es imprescindible verificar el release upstream de Rhasspy Larynx antes de cualquier uso comercial.
- Solo soporta italiano (`it-IT`); no es multilingüe.
- Requiere texto fonemizado con gruut en IPA; el texto plano debe pasar por la cadena de normalización de scriptconv, lo que añade dependencias (`scriptconv[gruut]`).
- No es un modelo de lenguaje: no razona, no hace tool calling ni genera código; cualquier expectativa de ese tipo es inaplicable.
- Riesgo de pronunciación incorrecta en nombres propios, siglas o palabras fuera del vocabulario de entrenamiento del fonemizador.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre calidad objetiva (MOS) del audio.
- Dependencia de la versión pre-release de phoonnx (`pip install --pre phoonnx`), lo que puede implicar inestabilidad de API.
- El vocoder se descarga aparte; en entornos sin red hay que prever su obtención previa.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-it-it-riccardo_fasol
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/it-it_riccardo_fasol-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv (repositorio): https://github.com/TigreGotico/scriptconv
