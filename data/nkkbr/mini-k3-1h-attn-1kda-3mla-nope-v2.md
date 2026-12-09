# nkkbr/Mini-K3-1H-attn-1kda-3mla-nope-v2

## Resumen

Mini-K3-1H-attn-1kda-3mla-nope-v2 es un checkpoint de preentrenamiento de aproximadamente mil millones de parámetros lógicos (993.388.324 exactos) desarrollado por el usuario nkkbr. No es un modelo de propósito general, sino una ablación arquitectónica controlada dentro de una comparación de 20 arquitecturas que reproducen a pequeña escala los operadores de Kimi-K3: KDA (atención lineal con decaimiento), Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing. La variante concreta de este repositorio combina 3 capas KDA con 10 capas Gated MLA en una pila de 13 capas, con MLA en modo NoPE.

El modelo resuelve un problema de investigación: permitir estudiar el comportamiento de los componentes de Kimi-K3 a escala de laboratorio con inicialización canónica y una mezcla de datos idéntica entre variantes, de modo que las diferencias de pérdida sean atribuibles a la arquitectura y no al azar. Se ha entrenado con 16.000 millones de tokens objetivo, longitud de secuencia de 8192 y sin post-entrenamiento.

Es relevante ahora porque ofrece pesos abiertos (safetensors en BF16) junto con el código de modelado independiente (`modeling_mini_k3.py`, `configuration_mini_k3.py`), lo que permite reproducir la arquitectura sin depender del checkout original de entrenamiento. No obstante, es un checkpoint intermedio de investigación, sin evaluación en tareas downstream y no apto como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 3 capas KDA (atención lineal) + 10 capas Gated MLA, MoE con 64 expertos enrutados + 2 compartidos, top-k 4, Attention Residuals por bloques de 4 |
| Parametros totales | 993.388.324 (lógicos) |
| Parametros activos | 330.164.004 por token |
| Longitud de contexto | 8192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), BF16 con estado de decaimiento KDA, convolución, normalización y router en FP32 |

## Arquitectura y entrenamiento

La pila tiene 13 capas decoder con anchura oculta 1024, 12 cabezas de atención y anchura de cabeza KDA de 128. Las capas KDA ocupan los índices [1, 5, 9] y las Gated MLA los índices [2, 3, 4, 6, 7, 8, 10, 11, 12, 13]. La KDA usa convolución causal depthwise de kernel 4 y 128 grupos de decaimiento contiguos por cabeza. La MLA opera en modo NoPE (sin codificación posicional explícita) y con puerta de salida activada. Hay una capa densa antes del bloque MoE. El MoE usa 64 expertos enrutados y 2 compartidos, top-k 4, con anchura oculta de experto de 512. El vocabulario es de 163840 entradas, con BOS 163584, EOS de generación 163586 y PAD 163839.

El entrenamiento consumió exactamente 16.000.000.000 de tokens objetivo válidos en 24.415 pasos de optimizador, con secuencia de 8192. Se usó Muon por cabeza para matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1000 bins. El router selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados están aislados: MLA usa máscara causal bloqueada por documento y el estado recurrente KDA y el historial de convolución corta Q/K/V se reinician en cada frontera de segmento. Las 20 variantes comparten inicialización canónica con semilla base 20260914 y la misma mezcla de datos inmutable. No hubo post-entrenamiento.

## Capacidades

- Generación de texto autoregresiva a nivel de preentrenamiento (continuación de texto, modelado de lenguaje).
- Razonamiento de arquitectura: el modelo está diseñado para estudios comparativos de operadores de atención y MoE, no para tareas de razonamiento evaluadas.
- No soporta tool calling ni function calling de forma nativa (no hay post-entrenamiento ni formato de herramientas documentado).
- No soporta agentes ni razonamiento multi-paso de forma fiable; es un checkpoint base.
- Capacidades multilingües: no documentadas; el vocabulario de 163840 entradas sugiere cobertura amplia, pero no hay idiomas declarados.
- No dispone de visión, audio ni modo de pensamiento. Es explícitamente text-only.
- No hay evaluación downstream publicada, por lo que no se puede afirmar ninguna capacidad específica más allá de la generación de texto.

## Casos de uso

- Investigación de arquitecturas de atención híbrida: sirve para medir el efecto de la proporción KDA/MLA en la pérdida de validación frente a las otras 19 variantes del mismo experimento, con inicialización y datos idénticos.
- Ablación de codificación posicional: al usar MLA en modo NoPE, permite comparar directamente con variantes con RoPE u otras codificaciones dentro del mismo presupuesto de tokens.
- Estudio de decaimiento en atención lineal: los 128 grupos de decaimiento contiguos por cabeza y el kernel de convolución 4 son parámetros de investigación que se pueden variar y comparar con este checkpoint como referencia.
- Análisis de enrutamiento MoE: con 64 expertos enrutados, 2 compartidos y top-k 4, se puede instrumentar la carga de expertos y el equilibrio (Quantile Balancing) durante la inferencia.
- Validación de recetas de entrenamiento: la receta Muon/AdamW, QK-Clip y decaimiento coseno queda documentada y es replicable con los manifiestos JSON incluidos.
- Reproducción de infraestructura: el paquete independiente (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) permite cargar el modelo sin el entorno de entrenamiento original, útil para construir pipelines de evaluación propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo en W&B y en las métricas JSONL de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (993 millones de parámetros × 2 bytes), más estado de caché KV y buffers de atención lineal; en la práctica, entre 3 y 5 GB según longitud de secuencia y lote.
- En FP32: aproximadamente 4 GB solo de pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en lotes pequeños; A100, H100 o RTX 4090 son adecuadas y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares. También es viable en CPU con suficiente RAM.
- Opciones de despliegue: el repositorio usa PyTorch con código propio (`modeling_mini_k3.py`), por lo que la carga estándar es mediante `transformers`/PyTorch con `trust_remote_code` o importando el paquete incluido. No hay conversión documentada a GGUF, por lo que llama.cpp u Ollama requerirían conversión manual; vLLM y TGI no soportan esta arquitectura sin adaptación.
- Latencia y throughput: no disponibles. Al ser un modelo de 993 millones con 330 millones activos, el throughput sería alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-attn-1kda-3mla-nope-v2 | 993 M | 330 M | 8192 | no disponible | Hugging Face, safetensors |
| Modelos de ~1B densos (p. ej. variantes tipo Llama/Qwen de 1B) | ~1 B | ~1 B | variable | variable | amplia |
| Otras variantes Mini-K3-1H del mismo autor | ~993 M | ~330 M | 8192 | no disponible | Hugging Face |

La comparación con modelos de producción de tamaño similar no es directa: este checkpoint es una ablación de preentrenamiento sin post-entrenamiento ni evaluación downstream, mientras que los modelos de ~1B comerciales están alineados para instrucciones. Dentro de su propia familia, la comparación relevante es con las otras 19 variantes del experimento, cuyos resultados no se incluyen en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento intermedio: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; no hay evidencia de calidad en MMLU, HumanEval, GSM8K ni similares.
- Puede producir salidas inexactas, sesgadas, inseguras o repetitivas, según advierte la propia model card.
- Los rankings de arquitectura a esta escala y con longitud de entrenamiento de 8K necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el repositorio.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- El estado del optimizador no se publica deliberadamente, por lo que no se puede reanudar el entrenamiento desde este checkpoint.
- Los datasets de origen conservan sus propias licencias y no se redistribuyen; el uso del modelo puede estar sujeto a esas condiciones.
- La arquitectura requiere código personalizado; no es compatible con herramientas estándar sin adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attn-1kda-3mla-nope-v2
- Repositorio de experimentos y diagnósticos de arquitectura: mencionado en la model card como "experiment repository", sin URL disponible en la información proporcionada.
- Métricas de entrenamiento: registradas en W&B y en los JSONL de la ejecución, sin enlace directo disponible.
- Manifiestos JSON con revisiones de fuentes, cuotas de tokens, hashes de schedule y splits de validación: incluidos en el propio repositorio de Hugging Face.
