# omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35B parámetros totales y 3B activos por token. Esta ficha describe la build cuantizada en formato MLX publicada por omko-ai, pensada para ejecutarse en Macs con Apple Silicon y 24 GB o más de memoria unificada mediante el runtime oMLX. El objetivo es hacer viable un modelo MoE de gran tamaño en hardware de consumo Apple, reduciendo el peso en disco a 23,7 GB con cuantización de 3 bits.

La build aplica cuantización de 3 bits sobre los pesos originales en BF16 y se distribuye bajo la licencia Omko Open Model License (OOML) v1.0, mientras que el modelo base Qwen4-35B-A3B se publica bajo Apache 2.0. El autor reporta métricas de fidelidad frente al original (Mean KLD de 0,241 y 86,1% de coincidencia en el token más probable) y un rendimiento de 75 tokens por segundo en un Mac mini con M5 Pro de 48 GB, usando la función SSD N-gram Offload de oMLX.

La relevancia de esta build radica en que permite desplegar localmente un MoE de 35B con solo 3B activos en equipos Apple de gama alta, sin GPU dedicada y con una API compatible con OpenAI a través del binario omlx-cli. Es una opción práctica para desarrollo local, prototipado y experimentación con modelos de gran tamaño en entornos macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.827 (segun safetensors); el autor lo denomina 35B-A3B |
| Parametros activos | 3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (build MLX); existe build GGUF desde 12,95 GB en otro repo |
| Idiomas soportados | no disponible |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe variante GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 3B parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño total. Esta build concreta no entrena el modelo, sino que cuantiza los pesos originales en BF16 a 3 bits y los empaqueta en formato MLX para su ejecución en oMLX sobre Apple Silicon. El repositorio ocupa 23,7 GB en disco y, con SSD N-gram Offload activado, oMLX mantiene unos 15 GB en memoria.

El autor documenta el proceso de evaluación de la cuantización comparando la build con el modelo original BF16 sobre 854.335 tokens generados a partir de 600 prompts de dominios públicos (chat, código, uso de herramientas, matemáticas y multilingüe). Las métricas reportadas son Mean KLD de 0,241 y 86,1% de coincidencia en el token más probable. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de arquitectura más allá de la propia naturaleza MoE.

## Capacidades

- Generación de texto en modo chat multi-turno mediante la API compatible con OpenAI de omlx-cli.
- Razonamiento y matemáticas: la model card incluye un ejemplo de consulta aritmética ("What is 17 * 23?") y menciona prompts de matemáticas en su conjunto de evaluación.
- Generación de código: el conjunto de evaluación incluye prompts de coding, lo que sugiere capacidad para tareas de programación.
- Uso de herramientas (tool use): el conjunto de evaluación incluye prompts de tool-use, indicando soporte para function calling en el modelo base.
- Capacidades multilingües: el conjunto de evaluación incluye prompts multilingües, aunque no se especifican los idiomas concretos.
- Entrada solo de texto en esta build: la model card indica "Input: Text only", mientras que el modelo original admite texto e imagen.
- Ejecución local en Apple Silicon con API HTTP expuesta por omlx-cli serve en el puerto 8000.

## Casos de uso

- Asistente de desarrollo local en Mac: ejecutar el modelo con omlx-cli serve y consumirlo desde editores o scripts mediante la API compatible con OpenAI, aprovechando los 75 tokens por segundo reportados en M5 Pro.
- Prototipado de agentes con tool calling: el modelo base soporta uso de herramientas, por lo que se puede integrar en flujos de agente que consulten APIs externas desde un entorno macOS sin GPU dedicada.
- Generación y revisión de código en local: usar los prompts de coding del conjunto de evaluación como referencia y desplegar el modelo para autocompletado o explicación de fragmentos en proyectos personales.
- Experimentación académica con MoE cuantizados: comparar el comportamiento de la build de 3 bits frente al original BF16 usando las métricas de KLD y coincidencia de token publicadas por el autor.
- Chat multilingüe de propósito general: aprovechar el soporte multilingüe del modelo base para conversaciones y resúmenes en varios idiomas, con la salvedad de que los idiomas no están detallados.
- Evaluación de fidelidad de cuantización: reproducir el protocolo del autor (600 prompts, 854.335 tokens) para medir la degradación de otras builds o configuraciones de muestreo.
- Servicio de inferencia ligero en red local: exponer el endpoint /v1/chat/completions en un Mac mini o Mac Studio para que otras máquinas de la red consuman el modelo sin infraestructura cloud.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente al modelo original BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Build | Tamano (GB) | Mean KLD | Same top token |
|---|---|---|---|
| VisualInference 3bit-32GB | 22,40 | 0,277 | 84,6% |
| Omko MLX 24GB (esta build) | 23,68 | 0,241 | 86,1% |
| VisualInference 2bit-24GB | 24,82 | 0,498 | 78,5% |

Las métricas se calcularon sobre 854.335 tokens generados por el modelo original a partir de 600 prompts de chat, coding, tool-use, matemáticas y multilingüe. Mean KLD mide la divergencia de las probabilidades del siguiente token frente al original sobre sus 1.024 tokens más probables (menor es mejor). Same top token mide la frecuencia con la que la build elige el mismo siguiente token que el original. El autor advierte que KLD depende del texto y que solo deben compararse builds dentro de la misma columna. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB en Macs con Apple Silicon (de ahí el nombre de la build); con SSD N-gram Offload activado, oMLX mantiene unos 15 GB en memoria.
- GPU: no aplica GPU dedicada; se ejecuta sobre la GPU integrada de Apple Silicon mediante MLX.
- Cabe en consumer hardware Apple: Mac mini con M5 Pro de 48 GB probado por el autor a 75 tokens por segundo; se asume compatible con otros chips Apple Silicon de 24 GB o más.
- Sistema operativo: macOS 15 o superior; probado en macOS 27.0.
- Runtime: oMLX 0.8.5 o superior, con la opción SSD N-gram Offload activada para ajustarse al presupuesto de memoria indicado.
- Despliegue: app oMLX o binario omlx-cli serve con API compatible con OpenAI; existe build GGUF para llama.cpp en GPUs, CPUs y Macs desde 12,95 GB.
- Latencia y throughput: 75 tokens por segundo en Mac mini con M5 Pro (48 GB) según el autor; no se reportan cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX (esta build) | 55,5B totales, 3B activos | no disponible | OOML v1.0 | MLX / oMLX | Mean KLD 0,241; 86,1% same top token; 23,7 GB |
| omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX | mismo modelo base | no disponible | OOML v1.0 | MLX / oMLX | Build para Macs de 36 GB o más |
| omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX | mismo modelo base | no disponible | OOML v1.0 | MLX / oMLX | Build para Macs de 48 GB o más |
| omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF | mismo modelo base | no disponible | OOML v1.0 | GGUF / llama.cpp | Desde 12,95 GB; GPUs, CPUs y Macs |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Apache 2.0 | BF16 | Entrada de texto e imagen; referencia de fidelidad |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de 3 bits: aunque el autor reporta buena fidelidad (Mean KLD 0,241), existe una degradación medible frente al BF16 original que puede afectar a tareas sensibles a la precisión.
- Entrada solo de texto en esta build: pierde la capacidad de entrada de imagen que sí tiene el modelo original Qwen4-35B-A3B.
- Requiere hardware Apple Silicon con 24 GB o más y macOS 15 o superior; no es ejecutable en GPUs NVIDIA o AMD en este formato.
- Dependencia del runtime oMLX 0.8.5 o superior y de la función SSD N-gram Offload para cumplir el presupuesto de memoria indicado.
- Licencia OOML v1.0 para esta build, distinta de la Apache 2.0 del modelo base; es necesario revisar LICENSE y NOTICE antes de uso comercial.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues con requisitos concretos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de sesgo o robustez en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria ni de validación independiente de las métricas reportadas.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build para 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build para 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases
- Equipo Qwen: https://huggingface.co/Qwen
