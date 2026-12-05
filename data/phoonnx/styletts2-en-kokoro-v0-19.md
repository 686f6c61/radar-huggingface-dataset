# Phoonnx/styletts2-en-kokoro-v0.19

## Resumen

Phoonnx/styletts2-en-kokoro-v0.19 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por hexgrad como parte del proyecto Kokoro y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia phoonnx. El modelo convierte texto en ingles (variantes en-GB y en-US) en audio inteligible a partir de fonemas IPA generados por el fonemizador misaki_en.

El modelo no es un transformer generativo de gran escala, sino un sistema TTS neuronal de aproximadamente 82 millones de parametros (segun la referencia upstream Kokoro-82M), disenado para sintesis de voz eficiente y de baja latencia. Su relevancia actual radica en que ofrece una alternativa ligera, con licencia Apache 2.0 y ejecutable en CPU mediante ONNX Runtime, lo que lo hace adecuado para asistentes de voz locales, sistemas embebidos y aplicaciones de OVOS (Open Voice OS).

El paquete incluye once voces predefinidas (cinco femeninas americanas, dos masculinas americanas, dos femeninas britanicas y dos masculinas britanicas) y se distribuye como un repositorio de 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal con difusion y discriminadores de estilo) |
| Parametros totales | aproximadamente 82 M (referencia upstream Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (formato ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | ingles (en-GB, en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas misaki_en (alfabeto IPA) |
| Voces incluidas | 11 (af, af_bella, af_nicole, af_sarah, af_sky, am_adam, am_michael, bf_emma, bf_isabella, bm_george, bm_lewis) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz que combina un codificador de estilo, un decodificador basado en difusion y discriminadores adversarios para producir habla natural. A diferencia de los modelos TTS autorregresivos, StyleTTS2 emplea un enfoque no autorregresivo con modelado de prosodia y estilo, lo que permite una sintesis rapida y paralelizable. El modelo original fue entrenado por hexgrad y publicado en el repositorio hexgrad/kLegacy (version v0.19), y posteriormente convertido a ONNX por onnx-community en el proyecto Kokoro-82M-ONNX.

La informacion disponible no detalla el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino con preferencias humanas. La innovacion principal del empaquetado Phoonnx es la integracion con la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante MisakiEnPhonemizer, y con el gestor de modelos TTSModelManager, que permite cargar voces y sintetizar audio en formato WAV de forma sencilla.

## Capacidades

- Sintesis de voz a partir de texto en ingles (en-GB y en-US) con salida en audio WAV.
- Once voces predefinidas con distintos timbres y acentos (americano y britanico, masculino y femenino).
- Conversion de texto a fonemas IPA mediante el fonemizador misaki_en.
- Ejecucion sobre ONNX Runtime, lo que permite inferencia en CPU sin GPU dedicada.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Carga de voces individuales a traves de TTSModelManager y sintesis directa a fichero WAV.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (es exclusivamente TTS).

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS para sintetizar respuestas habladas en ingles con baja latencia, aprovechando su ejecucion en CPU y su tamano reducido (0,1 GB).
- Lectura de notificaciones y alertas: en aplicaciones de escritorio o sistemas embebidos, el modelo puede convertir mensajes de texto en audio para notificaciones, con seleccion de voz segun el contexto.
- Audiolibros y contenido educativo: permite generar narraciones en ingles con distintas voces (masculinas y femeninas, americanas y britanicas) para material formativo o de accesibilidad.
- Accesibilidad web: integrado en navegadores o aplicaciones, puede leer contenido textual en voz alta para personas con discapacidad visual, usando la voz britanica o americana segun la preferencia del usuario.
- Prototipado rapido de interfaces conversacionales: los desarrolladores pueden probar flujos de voz en ingles sin depender de servicios en la nube, gracias a la licencia Apache 2.0 y al formato ONNX.
- Generacion de locuciones para videojuegos o demos: el modelo permite crear dialogos hablados con varias voces sin necesidad de grabar actores, adecuado para prototipos y pruebas internas.
- Sistemas de respuesta vocal en dispositivos IoT: al ejecutarse en CPU y con un repositorio de 0,1 GB, puede desplegarse en dispositivos con recursos limitados para confirmaciones habladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de aproximadamente 82 M de parametros, se espera que pueda ejecutarse en CPU con un consumo de memoria moderado (inferior a 1 GB en la mayoria de configuraciones), aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta disenado para ONNX Runtime y puede ejecutarse en CPU. No se especifican GPU concretas.
- Cabe en GPU de consumo: no se confirma, pero por tamano (0,1 GB de repositorio) es plausible que quepa en cualquier GPU de consumo; sin datos oficiales.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, y ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/styletts2-en-kokoro-v0.19 | aprox. 82 M | no aplica | en-GB, en-US | Apache 2.0 | ONNX | Hugging Face |
| hexgrad/kLegacy (v0.19) | aprox. 82 M | no aplica | en-GB, en-US | Apache 2.0 | pesos originales | Hugging Face |
| onnx-community/Kokoro-82M-ONNX | aprox. 82 M | no aplica | en | Apache 2.0 | ONNX | Hugging Face |
| Coqui TTS (modelos VITS) | variable (decenas de M) | no aplica | multiidioma | MPL 2.0 / otras | varios | GitHub / Hugging Face |

La comparativa se limita a variantes del mismo modelo upstream (Kokoro/StyleTTS2) y a Coqui TTS como alternativa generica de TTS open source; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles (en-GB y en-US); no es multilingue.
- Al ser un modelo TTS, puede presentar errores de pronunciacion en palabras poco frecuentes, siglas o nombres propios, dependiendo de la calidad del fonemizador misaki_en.
- No se dispone de informacion sobre sesgos de generacion de voz (por ejemplo, sesgos de genero o acento) ni sobre la diversidad de los hablantes del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento upstream (hexgrad/kLegacy) para confirmar que no existen restricciones adicionales.
- El modelo esta empaquetado para phoonnx y OVOS; su uso fuera de ese ecosistema requiere manejar directamente el modelo ONNX y el fonemizador misaki_en.
- No se han publicado benchmarks objetivos (MOS, WER) en la informacion disponible, por lo que la calidad de sintesis no puede cuantificarse con datos oficiales.
- El repositorio tiene pocas descargas (162) y ningun like, lo que sugiere una adopcion limitada y menor madurez de la comunidad en torno a este empaquetado concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/styletts2-en-kokoro-v0.19
- Repositorio upstream: https://huggingface.co/hexgrad/kLegacy/tree/main/v0.19
- Conversion ONNX: https://huggingface.co/onnx-community/Kokoro-82M-ONNX
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
