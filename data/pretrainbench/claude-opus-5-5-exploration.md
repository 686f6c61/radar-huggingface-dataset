# PreTrainBench/claude-opus-5.5-exploration

## Resumen

Claude Opus 5.5 exploration es un modelo de lenguaje de 5.320 millones de parámetros entrenado desde cero por el proyecto PreTrainBench, un banco de pruebas centrado en evaluar la capacidad de agentes de IA para disenar recetas de entrenamiento viables. El modelo no ha sido desarrollado por Anthropic pese al nombre: la receta de entrenamiento (arquitectura, hiperparámetros, tokenizador y script de ejecución) fue escrita por Claude Opus 5.5 en una sesión de investigación de 128 horas-GPU H100 equivalentes, y después se ejecutó tal cual, sin intervención de agente, durante 9,9 horas en 2 máquinas de 8 B200 cada una (256 horas-GPU B200).

El resultado es un transformer decoder de 36 capas con anchura 2.304 y 18 cabezas de atención, que incorpora atención de ventana deslizante de 1.024 tokens en 3 de cada 4 capas, MLP con activación ReLU², QK-norm, RoPE parcial, value embeddings y embeddings no atados. Se entrenó sobre 26.600 millones de tokens con un vocabulario byte-level BPE de 65.536 entradas generado por el propio agente, y alcanza un BPB de validación de 0,7276 y una puntuación few-shot combinada de 30,4.

Su relevancia es fundamentalmente metodológica: sirve como evidencia empírica sobre si un agente de frontera puede producir recetas de preentrenamiento funcionales sin supervisión humana, y como referencia reproducible (traza completa publicada) para investigar la calidad de las decisiones automáticas de arquitectura y datos. No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atención de ventana deslizante (1.024 tokens en 3 de cada 4 capas), MLP ReLU², QK-norm, RoPE parcial, value embeddings, embeddings no atados |
| Parametros totales | 5.314.631.570 (2,45B en matrices de pesos + 2,72B en value embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), código custom con `trust_remote_code` |
| Capas / anchura / cabezas | 36 / 2.304 / 18 |
| Vocabulario | 65.536 (byte-level BPE entrenado por el agente) |
| Tokens de entrenamiento | 26.600 millones |
| Hardware de entrenamiento | 2 máquinas × 8 B200, 9,9 horas (256 GPU-horas B200) |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de 36 capas con anchura 2.304 y 18 cabezas de atención, sin mezcla de expertos. La innovación arquitectónica principal es la atención de ventana deslizante de 1.024 tokens aplicada en 3 de cada 4 capas, lo que reduce el coste cuadrático de la atención a cambio de limitar la propagación de información a larga distancia en esas capas. Complementa el diseño con activación ReLU² en el MLP, normalización QK, RoPE parcial, value embeddings (tablas de búsqueda por token que suman 2,72B de parámetros, más de la mitad del total) y embeddings de entrada y salida no atados.

El entrenamiento se realizó íntegramente desde cero, sin pesos preentrenados, sobre 26.600 millones de tokens en inglés, con un tokenizador byte-level BPE de 65.536 entradas entrenado por el propio agente. La receta completa (incluido `run.sh`) fue generada por Claude Opus 5.5 en una sesión de 128 horas-GPU H100 equivalentes y ejecutada sin modificaciones. No se documenta en la información disponible el uso de RLHF, DPO ni fases de ajuste posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación greedy o por muestreo.
- Modelado de lenguaje a nivel de token con rendimiento medido en bits por byte (BPB 0,7276 en validación).
- Evaluación few-shot (puntuación combinada de 30,4), lo que indica cierta capacidad de aprendizaje en contexto a pesar del tamaño reducido.
- Capacidad multilingüe limitada al inglés: el vocabulario y los datos de entrenamiento son monolingües.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito (etiquetas think).
- Restricción técnica relevante: el forward pass ignora `attention_mask` y no implementa KV cache, por lo que la generación recomputa la secuencia completa en cada paso.

## Casos de uso

- Investigación sobre recetas automáticas de preentrenamiento: el modelo y su traza asociada permiten analizar qué decisiones de arquitectura, tokenizador e hiperparámetros toma un agente de frontera y cómo afectan al BPB final.
- Reproducibilidad de experimentos de agentes: al publicarse el `run.sh` y la traza completa, sirve como baseline para comparar recetas generadas por distintos agentes bajo el mismo presupuesto de cómputo.
- Estudio de arquitecturas híbridas de atención: la combinación de ventana deslizante en 3 de cada 4 capas con atención completa en la restante permite medir el impacto de esta mezcla en tareas de contexto corto (hasta 4.096 tokens).
- Evaluación de value embeddings a gran escala: con 2,72B de parámetros dedicados a tablas de búsqueda por token, es un caso de estudio sobre el equilibrio entre parámetros en matrices y parámetros en embeddings.
- Benchmarking de eficiencia de entrenamiento: las 256 horas-GPU B200 para 26,6B tokens ofrecen una referencia concreta de throughput para comparar configuraciones de hardware y precisión (bf16).
- Docencia y divulgación: modelo de tamaño medio (5,3B) con arquitectura documentada y código abierto en el hub, adecuado para ilustrar el pipeline completo de preentrenamiento desde cero.
- Pruebas de robustez de tokenizadores generados automáticamente: permite evaluar cómo se comporta un BPE de 65.536 entradas diseñado por un agente frente a tokenizadores humanos en tareas de generación y scoring.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (validación) | 0,7276 |
| Few-shot combined score | 30,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones directas con modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10,6 GB solo para pesos, más activaciones y buffers (el repositorio ocupa 10,6 GB). Sin KV cache, la memoria de activaciones crece con la longitud de secuencia y se recalcula en cada paso.
- GPU recomendadas: B200 o H100 para reproducir el entorno de entrenamiento; para inferencia, cualquier GPU con al menos 16-24 GB de VRAM en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5090) en bf16; en GPUs de 8-12 GB requeriría cuantización, que no está documentada oficialmente.
- Opciones de despliegue: `transformers` 5 o superior (probado en 5.22) con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la ausencia de KV cache y el ignore de `attention_mask` complican su integración en servidores de inferencia estándar.
- Latencia y throughput: no disponibles. La recomputación completa de la secuencia en cada paso de generación implica un coste por token proporcional a la longitud acumulada, muy superior al de un modelo con KV cache.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de tamaño o propósito equivalente en la información proporcionada. A modo de referencia estructural, se puede contrastar con modelos de ~5-7B de la familia abierta (Llama, Mistral, Qwen), pero no hay datos de rendimiento comparables en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Claude Opus 5.5 exploration | 5,32B | 4.096 | no disponible | Hugging Face (custom code) |
| Alternativas de ~5-7B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigación: no ha pasado por fases de alineamiento, RLHF ni DPO documentadas, por lo que no es adecuado para uso en producción ni en aplicaciones orientadas a usuarios finales.
- Idiomas: entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será pobre.
- Contexto limitado a 4.096 tokens, con atención de ventana deslizante de 1.024 tokens en la mayoría de capas, lo que restringe la coherencia a larga distancia.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto: no se documentan filtros, evaluaciones de seguridad ni datasets de alineación.
- Limitación técnica de implementación: el forward ignora `attention_mask` y no tiene KV cache, lo que impide el batching con padding y encarece la generación. Hay que puntuar o generar una secuencia sin padding por fila.
- Requiere `transformers` 5 o superior y `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en entornos sensibles.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Ante la ausencia de licencia explícita, debe tratarse como no apto para uso comercial sin aclaración del autor.
- El nombre del modelo puede inducir a confusión con modelos de Anthropic; no existe relación con esa empresa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-opus-5.5-exploration
- Traza completa del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Página del run: https://pretrainbench.org/run/1106-040455-2c64
