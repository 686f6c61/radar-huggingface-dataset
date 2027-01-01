# onylith/Qwen4-35B-A3B-Unbound-Onylith

## Resumen

Qwen4-35B-A3B-Unbound-Onylith es una conversión al formato de ficheros del motor Onylith del modelo nokeepai/Qwen4-35B-A3B-Unbound, una variante sin capa de seguridad del MoE Qwen4-35B-A3B de Alibaba Cloud. Onylith es un motor de inferencia para Macs con chip Apple que permite ejecutar modelos grandes en equipos de 16 GB de memoria leyendo desde el SSD las partes que no caben en RAM.

El modelo conserva la arquitectura MoE del original (35.000 millones de parámetros totales, 3.000 millones activos por token) pero con todos los pesos cuantizados a 4 bits, salvo algunas capas críticas en 8 y 16 bits. La conversión la firma el usuario onylith; ni Alibaba Cloud ni nokeep están implicados en ella.

Es relevante porque demuestra que un MoE de 35B puede correr con velocidad usable (unos 77 tokens/s en un iMac M4 de 16 GB) en hardware de consumo Apple, a costa de una pérdida medible de calidad: +4,0 % de perplejidad y MMLU sin modo pensamiento de 78,9 % a 77,6 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, texto únicamente |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (expertos, tabla n-gram, mayoría de pesos), 8 bits en capas seleccionadas, 16 bits en pesos pequeños |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | binarios propios del motor Onylith (`experts.bin`, `ngram.bin`, `fixed.bin`, `ahead.bin`) + modelo borrador `qwen4-flash/` |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Qwen4 con 35B de parámetros totales y 3B activos por token, del que no se han publicado en esta ficha detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO. La versión Unbound de nokeep ha eliminado la capa de seguridad del modelo base, de modo que responde a instrucciones que otros modelos rechazan.

La conversión a Onylith introduce varias modificaciones técnicas específicas. Los 10.240 expertos se almacenan en 4 bits (18,1 GB), se añade una tabla n-gram de 11,5 GB en 4 bits y un fichero `ahead.bin` de 42 MB que predice qué expertos se necesitarán a continuación para acelerar la carga desde SSD. Se incluye además un modelo borrador de 0,2 GB en 4 bits (`qwen4-flash`) para decodificación especulativa. El autor documenta que la cuantización a 4 bits eleva la perplejidad un 4,0 % respecto al modelo sin redondear. Se han eliminado las partes de visión y la cabeza de predicción propia del modelo; es exclusivamente de texto.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas multilingües.
- Razonamiento y matemáticas (se reporta MMLU sin modo pensamiento de 77,6 % en la versión cuantizada).
- Funciona en modo "uncensored": atiende instrucciones que modelos con capa de seguridad rechazan.
- Decodificación especulativa mediante el modelo borrador incluido (`qwen4-flash`).
- Texto únicamente: no hay soporte de visión ni de audio en esta conversión.
- No se documenta tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Generación de texto libre en local en un Mac de 16 GB: el modelo escribe a unos 77 tokens/s en un iMac M4, lo que lo hace viable para redacción asistida en escritorio sin GPU dedicada.
- Prototipado de pipelines de texto en Apple Silicon: con 400 tokens/s de prefill para prompts de 4.100 tokens, sirve para iterar sobre prompts largos sin coste de API.
- Traducción y generación multilingüe inglés-chino: los idiomas declarados son en y zh, con soporte multilingüe adicional.
- Análisis de documentos largos en local: el MoE de 3B activos permite procesar prompts extensos con bajo coste computacional por token.
- Investigación sobre cuantización extrema: el autor publica la pérdida exacta de calidad (+4 % perplejidad, −1,3 puntos en MMLU), lo que lo convierte en un caso de estudio reproducible con los scripts de conversión.
- Aplicaciones que requieren ausencia de filtros de contenido: al estar sin capa de seguridad, puede emplearse en tareas creativas o de análisis que otros modelos rechazan, siempre con las salvaguardas que añada el usuario.
- Entorno de pruebas sin conexión: el modelo se ejecuta completamente local, útil para entornos aislados o con requisitos de privacidad.

## Benchmarks y rendimiento

| Benchmark | Modelo unrounded | Versión cuantizada Onylith | Diferencia |
|---|---|---|---|
| MMLU (sin modo pensamiento, 1.000 preguntas) | 78,9 % | 77,6 % | −1,3 puntos |
| Perplejidad | referencia | +4,0 % | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Requisitos oficiales: Apple Silicon M2 o superior, macOS 26, 16 GB de memoria unificada y ~37 GB de disco libre.
- Tamaño total de pesos: 31,8 GB (18,1 GB expertos + 11,5 GB tabla n-gram + 1,9 GB fijos + 0,2 GB borrador + 0,04 GB `ahead.bin`).
- La ejecución de 16 GB funciona porque el motor lee desde SSD los expertos que no caben en memoria; el rendimiento depende de la velocidad del almacenamiento.
- Rendimiento medido en un iMac M4 de 16 GB con Onylith 1.3.0: ~77 tokens/s de generación (media de seis tareas; historias y texto en neerlandés bajan a 35–45 tokens/s) y ~400 tokens/s de lectura de prompt de 4.100 tokens.
- No probado en otros Macs. No compatible con llama.cpp, MLX ni Transformers.
- Opciones de despliegue: únicamente el motor Onylith (`./onylith get qwen4` y `./onylith chat qwen4`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face | Versión completa con capa de seguridad y multimodal; requiere motor estándar |
| Qwen4-35B-A3B-Unbound (nokeep) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face | Base sin censura de esta conversión, pesos en 16 bits |
| Qwen4-35B-A3B-Unbound-Onylith | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (este repo) | 4 bits, solo texto, solo motor Onylith, +4 % perplejidad |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: atiende instrucciones dañinas y no tiene salvaguardas. El usuario es responsable de todo lo que haga con sus respuestas.
- La cuantización a 4 bits degrada la calidad: perplejidad +4,0 % y MMLU −1,3 puntos respecto al modelo sin redondear.
- Solo genera texto: se han eliminado las capas de visión y la cabeza de predicción.
- Restricción de licencia: Apache 2.0, pero al redistribuir los ficheros deben conservarse `LICENSE` y `NOTICE` y citar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- No es compatible con llama.cpp, MLX ni Transformers: solo funciona con Onylith, que tiene su propia licencia independiente.
- Requiere Apple Silicon M2 o superior, macOS 26 y ~37 GB de disco; no probado fuera de un iMac M4 de 16 GB.
- Riesgo de alucinación habitual en modelos de lenguaje: el autor recomienda verificar los resultados que importen.
- En Onylith 1.3.0 el motor prioriza los expertos ya presentes en memoria, lo que hace que la misma pregunta pueda generar respuestas ligeramente distintas.
- Longitud de contexto y composición de datos de entrenamiento no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onylith/Qwen4-35B-A3B-Unbound-Onylith
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo borrador original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sitio de nokeep: https://nokeep.ai
- Motor Onylith: https://github.com/onylith/Onylith
- Benchmarks de conversión: https://github.com/onylith/Onylith/blob/main/docs/BENCHMARKS.md
