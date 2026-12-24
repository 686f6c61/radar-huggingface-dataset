# wybxc/Irodori-TTS-v5-Small-Watanare-LoRA

## Resumen

Irodori-TTS-v5-Small-Watanare-LoRA es un adaptador LoRA (formato PEFT) publicado por wybxc sobre el modelo base de síntesis de voz Aratako/Irodori-TTS-v5-Small. Añade seis voces femeninas en japonés correspondientes a personajes de la obra *Watanare* (renako, mai, ajisai, satsuki, kaho y haruna), pensadas para generar diálogo, distintos tonos de voz y sonidos vocales no verbales como risas, suspiros e inhalaciones.

El repositorio tiene un tamaño de 1,6 GB e incluye, por cada voz, ficheros de referencia acústica y 17 clips de audio sintetizados en la carpeta `samples/`. La pipeline declarada en Hugging Face es `text-to-speech` y el único idioma soportado es el japonés (`ja`). El proyecto se presenta como no oficial y de aficionados.

Su relevancia radica en que demuestra un flujo de trabajo reutilizable de ajuste fino ligero (LoRA) para clonación y estilización de voz en un TTS ya entrenado, con instrucciones listas para ejecutar (`speak.py` y presets de estilo), lo que permite a desarrolladores incorporar voces concretas sin reentrenar el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo TTS base Aratako/Irodori-TTS-v5-Small; arquitectura interna del modelo base no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | japonés (`ja`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`peft`, `lora`) con relación `adapter` respecto a Aratako/Irodori-TTS-v5-Small. No se detalla la arquitectura interna del modelo base ni el rango o los módulos adaptados en la información disponible.

El adaptador se entrenó con el conjunto de datos wybxc/Irodori-TTS-v5-Small-Watanare, del que se publican además paquetes de entrenamiento por rol en `training/roles`. Cada voz incluye ficheros de referencia acústica y presets de estilo clasificados en tres categorías: diálogo (`personal`, `smile`, `inhale_line`), tono (`daily`, `warm`, `joy`, `firm`, `shy`, `hurry`, `question`, `soft`, `whisper`) y sonidos vocales (`giggle`, `inhale`, `sigh`, `laugh`, `gasp`), además de etiquetas de control como `<slow>…</slow>` para ralentizar frases. No se informa del volumen de horas de audio, ni de técnicas de alineación, RLHF o DPO empleadas.

## Capacidades

- Síntesis de voz japonesa (text-to-speech) en seis voces de personaje con identificadores propios.
- Control de tono y estilo mediante presets o descripciones de estilo en japonés (`--style`).
- Sonidos vocales no verbales: risas, suspiros, inhalaciones y expresiones de sorpresa, algunas con onomatopeyas japonesas.
- Referencia acústica configurable: posibilidad de sustituir la muestra de referencia con `--ref-wav` usando el mismo personaje del dataset.
- Control prosódico parcial mediante etiquetas como `<slow>…</slow>`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni síntesis en idiomas distintos del japonés.

## Casos de uso

- Doblaje amateur de proyectos de fansub o vídeos de aficionados: el adaptador reproduce seis voces diferenciadas y permite regular el tono con presets (`joy`, `shy`, `whisper`), adecuado para escenas de diálogo en japonés.
- Creación de audiolibros o narraciones en japonés con personajes: cada voz tiene ficheros de referencia y presets de narración (`daily`, `warm`, `soft`), lo que facilita mantener consistencia a lo largo de un texto.
- Prototipado de asistentes conversacionales en japonés: las llamadas a `speak.py` con texto y estilo permiten generar respuestas de voz en un pipeline local sin GPU de gran tamaño.
- Generación de contenido para videojuegos indie o novelas visuales: seis voces predefinidas y sonidos no verbales (risas, suspiros) cubren las expresiones habituales de los diálogos.
- Investigación en ajuste fino de TTS: el repositorio y el dataset de entrenamiento por rol permiten replicar o extender el procedimiento LoRA a otros personajes.
- Pruebas de control prosódico: la etiqueta `<slow>…</slow>` y el parámetro `--style` permiten experimentar con ritmo y timbre sin reentrenar el adaptador.
- Demostraciones de voces sintéticas en entornos web: los clips de `samples/` y el script `speak.py` sirven como material de validación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,6 GB en disco, lo que incluye el adaptador y los clips de muestra; el modelo base y el códec se descargan aparte.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente, aunque el tamaño del repositorio y la carga de un LoRA sobre un modelo base de tamaño "Small" sugieren que podría ejecutarse en GPU de consumo; no se confirma en la información disponible.
- Opciones de despliegue: entorno Python de Irodori-TTS v5 con el script `speak.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; los datos de parámetros, contexto y licencia del modelo base no están disponibles para construir una comparación fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se indica si se permite uso comercial; conviene verificar antes de desplegar en producción.
- Proyecto no oficial y de aficionados: el autor pide etiquetar la voz generada como sintética.
- Solo japonés: no se documenta soporte de otros idiomas; las descripciones de estilo y las onomatopeyas están en japonés.
- Posible dependencia de las referencias acústicas: la calidad puede variar según la voz y el clip de referencia elegido.
- Riesgo de alucinación o artefactos vocales: la documentación señala que los sonidos vocales cortos varían según la voz, lo que sugiere consistencia irregular.
- Sin datos de benchmarks, parámetros ni contexto: difícil evaluar el rendimiento objetivo frente a alternativas.
- Uso de voces de personajes: las voces derivan de personajes de una obra; existen consideraciones de derechos de imagen o voz que no se abordan en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Watanare-LoRA
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/wybxc/Irodori-TTS-v5-Small-Watanare
- Paquetes de entrenamiento por rol: https://huggingface.co/datasets/wybxc/Irodori-TTS-v5-Small-Watanare/tree/main/training/roles
- Repositorio de código Irodori-TTS v5: https://github.com/Aratako/Irodori-TTS/tree/671c62b078acc6477662488d12da8e5814029e45
- Clips de muestra por voz: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Watanare-LoRA/resolve/main/renako/preview.wav (sustituir `renako` por mai, ajisai, satsuki, kaho o haruna; ficheros `tones.wav` y `nonverbal.wav` en la misma ruta)
