# SaqrCorp/sidra-one-0.1B

## Resumen

Sidra One 0.1B es un modelo de lenguaje de 104,8 millones de parámetros desarrollado por Saqr Tech and Development (fundador e investigador: Karim Mohammed Yossry Saqr), entrenado desde cero con una arquitectura híbrida propia denominada CGS (Continually Growing Self-aware). El modelo combina capas de Gated DeltaNet con atención causal completa cada cuatro capas, un tokenizador BPE a nivel de byte de 64.000 entradas y una ventana de contexto de entrenamiento de 1.024 tokens.

Su relevancia radica en dos factores: por un lado, explora una línea de investigación arquitectónica poco habitual a esta escala (estado recurrente con señal de incertidumbre y modelado de sesión como objetivos declarados de versiones futuras); por otro, publica pesos en safetensors y GGUF bajo licencia Apache 2.0, lo que facilita su inspección y experimentación en entornos académicos. Está orientado a generación de texto conversacional y uso de herramientas (tool-use) en inglés, árabe (incluido árabe egipcio), francés, español y alemán.

El propio autor marca el modelo explícitamente como de solo investigación: no debe usarse en productos ni para decisiones reales, no ha recibido evaluación de seguridad y no incorpora todavía las capacidades de auto-monitorización que definen la dirección CGS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + atención causal completa cada 4.ª capa (RoPE, QK-norm) |
| Parametros totales | 104.774.168 (104,8 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (se publican pesos GGUF, sin detalle de niveles) |
| Idiomas soportados | Inglés, árabe (incl. egipcio), francés, español, alemán |
| Licencia | Apache 2.0 (materiales del proyecto; los datasets de entrenamiento conservan sus licencias) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo tiene 16 capas, anchura de 576 y 9 cabezas de atención. El mezclado de tokens se realiza mediante Gated DeltaNet, con atención causal completa (RoPE y QK-norm) aplicada cada cuarta capa. El bloque feed-forward es SwiGLU de dimensión 1536, con RMSNorm y embeddings atados (tied embeddings). El tokenizador es un BPE a nivel de byte con 64.000 entradas y la modalidad es exclusivamente texto.

El preentrenamiento consumió 2.500 millones de tokens sobre 2 × NVIDIA T4, empleando Muon y AdamW. Las fuentes fueron FineWeb-Edu (snapshots seleccionados de Common Crawl de 2021), FineWeb2 en subconjuntos de árabe, árabe egipcio, francés, español y alemán (corte de crawl en diciembre de 2022) y Wikipedia en inglés y árabe (dumps de noviembre de 2023). El ajuste fino constó de 21.342 pasos con Dolly 15K, OASST1, GSM8K, SQuAD 2.0 y ARCD, más interacciones de herramienta construidas con reglas fijas (soluciones matemáticas convertidas a llamadas de calculadora, pasajes de comprensión lectora formateados como resultados de búsqueda). La etapa final añadió datos sintéticos con plantillas escritas con asistencia de IA (identidad, reglas, aritmética) y datos de Aya en árabe escritos por humanos.

A pesar del nombre CGS (que alude a acceso al estado propio, al modelado de sesión y a una señal interna de incertidumbre), el propio autor aclara que esta versión no aprende durante la conversación y carece todavía de capacidades de auto-monitorización; son objetivos de versiones posteriores. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno dentro de la ventana de 1.024 tokens.
- Razonamiento aritmético básico, con interacciones de calculadora inducidas por datos de GSM8K.
- Comprensión lectora y extracción de respuestas, incluidas preguntas sin respuesta (SQuAD 2.0) y comprensión lectora en árabe (ARCD).
- Soporte de tool calling / function calling, aprendido en parte vía interacciones construidas con reglas fijas (calculadora y búsqueda simulada).
- Capacidad multilingüe en inglés, árabe (incluido egipcio), francés, español y alemán, con énfasis en inglés y árabe en el entrenamiento.
- Seguimiento de instrucciones y conversación básica (Dolly 15K, OASST1).
- Sin visión, audio ni modo de razonamiento extendido: la modalidad es solo texto y no se documentan etiquetas think ni "thinking mode".

## Casos de uso

- Experimentación académica con arquitecturas híbridas: ideal para reproducir y comparar Gated DeltaNet frente a atención completa a escala pequeña, dado que el autor publica detalles de configuración y entrenamiento.
- Línea base para estudios de tool calling a baja escala: permite validar pipelines de function calling y formateo de salidas en calculadora o búsqueda antes de escalar a modelos mayores.
- Prototipado de chatboxes multilingües inglés-árabe: cubre instrucciones y preguntas frecuentes en ambos idiomas, suficiente para evaluar flujos de interfaz en entornos de laboratorio.
- Evaluación de comprensión lectora y extracción de respuestas: el modelos está ajustado con SQuAD 2.0 y ARCD, lo que lo hace útil para probar mecanismos de abstención ante preguntas sin respuesta.
- Investigación en tokenización BPE de 64.000 entradas: permite analizar el impacto de un vocabulario multilingüe amplio en un modelo de 104,8 M de parámetros.
- Demos educativas y docencia: por su tamaño reducido y doble formato (safetensors y GGUF) se puede ejecutar en portátiles y GPUs de consumo para ilustrar conceptos de preentrenamiento, SFT y cuantización.
- Despliegue de referencia en entornos de CI para regresión de pipelines: sirve como modelo canario para comprobar compatibilidad de plantillas conversacionales y endpoints, no para calidad de producción.

## Benchmarks y rendimiento

Precisión zero-shot (%), medida con lm-evaluation-harness 0.4.13 el 29 de diciembre de 2026, con máximo de 1.000 ejemplos por tarea y 100 por subconjunto de BLiMP. El autor advierte de que los resultados son preliminares y que los modelos de comparación difieren en datos, cómputo, tokenizador, arquitectura y número de parámetros.

| Tarea | Resultado |
|---|---|
| Benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) | No disponible en la información proporcionada |
| BLiMP (subconjuntos) | No disponible en la información proporcionada |

Los valores numéricos concretos de la tabla de benchmarks no están incluidos en la información disponible, por lo que no se reproducen.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 420 MB solo de pesos (104,8 M × 4 bytes), más estado de la caché por capa híbrida.
- Inferencia en FP16/BF16: alrededor de 210 MB de pesos.
- Cuantización a 8 bits: ~105 MB; a 4 bits (GGUF Q4): ~55-60 MB, con la sobrecarga habitual de metadatos.
- GPU recomendadas: no requiere GPU dedicada; entra holgadamente en T4, RTX 3060, RTX 4090 o incluso CPU. El autor preentrenó con 2 × NVIDIA T4, coherente con un perfil de consumo.
- Cabe en cualquier GPU de consumo actual y en muchas integradas, dado que la huella es inferior a 1 GB incluso con caché de contexto.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; Transformers para safetensors; vLLM o TGI son compatibles en principio, aunque con un modelo tan pequeño el cuello de botella puede ser el lanzamiento. El tag `endpoints_compatible` indica compatibilidad con endpoints del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas controladas en la información disponible. A continuación se listan alternativas de escala similar (≈100-150 M de parámetros) con contexto, licencia y disponibilidad; los datos de rendimiento no están disponibles para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sidra One 0.1B | 104,8 M | 1.024 | Apache 2.0 (pesos del proyecto) | safetensors, GGUF en Hub |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | ~494 M | 32.768 | Apache 2.0 | safetensors, GGUF |
| Pythia-160M | 162 M | 2.048 | Apache 2.0 | safetensors |

La comparativa de rendimiento (benchmarks) entre estos modelos se indica como no disponible, ya que el autor no aporta los números concretos en la información que acompaña a la ficha.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo solo para investigación: no debe usarse en productos ni para decisiones reales.
- No ha recibido evaluación de seguridad; no debe emplearse para asesoramiento médico, legal o financiero.
- El autor advierte de que el modelo "se inventa cosas" (alucinación) de forma habitual.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones prolongadas.
- No aprende durante la conversación ni dispone de auto-monitorización; las capacidades de la dirección CGS son objetivos futuros.
- Cobertura idiomática sesgada hacia inglés y árabe; francés, español y alemán tienen menos volumen de datos.
- Los datasets de SFT conservan sus propias licencias (CC BY-SA 3.0/4.0, MIT, Apache 2.0) y pueden imponer condiciones adicionales al ser redistribuidos; la licencia Apache 2.0 del modelo no las sustituye.
- Datos sintéticos generados con asistencia de IA en el ajuste fino: posible propagación de errores y patrones repetitivos.
- Benchmark preliminar: máximo de 1.000 ejemplos por tarea y 100 por subconjunto BLiMP, con modelos de comparación no controlados; no debe interpretarse como una evaluación exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaqrCorp/sidra-one-0.1B
- Sitio del desarrollador: https://saqrcorp.tech
- Databricks Dolly 15K: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- OpenAssistant OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Arabic Reading Comprehension Dataset (ARCD): https://huggingface.co/datasets/hsseinmz/arcd
- Aya Dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
