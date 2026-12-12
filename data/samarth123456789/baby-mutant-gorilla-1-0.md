# Samarth123456789/baby-mutant-gorilla-1.0

## Resumen

Baby-Mutant-Gorilla-1.0 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con bucle ("looped transformer") construido sobre el tronco denso de Qwen3.8-27B y publicado por el usuario Samarth123456789 en Hugging Face. El modelo ensambla cuatro expertos enrutados (el propio tronco más BAAI/AREX-2, sabicap/sabi-noema y Qwen3.8-Queen-27B) en una arquitectura `qwen35moe` de 64 capas, tamaño oculto 5120 y 17408 de dimensión intermedia MoE, con un experto compartido por capa. El resultado son 95,35 mil millones de parámetros totales, de los cuales aproximadamente 61,12 mil millones están activos por token con enrutamiento top-2.

La innovación principal es un bucle virtual sobre las capas 24-39: un bloque de 16 capas se ejecuta dos veces con un residual amortiguado (alpha 0,40), una penalización de contraste LoopCD sobre el estado oculto y una penalización de router (0,20) que evita que la segunda pasada reseleccione el mismo experto top-1 de la primera. Los pesos físicos siguen siendo 64 capas, pero los módulos de memoria asignan 80 ranuras lógicas de KV y Gated DeltaNet para que ambas pasadas no compartan estado recurrente. El modelo se distribuye únicamente en formato GGUF para llama.cpp, con dos niveles de cuantización (Tier1-Flagship de 78,24 GiB a 7,05 BPW y Tier2-STEM de 47,48 GiB a 4,28 BPW).

Es relevante porque demuestra una vía poco explorada para aumentar la profundidad efectiva de un transformer sin añadir parámetros, combinando MoE con repetición de capas y recetas de cuantización específicas por bloque. No obstante, el propio autor lo describe como un artefacto de investigación con conjuntos de evaluación pequeños (30 y 24 prompts), no como un modelo de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle virtual (looped Mixture-of-Experts), formato `qwen35moe`, 64 capas, hidden size 5120, `moe_intermediate_size` 17408, un experto compartido por capa, Gated DeltaNet |
| Parametros totales | 95.348.678.144 (95,35B) |
| Parametros activos | Aproximadamente 61,12B por token con enrutamiento top-2 (68,45B enrutados entre cuatro expertos, 17,11B en expertos compartidos, 9,78B en atención/DeltaNet/embeddings) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Tier1 con Q6_K (expertos enrutados, embeddings, head), Q8_0 (atención, proyecciones Gated DeltaNet, expertos compartidos) y F32 (routers y norms); Tier2 con IQ4_XS (expertos del bloque de bucle), IQ3_S/IQ3_XXS adaptativo (expertos fuera del bucle), Q6_K (atención y expertos compartidos), Q8_0 (DeltaNet) y F32 (routers y norms) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); repo de 135,1 GB |

## Arquitectura y entrenamiento

El modelo parte de un tronco denso Qwen3.8-27B normalizado a 64 capas de texto, con 26,90B de parámetros. Sobre ese tronco se ensamblan tres expertos adicionales (BAAI/AREX-2, sabicap/sabi-noema y Qwen3.8-Queen-27B) para formar un MoE de cuatro expertos con enrutamiento top-2. El tronco se mantiene denso y estable mientras los expertos enrutados aportan capacidad. La novedad estructural es el bucle virtual en las capas 24-39: dos pasadas sobre un bloque de 16 capas con residual amortiguado (`--loop-alpha 0.40`), extrapolación contrastiva LoopCD sobre el estado oculto (`--loopcd-omega 0.35`, `--loopcd-margin 0.25`) y penalización de router de 0,20 para diversificar la selección de expertos entre pasadas. La primera pasada enruta top-1 (`--loop-pass1-topk 1`); un experimento con top-2 en la primera pasada degradó la codificación (6/10 frente a 8/10) y fue descartado.

El bucle añade cómputo pero no parámetros: los pesos físicos permanecen en 64 capas, mientras que los módulos de memoria asignan 80 ranuras lógicas de KV y DeltaNet para aislar el estado recurrente de cada pasada. La implementación es un parche C++ acotado (`bmg_rerouted_loop_fixed.patch`, 70 KB) restringido a `src/`, `ggml/`, `common/`, `include/` y `tools/`. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el proceso descrito es de ensamblaje y cuantización, no de preentrenamiento desde cero. La calibración de las cuantizaciones usa una imatrix de 80 fragmentos (aproximadamente 40K tokens; 46% código, 22% herramientas/JSON, 22% STEM, 10% prosa) que cubre 192 de 192 tensores de experto, con cobertura mínima del 64,95% y mínima del 72,55% en el bloque de bucle.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de conversaciones multi-turno.
- Razonamiento STEM y conceptual: el autor reporta una mejora estable de +1 prompt en la suite STEM de 30 prompts respecto al tronco denso.
- Generación de código, incluyendo código con tests unitarios; el rendimiento varía entre ejecuciones y requiere verificación con tests.
- Tool calling y function calling: alcanza paridad con el modelo base en la suite de herramientas (6/10), con fallos atribuidos a diferencias estrictas de formato de argumentos.
- Razonamiento multi-paso (multi-hop STEM) evaluado en el conjunto duro de 24 prompts.
- Modo de razonamiento con etiquetas think, que consume tokens de la ventana de generación y puede provocar truncamiento si el límite es bajo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Identidad opcional mediante el sidecar `identity-lora-v2-moe.gguf` (21 MB), que permite que el modelo responda con el nombre del proyecto a preguntas de identidad; no está integrado en los GGUF principales.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Razonamiento STEM y resolución de problemas conceptuales: el Tier1-Flagship muestra una mejora estable sobre el tronco denso en la suite STEM, por lo que es adecuado para asistencia en matemáticas, física o explicaciones técnicas donde se prioriza la precisión sobre la latencia.
- Tool calling en asistentes con funciones: el modelo alcanza paridad con el base en la suite de herramientas, de modo que puede integrarse en agentes que invocan APIs, con la advertencia de que los formatos de argumentos deben validarse en el lado del orquestador (por ejemplo, normalizar `Japanese` a `ja` o `kilometers` a `km`).
- Generación de código con verificación por tests: el Tier1 mantiene 9/10 en codificación en la primera ejecución de la suite de 30 prompts; se usaría en pipelines donde el código generado pase por tests unitarios antes de fusionarse, y con un límite de generación de 1536-2048 tokens para evitar truncamientos dentro del bloque de razonamiento.
- Despliegue en una GPU de 48 GB con el Tier2-STEM: al ocupar 47,48 GiB, cabe en tarjetas como la RTX 6000 Ada o A6000 y ofrece un rendimiento 1,78 veces más rápido que el Tier1, lo que lo hace apto para prototipado interactivo y trabajo STEM en estación de trabajo.
- Investigación sobre arquitecturas con bucle y MoE: el parche C++ y las recetas de cuantización por bloque permiten reproducir experimentos sobre profundidad efectiva sin aumentar parámetros, útil para grupos que estudian eficiencia computacional.
- Evaluación comparativa de cuantizaciones: las dos recetas (7,05 BPW y 4,28 BPW) con imatrix específica por dominio sirven como caso de estudio de cómo el error de cuantización se amplifica dentro de un bloque reutilizado y cómo compensarlo con un suelo de precisión más alto.
- Asistencia conversacional en inglés con contexto multi-turno: el modelo mantiene identidad limpia (los 64 tensores de atención verifican a `max_abs = 2.980e-08` frente al tronco denso) y puede usarse en chat, aunque sin datos publicados de longitud de contexto.

## Benchmarks y rendimiento

Resultados propios del autor, deterministas (temperatura 0, top_p 1, `--max-tokens 1280`, timeout 600). Suite de 30 prompts (10 código / 10 herramientas / 10 STEM):

| Modelo | Código | Herramientas | STEM |
|---|---|---|---|
| Qwen3.8-27B denso, 26,9B (referencia) | 9/10 | 6/10 | 7/10 |
| Tier1-Flagship, 95,4B, ejecución 1 | 9/10 | 6/10 | 8/10 |
| Tier1-Flagship, 95,4B, ejecución 2 | 7/10 | 6/10 | 8/10 |
| Tier1-Flagship, 95,4B, steerA | 7/10 | 6/10 | 8/10 |
| Tier2-STEM, 95,4B (control) | 8/10 | 6/10 | 7/10 |

Conjunto duro validado de 24 prompts (8 de código verificados por ejecución / 8 de herramientas estrictas / 8 de STEM multi-hop):

| Modelo | Código | Herramientas | STEM |
|---|---|---|---|
| Qwen3.8-27B denso, 26,9B | 4/8 | 5/8 | 7/8 |
| Tier1-Flagship, 95,4B | 4/8 | 5/8 | 7/8 |

El autor indica que los resultados de benchmarks externos son extrapolaciones y no mediciones; no se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: Tier1-Flagship ocupa 78,24 GiB en disco y no cabe en una GPU de 48 GB (47 capas de expertos van a RAM del host, con la consiguiente penalización de latencia); Tier2-STEM ocupa 47,48 GiB y está diseñado para caber en una tarjeta de 48 GB.
- GPU recomendadas: para Tier1, GPU de 80 GB o superior (A100 80GB, H100 80GB) o configuraciones multi-GPU; para Tier2, RTX 6000 Ada 48GB, A6000 48GB o similares.
- GPU de consumo: no se documenta que ninguna de las dos variantes quepa en GPUs de consumo de 24 GB o menos; el Tier2 requiere 48 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con el parche C++ específico del autor), endpoints compatibles según los tags del repo. No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: el autor reporta que Tier2-STEM es 1,78 veces más rápido que Tier1; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 30 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baby-Mutant-Gorilla-1.0 Tier1 | 95,35B totales, ~61,12B activos | No disponible | Código 9/10, herramientas 6/10, STEM 8/10 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-27B denso (base) | 26,9B | No disponible | Código 9/10, herramientas 6/10, STEM 7/10 | No disponible en la información | Hugging Face |
| Qwen3.8-Queen-27B (experto fuente) | 27B (aproximado) | No disponible | No disponible | No disponible | Hugging Face |
| BAAI/AREX-2 (experto fuente) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparación con el tronco denso es la más significativa: el MoE con bucle añade 68,45B de parámetros totales y mejora +1 prompt en STEM, mantiene paridad en herramientas y muestra variabilidad de ±1-2 en código. No se dispone de datos de benchmarks estándar para comparar con otros MoE de tamaño similar.

## Limitaciones y advertencias

- El propio autor describe el modelo como un artefacto de investigación con conjuntos de evaluación pequeños (30 y 24 prompts), no como un modelo de frontera; las conclusiones sobre capacidad son limitadas.
- Los resultados de código varían ±1-2 entre ejecuciones; el código generado debe verificarse siempre con tests unitarios.
- El truncamiento a 1280 tokens corta respuestas dentro del bloque de razonamiento (etiquetas think) en lugar de producir respuestas incorrectas; para código se recomienda un límite de 1536-2048 tokens.
- En el Tier2, la cuantización a ~3 bpw puede romper la sintaxis en código con tests estrictos (se observó un fallo real en `rotate_matrix`).
- Los fallos en herramientas son diferencias estrictas de formato de argumentos compartidas con el modelo base, no errores de razonamiento; requieren normalización en el orquestador.
- Idiomas: solo inglés según la model card; no se documenta soporte multilingüe.
- Longitud de contexto: no disponible en la información proporcionada.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.8-27B y otros modelos, hereda los sesgos de sus fuentes, no evaluados por el autor.
- Riesgo de alucinación: no cuantificado; el modo de razonamiento con etiquetas think puede producir cadenas largas que consumen la ventana de generación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo incorpora pesos de Qwen3.8-27B, BAAI/AREX-2, sabicap/sabi-noema y Qwen3.8-Queen-27B cuyas licencias deben verificarse por separado antes de un despliegue comercial.
- El Tier1 no cabe en una GPU de 48 GB y descarga 47 capas de expertos a RAM del host, con latencia elevada; no es apto para producción de baja latencia en ese hardware.
- La identidad del modelo no está integrada por defecto; requiere el sidecar `identity-lora-v2-moe.gguf` si se necesita que responda con el nombre del proyecto.
- El parche C++ específico (`bmg_rerouted_loop_fixed.patch`) es necesario para ejecutar el bucle; no es compatible con versiones estándar de llama.cpp sin aplicarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samarth123456789/baby-mutant-gorilla-1.0
- Demo en vivo (ambos modelos): https://huggingface.co/spaces/Samarth123456789/BMG-2.0-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Experto fuente: https://huggingface.co/BAAI/AREX-2
- Experto fuente: https://huggingface.co/sabicap/sabi-noema
- Experto fuente: https://huggingface.co/Qwen/Qwen3.8-Queen-27B
