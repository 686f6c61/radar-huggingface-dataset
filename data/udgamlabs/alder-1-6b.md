# udgamlabs/alder-1.6b

## Resumen

Alder-1.6B es un modelo de lenguaje denso de 1.590.731.520 parámetros (1,59B) desarrollado desde cero por Udgam Labs, un laboratorio fundado por Jitesh K Prasad. Está orientado a razonamiento y uso de herramientas (tool calling), con una ventana de contexto nativa de 32.768 tokens y entrenamiento completamente abierto: se publican los pesos finales, los 41 checkpoints intermedios, las cuantizaciones, las transcripciones de evaluación y los scripts de entrenamiento bajo licencia Apache-2.0.

El modelo emplea una arquitectura Transformer con 24 capas, hidden size de 2304, 18 cabezas de consulta y 6 cabezas KV (GQA 3:1), head_dim de 128, SwiGLU de 6144, RMSNorm con QK-Norm y embeddings no atados. Los pesos se publican en un formato nativo `Qwen3ForCausalLM` convertido de forma sin pérdida (diferencia máxima de logits de 1,43e-4 en fp32), lo que permite ejecutarlo en transformers, vLLM, llama.cpp, Ollama, LM Studio y MLX sin necesidad de `trust_remote_code`.

Su relevancia actual radica en dos factores: por un lado, es un ejemplo de entrenamiento from scratch completamente auditable (con informe técnico, registro de gasto y todas las curvas de entrenamiento publicadas); por otro, ofrece un rendimiento notable en tool calling para su tamaño, con un 95,7% de llamadas exactas y un 86,6% de rechazos correctos cuando ninguna herramienta encaja, medido sobre una suite propia de 904 elementos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM nativo), 24 capas, hidden_size=2304, 18 cabezas Q / 6 cabezas KV (GQA 3:1), head_dim=128, SwiGLU 6144, RMSNorm + QK-Norm, embeddings no atados |
| Parametros totales | 1.590.731.520 (1,59B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos (RoPE base = 2.000.000) |
| Tipos de cuantizacion | bf16 (original), F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (GGUF); MLX 8-bit y 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 3,0 GB), GGUF, MLX |

## Arquitectura y entrenamiento

Alder-1.6B es un Transformer denso decoder-only de 24 capas con atención GQA de ratio 3:1 (18 cabezas de consulta, 6 de clave/valor), head_dim de 128, FFN SwiGLU con dimensión intermedia de 6144, normalización RMSNorm con QK-Norm y embeddings de entrada/salida no atados. El tokenizador es `gpt2-ctl16`, una BPE de GPT-2 ampliada con 16 tokens de control reservados para chat, razonamiento y herramientas, con un vocabulario de 50.273 entradas. La codificación posicional usa RoPE con base 2.000.000, lo que sostiene el contexto nativo de 32.768 tokens. Los pesos se han convertido matemáticamente al formato nativo `Qwen3ForCausalLM` sin pérdida (diferencia máxima absoluta de logits de 1,43e-4 en fp32, coincidencia del 100% en argmax en las 24 capas y paridad exacta con la plantilla de chat).

El modelo base se entrenó desde cero sobre 25,4B tokens (checkpoint final `step_012100`, contexto de 2K, 0,6720 bpb en el panel de evaluación). Sobre esa base se aplicó un post-entrenamiento en 8 etapas que incluye ajuste supervisado y entrenamiento orientado a razonamiento y tool calling, con un modo de pensamiento explícito delimitado por `<|think|>...`. Se publican los 33 checkpoints de preentrenamiento y los 8 de post-entrenamiento, junto con el código de entrenamiento, el conversor de pesos y el arnés de evaluación en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento paso a paso activable mediante `enable_thinking=True`, que produce cadenas de pensamiento dentro de `<|think|>...`.
- Tool calling nativo: emite llamadas en el formato `<|tool_call|>{"name": "...", "arguments": {...}}</tool_call>` y consume resultados envueltos en `<|tool_response|>...</|tool_response|>`.
- Detección de ausencia de herramienta adecuada: rechaza la llamada cuando ninguna herramienta del sistema encaja (86,6% en la suite propia).
- Contexto largo nativo de 32.768 tokens, adecuado para documentos extensos o historiales de conversación prolongados.
- Compatibilidad nativa con transformers, vLLM, llama.cpp, Ollama, LM Studio, MLX y text-generation-inference, sin `trust_remote_code`.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Agentes de tool calling en producción: el modelo lee las herramientas desde el mensaje de sistema y emite llamadas estructuradas en JSON, lo que permite integrarlo en orquestadores de agentes que necesiten un modelo pequeño y rápido con alta tasa de llamadas exactas (95,7% en la suite del autor).
- Automatización de atención al cliente: con 32K tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos, y decidir cuándo escalar a una herramienta (consulta de pedidos, estado de cuenta) y cuándo responder directamente.
- Ejecución local en portátiles y equipos de sobremesa: las cuantizaciones Q4_K_M (931 MB) y Q8_0 (1,6 GB) caben en cualquier GPU de consumo moderna o incluso en CPU, lo que lo hace apto para asistentes de escritorio sin conexión.
- Despliegue en Apple Silicon: los pesos MLX de 8 y 4 bits alcanzan 85,8 tok/s con 1,79 GB de RAM máxima en 8 bits, adecuados para aplicaciones nativas de macOS con requisitos de memoria muy bajos.
- Razonamiento ligero en pipelines de CI/CD: el modo thinking permite generar justificaciones paso a paso para tareas de clasificación, extracción o validación de datos donde se requiere trazabilidad del razonamiento sin recurrir a modelos de mayor tamaño.
- Investigación y docencia sobre entrenamiento from scratch: la publicación de los 41 checkpoints, las curvas de entrenamiento, el registro de gasto y el informe técnico permite estudiar la dinámica de entrenamiento de un modelo pequeño completo, algo poco habitual en la industria.
- Prototipado rápido de aplicaciones con tool calling: al no requerir `trust_remote_code` y ser compatible con Ollama y llama.cpp, se puede levantar un endpoint funcional en minutos para validar flujos de agente antes de migrar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Suite propia de tool calling (904 elementos) | 95,7% de llamadas exactas | Medición del autor sobre conjunto held-out |
| Suite propia de tool calling (904 elementos) | 86,6% de rechazos correctos sin herramienta adecuada | Medición del autor sobre conjunto held-out |
| Panel bpb del modelo base | 0,6720 bpb | Checkpoint `step_012100`, contexto 2K |
| Throughput MLX 8-bit (Apple Silicon) | 85,8 tok/s, 1,79 GB RAM máxima | Medición del autor |
| Throughput Ollama Q8_0 (Apple Silicon) | ~79 tok/s | Medición del autor |
| Throughput Ollama Q4_K_M (Apple Silicon) | ~122 tok/s | Medición del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,2 GB en bf16/fp16, ~1,6 GB en Q8_0, ~931 MB en Q4_K_M, ~854 MB en MLX 4-bit.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 4 GB o más; también en CPU y en Apple Silicon.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, LM Studio, MLX (Apple Silicon) y text-generation-inference.
- Latencia y throughput: ~79 tok/s con Ollama Q8_0 y ~122 tok/s con Q4_K_M en Apple Silicon; 85,8 tok/s con MLX 8-bit y 1,79 GB de RAM máxima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tool calling | Disponibilidad |
|---|---|---|---|---|---|
| Alder-1.6B | 1,59B denso | 32.768 | Apache-2.0 | Si, nativo | HF, GGUF, MLX, Ollama |
| Qwen3-1.7B | 1,7B denso | 32.768 (nativo) | Apache-2.0 | Si | HF, GGUF, MLX |
| Llama 3.2 1B | 1,24B denso | 128.000 | Llama 3.2 Community License | Si | HF, GGUF, Ollama |
| Gemma 3 1B | 1B denso | 32.768 | Gemma Terms of Use | No nativo | HF, GGUF, Ollama |

La comparación con Qwen3-1.7B es especialmente pertinente porque Alder usa el mismo formato de pesos (`Qwen3ForCausalLM`) y una geometría muy similar; la diferencia principal es el entrenamiento from scratch y la publicación completa de checkpoints. Frente a Llama 3.2 1B, Alder ofrece menor contexto pero licencia Apache-2.0 pura y tool calling nativo. No se dispone de datos de benchmarks estándar para comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación inherente a un modelo de 1,59B; el propio autor advierte que si las herramientas no llegan en el formato correcto, el modelo puede responder con sus propias suposiciones.
- La plantilla de chat publicada no renderiza el campo `tools` de estilo OpenAI: las herramientas deben incluirse manualmente en el mensaje de sistema con la línea `Tools:` y un objeto JSON por línea. Una petición estándar con `tools` llega al modelo sin herramientas.
- Al decodificar es necesario mantener los tokens especiales (`skip_special_tokens=False` en transformers) para que los marcadores `<|tool_call|>` y `<|tool_response|>` no se eliminen.
- El contexto nativo es de 32.768 tokens; no se han publicado evaluaciones de rendimiento más allá de esa longitud (no hay extensión por YaRN u otras técnicas documentadas).
- Aunque la licencia es Apache-2.0 y permite uso comercial sin restricciones adicionales, el modelo no incluye salvaguardas documentadas frente a usos dañinos; se recomienda evaluar su comportamiento antes de desplegarlo en producción.
- El modelo base se entrenó con solo 25,4B tokens, un volumen bajo en comparación con modelos de tamaño similar, lo que puede limitar su conocimiento factual y su robustez en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/alder-1.6b
- Modelo base: https://huggingface.co/udgamlabs/alder-1.6b-base
- Suite GGUF: https://huggingface.co/udgamlabs/alder-1.6b-GGUF
- MLX 8-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-8bit
- MLX 4-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-4bit
- Checkpoints: https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- Repositorio de código y evaluaciones: https://github.com/udgamlabs/alder
- Página del modelo y demo en navegador: https://udgamlabs.com/models/alder
- Informe técnico: https://udgamlabs.com/research/alder
- Blog en lenguaje llano: https://udgamlabs.com/blog/alder
- Registro de entrenamiento en vivo: https://udgamlabs.com/live/alder
- Vídeo de lanzamiento: https://www.youtube.com/watch?v=sWzQCU9MLII
