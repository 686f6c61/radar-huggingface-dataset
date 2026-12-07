# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

Este repositorio contiene un ajuste fino supervisado (SFT) del modelo Qwen3.5 de 2B parámetros, publicado por el usuario sanggusti bajo el identificador `gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1`. El nombre sugiere un entrenamiento orientado a razonamiento matemático en inglés sobre el conjunto de datos GSM8K, con una variante de instrucciones de "dificultad media" y una fase posterior de tipo R1 (probablemente destilación de cadenas de razonamiento). El modelo cuenta con 1.881.825.088 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 3,9 GB.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo pequeño (2B) derivado de la familia Qwen3.5, pensado para tareas de razonamiento aritmético y generación de texto conversacional. La model card está generada automáticamente y no aporta información sustantiva sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia, por lo que la mayor parte de los apartados técnicos deben marcarse como no disponibles.

El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con endpoints compatibles con la API de OpenAI. Su utilidad práctica queda condicionada a la verificación empírica por parte del usuario, dado que no hay benchmarks publicados ni documentación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 1.881.825.088 (1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se asume compatible con cuantización estándar vía transformers/GGUF, pero no confirmado) |
| Idiomas soportados | no disponibles (el nombre sugiere entrenamiento en inglés para GSM8K) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen3.5, según el tag `qwen3_5_text` del repositorio. El número de parámetros (1,88 B) es coherente con una variante pequeña de dicha familia. No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto nativa, ya que la model card no los documenta.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con la librería TRL, según los tags `trl` y `sft`. El nombre del repositorio indica que el dataset base es GSM8K en inglés (`gsm8k-en`), con una configuración de instrucciones de dificultad media (`language_medium`) y una fase o variante `r1`, que habitualmente hace referencia a la destilación de cadenas de razonamiento al estilo DeepSeek-R1. No se especifican hiperparámetros, número de épocas, composición del dataset, ni si hubo RLHF o DPO posterior. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, presumiblemente con cadenas de razonamiento paso a paso.
- Generación de texto general propia de un modelo base Qwen3.5 de 2B.
- Compatibilidad con endpoints compatibles con la API de OpenAI (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado, aunque el formato R1 podría habilitarlo parcialmente).
- Capacidades multilingües: no disponibles (el entrenamiento parece centrado en inglés).
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de primaria y secundaria: el modelo está ajustado específicamente sobre GSM8K, por lo que puede emplearse para generar soluciones paso a paso a problemas aritméticos verbales en inglés, útil como componente en un pipeline educativo o de verificación de razonamiento.
- Generación de datos sintéticos de razonamiento: al producir cadenas de solución estilo R1, puede usarse para aumentar datasets de entrenamiento de modelos mayores en tareas matemáticas.
- Prototipado rápido en entornos con recursos limitados: con 1,88 B de parámetros, cabe en GPUs de consumo y permite iterar sobre prompts y formatos sin coste elevado.
- Evaluación de técnicas de SFT: sirve como caso de estudio para investigadores que quieran reproducir o comparar recetas de ajuste fino sobre Qwen3.5-2B con TRL.
- Asistente conversacional especializado en matemáticas básicas: integrable vía API compatible con OpenAI en aplicaciones de tutoría o ayuda a estudiantes, siempre con validación humana.
- Filtrado y clasificación de soluciones: puede emplearse para generar o comparar soluciones candidatas en sistemas de verificación automática de respuestas numéricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 5-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: en torno a 2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 1,2-1,5 GB para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM en fp16, y en 4 GB o más con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, TGI, llama.cpp/Ollama (previa conversión a GGUF, no incluida en el repo), endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1 | 1,88 B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4 096 tokens | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 131 072 tokens | MIT | Hugging Face, Ollama |

La comparación se ofrece a título orientativo: el modelo de esta ficha no documenta contexto, licencia ni evaluación, por lo que la comparación con alternativas consolidadas debe tomarse con cautela. Las cifras de los modelos comparados corresponden a sus model cards públicas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no aporta información sobre sesgos, datos de entrenamiento ni evaluación; se desconoce el comportamiento real del modelo.
- Licencia no especificada: no puede confirmarse el uso comercial; debe contactarse con el autor o asumirse riesgo legal hasta verificarlo.
- Riesgo de alucinación elevado en un modelo de 2B ajustado sobre un dataset específico (GSM8K); puede producir razonamientos plausibles pero incorrectos.
- El entrenamiento parece centrado en inglés y en problemas matemáticos de GSM8K; el rendimiento fuera de ese dominio es incierto.
- No se documenta la longitud de contexto nativa ni si el ajuste fino la ha modificado.
- Sin benchmarks publicados, no hay evidencia de mejora frente al modelo base Qwen3.5-2B.
- El identificador sugiere una fecha de creación futura (2026-12-07), lo que puede indicar un repositorio de prueba o experimental; conviene verificar su procedencia antes de usarlo en producción.
- Sin información sobre tool calling, agentes o modo thinking explícito; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact (citada en la model card): https://mlco2.github.io/impact
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio transformers: https://github.com/huggingface/transformers
