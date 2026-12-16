# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 2.031.739.904 parámetros (aproximadamente 2,03 B, con 1,7 B efectivos) derivado de Qwen3-1.7B mediante una cadena de ajuste supervisado (SFT). Lo desarrolla el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Su propuesta central es el razonamiento de doble modalidad mental: un único conjunto de pesos que genera tres fases diferenciadas por tokens de rol, etiquetas explore, examine y response, de modo que el modelo primero razona libremente, después se critica de forma adversarial y finalmente sintetiza una respuesta limpia.

El modelo se entrenó con TRL sobre el conjunto de datos zai-org/LongWriter-6k (según los metadatos del Hub) y, según la model card, sobre KK04/LogicInference_OA reformateado al bucle cognitivo de DualMind. La arquitectura subyacente es Qwen3ForCausalLM con 28 capas, tamaño oculto de 2048, atención GQA con 16 cabezas de consulta y 8 de clave/valor, y una ventana de contexto de 40.960 tokens. Se distribuye en safetensors con licencia Apache 2.0.

Su relevancia actual reside en que propone una alternativa estructural al razonamiento en cadena convencional: en lugar de una única corriente de pensamiento, el modelo dispone de un mecanismo explícito de autocorrección dentro de los mismos pesos, orientado a despliegues en el borde (edge) por su tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03 B; 1,7 B efectivos según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamano oculto | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Precision de entrenamiento | BF16 (entrenado en H100) |
| Tamano del repositorio | 4,1 GB |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |

## Arquitectura y entrenamiento

DualMind parte de Qwen3ForCausalLM, un transformer decoder-only con atención de consulta agrupada (GQA), 28 capas y un tamaño oculto de 2048. No es un modelo MoE ni híbrido SSM: todos los parámetros están activos en cada token. La innovación no reside en la arquitectura física, sino en el condicionamiento por rol: el mismo modelo genera tres bloques diferenciados por etiquetas de rol (explore, examine y response) que estructuran un ciclo de razonamiento, autocrítica adversarial y síntesis.

El entrenamiento se realizó mediante SFT con TRL en una GPU H100 de Colab, en precisión BF16, durante 512 pasos con una tasa de aprendizaje de 5e-6. La cadena de destilación documentada es: Qwen3-1.7B, seguido de DiStil-Qwen3-1.7B-uncensored (SFT sin censura), después Disctil-Qwen3-1.7B (refinamiento DISC) y finalmente DualMind. Los datos de entrenamiento proceden de KK04/LogicInference_OA, con soluciones de cadena de pensamiento reestructuradas en el formato de tres bloques mediante detección de disparadores léxicos (check, verify, however, but wait) y un respaldo posicional 70/30 para localizar la transición entre razonamiento y verificación. Los metadatos del Hub indican además el uso del conjunto zai-org/LongWriter-6k. La model card menciona una siguiente iteración en entrenamiento sobre Crownelius/Opus-4.6-Reasoning-3300x, con 2.160 muestras de razonamiento de Claude Opus 4.6 y columnas thinking/solution pre-separadas.

## Capacidades

- Generación de texto y razonamiento estructurado en tres fases mediante etiquetas de rol (explore, examine, response).
- Autocrítica adversarial: la fase examine relee la salida de explore buscando errores, huecos y pasos no verificados.
- Razonamiento lógico y matemático, orientado por el conjunto de datos de inferencia lógica empleado en el ajuste.
- Síntesis de respuesta final a partir del diálogo interno, con menor contaminación de pasos descartados.
- Generación de código y matemáticas: capacidad heredada de Qwen3-1.7B, aunque no documentada explícitamente en la model card.
- Conversación multi-turno: el formato de prompt documentado emplea marcas de usuario y bloques de rol.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explícita; el bucle explore-examine-response es en sí mismo un mecanismo multi-paso interno.
- Modo thinking: implementado mediante las etiquetas de rol explore y examine, no mediante etiquetas think convencionales.
- Visión y audio: no disponibles.

## Casos de uso

- Razonamiento lógico y matemático en el borde: con 2,03 B de parámetros y 40.960 tokens de contexto, el modelo puede ejecutar demostraciones y problemas de inferencia lógica en dispositivos con recursos limitados, usando el bucle explore-examine-response para reducir errores de derivación antes de emitir la respuesta.
- Tutoría y explicación paso a paso: la estructura de tres bloques permite mostrar al estudiante el razonamiento libre, la verificación de cada paso y la conclusión limpia, lo que resulta útil en plataformas educativas que quieren exponer el proceso de corrección.
- Generación de documentación técnica con autoverificación: el modelo puede redactar una explicación en explore, revisar consistencia y afirmaciones en examine y emitir una versión final en response, reduciendo afirmaciones no comprobadas en textos largos.
- Asistentes conversacionales de contexto largo: la ventana de 40.960 tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos en una sola pasada, con la fase examine como filtro de calidad antes de responder.
- Verificación de borradores y detección de errores: integrado en un pipeline de revisión, el modelo puede recibir un texto o una derivación en explore y usar examine para señalar incoherencias, huecos lógicos o pasos incorrectos antes de producir la respuesta final.
- Prototipado de agentes de razonamiento en investigación: el formato de roles permite experimentar con dinámicas de colisión cognitiva dentro de un único modelo, útil para estudiar autocorrección y destilación de cadenas de pensamiento sin desplegar varios modelos.
- Despliegue en entornos con GPU de consumo: al caber en tarjetas de gama media en BF16 o cuantizado, puede servir como modelo local para tareas de razonamiento y generación de texto en estaciones de trabajo o entornos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos, más memoria para el contexto (hasta 40.960 tokens) y las cachés KV; en la práctica, entre 6 y 10 GB según la longitud de secuencia.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,2 GB para pesos; en 4 bits, alrededor de 1,2 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluación a máxima longitud de contexto; RTX 4090, RTX 3090 o RTX 4080 para inferencia cómoda en BF16 con contexto moderado.
- GPU de consumo: cabe en tarjetas con 8 GB o más en BF16 para contextos cortos y en tarjetas con 6 GB o más si se cuantiza; en GPUs de 4 GB solo sería viable con cuantización agresiva y contextos reducidos.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados oficialmente, aunque el formato safetensors permite convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind | ~2,03 B (1,7 B efectivos) | 40.960 tokens | Tres fases por rol (explore, examine, response) | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen3-1.7B | ~1,7 B | no disponible en la informacion proporcionada | Razonamiento estándar de Qwen3 | Apache 2.0 (según el modelo base) | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored | ~1,7 B | no disponible en la informacion proporcionada | SFT sin censura sobre Qwen3 | no disponible | Hugging Face |
| Disctil-Qwen3-1.7B | ~1,7 B | no disponible en la informacion proporcionada | Refinamiento DISC | no disponible | Hugging Face |

La comparativa se limita a los modelos de la propia cadena de destilación, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas externas en la información proporcionada. DualMind se diferencia de su base por el condicionamiento por roles y por el contexto declarado de 40.960 tokens; el resto de diferencias de rendimiento no están cuantificadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo deriva de una cadena de SFT sin censura (DiStil-Qwen3-1.7B-uncensored), por lo que puede reproducir contenido sensible o sesgado presente en los datos de ajuste.
- Riesgo de alucinación: presente como en cualquier modelo de 1,7 B; la fase examine está diseñada para mitigarlo, pero no hay evaluaciones publicadas que cuantifiquen la reducción.
- Limitaciones de contexto e idioma: el contexto declarado es de 40.960 tokens, pero no se documenta el rendimiento efectivo a longitudes máximas; los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base sin censura puede arrastrar obligaciones o consideraciones adicionales no detalladas.
- Caveats para producción: el entrenamiento se realizó en 512 pasos sobre un conjunto de datos de inferencia lógica, por lo que la generalización a dominios ajenos al razonamiento lógico no está verificada; el formato de tres bloques exige prompts y plantillas específicas y puede degradarse si el modelo no cierra correctamente las etiquetas de rol.
- La model card mezcla referencias a marcos teóricos propios (Discrepancy Calculus) sin validación externa publicada; deben tratarse como material descriptivo del autor, no como garantía de rendimiento.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo intermedio Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Conjunto de datos KK04/LogicInference_OA: https://huggingface.co/datasets/KK04/LogicInference_OA
- Conjunto de datos Crownelius/Opus-4.6-Reasoning-3300x: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Conjunto de datos zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Repositorio de experimentos del autor: https://huggingface.co/reaperdoesntknow
