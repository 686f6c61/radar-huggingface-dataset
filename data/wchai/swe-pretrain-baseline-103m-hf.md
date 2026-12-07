# wchai/swe-pretrain-baseline-103m-hf

## Resumen

`wchai/swe-pretrain-baseline-103m-hf` es un modelo de lenguaje de 299,7 millones de parámetros totales (102,7 millones no de embedding) entrenado desde cero exclusivamente sobre trazas de agentes de programación. Lo desarrolla Wenhao Chai como parte del proyecto SWE-PreTrain, que investiga si es posible obtener modelos pequeños de agentes sin preentrenamiento general ni destilación de un profesor. El modelo completa una pasada sobre una mezcla de 21 fuentes en ventanas de 32.768 tokens, lo que supone 64.650 millones de tokens con el tokenizador de Llama 3.

La arquitectura es un decodificador denso de estilo Qwen3 (QK-norm, RoPE, SwiGLU, lm_head sin atar) al que se añade una RMSNorm extra a la salida de cada atención y de cada MLP. El repositorio es la versión en formato transformers del checkpoint original `wchai/swe-pretrain-baseline-103m`, con el mismo peso en `model.safetensors` y código de inferencia autocontenido.

Su relevancia es experimental: sirve como línea base para medir cuánto aprende un modelo diminuto cuando el corpus es únicamente código y trazas de agente, sin datos generales. Los resultados publicados son modestos (5 de 91 tareas en un subconjunto de SWE-bench Verified), lo que lo convierte en una referencia útil para comparar recetas de entrenamiento más que en un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso estilo Qwen3 (QK-norm, RoPE, SwiGLU, lm_head sin atar, RMSNorm adicional en salida de atención y MLP) |
| Parámetros totales | 299.669.760 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | no disponible (los pesos se publican en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (entrenado sobre trazas de código y agentes; sin declaración de idiomas) |
| Licencia | MIT para los pesos; el tokenizador (Llama 3) queda bajo Meta Llama 3 Community License |
| Formato de pesos | safetensors (`model.safetensors`), con `custom_code` para la arquitectura |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer denso con atención de múltiples cabezas con QK-norm, embeddings rotatorios (RoPE), activación SwiGLU y cabeza de lenguaje no atada a los embeddings de entrada. Sobre la arquitectura base de estilo Qwen3 se añade una RMSNorm adicional a la salida de cada bloque de atención y de cada bloque MLP. El tokenizador es el de Llama 3, con un vocabulario de 128.256 tokens.

El entrenamiento parte de cero, sin preentrenamiento general ni profesor, y hace una única pasada sobre la mezcla SWE-PreTrain de 21 fuentes en ventanas de 32.768 tokens, totalizando 64.650 millones de tokens. Los pesos se guardan en float32 tras 123.311 pasos de entrenamiento. Las activaciones en CUDA se ejecutan en bfloat16, igual que en entrenamiento y evaluación. No se documentan fases de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal; de hecho, el código de inferencia no implementa caché KV, por lo que la generación recalcula la secuencia completa en cada paso.

## Capacidades

- Generación de texto condicionada al formato de chat específico de SWE-PreTrain, con etiquetas de cabecera de Llama 3 (`<|start_header_id|>`, `<|end_header_id|>`, `<|eot_id|>`).
- Generación de llamadas a herramientas (tool calls) en JSON, que es precisamente la métrica que el autor evalúa con Dev AgenticBPB.
- Razonamiento orientado a tareas de agente de software: interpretar una instrucción, localizar el fallo y proponer una edición.
- Capacidad multilingüe: no disponible; no se declara ni se evalúa.
- Modo de razonamiento explícito (etiquetas think): no se documenta.
- Visión y audio: no soportados.
- Sin caché KV: la generación es funcional pero costosa en tiempo por token.

## Casos de uso

- Línea base de investigación en entrenamiento de agentes: sirve para comparar recetas (mezcla de datos, tamaño, contexto) contra un punto de partida reproducible con métricas publicadas (Dev AgenticBPB y subset91).
- Estudio de eficiencia de datos en modelos pequeños: con 102,7 M de parámetros no de embedding y 64,65 B de tokens vistos, permite analizar curvas de escalado en dominios estrechos sin el coste de un preentrenamiento general.
- Prototipado de pipelines de agente en local: al caber en una GPU de consumo y publicarse en safetensors, se puede integrar en un bucle de agente para probar formatos de traza y esquemas de tool calling antes de pasar a un modelo mayor.
- Evaluación de tokenizadores en código: al usar el tokenizador de Llama 3 sobre un corpus puramente de agente, es útil para medir bits por byte en argumentos de herramientas (AgenticBPB) y comparar con otros vocabularios.
- Docencia y experimentación con arquitecturas Qwen3-style: el código de `modeling_swe_pretrain.py` es PyTorch plano sin kernels personalizados, lo que facilita inspeccionar QK-norm, RoPE y las RMSNorm adicionales.
- Reproducción de resultados de un blog técnico: permite verificar el 5/91 en subset91 con una única tentativa por tarea a temperatura 0,7, y contrastar la metodología del autor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Dev AgenticBPB (495 sesiones Dev) | 0,1273 | Bits por byte UTF-8 sobre los argumentos JSON de las tool calls; menor es mejor |
| SWE-bench Verified, subset91 (pass@1) | 5 / 91 | Una tentativa por tarea a temperatura 0,7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estándar, ni comparaciones numéricas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 1,2 GB solo para pesos; con activaciones y sin caché KV, el consumo crece con la longitud de la secuencia y puede superar varios GB en contextos largos.
- En bfloat16 (si se convierte) los pesos ocuparían aproximadamente 0,6 GB; el repo se distribuye en float32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para secuencias cortas; A100 o H100 no son necesarias, pero aceleran la generación sin caché KV.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4070 o superiores, siempre que se limiten los tokens generados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el `modeling_swe_pretrain.py` incluido; también el cargador `swe_pretrain.models` del repositorio de código con kernels rápidos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ausencia de caché KV implica recalcular la secuencia completa en cada token generado, lo que penaliza fuertemente la latencia en contextos de 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe-pretrain-baseline-103m-hf | 299,7 M totales (102,7 M no embedding) | 32.768 | Entrenamiento desde cero solo con trazas de agente | MIT (pesos); tokenizador Llama 3 | Hugging Face y GitHub |
| Qwen2.5-Coder-0.5B | 0,5 B | 32.768 | Preentrenamiento general de código más ajuste | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | Preentrenamiento general de texto | Apache-2.0 | Hugging Face |

La comparación es orientativa: los dos modelos alternativos se preentrenan con corpus generales y de código amplios, mientras que este modelo se limita a trazas de agente y no declara resultados en las suites habituales, por lo que no es posible contrastar rendimiento numérico con ellos a partir de la información disponible.

## Limitaciones y advertencias

- Rendimiento muy limitado en tareas reales de reparación de software: 5 de 91 tareas en subset91 de SWE-bench Verified.
- Entrenado solo con trazas de agente, sin preentrenamiento general: es previsible un conocimiento del mundo y un vocabulario fuera de dominio muy reducidos.
- Sin caché KV: la generación es lenta y poco adecuada para producción con secuencias largas.
- Formato de chat específico y no estándar: requiere respetar el formato SWE-PreTrain documentado en `docs/DATA_FORMAT.md`; fuera de él el comportamiento no está garantizado.
- Licencia dual: los pesos son MIT, pero el tokenizador es el de Meta Llama 3 y queda sujeto a la Meta Llama 3 Community License, con las obligaciones de atribución correspondientes ("Built with Meta Llama 3").
- Sin declaración de idiomas ni evaluación multilingüe; no se recomienda su uso en tareas de lenguaje natural general.
- Riesgo de alucinación en argumentos de tool calls: la métrica AgenticBPB mide precisamente la perplejidad en ese campo, pero no hay evaluación de corrección semántica de las llamadas.
- Sin datos publicados sobre sesgos, robustez o seguridad; no apto para despliegues en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-103m-hf
- Checkpoint original: https://huggingface.co/wchai/swe-pretrain-baseline-103m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Código y datos: https://github.com/wenhaochai/swe-pretrain
- Foro del proyecto: https://github.com/wenhaochai/swe-pretrain-swarm
