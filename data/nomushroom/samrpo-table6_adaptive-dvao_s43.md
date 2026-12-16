# noMushroom/samrpo-table6_adaptive-dvao_s43

## Resumen

samrpo-table6_adaptive-dvao_s43 es un checkpoint experimental de investigación publicado por el usuario noMushroom, derivado mediante ajuste fino por refuerzo (RL) del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Forma parte de los experimentos SA-MRPO (un marco de optimización de política con múltiples recompensas) y, concretamente, corresponde a la variante DVAO con semilla 43 y configuración de razonamiento adaptativo.

El modelo hereda la arquitectura Qwen2 del checkpoint base de DeepSeek, con 7.615.616.512 parámetros en precisión float32 y una ventana de contexto que no se detalla en la documentación disponible. Su interés radica en que ejemplifica una línea de trabajo centrada en controlar la longitud de las cadenas de razonamiento mediante recompensas de longitud cuadráticas, un problema relevante para desplegar modelos de razonamiento en producción sin disparar costes de inferencia.

No es un modelo destinado a uso general: es un artefacto reproducible asociado a las tablas 4 y 6 y a las figuras 2-3 de un artículo sobre SA-MRPO, pensado para que otros investigadores puedan replicar y comparar resultados de entrenamiento con RL sobre tareas matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; admite cuantizacion estandar de transformers/GGUF no verificada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso de la familia Qwen2 destilado a partir de DeepSeek-R1. Sobre esa base se aplicó un ajuste fino con aprendizaje por refuerzo denominado DVAO, dentro del marco SA-MRPO, con una semilla fija (43) y una configuración de razonamiento adaptativo que combina una recompensa de corrección con una recompensa cuadrática de longitud acotada entre L_min = 1024 y L_max = 2048 tokens.

El entrenamiento se realizó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. El objetivo de la recompensa de longitud es penalizar o premiar la extensión de la cadena de razonamiento según se acerque a la ventana objetivo, de modo que el modelo aprenda a razonar de forma más concisa sin perder precisión en tareas matemáticas. El repositorio contiene la política final en float32.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, heredado del modelo base destilado de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con cadenas de razonamiento explícitas.
- Control adaptativo de la longitud de la respuesta gracias a la recompensa de longitud cuadrática del entrenamiento.
- Conversación multi-turno básica (etiqueta `conversational` en el Hub).
- Compatibilidad con `text-generation-inference` y endpoints estándar de transformers.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Evaluación reproducible de métodos de RL: el checkpoint está pensado para reproducir las tablas 4 y 6 y las figuras 2-3 del artículo de SA-MRPO, ejecutando `scripts/eval_math.py` con el código publicado.
- Investigación sobre control de longitud en razonamiento: permite comparar políticas entrenadas con recompensa de longitud cuadrática frente a baselines sin esa penalización, midiendo precisión y tokens medios por respuesta.
- Generación de soluciones matemáticas concisas: con una media de 504 tokens por respuesta en evaluación, es adecuado para escenarios donde el coste por token importa y se prefiere una cadena de razonamiento acotada.
- Benchmarking de destilación de modelos de razonamiento: sirve como referencia para estudiar cuánto rendimiento se conserva tras un ajuste RL de una época sobre un modelo destilado de 7B.
- Docencia e investigación académica: al estar bajo licencia MIT y publicarse en float32, puede inspeccionarse y modificarse libremente en entornos universitarios.
- Base para experimentos de ajuste posterior: al ser un checkpoint intermedio de una línea de experimentos, puede utilizarse como punto de partida para nuevas variantes de SA-MRPO con otras semillas o configuraciones.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 6.67 | 633 |
| AMC23 | 83 | 46.99 | 535 |
| MATH500 | 500 | 71.80 | 421 |
| Minerva | 272 | 25.74 | 425 |
| Media | — | 37.80 | 504 |

No se han publicado en la información disponible resultados comparativos frente a otros checkpoints de la misma serie ni frente al modelo base sin ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica requiere GPUs de 40 GB o más (A100 40GB/80GB, H100).
- En cuantización de 16 bits (bf16/fp16) el peso ronda los 15 GB, lo que permite ejecución en una RTX 4090 de 24 GB con margen para contexto moderado.
- En cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente, pero habituales en llama.cpp/GGUF) podría caber en GPUs consumer de 12-16 GB, aunque no hay artefactos GGUF en el repositorio.
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). El script de evaluación del autor usa `--tp` con 4 GPUs por defecto.
- Latencia y throughput: no disponibles. Los tokens medios por respuesta (421-633 según benchmark) dan una idea del coste computacional típico, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-table6_adaptive-dvao_s43 | 7,6B | No disponible | MIT | Checkpoint RL experimental sobre DeepSeek-R1-Distill-Qwen-7B |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | No disponible en esta ficha | MIT | Modelo base destilado; referencia directa del ajuste |
| Qwen2-7B | 7,6B | 32K (según documentación de Qwen2) | Apache 2.0 | Modelo original de la familia Qwen2, sin ajuste de razonamiento |

No se dispone de datos de benchmarks del modelo base ni de Qwen2-7B en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 57 descargas y 0 likes; no hay evidencia de validación en producción ni de uso comunitario.
- Precisión baja en AIME24 (6,67 %) y Minerva (25,74 %), lo que indica limitaciones claras en problemas matemáticos de alta dificultad.
- No se documentan idiomas soportados; el entrenamiento se centró en matemáticas en inglés, por lo que el rendimiento multilingüe es incierto.
- No se documenta la longitud de contexto efectiva del checkpoint, aunque el entrenamiento usó respuestas de hasta 4096 tokens.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados, especialmente fuera del dominio matemático.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo no está pensado ni validado para ello.
- Los pesos están en float32 (30,5 GB), lo que complica el despliegue sin cuantización previa.
- Al ser un artefacto asociado a una tabla concreta de un artículo, su comportamiento está fuertemente condicionado por la configuración de entrenamiento (semilla 43, ventana de longitud 1024-2048); no debe extrapolarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-dvao_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento referenciada: `samrpo/configs/table6_adaptive.yaml` (en el repositorio de código del autor, no enlazado en la información disponible)
- No se han encontrado otros enlaces (paper, blog, demo) en la información proporcionada.
