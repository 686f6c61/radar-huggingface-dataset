# rocomo/piper-voices

## Resumen

`rocomo/piper-voices` es un repositorio de voces preentrenadas para Piper, el sistema de síntesis de voz (text-to-speech) de código abierto mantenido por el proyecto Rhasspy. No se trata de un modelo de lenguaje generativo, sino de una colección de modelos acústicos y vocoders exportados en formato ONNX que Piper utiliza para convertir texto en audio en local.

El repositorio reúne voces para 35 idiomas (entre ellos español, catalán, inglés, alemán, francés, ruso, chino y árabe), con un tamaño total de 12,6 GB, lo que indica que contiene decenas o cientos de checkpoints individuales de distintos hablantes y calidades. Su relevancia radica en que permite desplegar TTS neuronal multilingüe sin depender de servicios en la nube, con licencia MIT y ejecución en CPU.

La model card es mínima: únicamente declara la licencia, la lista de idiomas y remite al repositorio de Piper y al dataset de checkpoints de entrenamiento. No se documentan detalles de arquitectura, parámetros ni benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos acústicos y vocoders para TTS neuronal (formato ONNX); arquitectura concreta no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a voz) |
| Tipos de cuantización | No disponible (los ficheros se distribuyen en ONNX; cuantización int8 no confirmada) |
| Idiomas soportados | 35: ar, ca, cs, cy, da, de, el, en, es, fa, fi, fr, hu, is, it, ka, kk, lb, lv, ne, nl, no, pl, pt, ro, ru, sk, sl, sr, sv, sw, tr, uk, vi, zh |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Piper es un sistema de TTS neuronal que combina un modelo acústico (que convierte fonemas en representaciones espectrales) con un vocoder (que transforma esas representaciones en audio PCM). Los modelos se distribuyen como ficheros ONNX junto con ficheros de configuración JSON que definen la fonemización y los parámetros de inferencia. La arquitectura exacta de cada checkpoint (VITS, Glow-TTS, HiFi-GAN u otras variantes empleadas por Piper) no se detalla en la información proporcionada.

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de ajuste fino o RLHF. La model card remite al dataset `rhasspy/piper-checkpoints` para quienes deseen entrenar sus propias voces, lo que sugiere que los modelos aquí incluidos son checkpoints derivados de ese esfuerzo de entrenamiento comunitario.

## Capacidades

- Síntesis de voz (text-to-speech) en 35 idiomas, incluyendo español, catalán, inglés, alemán, francés, italiano, portugués, ruso, chino, árabe y turco.
- Conversión de texto a audio ejecutable en local sobre CPU mediante ONNX Runtime.
- Múltiples voces por idioma (el tamaño del repositorio, 12,6 GB, sugiere varios hablantes y calidades por lengua, aunque no se detalla el desglose).
- Integración con el ecosistema Piper (CLI, servidor HTTP, bindings para Python y otros lenguajes).
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un modelo de voz.
- No se documenta soporte de clonación de voz ni de control de estilo o emoción en la información disponible.

## Casos de uso

- Asistentes de voz locales: integrar una voz en español o catalán en un asistente doméstico (por ejemplo, Home Assistant) que funcione sin conexión a internet, aprovechando la ejecución en CPU de los modelos ONNX.
- Lectura de contenidos en aplicaciones: convertir artículos, noticias o documentación a audio para usuarios con discapacidad visual o para consumo en movilidad, seleccionando la voz del idioma correspondiente entre las 35 disponibles.
- Sistemas de anuncios y megafonía: generar avisos pregrabados dinámicamente en entornos como transporte público o comercios, donde la licencia MIT permite uso comercial sin restricciones.
- Accesibilidad en interfaces: añadir retroalimentación por voz a aplicaciones de escritorio o web para personas mayores o con dificultades de lectura, con despliegue íntegramente local.
- Generación de audiolibros y pódcast automatizados: sintetizar textos largos por lotes con Piper en servidores sin GPU, eligiendo voces por idioma y hablante según el proyecto.
- Prototipado de agentes conversacionales: combinar Piper con un LLM local para construir pipelines de voz a texto y texto a voz completamente offline en investigación.
- Doblaje y localización de contenidos: producir pistas de voz en varios idiomas para vídeos o tutoriales internos, aprovechando la cobertura multilingüe del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos ONNX de Piper están diseñados para ejecutarse en CPU.
- GPU: no es necesaria; opcionalmente puede acelerarse con ONNX Runtime en GPU, pero no se documentan requisitos específicos.
- Cabe en cualquier equipo consumer: incluso Raspberry Pi y dispositivos de bajo consumo son objetivos habituales de Piper, aunque no se detallan cifras concretas en la información disponible.
- Opciones de despliegue: Piper CLI, servidor HTTP de Piper, bindings de Python (`piper-tts`), integración con Home Assistant y otros proyectos del ecosistema Rhasspy.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rocomo/piper-voices | TTS neuronal (Piper) | 35 | MIT | ONNX | Ejecución en CPU, voces comunitarias |
| Coqui TTS (XTTS v2) | TTS neuronal | ~17 | Coqui Public Model License (no comercial en algunas variantes) | PyTorch | Soporta clonación de voz; requiere más recursos |
| Kokoro TTS | TTS neuronal | varios (principalmente inglés) | Apache 2.0 | ONNX/PyTorch | Modelo compacto de 82M parámetros; cobertura de idiomas más limitada |
| eSpeak NG | TTS por reglas | más de 100 | GPLv3 | C++ nativo | Sin red neuronal; menor naturalidad, licencia copyleft |

La comparación se ofrece a nivel cualitativo porque no hay benchmarks publicados en la información disponible para `rocomo/piper-voices`.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el número de parámetros ni el proceso de entrenamiento de cada voz, lo que dificulta evaluar su calidad de forma previa.
- No hay benchmarks ni métricas de naturalidad (MOS) publicadas en la información disponible.
- Al ser un repositorio agregado de voces comunitarias, la calidad puede variar notablemente entre idiomas y hablantes.
- No se documenta soporte de clonación de voz, control de prosodia ni emociones.
- La licencia MIT es permisiva y permite uso comercial, pero conviene verificar la procedencia de cada voz individual, ya que algunas pueden derivar de datasets con condiciones propias.
- El repositorio ocupa 12,6 GB, por lo que descargarlo completo puede ser costoso; se recomienda descargar solo los ficheros de los idiomas necesarios.
- El número de descargas registrado es 0 y el de likes es 1, lo que sugiere un repositorio poco validado por la comunidad; para producción conviene contrastar con el repositorio oficial de voces de Piper.
- Al ser un modelo de TTS, no debe evaluarse con métricas de LLM (MMLU, HumanEval, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/rocomo/piper-voices
- Repositorio Piper: https://github.com/rhasspy/piper
- Guía de entrenamiento de voces Piper: https://github.com/rhasspy/piper/blob/master/TRAINING.md
- Dataset de checkpoints de Piper: https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main
