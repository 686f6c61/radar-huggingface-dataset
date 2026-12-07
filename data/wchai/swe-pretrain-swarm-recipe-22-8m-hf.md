# wchai/swe-pretrain-swarm-recipe-22.8m-hf

## Resumen

`wchai/swe-pretrain-swarm-recipe-22.8m-hf` es un modelo de lenguaje entrenado desde cero exclusivamente sobre trazas de agentes de código (coding-agent traces), sin preentrenamiento general y sin modelo profesor. Lo desarrolla Wenhao Chai como parte del proyecto SWE-PreTrain, cuyo objetivo es estudiar hasta qué punto un modelo pequeno puede adquirir comportamiento de agente de software (edición de ficheros, ejecución de tests, llamadas a herramientas) cuando se le entrena únicamente con la distribución de datos de esa tarea en lugar de con texto general.

El modelo usa una arquitectura transformer tipo Inkling 2 de una sola pasada (sin bucles recurrentes), con 22,8M de parámetros no de embedding y 56,3M totales, y una ventana de contexto de 32.768 tokens con tokenizador BPE a nivel de byte. Incorpora varias innovaciones validadas en el "swarm" de SWE-PreTrain: atención por bandas divididas (split band attention), SmearGate, lm_head independiente, escalas por subcapa, MLP con softcap y una proporción 5:1 entre atención deslizante y atención completa.

Su relevancia es fundamentalmente de investigación: demuestra que un modelo de 22,8M de parámetros puede resolver 3 de 91 tareas de un subconjunto de SWE-bench Verified (pass@1) sin ningún conocimiento general previo, lo que sirve como referencia para estudiar eficiencia de datos y recetas de entrenamiento de agentes pequenos. No está pensado como modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Inkling 2 (single pass, sin loop); split band attention, SmearGate, lm_head independiente, escalas por subcapa, MLP con softcap, atención deslizante/completa 5:1 |
| Parametros totales | 56.341.505 |
| Parametros activos | No aplica (no es MoE) |
| Parametros no de embedding | 22,8M |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrenado sobre trazas de código y agentes; no se declaran idiomas naturales) |
| Licencia | MIT (pesos); código de modelado derivado de Inkling 2 bajo Apache-2.0 |
| Formato de pesos | safetensors (repo HF) y model.pt (repo original) |
| Tokenizador | BPE a nivel de byte, 32.768 tokens |
| Pasos de entrenamiento | 119.943 |
| Tokens de entrenamiento | 62,88B (tokenizador propio) / 64,65B (tokenizador Llama 3) |
| Precisión de activaciones | bfloat16 en CUDA |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de una sola pasada basado en el backbone Inkling 2. Sobre esa base se aplican las técnicas validadas por el swarm de SWE-PreTrain: atención por bandas divididas (split band attention), SmearGate, un lm_head independiente, escalas por subcapa, MLP con softcap y una mezcla de atención deslizante y completa en proporción 5:1. El tokenizador es un BPE a nivel de byte de 32.768 tokens.

El entrenamiento es un único pase sobre la mezcla de 21 fuentes de SWE-PreTrain, con ventanas de 32.768 tokens, sumando 62,88B tokens bajo su propio tokenizador (64,65B bajo el tokenizador de Llama 3). No hubo preentrenamiento general ni modelo profesor; el modelo se entrena desde cero sobre trazas de agentes de código. Los pesos se publican en float32 tras 119.943 pasos. La implementación de referencia (`modeling_swe_pretrain.py`) es PyTorch puro, sin kernels personalizados, y no usa KV cache: la generación recomputa toda la secuencia en cada paso.

## Capacidades

- Generación de texto en el formato de chat de SWE-PreTrain (etiquetas tipo Llama 3: `begin_of_text`, `start_header_id`, `end_header_id`, `eot_id`).
- Comportamiento de agente de software: interpretación de instrucciones de reparación de tests, edición de ficheros y generación de argumentos de llamadas a herramientas.
- Generación de llamadas a herramientas en formato JSON (evaluada mediante AgenticBPB sobre los argumentos de tool calls).
- Razonamiento multi-paso dentro de una sesión de agente, limitado por el tamaño del modelo.
- No se declaran capacidades multilingües, de visión, audio ni modo "thinking" explícito.
- No se documenta soporte de function calling genérico más allá del formato de agente de SWE-PreTrain.

## Casos de uso

- Investigación sobre entrenamiento de agentes desde cero: sirve como referencia reproducible para estudiar cómo la mezcla de datos de SWE-PreTrain y la receta swarm afectan al comportamiento agéntico en modelos de muy bajo parámetro.
- Reparación de tests en entornos controlados: el modelo recibe una instrucción como "Fix the failing test in tests/test_api.py" y genera una secuencia de acciones; es adecuado para experimentos de pass@1 sobre subconjuntos de SWE-bench Verified.
- Estudio de eficiencia de datos: con 62,88B tokens en un modelo de 22,8M de parámetros no de embedding, permite analizar curvas de aprendizaje y saturación en tareas de código.
- Evaluación de recetas arquitectónicas: al incorporar split band attention, SmearGate y atención 5:1 deslizante/completa, sirve para comparar variantes de atención en tareas agénticas.
- Generación de trazas sintéticas para destilación: sus salidas en formato SWE-PreTrain pueden usarse como datos de arranque en pipelines de investigación, siempre con validación humana.
- Prototipado de formato de chat y tool calling: útil para validar parsers y pipelines de evaluación de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Dev AgenticBPB (495 sesiones Dev, bits por byte UTF-8 en argumentos de tool calls) | 0,1316 (menor es mejor) |
| SWE-bench Verified, subset91 (pass@1, temperatura 0,7, un intento por tarea) | 3 / 91 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 225 MB (56,3M parámetros × 4 bytes); con activaciones en bfloat16 y contexto de 32.768 tokens el consumo crece de forma notable por la ausencia de KV cache.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para contextos cortos; para contextos largos se recomienda una GPU con 8 GB o más (RTX 3060/4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer recientes, especialmente con contextos moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el código `modeling_swe_pretrain.py`; también carga mediante `swe_pretrain.models` desde el repositorio de código con kernels rápidos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ausencia de KV cache implica que la generación recomputa la secuencia completa en cada paso, lo que penaliza la latencia en contextos largos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables de la misma categoría (agentes de código entrenados desde cero a muy baja escala). Se indica "no disponible" para una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| swe-pretrain-swarm-recipe-22.8m-hf | 56,3M totales / 22,8M no embedding | 32.768 | MIT | Entrenado solo con trazas de agentes; pass@1 3/91 en subset91 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo entrenado exclusivamente con trazas de agentes de código: no tiene conocimiento general, por lo que su uso fuera de tareas agénticas de software es muy limitado.
- Riesgo alto de alucinación fuera de la distribución de entrenamiento; las salidas deben validarse siempre en producción.
- Sin KV cache: la generación es lenta en contextos largos porque recomputa la secuencia completa en cada paso.
- No se declaran idiomas naturales soportados; el formato de chat es específico de SWE-PreTrain y requiere el tokenizador y el código de modelado incluidos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_swe_pretrain.py` antes de usarlo.
- Licencia MIT para los pesos, pero el código de modelado deriva de Inkling 2 bajo Apache-2.0; revisar ambas licencias en uso comercial.
- Sesgos conocidos: no documentados en la información disponible.
- Resultado de 3/91 en SWE-bench Verified: útil como referencia de investigación, no como solución de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-22.8m-hf
- Modelo original (model.pt): https://huggingface.co/wchai/swe-pretrain-swarm-recipe-22.8m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Código y datos: https://github.com/wenhaochai/swe-pretrain
- Foro: https://github.com/wenhaochai/swe-pretrain-swarm
