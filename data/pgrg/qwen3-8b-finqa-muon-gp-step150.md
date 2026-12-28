# PGRG/Qwen3-8B-FinQA-Muon-Gp-step150

## Resumen

Qwen3-8B-FinQA-Muon-Gp-step150 es un checkpoint de investigación en BF16 publicado por el usuario PGRG, obtenido mediante ajuste fino con GRPO de 150 pasos sobre el modelo base Qwen3-8B de Qwen. El entrenamiento se realizó sobre 7.528 preguntas de entrenamiento del conjunto MMOPD Finance, dejando FinQA como conjunto de evaluación retenido para razonamiento financiero. Cada paso emplea 32 preguntas con 8 respuestas por pregunta y semilla 42.

El modelo tiene 8.190.735.360 parámetros y un repositorio de 16,4 GB en formato safetensors, orientado a generación de texto y uso conversacional bajo licencia Apache 2.0. Su interés técnico principal no es tanto el rendimiento final como la receta de optimización: combina Muon en FP32 para todas las matrices de proyección de atención y MLP con AdamW para embeddings, cabeza de salida y normalizaciones, aplicando gradientes solo en la posición del prompt aunque los gradientes de entrada se propaguen por toda la red.

Es relevante ahora porque documenta de forma reproducible una configuración poco habitual de RL con Muon sobre un modelo de 8B y porque permite estudiar empíricamente el efecto de esa combinación de optimizadores en tareas de razonamiento financiero. Al tratarse de un checkpoint de investigación con 13 descargas y sin métricas publicadas en la model card, no debe confundirse con un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (familia Qwen3, según tags y modelo base) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; el checkpoint se publica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, 16,4 GB en el repositorio) |

## Arquitectura y entrenamiento

La ficha del modelo no describe la arquitectura interna más allá de identificarlo como derivado de Qwen3-8B y de citar "252 attention and MLP projection matrices". Por tanto, la estructura es la del transformer de Qwen3-8B, pero el repositorio no aporta detalles propios sobre número de capas, dimensión de atención, cabezas o mecanismos de atención. Tampoco se indica la longitud de contexto del modelo base ni los idiomas del preentrenamiento.

El ajuste se hizo con GRPO durante 150 pasos sobre 7.528 preguntas de MMOPD Finance, con 32 preguntas por paso y 8 respuestas por pregunta, semilla 42. La parte diferencial es la configuración del optimizador: todas las matrices de proyección de atención y MLP emplean Muon de matriz completa en FP32 con learning rate 4e-06, momento de Nesterov 0.95, cinco iteraciones de Newton–Schulz y un escalado de 0,2 veces la raíz cuadrada de la dimensión mayor de la matriz; embeddings, cabeza de salida y normas usan AdamW con learning rate 1e-6. Se aplica clipping global de gradiente de 1.0 y weight decay de 0.01. Los gradientes de los parámetros compartidos se calculan solo en las posiciones del prompt, mientras que los gradientes de entrada se propagan por toda la red. No se describe ningún proceso de RLHF ni DPO adicional.

## Capacidades

- Generación de texto y conversación multirretorno, según el pipeline declarado (text-generation, conversational).
- Razonamiento financiero especializado como objeto del ajuste con GRPO sobre MMOPD Finance.
- Capacidad de razonamiento general heredada de Qwen3-8B, aunque no está evaluada en el repositorio.
- Compatibilidad con transformers, safetensors y text-generation-inference según los tags del modelo.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada; el uso de etiquetas think no está confirmado en la model card.

## Casos de uso

- Estudio comparativo de optimizadores: reproduce el ajuste con Muon frente a AdamW sobre el mismo modelo base para medir el impacto en el coste por paso, la estabilidad del entrenamiento y la generalización en tareas de razonamiento financiero.
- Evaluación de razonamiento financiero sobre FinQA: el checkpoint está pensado precisamente para este conjunto retenido, de modo que sirve como punto de partida para medir acierto en preguntas numéricas sobre informes financieros.
- Investigación en RL con GRPO: permite analizar el efecto de 150 pasos con 32 preguntas y 8 muestras por pregunta, y estudiar cómo escala el bucle de refuerzo a pasos cortos y presupuestos reducidos.
- Ajuste ulterior específico de finanzas: al estar en BF16 y sotto Apache 2.0, puede emplearse como punto de partida para continuar el entrenamiento con más pasos o con datos de dominio propios.
- Reproducción de configuraciones de gradiente parcial: el checkpoint es útil para validar experimentos sobre gradientes en posición de prompt frente a gradiente completo, un aspecto relevante cuando el contexto crece.
- Probing de calidad de base: sirve para comprobar si el ajuste con Muon sobre 8B mantiene las capacidades generales de Qwen3-8B antes de integrar el modelo en un pipeline mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que FinQA es el conjunto de evaluación retenido, sin aportar métricas. No hay datos de MMLU, HumanEval, GSM8K ni de rendimiento en FinQA.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (8,19 mil millones de parámetros a 2 bytes), más margen para caché KV y activaciones; el repositorio ocupa 16,4 GB en disco.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-10 GB de pesos, más reserva para contexto y activaciones (estimación propia, no publicada por el autor).
- VRAM estimada en cuantización de 4 bits: alrededor de 4-6 GB de pesos, más reserva para contexto (estimación propia, no publicada por el autor).
- GPU recomendadas: A100 80 GB o H100 para entrenamiento y experimentos de GRPO con 32 preguntas y 8 respuestas por paso; RTX 4090 24 GB como mínimo práctico para inferencia en BF16 y para ajustes con cuantización.
- GPU de consumo: cabe en RTX 4090 24 GB en BF16 para inferencia; en tarjetas de 16 GB conviene cuantizar a 8 bits; en 8-12 GB sería necesario 4 bits con contexto reducido.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM u Ollama previa conversión a GGUF; esta última no está confirmada en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-Muon-Gp-step150 | 8.190.735.360 | no disponible | ninguno en la model card | Apache 2.0 | Hugging Face, 13 descargas |
| Qwen/Qwen3-8B (modelo base) | 8B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Otros ajustes de Qwen3-8B para finanzas | no disponible | no disponible | no disponible | depende del autor | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación con 150 pasos de GRPO: no hay garantía de convergencia ni de calidad frente al modelo base.
- No se publican benchmarks ni métricas de FinQA, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación: es un modelo de lenguaje de 8B sin datos de evaluación que permitan acotar su fiabilidad en cálculos financieros.
- Sesgos: no documentados; hereda los sesgos del preentrenamiento de Qwen3-8B, no analizados en el repositorio.
- Limitaciones de contexto e idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el cumplimiento de la licencia del modelo base Qwen3-8B está cubierto, ya que ambos son Apache 2.0 según los metadatos.
- Reproducibilidad: se indica semilla 42 y una configuración detallada de optimizador, pero no se detalla si las 7.528 preguntas y el dataset MMOPD Finance se publican íntegros.
- Cualquier uso en producción debería ir precedido de una evaluación propia en FinQA u otro conjunto de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Muon-Gp-step150
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
