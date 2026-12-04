# OrbitLabsCo/Qwen3.6-35B-A3B

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba. Se trata de la primera variante de pesos abiertos de la serie Qwen3.6, sucesora de la familia Qwen3.5, y está orientada explícitamente a cargas de trabajo de programación agéntica y razonamiento a nivel de repositorio. El modelo combina un codificador de visión con un transformer híbrido que alterna capas de atención lineal (Gated DeltaNet) y atención con compuertas (Gated Attention), organizadas en una arquitectura de mezcla de expertos (MoE).

Con 35.000 millones de parámetros totales y solo 3.000 millones activados por token, el modelo busca un equilibrio entre capacidad y coste de inferencia: ofrece el rendimiento de un modelo denso grande con el coste computacional de uno mucho menor. Incorpora 256 expertos con 8 enrutados más 1 compartido por capa, y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia actual del modelo radica en dos innovaciones declaradas por el autor: mejoras sustanciales en flujos de trabajo de frontend y razonamiento a nivel de repositorio (agentic coding), y una nueva opción de "preservación del razonamiento" que retiene el contexto de razonamiento de mensajes históricos para reducir la sobrecarga en desarrollo iterativo. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopción comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; transformer híbrido con capas Gated DeltaNet (atención lineal) y Gated Attention, con MoE |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face Transformers); compatible con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con dimensión oculta de 2048 y un layout de 10 bloques que alternan tres repeticiones de (Gated DeltaNet → MoE) seguidas de una (Gated Attention → MoE). Las capas de Gated DeltaNet usan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas de Gated Attention usan 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, con RoPE de dimensión 64. La capa MoE contiene 256 expertos con dimensión intermedia de 512, activando 8 enrutados más 1 compartido. El embedding de tokens y la salida LM tienen 248.320 entradas (con padding). El modelo se entrenó con multi-step MTP (multi-token prediction).

El entrenamiento consta de dos fases: pre-entrenamiento y post-entrenamiento. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la "preservación del razonamiento" (thinking preservation), que permite retener el contexto de razonamiento de mensajes históricos en conversaciones iterativas, reduciendo el coste de recómputo. El codificador de visión habilita la entrada image-text-to-text.

## Capacidades

- Generación de texto y razonamiento general en modo conversacional.
- Programación agéntica: manejo de flujos de trabajo de frontend y razonamiento a nivel de repositorio.
- Comprensión de imágenes (pipeline image-text-to-text).
- Modo de razonamiento con preservación de contexto histórico (thinking preservation) para desarrollo iterativo.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes multi-paso: implícito en las capacidades de agentic coding y en los benchmarks SWE-bench y Terminal-Bench.
- Capacidades multilingües: no disponibles en detalle; el benchmark SWE-bench Multilingual sugiere soporte de múltiples lenguajes de programación.
- Predicción multi-token (MTP) entrenada con múltiples pasos, lo que puede habilitar decodificación especulativa.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un repositorio y un issue, razonar sobre el código y proponer parches, apoyándose en su ventana de 262.144 tokens para cargar múltiples ficheros y su entrenamiento específico en SWE-bench (73,4 en Verified).
- Asistente de programación en IDE: integración vía vLLM o SGLang para autocompletado, refactorización y explicación de código con contexto de repositorio completo.
- Automatización de tareas de terminal: el modelo aborda flujos de línea de comandos y operaciones de sistema (evaluado en Terminal-Bench 2.0), adecuado para agentes de DevOps que ejecutan comandos y verifican resultados.
- Generación de interfaces frontend: dado su énfasis en flujos de frontend, puede generar componentes y maquetación a partir de descripciones o capturas de imagen gracias al codificador de visión.
- Análisis de documentación técnica con imágenes: al ser image-text-to-text, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o mockups junto con texto para generar explicaciones o código.
- Desarrollo iterativo con agente de larga duración: la preservación del razonamiento reduce el coste de repetir contexto en sesiones multi-turno, útil en pipelines de CI/CD que ejecutan agentes de corrección de tests de forma repetida.
- Procesamiento de repositorios grandes: la extensión de contexto hasta 1.010.000 tokens permite analizar monorepos o auditar cambios masivos en una sola pasada.

## Benchmarks y rendimiento

Datos de benchmarks de lenguaje publicados en la model card (columnas comparativas según el autor):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible (truncado) | no disponible | no disponible | no disponible | no disponible |

Nota: la información proporcionada se trunca durante la fila de Terminal-Bench 2.0, por lo que no se dispone del resto de resultados. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 35B parámetros en FP16 requieren aproximadamente 70 GB de VRAM; en cuantización de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB. Estas cifras son estimaciones genéricas y no datos publicados por el autor.
- GPU recomendadas: para FP16, GPU de 80 GB como A100 o H100. Para cuantizaciones de 8 y 4 bits, GPU profesionales de 24-48 GB (A6000, L40S) o consumer de gama alta (RTX 4090 de 24 GB en 4 bits).
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) con cuantización de 4 bits, sujeto a la disponibilidad de pesos GGUF/AWQ, no confirmada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | SWE-bench Verified | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | 35B | 3B | 262.144 (ext. 1.010.000) | 73,4 | Apache 2.0 |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | 70,0 | no disponible |
| Qwen3.5-27B | 27B | denso | no disponible | 75,0 | no disponible |
| Gemma4-31B | 31B | denso | no disponible | 52,0 | no disponible |
| Gemma4-26B-A4B | 26B | 4B | no disponible | 17,4 | no disponible |

Los datos de la comparativa proceden de la tabla publicada por el autor; los detalles de contexto y licencia de los modelos competidores no se especifican en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado por el autor; aplicable el riesgo habitual de los modelos generativos, especialmente en tareas de código donde puede producir APIs o ficheros inexistentes.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el rendimiento fuera del inglés y de los lenguajes de programación evaluados no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el enlace de licencia apunta al repositorio oficial de Qwen; conviene verificar los términos exactos antes de desplegar en producción.
- Caveat de producción: el repositorio de Hugging Face aparece con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB en el momento de la consulta, lo que sugiere que los pesos podrían no estar aún completamente subidos o que la publicación es muy reciente. Verificar la integridad de los artefactos antes de su uso.
- Los resultados de benchmarks son los reportados por el autor y no han sido verificados de forma independiente.
- No se especifican los tipos de cuantización soportados ni el número de tokens de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.6-35B-A3B
- Repositorio oficial de referencia (licencia): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog del modelo: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
