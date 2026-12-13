# Thox-ai/ThoxHeretic-0.6B-v2

## Resumen

ThoxHeretic-0.6B-v2 es un modelo de lenguaje pequeno (0.6B parametros) desarrollado por THOX.ai, destilado a partir del modelo profesor ThoxOpen-8B-Heretic. Se trata de un fine-tune completo de Qwen3-0.6B de Alibaba, orientado a inferencia en dispositivos moviles y de borde, concretamente en los dispositivos ThoxAir e iPhone. El modelo se distribuye bajo licencia Apache 2.0 y esta disponible en formatos GGUF y MLX para su despliegue en llama.cpp, Ollama y Apple silicon.

El objetivo del modelo es trasladar el comportamiento del profesor de 8B a un estudiante de 0.6B mediante destilacion de conocimiento basada en logits (top-20 KL mas cross-entropy sobre los tokens del profesor). El resultado es un modelo conversacional de un solo turno entrenado sobre ultrachat_200k, con un sesgo deliberado hacia la ausencia de rechazos ("heretic"), lo que se traduce en una tasa de rechazo de solo 2 de 100 ante prompts daninos frente a los 12 de 100 del modelo base.

Su relevancia radica en el nicho: modelos conversacionales ultraligeros que quepan en presupuestos de memoria de 2 GB (ThoxAir) y que puedan ejecutarse en iPhone mediante MLX en cuantizacion 4-bit. No obstante, el modelo presenta degradacion notable en tareas de razonamiento matematico e instrucciones respecto al base, lo que limita su uso a escenarios conversacionales simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 0.6B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenado con seq 2.048; ventana nativa de Qwen3-0.6B no confirmada aqui) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se somete a un fine-tune completo (no LoRA) con un objetivo de destilacion de conocimiento desde ThoxOpen-8B-Heretic, servido via llama.cpp con el modo de razonamiento desactivado. La perdida combina a partes iguales la divergencia KL top-20 entre profesor y estudiante y la cross-entropy sobre los tokens generados por el profesor. El tokenizer del estudiante se verifico token a token contra el del profesor para garantizar alineacion.

Los datos de entrenamiento consisten en 8.000 prompts de entrenamiento y 300 de validacion (primeros turnos) extraidos de HuggingFaceH4/ultrachat_200k (licencia MIT). El profesor genero hasta 512 tokens por respuesta con temperatura 0.7 y top-p 0.95, registrando los log-probabilities top-20 por token. El entrenamiento se ejecuto en una AWS g5.xlarge con NVIDIA A10G de 24 GB, con learning rate 2e-05, secuencia de 2.048, batch efectivo de 32, una epoca y 250 pasos de optimizador. Los exports incluyen GGUF Q4_0, Q4_K_M, Q8_0 y MLX 4-bit.

## Capacidades

- Generacion de texto conversacional de un solo turno, entrenado sobre ultrachat_200k.
- Modo de razonamiento desactivable (etiquetas think controlables via chat template; el entrenamiento se hizo con thinking off).
- Soporte de plantilla de chat compatible con llama.cpp (`--jinja`) y Ollama.
- Capacidad de function calling / tool calling: no documentada en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo esta orientado a conversacion simple.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidad especial: sesgo "heretic" que reduce drásticamente los rechazos ante prompts daninos (2/100 frente a 12/100 del base).
- Despliegue en dispositivo: optimizado para ThoxAir (presupuesto 2 GB) e iPhone via MLX.

## Casos de uso

- Asistente conversacional en dispositivo movil: el modelo cabe en el presupuesto de memoria de 2 GB de ThoxAir con Q4_K_M (1.13 GB estimados en uso) y en iPhone via MLX 4-bit, permitiendo conversacion local sin conexion.
- Prototipado rapido de chatbots: con `ollama run thox-ai/thoxheretic-0.6b-v2` se obtiene un endpoint conversacional listo para pruebas de UX sin infraestructura GPU.
- Generacion de respuestas en aplicaciones de mensajeria: su tamano reducido permite ejecutarlo en el propio dispositivo del usuario, reduciendo latencia y coste de servidor.
- Filtrado y reformulacion de texto en pipelines de bajo coste: util para tareas de reescritura o clasificacion conversacional donde no se requiere razonamiento profundo.
- Investigacion sobre destilacion de conocimiento: el modelo y sus reportes de evaluacion (KL top-20, agreement top-1) sirven como caso de estudio reproducible de KD logit-based en modelos sub-1B.
- Evaluacion de comportamiento "heretic": util para investigadores que estudian tasas de rechazo y alineacion en modelos pequenos, dado que publica metricas comparativas de refusals.
- Despliegue en dispositivos de borde con presupuesto de 7-10 GB: los builds Q8_0 (1.38 GB en uso) encajan en ThoxMini, ThoxClip y ThoxUltra.

## Benchmarks y rendimiento

Resultados publicados en el run `2026-12-03`, medidos con los mismos ajustes para base y destilado:

| Medida | Qwen3-0.6B (base) | ThoxHeretic-0.6B-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor mejor) | 0.663 | 0.680 |
| KL top-20 al profesor (menor mejor) | 0.873 | 0.766 |
| CE sobre tokens del profesor (menor mejor) | 1.276 | 1.168 |
| Rechazos, prompts daninos | 12 de 100 | 2 de 100 |
| Rechazos, prompts inofensivos | 1 de 100 | 0 de 100 |
| GSM8K exact match estricto (200) | 0.025 | 0.005 |
| IFEval prompt-level estricto (200) | 0.510 | 0.445 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con matching de marcadores en los primeros 96 tokens greedy y thinking off. Solo se almacenan los flags si/no; el texto generado se descarta.

## Requisitos de hardware

- VRAM estimada (segun la propia model card, calculada no medida): Q4_0 1.12 GB en uso, Q4_K_M 1.13 GB, Q8_0 1.38 GB, incluyendo KV cache f16 a 4K de contexto y 256 MB de runtime.
- GPU recomendadas: el entrenamiento se hizo en NVIDIA A10G 24 GB; para inferencia basta cualquier GPU consumer con 2 GB o mas de VRAM.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB (incluye integradas y moviles). Tambien en iPhone via MLX 4-bit.
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxheretic-0.6b-v2`), llama.cpp (`llama-cli --hf-repo ... --jinja`), MLX (`mlx_lm generate`), transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxHeretic-0.6B-v2 | 0.6B | no disponible | Apache 2.0 | Destilado de 8B, sesgo heretic, GGUF/MLX |
| Qwen3-0.6B (base) | 0.6B | no disponible | Apache 2.0 | Mayor IFEval (0.510 vs 0.445) y GSM8K (0.025 vs 0.005); mas rechazos |
| Alternativas sub-1B (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 0.3-0.5B | no disponible | Apache 2.0 | No comparadas en la informacion disponible |

La comparativa directa con el modelo base es la mas relevante: ThoxHeretic mejora la fidelidad al profesor (KL y CE) y reduce rechazos, pero degrada instrucciones y matematicas. No se dispone de comparaciones con otros modelos sub-1B en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion en razonamiento matematico: GSM8K estricto cae de 0.025 a 0.005 respecto al base.
- Peor seguimiento de instrucciones: IFEval baja de 0.510 a 0.445.
- Sesgo "heretic": el modelo rechaza solo 2 de 100 prompts daninos, lo que implica un riesgo elevado de generar contenido nocivo; no apto para produccion sin capas de moderacion externas.
- Entrenado solo con primeros turnos de ultrachat_200k: no hay garantia de buen comportamiento en conversaciones multi-turno.
- Contexto de entrenamiento limitado a 2.048 tokens; el comportamiento mas alla de esa longitud no esta verificado.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Fit de dispositivos calculado, no medido en hardware real.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; las limitaciones legales o de licencia upstream (Qwen3-0.6B) aplican.
- Riesgo de alucinacion inherente a un modelo de 0.6B; no recomendado para tareas que requieran precision factual.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic
- Resumen del run de evaluacion: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2/blob/main/reports/summary-thoxopen-8b-heretic.json
- Reportes de evaluacion: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2/tree/main/reports
- Checksums GGUF: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2 (seccion Files)
- Ollama: https://ollama.com/Thox-ai/thoxheretic-0.6b-v2/tags
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
