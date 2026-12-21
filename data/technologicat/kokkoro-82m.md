# Technologicat/Kokkoro-82M

## Resumen

Kokkoro-82M es un repositorio de modelos de síntesis de voz (text-to-speech) publicado por el usuario Technologicat en Hugging Face. Su componente principal es un ajuste fino en finés del modelo Kokoro-82M de hexgrad, que conserva las 54 voces originales de Kokoro para que cada voz mantenga su identidad en todos los idiomas. El repositorio actúa además como espejo de los pesos originales de Kokoro-82M (inglés y otros idiomas) y de dos modelos alemanes de kikiri-tts (`df_victoria` y `dm_martin`), todos convertidos a safetensors tensor por tensor.

El modelo resuelve la síntesis de voz multilingüe con un único pipeline ligero: 82 millones de parámetros, audio a 24 kHz y voces reutilizables entre idiomas. Su relevancia radica en que permite generar habla en finés con las mismas voces sintéticas de Kokoro, además de leer números, fechas, horas, unidades y abreviaturas comunes en finés con la flexión de caso adecuada.

La arquitectura subyacente es StyleTTS2 (referenciada en los tags mediante el paper arXiv:2306.07691), un modelo de TTS no autorregresivo basado en difusión y redes neuronales. El repositorio ocupa 3,2 GB e incluye checkpoints de entrenamiento del modelo finés para fine-tuning adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS no autorregresivo, tags: styletts2) |
| Parametros totales | 82M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fi, en, de, es, fr, hi, it, pt, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de audio | 24 kHz |
| Voces | 54 voces de Kokoro + 2 voces alemanas de kikiri-tts |
| Tamano del repositorio | 3,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, una arquitectura de síntesis de voz no autorregresiva que combina un codificador de estilo con un módulo de difusión para generar audio de alta calidad. El componente finés es un ajuste fino de Kokoro-82M entrenado por Technologicat, del que se conservan checkpoints de entrenamiento (carpeta `train/`, 2 × 0,7 GB) para permitir fine-tuning posterior. La model card indica que dos voces concretas (`am_echo` y `am_michael`) usan el checkpoint de la época 8 (`-ep8`) por resultar más limpias al oído.

Los pesos de Kokoro-82M originales (inglés y demás idiomas) y los dos modelos alemanes de kikiri-tts se incluyen como espejo convertido a safetensors tensor por tensor, sin modificación. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en finés con las 54 voces de Kokoro, manteniendo el nombre de cada voz entre idiomas.
- Síntesis de voz en inglés y el resto de idiomas de Kokoro (es, fr, hi, it, pt, ja, zh) mediante los pesos originales espejados.
- Síntesis de voz en alemán con dos voces específicas (`df_victoria`, `dm_martin`).
- Lectura correcta en finés de números, fechas, horas, unidades y abreviaturas comunes, aplicando la flexión de caso que requiera la frase.
- Generación de audio a 24 kHz.
- Pipeline de descarga bajo demanda: los modelos y voces se descargan al primer uso.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente (es un modelo TTS, no de lenguaje).

## Casos de uso

- Audiolibros y narración en finés: el modelo genera voz sintética a 24 kHz con 54 timbres distintos, lo que permite asignar voces diferentes a personajes o secciones sin entrenar modelos nuevos.
- Asistentes de voz en finés: integración en un pipeline `KPipeline(lang_code="fi")` para leer respuestas de un chatbot, con lectura automática de horas, fechas y unidades en la flexión correcta.
- Sistemas de megafonía y anuncios: lectura de avisos con cifras (por ejemplo, distancias, horarios o temperaturas) aprovechando el manejo de números y abreviaturas en finés.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para usuarios con discapacidad visual en finés, inglés y alemán, con voces reutilizables entre idiomas.
- Localización de contenidos multilingües: un mismo pipeline cubre diez idiomas con las voces de Kokoro, útil para doblar o generar versiones de audio de un texto en varios idiomas.
- Prototipado de interfaces conversacionales: el tamaño de 82M parámetros y el formato safetensors facilitan desplegar el modelo en entornos con recursos limitados para pruebas de UX de voz.
- Fine-tuning adicional: los checkpoints de entrenamiento incluidos en `train/` permiten adaptar el modelo finés a dominios o voces específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82M parámetros en safetensors (312 MB por modelo), la huella en memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no se confirma en la model card.
- Cabe en GPU consumer: sí, por el tamaño de los pesos (312 MB por modelo), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: el paquete `kokkoro` (instalable con `pip install "kokkoro @ git+https://github.com/Technologicat/kokkoro"`) y la API `KPipeline` con `lang_code`; también descarga con `hf download Technologicat/Kokkoro-82M --exclude "train/*"`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kokkoro-82M (este) | 82M | fi, en, de, es, fr, hi, it, pt, ja, zh | Apache 2.0 | Hugging Face (Technologicat/Kokkoro-82M) |
| Kokoro-82M (hexgrad) | 82M | en y otros idiomas de Kokoro | Apache 2.0 (segun el repo base) | Hugging Face (hexgrad/Kokoro-82M) |
| Modelos alemanes de kikiri-tts | no disponible | de | no disponible | espejados en este repositorio |

Kokkoro-82M se diferencia de Kokoro-82M en que añade el ajuste fino en finés y conserva las voces entre idiomas; el resto de pesos son espejo del modelo base. No se dispone de datos de benchmarks para comparar el rendimiento entre ambos.

## Limitaciones y advertencias

- Las voces son sintéticas (procedentes de Kokoro); no se indica en la información disponible si existen restricciones de uso sobre la voz generada.
- No se han publicado benchmarks que permitan evaluar la calidad objetiva del finés frente a otros modelos TTS.
- El modelo es exclusivamente text-to-speech: no soporta razonamiento, tool calling ni generación de texto.
- La calidad de la síntesis en finés varía según la voz; la model card clasifica las voces por calidad percibida y recomienda el checkpoint `-ep8` para `am_echo` y `am_michael`.
- El repositorio incluye checkpoints de entrenamiento (2 × 0,7 GB) que no se descargan por defecto; hay que excluirlos explícitamente con `--exclude "train/*"` si se descarga el repositorio completo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base y de las voces espejadas (kikiri-tts) antes de producción.
- No se detallan sesgos, tasas de alucinación ni limitaciones de contexto porque el modelo no es de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Technologicat/Kokkoro-82M
- Repositorio Kokkoro: https://github.com/Technologicat/kokkoro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Paper StyleTTS2 (referenciado en tags): https://arxiv.org/abs/2306.07691
- Documentación de safetensors: https://huggingface.co/docs/safetensors
- Muestras de audio: https://huggingface.co/Technologicat/Kokkoro-82M/tree/main/samples
