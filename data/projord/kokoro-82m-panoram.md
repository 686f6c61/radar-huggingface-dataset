# projord/kokoro-82m-panoram

## Resumen

Kokoro-82M para Panoram es un paquete de artefactos derivados de `hexgrad/Kokoro-82M`, el modelo de síntesis de voz (TTS) neuronal de 82 millones de parámetros publicado por hexgrad bajo licencia Apache 2.0. El repositorio lo mantiene `projord` y no contiene pesos nuevos: reempaqueta los pesos originales en formato safetensors con la normalización de pesos integrada, conserva únicamente cuatro voces y añade los diccionarios de pronunciación y el etiquetador morfológico que necesita el motor propio de Panoram (`src/neural/kokoro.rs`, en el repositorio `PROJORD-LLC/panoram`).

Su relevancia es práctica: sirve como conjunto de recursos autocontenido para desplegar TTS neuronal en local sin depender del ecosistema Python de `misaki` ni de spaCy en tiempo de ejecución. Al tratarse de un repositorio derivado con cero descargas y cero likes en el momento de la consulta, no debe considerarse un modelo independiente, sino una distribución de artefactos para un motor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kokoro-82M; no se detalla en la informacion proporcionada) |
| Parametros totales | 82 millones (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en 32 bits con normalizacion de pesos integrada |
| Idiomas soportados | no disponible en la metadata; las voces y diccionarios incluidos cubren ingles estadounidense y britanico |
| Licencia | Apache 2.0 (pesos y diccionarios); el etiquetador POS es MIT |
| Formato de pesos | safetensors (`kokoro.safetensors`, `voices.safetensors`) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | hexgrad/Kokoro-82M |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentación proporcionada. El repositorio declara explícitamente que los pesos son los de Kokoro-82M v1.0 sin modificar, salvo por la integración de la normalización de pesos (weight norm folding) y el reempaquetado a safetensors.

Los componentes añadidos son: cuatro voces (`af_heart`, `am_fenrir`, `bf_isabella`, `bm_fable`) extraídas del modelo base; los diccionarios de pronunciación `us_gold.json` y `gb_gold.json` procedentes de misaki 0.9.4 (Apache 2.0); un etiquetador de categorías gramaticales (`tagger.bin`, `tagger_labels.txt`) derivado de spaCy `en_core_web_sm` 3.8.0 (MIT); y dos modelos de pronunciación de palabras desconocidas (`guess_us.bin`, `guess_gb.bin`) entrenados por Projord sobre los diccionarios de misaki. No se indica si hubo ajuste fino, RLHF ni qué datos se usaron para los modelos de pronunciación.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés, con cuatro voces: dos estadounidenses (`af_heart`, `am_fenrir`) y dos británicas (`bf_isabella`, `bm_fable`).
- Conversión de grafemas a fonemas mediante diccionarios de pronunciación para inglés de EE. UU. y del Reino Unido.
- Etiquetado morfológico (POS tagging) para desambiguar pronunciaciones.
- Estimación de pronunciación de palabras fuera de diccionario mediante modelos `guess_us` y `guess_gb`.
- Ejecución en un motor propio en Rust (`panoram`), sin dependencias de Python en inferencia.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Lectura en voz alta dentro de la aplicación Panoram: el motor Rust carga `kokoro.safetensors` y `voices.safetensors` directamente y sintetiza texto con una de las cuatro voces, sin necesidad de instalar Python ni spaCy.
- Asistentes de voz locales y sin conexión: al ser un modelo de 82 M de parámetros y 0,4 GB de artefactos, cabe en equipos de escritorio y portátiles, lo que permite TTS en tiempo real sin enviar texto a servicios externos.
- Accesibilidad y lectores de pantalla: la licencia Apache 2.0 permite integrar el modelo en productos de apoyo sin restricciones de redistribución.
- Generación de audio para contenidos en inglés con acento estadounidense o británico: las cuatro voces cubren ambas variantes y permiten alternar narradores en un mismo flujo.
- Pruebas de integración en CI para el motor `panoram`: el repositorio fija versiones concretas (misaki 0.9.4, spaCy 3.8.0) y permite reproducir la síntesis de forma determinista en pipelines de integración.
- Evaluación de motores TTS en Rust: sirve como banco de pruebas para comparar latencia y calidad de un motor nativo frente a implementaciones en Python sobre el mismo modelo base.
- Prototipado de interfaces conversacionales: la combinación de diccionarios y etiquetador POS incluida reduce el trabajo de preprocesado lingüístico necesario para obtener pronunciaciones correctas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 82 millones de parámetros en 32 bits, los pesos ocupan aproximadamente 0,33 GB, a lo que se suman las voces y los artefactos auxiliares (0,4 GB de repositorio en total).
- GPU recomendadas: no se especifican. Por tamaño, el modelo es apto para GPU de consumo; no hay datos que confirmen el rendimiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos; no se detalla el comportamiento en tarjetas concretas.
- Opciones de despliegue: el motor propio de Panoram en Rust (`src/neural/kokoro.rs` en `PROJORD-LLC/panoram`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| projord/kokoro-82m-panoram | 82 M | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| hexgrad/Kokoro-82M | 82 M | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con la información proporcionada es frente al modelo base `hexgrad/Kokoro-82M`: este repositorio no cambia los pesos, reduce las voces de la colección original a cuatro, integra la normalización de pesos y añade diccionarios, etiquetador y modelos de pronunciación. No se dispone de datos de rendimiento para contrastar con otros sistemas TTS.

## Limitaciones y advertencias

- Es un repositorio derivado con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Los pesos son los del modelo base sin modificar; cualquier limitación de calidad, sesgo o cobertura de Kokoro-82M se hereda íntegramente.
- Solo se incluyen cuatro voces; si se necesita otra voz del modelo original, habrá que extraerla por separado.
- Los idiomas soportados no están declarados en la metadata; las voces y diccionarios incluidos cubren inglés de EE. UU. y del Reino Unido, pero no se documenta cobertura de otros idiomas.
- Los modelos `guess_us.bin` y `guess_gb.bin` los entrena Projord sobre los diccionarios de misaki; no se detalla su precisión ni el conjunto de evaluación.
- El etiquetador POS procede de spaCy `en_core_web_sm` 3.8.0 bajo licencia MIT, distinta de la Apache 2.0 del resto; hay que conservar el aviso de copyright correspondiente al redistribuir.
- El despliegue está pensado para el motor Rust de Panoram; no se documenta compatibilidad con runtimes estándar de TTS, lo que limita la portabilidad.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos de texto, pero sí existe riesgo de pronunciaciones incorrectas en palabras fuera de diccionario.
- La licencia Apache 2.0 permite uso comercial, siempre que se mantengan los avisos de atribución de todos los componentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/projord/kokoro-82m-panoram
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Motor Panoram: https://github.com/PROJORD-LLC/panoram
