# rhasspy/piper-voices

## Resumen

`rhasspy/piper-voices` es el repositorio oficial de voces preentrenadas para Piper, un sistema de síntesis de voz (text-to-speech, TTS) de código abierto desarrollado en el ecosistema Rhasspy, orientado a asistentes de voz locales y domótica. No se trata de un modelo de lenguaje, sino de una colección de voces neuronales ligeras exportadas a formato ONNX, pensadas para inferencia en CPU y en dispositivos de bajos recursos.

El repositorio agrupa decenas de voces en 34 idiomas (entre ellos castellano, catalán, euskera no incluido, inglés, alemán, francés, chino, árabe o vietnamita), cada una con sus ficheros de pesos ONNX y su configuración asociada. Su relevancia actual radica en que permite desplegar TTS de calidad razonable de forma totalmente local, sin dependencias de servicios en la nube, con licencia MIT y con un consumo de recursos muy contenido.

El tamaño total del repositorio es de 18,4 GB, lo que refleja la agregación de múltiples voces y variantes de cuantización. La ficha se centra en las características del conjunto de voces y del runtime Piper, ya que la información disponible no detalla parámetros por voz individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS (VITS) exportada a ONNX; no disponible el detalle por voz en la informacion proporcionada |
| Parametros totales | No disponible por voz; el repositorio agregado ocupa 18,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repositorio incluye ficheros ONNX |
| Idiomas soportados | ar, ca, cs, cy, da, de, el, en, es, fa, fi, fr, hu, is, it, ka, kk, lb, lv, ne, nl, no, pl, pt, ro, ru, sk, sl, sr, sv, sw, tr, uk, vi, zh (34 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible indica que se trata de voces para el sistema Piper, un TTS neuronal de código abierto. Piper emplea habitualmente arquitecturas del tipo VITS (Variational Inference for Text-to-Speech) exportadas a ONNX para permitir inferencia eficiente en CPU. No obstante, la model card proporcionada no detalla la arquitectura exacta por voz, el número de parámetros, el volumen de datos de entrenamiento ni la composición de los datasets.

El repositorio incluye únicamente las voces ya entrenadas. Para el entrenamiento de voces propias, la model card remite al dataset `rhasspy/piper-checkpoints`, donde se publican los checkpoints utilizables para fine-tuning. No se documentan en la información disponible procesos de RLHF, DPO ni innovaciones técnicas específicas más allá de la exportación a ONNX para despliegue ligero.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 34 idiomas.
- Generación de audio local sin dependencia de servicios en la nube.
- Voces múltiples por idioma (distintas voces y acentos según el idioma).
- Inferencia en CPU gracias al formato ONNX, adecuada para dispositivos embebidos.
- Integración con el ecosistema Rhasspy para asistentes de voz y domótica.
- Entrenamiento de voces propias a partir de los checkpoints publicados en `rhasspy/piper-checkpoints`.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente (no es un modelo de lenguaje).
- No dispone de visión ni audio de entrada; es un modelo exclusivamente de salida de audio.

## Casos de uso

- Asistentes de voz locales: Piper permite generar respuestas habladas en el propio dispositivo, sin enviar texto a la nube, lo que encaja en despliegues de domótica y privacidad estricta.
- Lectura de textos y accesibilidad: conversión de documentos, noticias o interfaces a audio para personas con discapacidad visual, con voces en castellano y catalán disponibles.
- Sistemas de megafonía y avisos automatizados: generación de mensajes de voz pregrabados dinámicamente en entornos industriales o de transporte.
- Integración en asistentes conversacionales autoalojados: combinación con motores de reconocimiento de voz y modelos de lenguaje para construir un pipeline completo local.
- Videojuegos y aplicaciones interactivas: generación de diálogos de personajes no jugadores (NPC) en tiempo de ejecución con bajo coste computacional.
- Prototipado e investigación en TTS: uso de las voces como línea base y de los checkpoints para experimentar con fine-tuning de nuevas voces.
- Educación y aprendizaje de idiomas: reproducción de pronunciaciones en los 34 idiomas soportados para materiales didácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; Piper está diseñado para ejecutarse en CPU. El consumo de memoria por voz es reducido, aunque la información disponible no cuantifica cifras exactas.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. No se documentan requisitos de GPU en la información proporcionada.
- Cabe en GPU consumer: sí, en la práctica cualquier GPU consumer es suficiente, e incluso innecesaria dado el diseño para CPU.
- Opciones de despliegue: runtime Piper (binarios oficiales), integración con Rhasspy, y ejecución de los ficheros ONNX mediante ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rhasspy/piper-voices | TTS neuronal (VITS/ONNX) | 34 | MIT | ONNX | Enfoque local y CPU, ecosistema Rhasspy |
| Coqui TTS | TTS neuronal | Múltiples | MPL 2.0 (según modelo) | Varios | Framework más amplio, mayor consumo |
| eSpeak NG | TTS por concatenación/formantes | Múltiples | GPLv3 | Nativo | Muy ligero, calidad inferior |
| MaryTTS | TTS | Múltiples | LGPL | Java | Orientado a servidor, menos voces neuronales |

Los datos de rendimiento comparativo entre estas alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas; solo sintetiza voz a partir de texto.
- La calidad y naturalidad de cada voz depende del idioma y de la voz concreta; no se documentan métricas objetivas en la información disponible.
- Riesgo de pronunciación incorrecta en palabras fuera de dominio, nombres propios y términos técnicos.
- Cobertura desigual entre idiomas: existen 34 idiomas, pero el número de voces por idioma no se detalla en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de cada voz y de los datasets de entrenamiento subyacentes.
- No se documentan sesgos específicos en la información disponible.
- Para producción, es necesario gestionar la selección de voz, la normalización de texto y el post-procesado de audio.

## Enlaces

- Hugging Face: https://huggingface.co/rhasspy/piper-voices
- Repositorio Piper: https://github.com/rhasspy/piper
- Guía de entrenamiento: https://github.com/rhasspy/piper/blob/master/TRAINING.md
- Checkpoints para entrenar voces: https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main
