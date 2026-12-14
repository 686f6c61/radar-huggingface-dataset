# webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-MLX-4bit

## Resumen

WebBrain-LingLoop-2-8B-A1.3B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo webbrain-one/WebBrain-LingLoop-2-8B-A1.3B, pensada para ejecutarse en Apple Silicon mediante mlx-lm. El modelo original es un transformer híbrido con mezcla de expertos (MoE) y una arquitectura "looped": 24 capas físicas, de las cuales las capas 4 a 19 se ejecutan dos veces, con 7.65B parámetros totales y aproximadamente 1.3B activos por token (128 expertos, top-8). Combina atención lineal KDA en 18 capas con MLA en 6 capas y una ventana de contexto declarada de 131072 posiciones.

La relevancia de esta ficha radica en que el export MLX permite ejecutar en un Mac con Apple Silicon un modelo MoE grande con contexto largo y decodificación rápida (71.8 tok/s en un M4 Max), sin necesidad de GPUs dedicadas. La conversión se realizó leyendo los tensores bf16 del editor, cargándolos en un port MLX de la arquitectura y cuantizando en memoria a 4 bits con grupo de 64, sin pasar por GGUF intermedio. El repositorio incluye el código de arquitectura (`lingloop_mlx_model.py`), el tokenizador original y ficheros de validación con mediciones de memoria, velocidad y fidelidad numérica frente a una build bf16 no cuantizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas "looped" (KDA linear attention + MLA); 24 capas físicas, capas 4-19 ejecutadas dos veces |
| Parámetros totales | 7.65B (según model card; recuento sin verificar en la ficha de HF) |
| Parámetros activos | ~1.3B por token (128 expertos, top-8) |
| Longitud de contexto | 131072 posiciones (RoPE theta 6e6, `rope_interleave`); no ejercitada más allá de ~5k tokens |
| Tipos de cuantización | 4-bit affine, group size 64 (excepciones en bf16/fp32: embeddings, lm_head, loop_adapter, norms, proyecciones MLA/KDA y convoluciones KDA) |
| Idiomas soportados | No disponible (la model card muestra salidas en inglés y turco, con errores factuales en este último) |
| Licencia | No disponible en la ficha de HF; el modelo base inclusionAI/Ling-3.0-tiny es MIT, MLX-LM es MIT |
| Formato de pesos | safetensors MLX (6 shards, 5.23 GB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con mezcla de expertos y un mecanismo de bucle sobre un bloque central. De las 24 capas físicas, las capas 0-3 actúan como preludio y se ejecutan una sola vez; las capas 4-19 se ejecutan dos veces partiendo de la misma salida del preludio. Cada par (pasada, capa) mantiene su propio estado recurrente/conv de KDA y su propia caché KV de MLA, lo que da 40 slots de caché en total (24 físicos + 16 de la segunda pasada). La atención se reparte entre KDA linear attention en 18 capas y MLA en 6 capas concretas (3, 7, 11, 15, 19 y 23).

En la segunda pasada, la entrada de cada subcapa se modifica mediante una compuerta de rango 64 que lee las activaciones de la primera pasada a través de una query de depth-attention en FP32. El export implementa esta semántica siguiendo la implementación PyTorch `LoopedBailingMoeV3` del editor y el grafo `bailingmoe3_loop` de su parche para llama.cpp. El código de arquitectura MLX está en `lingloop_mlx_model.py` y requiere `--trust-remote-code`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`chat_template.jinja`).
- Razonamiento aritmético básico y listas secuenciales (en las muestras greedy: 17×23 = 391, primeros ocho primos correctos).
- Generación de código simple (una línea de Python para invertir una cadena).
- Salida estructurada en JSON cuando se solicita (muestra con claves `city` y `country`).
- Recuperación de información en contexto largo: la model card reporta acierto recuperando una clave oculta en un prompt de 4930 tokens.
- Capacidad multilingüe limitada: produce turco fluido pero con errores factuales; no hay evaluación sistemática por idioma.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (la propia orden de ejemplo usa `enable_thinking: false` en la configuración de plantilla, pero no se describe el modo thinking).
- La visión (torre de 27 bloques, `mm_projector.safetensors`, `decision_head`, `span_head`) no forma parte de este export de texto.

## Casos de uso

- Asistente local en Mac Apple Silicon: el modelo cabe en 7.00 GB de memoria pico en un M4 Max con 64 GB, con carga en frío de 1.1 s y 71.8 tok/s de decodificación, lo que permite uso interactivo sin GPU dedicada.
- Procesamiento de documentos largos en local: la ventana declarada de 131072 posiciones y la recuperación verificada a ~5k tokens lo hacen apto para resúmenes y preguntas sobre contratos o informes, aunque la ventana completa no está ejercitada.
- Generación de salidas JSON para integración con APIs: la muestra de la model card confirma que respeta instrucciones de formato estructurado, útil para pipelines de extracción de datos.
- Prototipado de código en entornos de desarrollo en macOS: genera fragmentos cortos de Python y puede integrarse en scripts de autocompletado o generación de one-liners.
- Evaluación de arquitecturas MoE con bucle y atención híbrida: el repositorio incluye `VALIDATION.json` y comparativas bf16 vs 4-bit (34/36 de acuerdo top-1, coseno mínimo top-20 de 0.998014), útil para investigadores que estudian cuantización y ports.
- Experimentación con atención lineal KDA y MLA en MLX: el código `lingloop_mlx_model.py` sirve como referencia ejecutable de la semántica de bucle y de las compuertas de depth-attention.
- Chat multilingüe exploratorio: aunque el turco presenta errores factuales, el modelo mantiene fluidez, por lo que puede usarse en demos de conversación no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las mediciones disponibles son de rendimiento en Apple M4 Max (64 GB), MLX 0.32.5, MLX-LM 0.32.2, decodificación greedy:

| Métrica | Valor |
|---|---|
| Prefill | 2101 tok/s (prompt de 761 tokens) |
| Decode | 71.8 tok/s (presupuesto de 128 tokens) |
| Memoria pico | 7.00 GB |
| Carga en frío | 1.1 s |
| Pesos en disco | 5.23 GB |

Comprobaciones numéricas frente a una build bf16 no cuantizada del mismo port:

| Comprobación | Resultado |
|---|---|
| Acuerdo top-1 bf16 vs 4-bit | 34/36 |
| Coseno mínimo top-20 logits | 0.998014 |
| Export recargado vs ejecución que lo produjo | 36/36 (coseno mínimo 0.99977924) |
| Prompt de 4930 tokens, recuperar clave oculta | True |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7.00 GB de pico medidos en inferencia con el export de 5.23 GB en disco.
- GPU recomendadas: Apple Silicon (medido en M4 Max con 64 GB); no se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con al menos ~8 GB de memoria unificada en Apple Silicon; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con `mlx==0.32.5` y `mlx-lm==0.32.2`; requiere `--trust-remote-code`. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI (el autor menciona que no se usó GGUF intermedio).
- Latencia y throughput: prefill 2101 tok/s y decode 71.8 tok/s en M4 Max; carga en frío de 1.1 s.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~8B con bucle o híbridos KDA/MLA en MLX) ni resultados de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: confirmado en las muestras de la model card; las respuestas en turco son fluidas pero factualmente incorrectas (por ejemplo, identifica Sultanahmet como el distrito más poblado de Estambul y describe MLX como software para Windows).
- Limitaciones de contexto: la ventana de 131072 posiciones no se ha ejercitado más allá de ~5k tokens; el comportamiento a longitudes mayores es desconocido.
- Limitaciones de idioma: no hay evaluación sistemática multilingüe; el turco muestra errores factuales.
- Restricciones de licencia: la licencia del export no está indicada en la ficha de HF; el modelo base inclusionAI/Ling-3.0-tiny es MIT y MLX-LM es MIT, pero conviene verificar los términos del checkpoint y del adaptador de webbrain-one antes de uso comercial.
- Caveats de producción: el port MLX no se ha comparado a nivel de tensores con la referencia PyTorch (no había kernels FLA KDA disponibles); la corrección del port se apoya en el código fuente de referencia y en el grafo de llama.cpp. Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio. La visión no está incluida en este export. El recuento de parámetros de la ficha de HF está sin verificar.

## Enlaces

- Export MLX 4-bit: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-MLX-4bit
- Modelo base (bf16): https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- Pesos base originales: https://huggingface.co/inclusionAI/Ling-3.0-tiny
