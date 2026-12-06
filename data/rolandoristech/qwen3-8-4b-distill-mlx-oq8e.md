# RolanDorisTech/Qwen3.8-4B-Distill-MLX-oQ8e

## Resumen

Qwen3.8-4B-Distill-MLX-oQ8e es una versión cuantizada a 8 bits del modelo empero-ai/Qwen3.8-4B-Distill, un destilado comunitario de Qwen/Qwen3.8-2.4T-A95B reimplementado sobre la arquitectura Qwen3.5-4B. Lo publica RolanDorisTech, autor independiente que mantiene una familia de cuantizaciones MLX bajo la metodología oMLX Universal Dynamic Quantization (oQe). No es un lanzamiento oficial de Alibaba ni de Qwen: es un artefacto de la comunidad orientado a inferencia local en hardware Apple Silicon.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de 4B parámetros en Macs con memoria unificada, con un peso de 4,2 GB y una ventana de contexto nativa de 262.144 tokens. La cuantización oQe aplica presupuestos de bits mixtos medidos por capa y ponderación por importancia de activaciones (imatrix), en lugar de una cuantización uniforme de 8 bits. Esto concentra precisión en lm_head, embeddings y los bloques inicial y final, que son los más sensibles al error de cuantización.

Su relevancia es doble: por un lado, da acceso práctico a un modelo destilado con capacidades de razonamiento a usuarios de MLX, LM Studio y mlx-swift; por otro, documenta una metodología de cuantización que, según los benchmarks publicados por el propio autor, supera a la cuantización uniforme a igual ancho de bits nominal. El modelo tiene 4.205.751.296 parámetros y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (según model card); tag de arquitectura `qwen3_5` |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ8e (8 bits mixto con ponderación por importancia de activaciones); familia con variantes oQ4e, oQ5e, oQ6e y oQ8e |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio y mlx-swift) |

## Arquitectura y entrenamiento

El modelo base es un destilado comunitario: se generaron aproximadamente 45.000 trazas del modelo profesor Qwen/Qwen3.8-2.4T-A95B y se destilaron sobre la arquitectura Qwen3.5-4B. No hay información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card indica explícitamente que se trata de una destilación comunitaria y no de un lanzamiento oficial de Alibaba o Qwen.

La innovación destacable no está en el entrenamiento sino en la cuantización. La metodología oQe combina dos pasos: primero se ejecutan datos de calibración por el modelo para medir la sensibilidad real de cada capa al error de cuantización y se asigna un presupuesto de bits mixto en consecuencia; después se añade una pasada de calibración de importancia de activaciones que usa estadísticas por canal (imatrix) para ponderar el error, dando más peso a los canales relevantes. El resultado se serializa como safetensors MLX estándar, de modo que el runtime no necesita cambios respecto a mlx-lm.

El autor cita como base metodológica SqueezeLLM (arXiv:2306.07629) y el observador `imatrix_mse` de LLM Compressor de vLLM. El benchmark que respalda oQ se realizó sobre Qwen3.5-35B-A3B, no sobre estos modelos de 4B, y la propia model card advierte de que no constituye una evaluación de calidad de esta familia.

## Capacidades

- Generación de texto y razonamiento: el modelo es un destilado de un profesor de razonamiento y usa la plantilla de chat de Qwen3 con etiquetas think para el modo de pensamiento.
- Razonamiento multi-paso: el formato de plantilla permite separar la traza de razonamiento de la respuesta final.
- Codigo y matematicas: capacidad esperada por herencia del modelo base, aunque no hay evaluaciones publicadas que la cuantifiquen.
- Contexto largo: ventana nativa de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Tool calling y function calling: no confirmado en la información disponible; no se documenta en la model card.
- Capacidades de agente: no documentadas explícitamente; el modo de razonamiento con etiquetas think es el mecanismo disponible para encadenar pasos.
- Multilingue: no disponible; la model card no enumera idiomas.
- Inferencia local en Apple Silicon: integración con mlx-lm, oMLX, LM Studio y mlx-swift mediante safetensors MLX.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: con 4,2 GB de peso y 4,651 GB de pico de memoria en M1 Max, se puede ejecutar en un MacBook con memoria unificada suficiente y mantener conversaciones de razonamiento sin conexión ni coste por token.
- Análisis de documentos largos: la ventana de 262.144 tokens permite cargar contratos, informes o bases de código completas en una sola pasada y hacer preguntas sobre el conjunto sin trocear el contexto.
- Generación de código asistida en el editor: el formato safetensors MLX es compatible con LM Studio y mlx-swift, lo que permite integrarlo como backend local en herramientas de autocompletado y revisión de código.
- Prototipado de pipelines de razonamiento: el modo con etiquetas think permite separar la traza interna de la respuesta, útil para depurar cadenas de razonamiento antes de exponer la salida a un usuario final.
- Educación y experimentación con cuantización: el modelo sirve como caso de estudio reproducible de la metodología oQe, comparando su salida con la variante oQ4e del mismo tamaño (2,3 GB) para medir el coste de bajar a 4 bits.
- Despliegue en aplicaciones macOS nativas: mlx-swift permite embeber el modelo en apps de escritorio con inferencia en el dispositivo, sin depender de servicios en la nube, lo que simplifica el cumplimiento de requisitos de privacidad.
- Evaluación comparativa de destilados: al existir variantes de 2B, 4B y 9B en la misma familia, se puede escalar el tamaño según la memoria disponible sin cambiar de runtime ni de formato de prompt.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, GSM8K, HumanEval ni otras evaluaciones de precisión para este modelo; indica que se publicarán en una futura actualización. Los únicos datos medidos disponibles son de rendimiento en inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Throughput | 48,4 tok/s | M1 Max 64 GB |
| Memoria pico | 4,651 GB | M1 Max 64 GB |
| Tamano del modelo | 4,2 GB | Repositorio |

El benchmark de calidad de la metodología oQ se realizó sobre otro modelo (Qwen3.5-35B-A3B, MMLU, 300 muestras) y no es extrapolable a este artefacto:

| Bits | Cuantizacion uniforme (mlx-lm) | oQ |
|---:|---:|---:|
| 2-bit | 14,0% | 64,0% |
| 3-bit | 76,3% | 85,0% |
| 4-bit | 79,7% | 83,3% |

No se han publicado resultados de benchmarks de precisión en la información disponible para Qwen3.8-4B-Distill-MLX-oQ8e.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,651 GB de pico medido en M1 Max 64 GB para el modelo completo en oQ8e; conviene reservar al menos 6 GB para el contexto y el overhead del runtime.
- GPU recomendadas: Apple Silicon (M1 Max medido); por el formato MLX, la inferencia está pensada para chips Apple. No hay datos de ejecución en GPU NVIDIA o AMD con este artefacto.
- GPU de consumo: cabe en cualquier Mac con memoria unificada de 8 GB o superior, aunque 16 GB dan margen para contextos largos.
- Opciones de despliegue: mlx-lm (CLI y API Python), oMLX, LM Studio y mlx-swift.
- Latencia y throughput: 48,4 tok/s medidos en M1 Max 64 GB por el autor; no hay mediciones en otros equipos.
- Comando de referencia: `mlx_lm.generate --model RolanDorisTech/Qwen3.8-4B-Distill-MLX-8bit --prompt "..." --max-tokens 250 --temp 0.6 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-MLX-oQ8e (este) | 4,2B | 262.144 | oQ8e, 4,2 GB | Apache-2.0 | MLX safetensors |
| Qwen3.8-4B-Distill-MLX-oQ4e | 4,2B | 262.144 | oQ4e, 2,3 GB | Apache-2.0 | MLX safetensors |
| Qwen3.8-9B-Distill-MLX-oQ8e | 9B | 262.144 | oQ8e, 8,9 GB | Apache-2.0 | MLX safetensors |
| empero-ai/Qwen3.8-4B-Distill (base) | 4,2B | 262.144 | sin cuantizar | Apache-2.0 | safetensors |

La comparación con modelos de otros fabricantes no está disponible en la información proporcionada. Dentro de la familia, la elección entre oQ4e y oQ8e es un compromiso entre 2,3 GB y 4,2 GB de peso; el salto a 9B multiplica el peso hasta 8,9 GB en oQ8e. No hay datos de precisión publicados que permitan cuantificar la pérdida de calidad de oQ4e frente a oQ8e en este tamaño.

## Limitaciones y advertencias

- Es una destilación comunitaria, no un modelo oficial de Alibaba o Qwen; su comportamiento puede diferir del modelo profesor y no está respaldado por el fabricante original.
- No hay evaluaciones de precisión publicadas (MMLU, GSM8K, HumanEval u otras); no se puede afirmar su nivel de calidad frente al base sin cuantizar ni frente a otras cuantizaciones.
- El benchmark que valida la metodología oQ se hizo sobre Qwen3.5-35B-A3B, no sobre este modelo de 4B; la model card lo advierte explícitamente.
- Riesgo de alucinación inherente a los modelos de lenguaje destilados, no cuantificado en la documentación disponible.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Tool calling y capacidades de agente no confirmadas en la model card.
- El formato MLX limita el despliegue a hardware Apple Silicon y a los runtimes compatibles (mlx-lm, oMLX, LM Studio, mlx-swift); la compatibilidad con versiones concretas de cada aplicación debe verificarse.
- La licencia Apache-2.0 permite uso comercial, pero al ser un destilado conviene revisar las condiciones del modelo base y del profesor antes de distribuirlo en producción.
- El repositorio tiene 79 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-4B-Distill-MLX-oQ8e
- Modelo base destilado: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Documentación de la metodología oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- SqueezeLLM (paper citado): https://arxiv.org/abs/2306.07629
- LLM Compressor, observador imatrix (vLLM): https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor: https://www.youtube.com/@RolanDorisTech
