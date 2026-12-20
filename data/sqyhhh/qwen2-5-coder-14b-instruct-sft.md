# sqyhhh/Qwen2.5-Coder-14B-Instruct-SFT

## Resumen

Qwen2.5-Coder-14B-Instruct-SFT es un checkpoint de investigación publicado por el usuario sqyhhh en Hugging Face, consistente en un ajuste fino supervisado (SFT) durante dos épocas (296 actualizaciones) sobre el modelo base Qwen/Qwen2.5-Coder-14B-Instruct de Alibaba. Se distribuye en precisión BF16 completa con tokenizer incluido y licencia Apache 2.0, por lo que puede cargarse directamente con la librería Transformers.

El modelo hereda la arquitectura y las capacidades del Qwen2.5-Coder-14B-Instruct original, orientado a generación de código, razonamiento y conversación técnica, con aproximadamente 14.770 millones de parámetros. El ajuste SFT busca adaptar el comportamiento del modelo base a un conjunto de datos supervisado concreto, aunque la model card no detalla la composición de dicho dataset ni los hiperparámetros empleados más allá del número de épocas y actualizaciones.

Su relevancia es limitada pero específica: se trata de un checkpoint reproducible (con identificador de checkpoint y digests SHA-256 de los ficheros) pensado para investigación y evaluación, no para producción directa. El propio autor advierte de que el código generado debe revisarse antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tags del Hub) |
| Parametros totales | 14.770.033.664 (aprox. 14,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen2.5-Coder-14B-Instruct soporta hasta 128K tokens, pero este dato no se confirma en la ficha del SFT) |
| Tipos de cuantizacion | No distribuida por el autor; el checkpoint se publica en BF16. Compatible con cuantización posterior vía GPTQ, AWQ o GGUF mediante herramientas externas, aunque no se ofrece soporte oficial |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis shards, repo de 29,6 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-Coder-14B-Instruct (revisión aedcc2d42b622764e023cf882b6652e646b95671), un transformer decoder-only denso de la familia Qwen2.5 especializado en código. Sobre esa base se aplicó un ajuste fino supervisado (SFT) durante dos épocas, equivalentes a 296 actualizaciones de optimizador. El autor no especifica el dataset de entrenamiento, la longitud de secuencia, la tasa de aprendizaje ni si se emplearon técnicas de preferencia como RLHF o DPO.

El checkpoint se publica en BF16 completo, con seis shards de pesos y un fichero snapshot_sha256.json que lista los digests de cada fichero. El identificador de checkpoint es 62881afcf71c7eb59852c523e0fca53b7f6709587d64d805d9f30f10a6d5f5a7, y los shards coinciden con los usados en la evaluación con semilla 20261004. No se documentan innovaciones técnicas adicionales más allá del propio proceso de SFT.

## Capacidades

- Generación de texto y código en el dominio de programación, heredadas del modelo base Qwen2.5-Coder.
- Conversación multi-turno con formato instruct, según el tag `conversational`.
- Razonamiento técnico y resolución de problemas de programación.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card del SFT, aunque el modelo base Qwen2.5-Coder-Instruct lo incluye.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la ficha del SFT.
- Capacidades multilingües: no disponibles en los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación comparativa de ajustes SFT: el checkpoint permite reproducir experimentos de fine-tuning sobre Qwen2.5-Coder-14B-Instruct con semilla fija (20261004) y verificar la integridad de los pesos mediante los digests SHA-256 incluidos.
- Investigación en ajuste supervisado de modelos de código: sirve como punto de partida para estudiar el efecto de dos épocas de SFT (296 actualizaciones) sobre un modelo base de 14,77 B de parámetros.
- Generación asistida de código en entornos de desarrollo internos: el modelo puede integrarse en asistentes de autocompletado o revisión de código, siempre que se revise manualmente la salida, como advierte el autor.
- Experimentos de cuantización: al publicarse en BF16 completo, es un candidato adecuado para generar versiones cuantizadas (GPTQ, AWQ, GGUF) y medir la degradación de calidad frente al checkpoint original.
- Docencia y formación en fine-tuning: el tamaño de 14,77 B y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre ajuste de modelos de código.
- Reproducibilidad de benchmarks: al incluir identificador de checkpoint y digests, permite replicar evaluaciones de forma determinista en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,6 GB solo para pesos, más memoria para el contexto y las cachés KV; en la práctica se recomienda un mínimo de 32 GB y, para contextos largos, 40 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 en configuración multi-GPU.
- Cabe en GPU de consumo: una RTX 4090 de 24 GB no admite el checkpoint en BF16 sin cuantización; con cuantización a 8 bits o 4 bits (mediante herramientas externas) podría caber en 24 GB o 16 GB respectivamente, aunque el autor no distribuye versiones cuantizadas.
- Opciones de despliegue: Transformers (soporte oficial según la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`), y vLLM o llama.cpp mediante conversión externa a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-SFT (este) | 14,77 B | No disponible | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen2.5-Coder-14B-Instruct (base) | 14,77 B | Hasta 128K tokens (según documentación de Qwen) | Apache 2.0 | Hugging Face, modelo oficial |
| Qwen2.5-Coder-7B-Instruct | 7 B aprox. | Hasta 128K tokens (según documentación de Qwen) | Apache 2.0 | Hugging Face, modelo oficial |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (2,4 B activos, MoE) | 128K tokens | Licencia específica de DeepSeek | Hugging Face |

El checkpoint SFT no aporta mejoras documentadas frente al modelo base; su interés es de reproducibilidad y experimentación. Frente a alternativas como DeepSeek-Coder-V2-Lite, el modelo de Qwen es denso y no emplea arquitectura MoE, lo que implica mayor coste de inferencia por token generado.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe explícitamente como "complete BF16 research checkpoint" y recomienda revisar el código generado antes de usarlo.
- Sin datos de entrenamiento: no se documenta el dataset, la composición ni el proceso de filtrado, lo que impide evaluar sesgos introducidos por el SFT.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el ajuste mejore al modelo base.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Qwen2.5-Coder-14B-Instruct.
- Riesgo de alucinación: presente, como en cualquier modelo generativo de código; el autor advierte explícitamente sobre la necesidad de revisión humana.
- Limitaciones de contexto e idioma: no documentadas en la ficha del SFT; los metadatos no listan idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint derivado conviene verificar el cumplimiento de las condiciones del modelo base, también Apache 2.0.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria ni evidencia de uso en producción.
- Compatibilidad de cuantización: no se ofrecen versiones cuantizadas oficiales; cualquier cuantización debe generarse y validarse por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/sqyhhh/Qwen2.5-Coder-14B-Instruct-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Repositorio oficial de Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
