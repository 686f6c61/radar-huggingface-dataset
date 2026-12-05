# Phoonnx/vits-eu_es-maider-ahotts

## Resumen

vits-eu_es-maider-ahotts es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del País Vasco) bajo el identificador HiTZ/TTS-eu_maider y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo está especializado en la síntesis de euskera (variante eu-ES) y toma como entrada fonemas en alfabeto IPA generados por el fonemizador AhoTTS.

La relevancia de este modelo radica en su carácter específico para una lengua de bajos recursos como el euskera, un ámbito donde los sistemas TTS comerciales suelen tener cobertura limitada. Al estar empaquetado en ONNX y disponible bajo licencia Apache 2.0, puede integrarse en pipelines de producción sin depender de infraestructura propietaria, y su reducido tamaño de repositorio (aproximadamente 0,1 GB) facilita el despliegue en entornos con recursos limitados.

El modelo forma parte del ecosistema phoonnx/OVOS, orientado a asistentes de voz de código abierto, y se distribuye con una única voz identificada como `hitz/eu_maider-vits`. No se dispone de información pública sobre el número de parámetros ni sobre el volumen de datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con VAE + normalizing flows + decoder adversario) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que combina un codificador variacional, normalizing flows y un decodificador generativo entrenado con un discriminador adversario. Esta arquitectura produce audio de forma directa a partir de la secuencia de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue.

La entrada del modelo no es texto en bruto, sino fonemas en alfabeto IPA generados por el fonemizador AhoTTS, integrado en la librería scriptconv mediante el extra `scriptconv[eu]`. El modelo upstream es HiTZ/TTS-eu_maider, desarrollado por el HiTZ Center. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o fine-tuning preferencial, ya que la model card no detalla estos aspectos.

## Capacidades

- Síntesis de voz (text-to-speech) en euskera (eu-ES) a partir de fonemas IPA.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración con asistentes de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Normalización y conversión de texto a fonemas delegada en scriptconv (fonemizador AhoTTS).
- Una única voz disponible: `hitz/eu_maider-vits`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz en euskera: integración en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `hitz/eu_maider-vits` en `mycroft.conf` para respuestas habladas en euskera.
- Lectura de contenido en euskera: conversión de artículos, noticias o documentación a audio para aplicaciones de accesibilidad o consumo pasivo.
- Sistemas de navegación o información pública en euskera: generación de avisos hablados en transporte, aeropuertos o edificios públicos donde se requiera cobertura de la lengua vasca.
- Aplicaciones educativas: síntesis de pronunciación para aprendizaje de euskera, aprovechando la entrada fonémica IPA para un control preciso de la pronunciación.
- Integración en pipelines de código abierto: al distribuirse en ONNX y con licencia Apache 2.0, puede incorporarse en servicios backend sin dependencias propietarias ni costes de licencia.
- Prototipado de interfaces conversacionales: el reducido tamaño del repositorio (0,1 GB) permite desplegar el modelo en entornos de desarrollo y contenedores ligeros para pruebas rápidas.
- Audiolibros o podcasts en euskera: generación de narración automática para contenido textual en euskera, con la limitación de disponer de una sola voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere un modelo ligero que probablemente cabe en GPUs de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable dado el reducido tamaño, pero no confirmado.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), ejecución mediante ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia contextual, el modelo upstream HiTZ/TTS-eu_maider es la fuente original, y otros modelos VITS empaquetados para phoonnx se recogen en la colección VITS de Phoonnx, pero no se aportan datos de rendimiento que permitan una comparación cuantitativa.

| Modelo | Idioma | Arquitectura | Licencia | Formato |
|---|---|---|---|---|
| vits-eu_es-maider-ahotts | eu-ES | VITS | Apache 2.0 | ONNX |
| HiTZ/TTS-eu_maider (upstream) | eu-ES | VITS | Apache 2.0 | no disponible |
| Otros VITS de la colección Phoonnx | varios | VITS | variable | ONNX |

## Limitaciones y advertencias

- Cobertura lingüística restringida exclusivamente al euskera (eu-ES); no sintetiza otros idiomas.
- Una única voz disponible (`hitz/eu_maider-vits`), lo que limita la variedad de hablantes en aplicaciones que requieran múltiples voces.
- La entrada debe ser fonemas IPA generados por el fonemizador AhoTTS; un uso directo con texto en bruto requiere el front-end de scriptconv.
- No se dispone de información sobre sesgos acústicos, calidad perceptual (MOS) ni robustez ante texto fuera de dominio.
- Riesgo de pronunciación incorrecta en palabras extranjeras, neologismos o nombres propios no cubiertos por el fonemizador.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo upstream HiTZ/TTS-eu_maider antes de un uso comercial a gran escala.
- El modelo está empaquetado para phoonnx; su uso fuera de ese ecosistema requiere adaptar la integración con ONNX Runtime.
- No apto para tareas de generación de texto, razonamiento, código o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-eu_es-maider-ahotts
- Modelo upstream: https://huggingface.co/HiTZ/TTS-eu_maider
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
