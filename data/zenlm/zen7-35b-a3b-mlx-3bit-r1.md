# zenlm/zen7-35b-a3b-mlx-3bit-r1

## Resumen

Zen 7 35B-A3B MLX 3-bit r1 es una redistribución cuantizada del modelo Zen 7 35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por zenlm junto con hanzo-ai y zoo-labs. El repositorio no contiene un modelo entrenado desde cero, sino una asignación de precisión mixta reparada para Apple Silicon: mantiene los expertos enrutados y las tablas de n-gramas a 3 bits, y sube atención, embeddings, cabeza de salida y capas densas de alineación a 4 y 8 bits. Ocupa 23,12 GiB en disco.

La relevancia de esta variante es práctica: la cuantización uniforme a 3 bits degradaba gravemente las capas de atención y embeddings, y esta reconstrucción recupera parte de esa pérdida sin reentrenar ni recuantizar ningún tensor. Según las mediciones del autor en dos paneles de 150 preguntas de ciencias, pasa de un 42,7 % a un 67,3 % en el panel A y de un 60,7 % a un 72,0 % en el panel B, con valor p de McNemar de 1,2e-07 y 0,0076 respectivamente.

El modelo está pensado para inferencia local en hardware Apple Silicon mediante MLX, con licencia Apache 2.0 y soporte declarado de inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con capas densas de alineación en las capas 24-39 y tablas de n-gramas |
| Parametros totales | 35B (según el identificador del modelo; no verificado) |
| Parametros activos | 3B (según el identificador del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 3 bits en expertos enrutados (capas 0-39) y tablas de n-gramas; 4 bits en atención, embeddings, cabeza y capas compartidas; 8 bits en capas densas de alineación 24-39 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX; 23,12 GiB en disco (el repositorio ocupa 24,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 40 capas (0-39) en las que los expertos enrutados se cuantizan a 3 bits, mientras que las capas densas de alineación situadas entre las capas 24 y 39 se conservan a 8 bits. El modelo incorpora además tablas de n-gramas, también a 3 bits. Según el autor, las capas de atención, embeddings, cabeza de salida y capas compartidas no sobreviven a una cuantización uniforme a 3 bits, de ahí que se mantengan a 4 bits.

No hubo entrenamiento ni recuantización en esta variante: cada tensor se toma sin cambios de una de dos compilaciones publicadas previamente, `zenlm/zen7-35b-a3b-mlx-3bit@5e0b1c6a` (expertos enrutados y tablas de n-gramas) y `zenlm/zen7-35b-a3b-mlx-2bit@40e3a165` (atención, embeddings, cabeza, capas compartidas y capas densas de alineación). El repositorio incluye `recipe.json` con el origen de cada tensor y `files.sha256` con el digest de cada fichero. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas declarados como multilingües.
- Razonamiento y respuesta a preguntas de ciencias (física, química y biología), evaluado en dos paneles de 150 preguntas de MMLU-Pro.
- Modo de razonamiento con etiquetas think, activable o desactivable; las mediciones publicadas se hicieron con el modo desactivado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Generación de código y matemáticas: no evaluado por el autor.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 23,12 GiB permiten ejecutar el modelo en equipos con memoria unificada de 32 GB o superior mediante `hanzo-engine serve`, sin depender de GPU dedicadas.
- Asistente de consulta científica y técnica en inglés o chino: el modelo responde preguntas de física, química y biología con un 67,3-72,0 % de acierto en MMLU-Pro con el modo de razonamiento desactivado, adecuado para prototipos de tutoría o búsqueda asistida.
- Prototipado de aplicaciones conversacionales multilingües: la licencia Apache 2.0 permite uso comercial y modificación, lo que facilita integrarlo en productos de chat en inglés y chino.
- Evaluación comparativa de técnicas de cuantización: el repositorio documenta la asignación de bits por tensor y los resultados estadísticos, por lo que sirve como referencia reproducible para estudiar el impacto de la precisión mixta en modelos MoE.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con MLX, los datos no salen del equipo, útil para prototipos internos con información sensible.
- Base para ajuste fino o destilación posterior: al ser pesos safetensors con licencia permisiva, puede servir de punto de partida para tareas específicas, aunque el autor no publica recetas de entrenamiento.

## Benchmarks y rendimiento

Las únicas mediciones publicadas son sobre MMLU-Pro de ciencias, con prompt de opción múltiple, temperatura 0, modo de razonamiento desactivado y el mismo binario de motor para todas las compilaciones.

| Compilacion | Tamano (GiB) | Panel A (150 preguntas, cap 192) | Panel B (150 preguntas nuevas, cap 256) |
|---|---:|---:|---:|
| 2-bit | 21,76 | 48,0 % | 54,7 % |
| 3-bit | 22,83 | 42,7 % | 60,7 % |
| 3-bit r1 (esta compilacion) | 23,12 | 67,3 % | 72,0 % |

Comparaciones estadísticas publicadas por el autor:

- Panel A, r1 frente a 3-bit: 67,3 % frente a 42,7 % en 150 preguntas compartidas, 44 ganadas y 7 perdidas, p exacto de McNemar = 1,2e-07.
- Panel A, r1 frente a 2-bit: 67,3 % frente a 48,0 %, 39 ganadas y 10 perdidas, p = 3,9e-05.
- Panel B, r1 frente a 2-bit: 72,0 % frente a 54,7 %, 32 ganadas y 6 perdidas, p = 2,4e-05.
- Panel B, r1 frente a 3-bit: 72,0 % frente a 60,7 %, 27 ganadas y 10 perdidas, p = 0,0076.

El panel B se extrajo de la misma muestra con semilla, no comparte preguntas con el panel A y se puntuó una sola vez, después de elegir la asignación de bits en el panel A. No hay resultados de MMLU completo, HumanEval, GSM8K ni tareas agénticas.

## Requisitos de hardware

- Memoria: el repositorio ocupa 23,12 GiB en disco; se recomienda un Mac con al menos 32 GB de memoria unificada para cargar los pesos y dejar margen para el contexto.
- GPU: orientado a Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA ni AMD.
- GPU de consumo: no aplica en el sentido habitual; el equivalente es un Mac con memoria unificada suficiente.
- Despliegue: `hanzo-engine serve -m zen7-3bit-r1` (medido con hanzo-engine 1.7.118). El autor indica que otros runtimes MLX deberían cargarlo como cargan la compilación de 2 bits, por compartir el diseño mixto, pero no se probó.
- Requisito de kernels: servir las capas de expertos a 3 bits necesita un motor cuyos kernels Metal incluyan la reducción de expertos a 3 bits; los motores compilados sin el compilador de Metal necesitan el arreglo en la lista de fuentes de kernels del motor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B MLX 3-bit r1 | 35B totales, 3B activos (según identificador) | No disponible | 67,3 % / 72,0 % en MMLU-Pro ciencias (paneles A y B) | Apache 2.0 | Hugging Face, formato MLX |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B totales, 3B activos (según identificador) | No disponible | 42,7 % / 60,7 % en los mismos paneles | Apache 2.0 | Hugging Face, formato MLX |
| zenlm/zen7-35b-a3b-mlx-2bit | 35B totales, 3B activos (según identificador) | No disponible | 48,0 % / 54,7 % en los mismos paneles | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de datos de otros modelos MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- Las evaluaciones cubren solo dos paneles de 150 preguntas de física, química y biología; no se han medido código, matemáticas ni tareas agénticas.
- Todas las mediciones se hicieron con el modo de razonamiento desactivado; con las etiquetas think activas los resultados y la diferencia frente a otras compilaciones pueden variar.
- El panel B se puntuó una sola vez después de seleccionar la asignación de bits en el panel A, por lo que existe riesgo de sobreajuste a las preguntas de evaluación.
- El autor no detalla sesgos conocidos, tasas de alucinación ni comportamiento fuera de inglés y chino.
- La longitud de contexto no está documentada.
- El despliegue requiere un motor con kernels Metal para reducción de expertos a 3 bits; motores sin compilador de Metal necesitan un parche.
- El rendimiento en runtimes MLX distintos de hanzo-engine no está verificado.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base no publica detalles de entrenamiento que permitan auditar la procedencia de los datos.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit-r1
- Compilación 3-bit de origen: `zenlm/zen7-35b-a3b-mlx-3bit@5e0b1c6a`
- Compilación 2-bit de origen: `zenlm/zen7-35b-a3b-mlx-2bit@40e3a165`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
