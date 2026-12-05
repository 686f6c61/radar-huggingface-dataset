# vwdubb/sabi-noema-FP8

## Resumen

Sabi-Noema es un modelo de lenguaje de tipo agéntico desarrollado por el equipo de sabicap, construido mediante aprendizaje por refuerzo sobre Qwen3.8-27B. El modelo que nos ocupa, `vwdubb/sabi-noema-FP8`, es una cuantización FP8 del original realizada por el usuario vwdubb, orientada a reducir los requisitos de memoria para su despliegue en producción. Se trata de un modelo denso de aproximadamente 27.000 millones de parámetros con una arquitectura híbrida de atención y una ventana de contexto de 262.144 tokens.

El objetivo declarado del modelo es mejorar simultáneamente la capacidad agéntica y la eficiencia de razonamiento de un modelo de tamano medio. Según la model card, Sabi-Noema supera a su base en tareas de terminal, ingeniería de software y uso de herramientas, al tiempo que reduce de forma notable el número de tokens generados por tarea. Esto lo hace relevante para despliegues donde el coste por inferencia y la latencia importan tanto como la precisión.

La versión FP8 aquí descrita emplea el formato de compresión de `compressed-tensors` y mantiene la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial. El modelo está pensado para flujos de trabajo con llamadas a herramientas, razonamiento multi-paso y tareas de codificación de larga duración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (atención híbrida, base Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite conversión a GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, compressed-tensors) |

## Arquitectura y entrenamiento

Sabi-Noema parte de Qwen3.8-27B, un transformer denso de aproximadamente 27.000 millones de parámetros con atención híbrida y una ventana de contexto de 262.144 tokens. Sobre esta base, el equipo aplicó un proceso de aprendizaje por refuerzo utilizando exclusivamente entornos de código abierto, según indica la model card. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas adicionales como DPO o RLHF supervisado más allá del RL con entornos.

La innovación principal reside en el entrenamiento agéntico orientado a la eficiencia: el modelo aprende a resolver tareas con un número de tokens de salida significativamente menor que su base. La model card menciona también una variante con atención latente multi-cabeza (MLA) para sesiones largas por GPU, aunque no forma parte de esta ficha. La cuantización FP8 de vwdubb conserva la arquitectura y el comportamiento del original, reduciendo el peso de los pesos de ~55 GB en BF16 a un tamano de repositorio de 65,5 GB (que incluye otros artefactos).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Ejecución de tareas agénticas en terminal y entornos de línea de comandos.
- Ingeniería de software: resolución de tareas de codificación y depuración (DeepSWE, Terminal-Bench).
- Uso de herramientas y function calling en formato XML de Qwen3.8, con soporte de elección automática de herramienta en vLLM.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking, este último no evaluado según la model card.
- Capacidades de texto e imagen a texto (tag `image-text-to-text`), aunque la model card se centra en texto.
- Multilingüismo: no disponible en la información proporcionada.
- Alta fiabilidad declarada: tasa de alucinación del 15,1 % en AA-Omniscience frente al 30,4 % del base.

## Casos de uso

- Automatización de tareas en terminal: el modelo puede planificar y ejecutar comandos en entornos de línea de comandos, con un 76,0 % en Terminal-Bench 2.1, adecuado para agentes de operaciones y scripting.
- Asistencia en ingeniería de software: resolución de incidencias y generación de parches en pipelines de CI/CD, apoyado en su rendimiento en DeepSWE (47,5 %) y su bajo consumo de tokens por tarea.
- Agentes de atención al cliente con uso de herramientas: gestión de conversaciones multi-turno con llamadas a API (τ³-bench 259/278), gracias a su ventana de 262K tokens y su bajo consumo de tokens por conversación (3,9K de media).
- Integración en asistentes con function calling: conexión a servicios externos mediante el formato XML de Qwen3.8 y el parser `qwen3_xml` de vLLM, útil para orquestación de herramientas en producción.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar repositorios, informes o historiales extensos en una sola pasada.
- Despliegue en una sola GPU de 80 GB: la versión FP8 reduce el peso de los pesos y permite servir el modelo con vLLM en un A100/H100 de 80 GB, útil para equipos con recursos limitados.
- Evaluación de fiabilidad en dominios sensibles: su menor tasa de alucinación lo hace apto para tareas donde la precisión factual es crítica, como resúmenes técnicos o respuestas documentadas.

## Benchmarks y rendimiento

Datos de la model card (mismos arneses para todos los modelos):

| Benchmark | Sabi-Noema | Qwen3.8-27B | ThinkingCap | Swift 1.5 | Muse Glimmer 30B | GPT-6 Luna, high |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 (%) | **76,0** | 73,0 | 67,8 | 62,9 | 48,3 | 68,5 |
| DeepSWE (%) | 47,5 | 38,5 | 38,9 | 39,8 | 5,3 | **53,1** |
| τ³-bench (/278) | **259** | 220 | 204 | 195 | 219 | 183 |
| τ³-bench banking (%) | **43,5** | 39,8 | 36,9 | 40,4 | 15,9 | 28,7 |
| ClawEval (/199) | **162** | 151 | 151 | 160 | 153 | 160 |
| BFCL v4 multi-turn | **63,9** | 59,6 | 58,8 | 62,6 | 55,8 | 44,9 |
| MCPMark (/55) | **48** | 36 | 42 | 37 | 32 | 38 |
| AA-Omniscience index | +2,3 | −5,2 | −10,5 | −22,8 | −28,0 | **+5,2** |
| Tasa de alucinación (%) | **15,1** | 30,4 | 36,1 | 52,6 | 84,6 | 85,3 |
| LiveCodeBench v6 | 88,0 | **89,7** | 88,9 | 89,1 | 64,0 | 88,0 |
| GPQA-Diamond | **90,6** | 89,2 | 88,0 | 88,6 | 83,5 | 89,4 |
| MMLU-Pro | 85,1 | 85,4 | 85,0 | **85,7** | 84,2 | 83,4 |
| AA-LCR | 82,3 | **83,0** | 82,0 | 82,7 | 81,3 | **83,0** |
| IFBench | 80,9 | 79,5 | 79,7 | **81,1** | 77,0 | 61,0 |
| TB2.1 tokens/tarea (mediana) | 29,3K | 65,3K | 51,0K | 57,1K | **20,6K** | — |
| τ³-bench tokens/conversación | 3,9K | 4,2K | 3,0K | 3,6K | **2,7K** | — |
| DeepSWE tokens/tarea (media) | **82,7K** | 118,8K | 103,7K | — | — | — |

## Requisitos de hardware

- VRAM estimada: la versión FP8 ocupa aproximadamente la mitad que los ~55 GB en BF16 del original, es decir, en torno a 28-30 GB solo para pesos, más memoria para contexto y estados de atención.
- GPU recomendadas: una GPU de 80 GB (A100, H100) es suficiente para pesos y contextos largos; la model card del original indica que un solo GPU de 80 GB aloja los pesos BF16. Con FP8 cabría en GPUs de 40-48 GB (A6000, L40S) para contextos moderados.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 sin cuantización adicional; sería necesario convertir a GGUF de 4-8 bits.
- Opciones de despliegue: vLLM 0.31.0 (recomendado), Transformers, llama.cpp mediante conversión a GGUF.
- Parámetros de servicio: `--max-model-len 262144 --max-num-seqs 32 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_xml`; el límite de secuencias evita exceder los bloques de estado de atención lineal en una GPU.
- Latencia y throughput: no disponibles de forma directa; la model card reporta eficiencia de tokens (2,3× menos tokens de salida que Qwen3.8-27B en Terminal-Bench).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema (FP8) | ~27B denso | 262K | 76,0 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | ~27B denso | 262K | 73,0 % | Apache 2.0 | Hugging Face |
| ThinkingCap | No disponible | No disponible | 67,8 % | No disponible | No disponible |
| Swift 1.5 | No disponible | No disponible | 62,9 % | No disponible | No disponible |
| Muse Glimmer 30B | 30B | 131K | 48,3 % | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Tasa de alucinación del 15,1 % en AA-Omniscience: aunque baja frente a comparables, sigue siendo un riesgo en producción.
- El modo no-thinking está soportado por la plantilla de chat pero no fue evaluado, por lo que su comportamiento es incierto.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe equivalente al inglés.
- La cuantización FP8 puede introducir degradaciones menores de precisión respecto al BF16 original; no se han publicado evaluaciones específicas de esta versión cuantizada.
- El despliegue en vLLM requiere limitar `--max-num-seqs` a 32 en una sola GPU; configuraciones por defecto pueden fallar por falta de bloques de estado de atención lineal.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los entornos de RL empleados.
- El repositorio (65,5 GB) incluye artefactos adicionales; el consumo real de VRAM depende del formato de pesos cargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vwdubb/sabi-noema-FP8
- Modelo base: https://huggingface.co/sabicap/sabi-noema
- Variante MLA: https://huggingface.co/sabicap/sabi-noema-mla
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Metodología de Terminal-Bench 2.1: https://artificialanalysis.ai/methodology/intelligence-benchmarking#terminal-bench-v2-1
