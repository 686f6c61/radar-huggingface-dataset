# vnhellboy/kokoro-vietnamese-voices-coreml

## Resumen

Kokoro-82M Vietnamese voices (Core ML) es una colección de cinco fine-tunes del modelo de síntesis de voz contextboxai/Kokoro-Vietnamese, convertidos a una cadena de siete etapas de Core ML para su ejecución en el Neural Engine (ANE) de Apple. Lo publica el usuario vnhellboy y está pensado para inferencia local de texto a voz en vietnamita sobre hardware Apple, no para servidores GPU convencionales. Cada voz (Thục Trinh, Thanh Trúc, Lệ Thu, Thanh Nhàn y Khải Phong) se distribuye como un bundle completo e independiente, con su propio decodificador y proyección de F0.

El modelo parte de la arquitectura Kokoro de 82 millones de parámetros, un TTS ligero basado en transformer con un decoder de estilo, y añade un front-end fonético específico para vietnamita mediante el diccionario sea-g2p 0.10.0 con reglas vig2p. La conversión a Core ML usa precisión mixta: fp16 con paletización int8 en las etapas principales y fp32 en las etapas de prosodia, ruido y cola, lo que permite ejecutar el modelo en dispositivos Apple sin GPU dedicada.

Su relevancia es acotada pero concreta: cubre el hueco de TTS vietnamita de calidad en el ecosistema Core ML/ANE, con licencia Apache 2.0 y bundles verificables mediante manifiestos con SHA-256. El repositorio ocupa 0,8 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (transformer TTS) convertido a cadena Core ML de 7 etapas |
| Parametros totales | 82M (heredados del modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 con paletizacion int8 en etapas principales; fp32 en prosodia, ruido y cola |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (bundles `.mlpackage`/`.mlmodelc` dentro de `kokoro-82m-coreml/ANE/`), voz en `.bin` float32 `[510, 256]`, manifiesto JSON con SHA-256 |
| Voces incluidas | 5 (Thục Trinh, Thanh Trúc, Lệ Thu, Thanh Nhàn, Khải Phong) |
| Front-end fonetico | sea-g2p 0.10.0 + reglas vig2p (`sea_g2p.bin`) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo base es Kokoro-82M, un sistema de texto a voz de 82 millones de parámetros que combina un encoder de texto fonemizado con un decoder generativo y una proyección de F0 para el control de prosodia. Los cinco fine-tunes de contextboxai/Kokoro-Vietnamese adaptan ese backbone al vietnamita y a estilos de locución diferenciados: lectura estándar, cuentos infantiles, novelas y thrillers. No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset de fine-tuning ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal está en la conversión: cada voz se despliega como una cadena de siete etapas Core ML que FluidAudio ejecuta mediante su gestor `KokoroAneManager`. Cada etapa se validó contra el modelo original en PyTorch mediante correlación y comparación del espectro de salida. El texto de entrada debe fonemizarse con sea-g2p más las reglas vig2p, tal como se entrenó el modelo; no se acepta texto crudo sin ese paso previo. Cada carpeta de voz incluye el vocabulario (`vocab.json`), el pack de voz como `.bin` plano de forma `[510, 256]` en float32 y una copia redundante llamada `af_heart.bin` que existe solo porque la comprobación de ficheros de FluidAudio espera ese nombre.

## Capacidades

- Síntesis de voz en vietnamita a partir de texto fonemizado con sea-g2p y reglas vig2p.
- Cinco voces diferenciadas por estilo de lectura: estándar, cuentos, novela (dos voces) y thriller.
- Control de prosodia y F0 mediante etapas dedicadas en fp32.
- Ejecución en el Neural Engine de Apple a través de la cadena Core ML de siete etapas.
- Bundles autocontenidos y verificables: manifiesto `manifest.json` con tamaño y SHA-256 de cada fichero.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.
- No hay capacidades multilingües: solo vietnamita.

## Casos de uso

- Audiolibros en vietnamita: las voces Lệ Thu y Thanh Nhàn están ajustadas a lectura de novelas, de modo que se pueden narrar capítulos largos con una entonación más natural que la de una voz estándar genérica.
- Cuentacuentos y contenido infantil: la voz Thanh Trúc está entrenada para cuentos, lo que encaja en apps de lectura infantil o podcasts dirigidos a niños.
- Audiodescripción de ficción y suspense: la voz Khải Phong está orientada a thrillers, útil para demos de audiolibro o teasers de contenido narrativo.
- Lectura de noticias y boletines: la voz Thục Trinh, de lectura estándar, sirve para convertir artículos o resúmenes en audio dentro de una app de noticias vietnamita.
- Accesibilidad en apps iOS/macOS: al ejecutarse en el ANE mediante Core ML, permite lectura en voz alta de contenido en vietnamita sin depender de la nube ni de una GPU.
- Prototipado de asistentes de voz locales: integrable en pipelines de FluidAudio para dar respuesta hablada en vietnamita en dispositivos Apple, con verificación de integridad de los bundles mediante SHA-256.
- Generación de material de aprendizaje de idiomas: creación de clips de pronunciación vietnamita con distintas voces y estilos para cursos o apps de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona verificaciones de conversión (correlación y espectro de salida frente al modelo PyTorch), sin métricas objetivas de calidad de voz como MOS, ni cifras de latencia o throughput.

## Requisitos de hardware

- Diseñado para el Neural Engine (ANE) de Apple; requiere hardware Apple compatible con Core ML y el gestor `KokoroAneManager` de FluidAudio.
- No está pensado para GPU NVIDIA ni para despliegue en servidores convencionales; no se documentan rutas para CUDA.
- VRAM estimada: no aplica en el sentido convencional; el modelo reside en memoria unificada del dispositivo Apple. El repo completo ocupa 0,8 GB y cada bundle de voz incluye sus propias etapas.
- No cabe ni se ejecuta en GPU de consumo tipo RTX 4090 mediante este artefacto, ya que los pesos están en formato Core ML.
- Opciones de despliegue: Core ML en iOS/macOS a través de FluidAudio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS Core ML).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vnhellboy/kokoro-vietnamese-voices-coreml | 82M | vietnamita | Core ML (ANE) | Apache 2.0 | 5 voces, cadena de 7 etapas, requiere sea-g2p |
| contextboxai/Kokoro-Vietnamese | 82M (base) | vietnamita | PyTorch (no confirmado en la informacion) | no disponible | Modelo original del que derivan los fine-tunes |
| Kokoro-82M (original) | 82M | multilingue (no confirmado) | safetensors / ONNX (no confirmado) | Apache 2.0 (no confirmado) | Backbone base de la familia Kokoro |

Los datos de los modelos comparables no están confirmados en la información proporcionada; se indican como no disponibles cuando corresponde.

## Limitaciones y advertencias

- Solo admite vietnamita; no hay soporte multilingüe.
- Exige fonemización previa con sea-g2p 0.10.0 y reglas vig2p; pasar texto crudo produce resultados incorrectos.
- Dependencia fuerte del ecosistema Apple y de FluidAudio: no es portable a otros runtimes sin reconversión.
- La presencia de `af_heart.bin` como copia redundante es un requisito impuesto por la comprobación de ficheros de FluidAudio, no un artefacto útil por sí mismo.
- No se han publicado métricas de calidad de voz (MOS u otras), sesgos o tasas de alucinación; al ser TTS, el riesgo de alucinación se traduce en pronunciaciones erróneas o prosodia incorrecta en textos fuera de dominio.
- Sin descargas ni validación comunitaria en el momento de la consulta: modelo de nicho con soporte limitado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias del modelo base y del diccionario sea-g2p antes de producción.
- No hay información sobre el dataset de entrenamiento ni sobre posibles sesgos de voz o acento regional.

## Enlaces

- Hugging Face: https://huggingface.co/vnhellboy/kokoro-vietnamese-voices-coreml
- Modelo base: https://huggingface.co/contextboxai/Kokoro-Vietnamese
- sea-g2p: https://github.com/pnnbao97/sea-g2p
- FluidAudio (gestor `KokoroAneManager`): no disponible enlace directo en la informacion proporcionada
- Kokoro-82M (backbone): no disponible enlace directo en la informacion proporcionada
