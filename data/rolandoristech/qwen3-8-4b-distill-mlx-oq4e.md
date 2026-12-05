# RolanDorisTech/Qwen3.8-4B-Distill-MLX-oQ4e

## Resumen

Qwen3.8-4B-Distill-MLX-oQ4e es una versión cuantizada a 4 bits en formato MLX de un modelo destilado de la familia Qwen3.8, publicada por el usuario RolanDorisTech. El modelo base es empero-ai/Qwen3.8-4B-Distill, una destilación comunitaria (no oficial de Alibaba) del modelo Qwen/Qwen3.8-2.4T-A95B a la arquitectura Qwen3.5-4B, entrenada sobre aproximadamente 45.000 trazas de razonamiento. Esta versión concreta aplica la cuantización oQe (oMLX Universal Dynamic Quantization con ponderación por importancia de activaciones), que asigna presupuestos de bits distintos por capa en lugar de una precisión uniforme.

El resultado es un checkpoint de 2,3 GB y 4.205.751.296 parámetros que cabe holgadamente en memoria unificada de equipos Apple Silicon, con un consumo pico medido de 2,684 GB y un throughput de 65,4 tokens por segundo en un M1 Max de 64 GB. Su interés práctico reside en ofrecer capacidades de razonamiento con una ventana de contexto nativa de 262.144 tokens en hardware de consumo, algo poco habitual en modelos de este tamaño.

La relevancia actual del modelo es doble: por un lado, demuestra la viabilidad de destilar modelos masivos tipo MoE (2,4 billones de parámetros totales, 95.000 millones activos) en arquitecturas densas pequeñas; por otro, ilustra una técnica de cuantización no uniforme que, según los benchmarks publicados por el propio autor sobre otro modelo, mejora la retención de calidad frente a la cuantización uniforme a igual número nominal de bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (tag `qwen3_5`), destilado de Qwen3.8-2.4T-A95B |
| Parámetros totales | 4.205.751.296 (4,2 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | oQ4e (4 bits mixto con ponderación por importancia de activaciones); la familia incluye también oQ5e, oQ6e y oQ8e en otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (compatible con mlx-lm, oMLX, LM Studio y mlx-swift) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4,2 mil millones de parámetros que sigue la arquitectura Qwen3.5. Procede de una destilación comunitaria del modelo Qwen/Qwen3.8-2.4T-A95B (un MoE de 2,4 billones de parámetros totales y 95.000 millones activos) hacia la arquitectura Qwen3.5-4B. El proceso de destilación utilizó aproximadamente 45.000 trazas de razonamiento, según la model card del autor de la cuantización. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica de esta publicación concreta no está en el entrenamiento sino en la cuantización. El método oQe combina dos ideas: (1) medir la sensibilidad real de cada capa al error de cuantización mediante datos de calibración y asignar más bits a las capas sensibles (`lm_head`, embeddings de tokens, primer y último bloque) y menos a las tolerantes; y (2) ponderar el error por estadísticas de activación por canal (imatrix), de modo que los errores en canales relevantes penalicen más. El resultado se serializa como safetensors MLX estándar, por lo que es consumible por el ecosistema mlx-lm sin conversiones adicionales. La plantilla de chat es la de Qwen3 e incluye etiquetas think para el modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado de las trazas de destilación del modelo Qwen3.8 original.
- Modo de razonamiento explícito mediante etiquetas think en la plantilla de chat Qwen3.
- Razonamiento matemático y resolución de problemas, presumiblemente reforzado por las trazas de destilación (no hay benchmarks publicados que lo confirmen).
- Generación de código: capacidad esperable por la familia base, aunque no verificada con HumanEval ni similares en la información disponible.
- Soporte de conversaciones multi-turno con contexto largo gracias a la ventana de 262.144 tokens.
- Ejecución local en Apple Silicon mediante MLX, con integración en LM Studio y mlx-swift.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline declarado es text-generation.
- Capacidades multilingües: no disponibles; la model card no detalla idiomas.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: ejecutable en un Mac con 8 GB o más de memoria unificada, permite iterar sobre problemas de lógica y matemáticas sin enviar datos a la nube, con el modo think activado para trazas de razonamiento visibles.
- Análisis de documentos largos en el dispositivo: la ventana de 262.144 tokens permite cargar contratos, informes o bases de código extensas y hacer preguntas sobre ellas sin fragmentación, manteniendo todo el procesamiento en local.
- Prototipado rápido de aplicaciones MLX: al ser safetensors MLX nativo, se integra directamente en pipelines mlx-lm y mlx-swift para probar flujos de generación en apps macOS/iOS antes de pasar a modelos mayores.
- Evaluación de técnicas de cuantización: sirve como caso de estudio reproducible de oQe frente a cuantización uniforme, útil para investigadores que comparan políticas de bits mixtos en modelos pequeños.
- Generación de código asistida en editor local: con 65,4 tok/s en M1 Max, es viable para autocompletado y explicación de fragmentos en un IDE con backend LM Studio, aunque sin garantías de calidad verificadas por benchmarks.
- Educación y experimentación con destilación: al ser una destilación comunitaria documentada (45.000 trazas), permite estudiar cómo se transfieren capacidades de un MoE de 2,4 T a un denso de 4 B y qué se pierde en el proceso.
- Chatbot de atención al cliente en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware Apple, cumple escenarios donde no se permite salida de datos, siempre que se validen previamente calidad y sesgos.

## Benchmarks y rendimiento

La model card indica explícitamente que los benchmarks de precisión (MMLU, GSM8K, HumanEval, etc.) se publicarán en una futura actualización. Los únicos datos medidos disponibles son de rendimiento de inferencia en M1 Max 64 GB:

| Métrica | Valor | Condiciones |
|---|---|---|
| Throughput | 65,4 tok/s | M1 Max 64 GB, medición local del autor |
| Memoria pico | 2,684 GB | M1 Max 64 GB |
| Tamaño del checkpoint | 2,3 GB | Pesos oQ4e |

El benchmark de metodología oQ publicado por el autor (sobre Qwen3.5-35B-A3B, MMLU, 300 muestras) no evalúa este modelo y no debe interpretarse como su calidad:

| Bits | Cuantización uniforme (mlx-lm) | oQ |
|---:|---:|---:|
| 2-bit | 14,0 % | 64,0 % |
| 3-bit | 76,3 % | 85,0 % |
| 4-bit | 79,7 % | 83,3 % |

No se han publicado resultados de benchmarks de precisión para este modelo en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,684 GB pico medidos en M1 Max; el checkpoint ocupa 2,3 GB en disco.
- Cabe en cualquier Mac con Apple Silicon y 8 GB de memoria unificada o más, incluyendo M1, M2, M3 y M4 en sus variantes base.
- GPU recomendadas: Apple Silicon (M1 Max y superiores para el throughput medido); no es compatible con CUDA ni con GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX, LM Studio y mlx-swift. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión de formato.
- Latencia y throughput: 65,4 tok/s medidos en M1 Max 64 GB con la configuración de muestreo recomendada (temp 0,6, top-p 0,95, top-k 20). No hay datos para otros chips.
- Para el contexto completo de 262.144 tokens, la memoria necesaria para la caché KV no está especificada y probablemente exceda los 8 GB; conviene validarla empíricamente en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-MLX-oQ4e (este) | 4,2 B | 262.144 | MLX safetensors 4-bit | Apache-2.0 | Hugging Face, 123 descargas |
| empero-ai/Qwen3.8-4B-Distill (base) | 4,2 B | 262.144 (según familia) | safetensors sin cuantizar | no disponible en la información | Hugging Face |
| RolanDorisTech/Qwen3.8-4B-Distill-MLX-oQ8e | 4,2 B | 262.144 | MLX safetensors 8-bit (4,2 GB) | Apache-2.0 | Hugging Face |
| RolanDorisTech/Qwen3.8-9B-Distill-MLX-oQ4e | ~9 B | 262.144 (según familia) | MLX safetensors 4-bit (4,9 GB) | Apache-2.0 | Hugging Face |

La comparación con modelos de otras familias (Llama, Gemma, Mistral) no está disponible en la información proporcionada, y no existen benchmarks de precisión que permitan situar este modelo frente a alternativas de tamaño similar.

## Limitaciones y advertencias

- Es una destilación comunitaria, no un lanzamiento oficial de Alibaba/Qwen; la calidad puede diferir sustancialmente del modelo Qwen3.8 original.
- No hay benchmarks de precisión publicados (MMLU, GSM8K, HumanEval); no es posible verificar sus capacidades de razonamiento o código con datos objetivos.
- La cuantización a 4 bits introduce pérdida de calidad respecto al modelo base sin cuantizar; el método oQe la mitiga pero no la elimina, y no hay evaluación específica para este checkpoint.
- Riesgo de alucinación inherente a los modelos destilados de razonamiento, especialmente en dominios no cubiertos por las 45.000 trazas de entrenamiento.
- Idiomas soportados no documentados; no se recomienda asumir un rendimiento multilingüe sin evaluación previa.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni compatibilidad con ecosistemas CUDA.
- El contexto nativo de 262.144 tokens no implica que el modelo mantenga calidad en ventanas extremas; la destilación puede degradar el uso efectivo del contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero al ser una destilación de un modelo de origen no oficial conviene revisar la procedencia y los términos del modelo base antes de producción.
- Modelo con muy poca adopción (123 descargas, 1 like) y sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-4B-Distill-MLX-oQ4e
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Documentación del método oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Paper SqueezeLLM (referencia de cuantización sensible): https://arxiv.org/abs/2306.07629
- Documentación de imatrix en LLM Compressor: https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor: https://www.youtube.com/@RolanDorisTech
