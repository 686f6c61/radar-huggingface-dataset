# Welmia/welmia-2.0-103m-base

## Resumen

welmia-2.0-103m-base es un modelo de lenguaje de tipo GPT entrenado completamente desde cero por el desarrollador independiente Welmia. Se trata de un transformer decoder-only de 103,4 millones de parámetros declarados (121,85 millones reales en los pesos safetensors, probablemente por el recuento del embedding atado y cabezas auxiliares) con 12 capas, 12 cabezas de atención, dimensión de embedding de 768 y un vocabulario BPE personalizado de 24.000 tokens. Incorpora las técnicas habituales de los transformers modernos: RoPE para codificación posicional, RMSNorm como normalización, SwiGLU como activación y atado de pesos entre embedding de entrada y capa de salida.

El modelo se ha preentrenado sobre aproximadamente 5.000 millones de tokens de OpenWebText con el objetivo estándar de modelado de lenguaje causal, usando AdamW con un schedule de learning rate coseno. Es un modelo base, es decir, no ha pasado por ajuste por instrucciones ni por alineamiento con RLHF o DPO, por lo que su comportamiento es de continuación de texto puro y no de respuesta a preguntas.

Su relevancia es la de un artefacto de investigación y aprendizaje: un modelo pequeño, con arquitectura propia implementada en código personalizado (`modeling_gpt.py`), licencia Apache 2.0 y entrenamiento reproducible desde cero. No compite con modelos de producción en calidad, sino que sirve como referencia didáctica de pipeline completo de preentrenamiento a pequeña escala y como base para experimentos de ajuste fino en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (RoPE, RMSNorm, SwiGLU, weight tying), implementación custom en `modeling_gpt.py` |
| Parametros totales | 103,4 M declarados por el autor; 121.850.624 reales en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors publicados; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB, incluye código custom) |
| Capas | 12 |
| Cabezas de atencion | 12 |
| Dimension de embedding | 768 |
| Tamano de vocabulario | 24.000 (tokenizer BPE propio, no compatible con GPT-2/tiktoken) |
| Normalizacion | RMSNorm |
| Activacion | SwiGLU |
| Codificacion posicional | RoPE |
| Weight tying | Si |
| Tokens de entrenamiento | ~5.000 millones (OpenWebText) |
| Optimizador | AdamW con schedule coseno |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con las modificaciones estándar de los modelos GPT modernos: atención multi-cabeza con RoPE en lugar de embeddings posicionales aprendidos, RMSNorm aplicada antes de cada subcapa, SwiGLU como activación en el bloque feed-forward y atado de pesos entre la matriz de embedding y la proyección de salida del vocabulario. El modelo tiene 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, lo que da una dimensión por cabeza de 64. El vocabulario de 24.000 tokens se entrenó específicamente para este modelo mediante BPE, y el autor advierte explícitamente que no es intercambiable con el vocabulario de la versión anterior welmia-1.0-81m.

El entrenamiento se realizó desde cero sobre aproximadamente 5.000 millones de tokens de OpenWebText, un corpus de texto web en inglés, con objetivo de modelado de lenguaje causal y optimizador AdamW con schedule de learning rate coseno. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones en esta variante base; el autor remite a una versión `-instruct` publicada por separado. La implementación no incluye KV cache: la función `generate()` recalcula el forward completo en cada paso, lo que penaliza la latencia en generaciones largas. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto por continuación de secuencia (next-token prediction) en inglés.
- Modelado de lenguaje causal: útil para experimentos de perplexity y evaluación de arquitecturas.
- Capacidad limitada de razonamiento y conocimiento factual, propia de un modelo de 103 M de parámetros entrenado con 5.000 millones de tokens.
- No soporta tool calling ni function calling de forma nativa.
- No soporta comportamiento de agente ni razonamiento multi-paso guiado por instrucciones.
- No soporta visión, audio ni modalidades adicionales.
- Multilingüe: no; únicamente inglés según la model card.
- No dispone de modo thinking ni etiquetas think.
- Requiere `trust_remote_code=True` por el código de arquitectura personalizado.

## Casos de uso

- Investigación académica sobre arquitecturas transformer: permite estudiar el efecto de RoPE, RMSNorm, SwiGLU y weight tying en un modelo pequeño y con código legible, modificable y entrenado desde cero.
- Base para ajuste fino experimental: al ser un modelo base de 103 M con licencia Apache 2.0, sirve como punto de partida para fine-tuning supervisado en dominios concretos con una sola GPU consumer.
- Generación de texto de relleno y prototipado: continuación de frases y párrafos cortos en inglés para demos de pipelines de generación antes de escalar a modelos mayores.
- Evaluación de tokenizers personalizados: permite comparar el vocabulario BPE de 24.000 tokens frente a alternativas estándar en tareas de compresión y cobertura léxica.
- Reproducción de pipelines de preentrenamiento: el repositorio documenta la receta (OpenWebText, 5.000 millones de tokens, AdamW con coseno), lo que facilita replicar el entrenamiento a pequeña escala como ejercicio formativo.
- Pruebas de infraestructura de inferencia: útil para validar integraciones con `transformers` y código custom (`trust_remote_code`) en entornos de CI antes de desplegar modelos de mayor tamaño.
- Benchmarking de eficiencia: al carecer de KV cache, sirve como caso de control para medir el impacto del recálculo del forward en latencia frente a implementaciones optimizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (121,85 M de parámetros × 4 bytes), más overhead de activaciones y contexto; cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos; viable en GPUs integradas y en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también A100/H100, aunque no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU para prototipado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (única vía documentada); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF y de KV cache limita estas integraciones.
- Latencia y throughput: no disponibles de forma oficial; el autor advierte que la falta de KV cache hace la generación más lenta que implementaciones de producción, especialmente con salidas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| welmia-2.0-103m-base | 103,4 M (121,85 M reales) | 512 | Apache 2.0 | Entrenado desde cero, tokenizer propio, sin KV cache, solo inglés |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia clásica de tamaño similar; tokenizer BPE de 50.257 tokens, ampliamente soportado |
| GPT-2 medium | 355 M | 1.024 | MIT | Alternativa de mayor tamaño con ecosistema maduro de herramientas |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Modelo pequeño moderno con entrenamiento a mayor escala y soporte en llama.cpp/vLLM |

La comparación se limita a modelos de tamaño y propósito análogos; no se dispone de datos de rendimiento del modelo de Welmia para contrastar métricas objetivas.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue instrucciones; continúa texto.
- Ventana de contexto muy corta (512 tokens) y truncado por la izquierda en entradas más largas.
- Entrenado únicamente con OpenWebText en inglés: sesgos propios del corpus web, cobertura limitada de dominios especializados y nulo soporte multilingüe.
- Riesgo elevado de alucinación y de generar texto factualmente incorrecto, dado el tamaño y la escala de entrenamiento.
- Sin KV cache: la inferencia es más lenta que en implementaciones optimizadas y no escala bien a generaciones largas.
- Tokenizer propio no intercambiable con GPT-2/tiktoken; los checkpoints y tokenizers de welmia-1.0-81m y welmia-2.0-103m no son compatibles entre sí.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_gpt.py` antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan garantías ni soporte; la madurez del proyecto es baja (54 descargas y 1 like en el momento de la consulta).
- No se documentan cuantizaciones GGUF ni integraciones con runtimes de inferencia habituales, lo que complica el despliegue fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Welmia/welmia-2.0-103m-base
- Versión instruct (referenciada por el autor, publicada por separado): no disponible como URL directa en la información proporcionada
- Modelo anterior welmia-1.0-81m (referenciado en la model card): no disponible como URL directa en la información proporcionada
- Paper, blog o demo: no disponible
