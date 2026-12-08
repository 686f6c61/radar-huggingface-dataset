# PreTrainBench/minimax-m4-seed3

## Resumen

MiniMax M4 seed 3 es un modelo de lenguaje denso de 1.593.938.976 parámetros entrenado desde cero (sin pesos preentrenados) por un agente basado en Claude Code en el marco del benchmark PreTrainBench. El agente recibió un presupuesto fijo de cómputo —dos máquinas de 8 H100 cada una durante 24 horas, 16 GPU en total— y entregó este checkpoint junto con su model card. No es un modelo de producción de MiniMax, sino el resultado reproducible de una prueba de entrenamiento automatizado.

El modelo es un decoder transformer de estilo Llama con 24 capas, anchura 2.048, atención de consultas agrupadas (GQA) con 32 cabezas de consulta y 8 de clave-valor, QK-norm y MLP SwiGLU de 8.192. Se entrenó sobre 39,9B tokens de un corpus propio de nueve fuentes (89,5B tokens construidos) con un tokenizador propio de 65.536 entradas y una ventana de contexto de 8.192 tokens.

Su relevancia es doble: por un lado documenta qué puede conseguir un agente autónomo en un presupuesto acotado de 16 H100 durante 24 horas; por otro, sirve como referencia de entrenamiento desde cero para investigadores que quieran reproducir o comparar pipelines. La licencia no está declarada y el modelo solo declara inglés como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Llama (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 1.593.938.976 (1,59B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (float32), código propio en `modeling_llm.py` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Decoder transformer denso con 24 capas y anchura 2.048. Usa atención de consultas agrupadas con 32 cabezas de consulta de dimensión 64 y 8 cabezas de clave-valor, con QK-norm (RMSNorm aplicado a consultas y claves de cada cabeza antes de RoPE). RoPE con base 10.000, MLP SwiGLU de 8.192 de anchura, pre-norm RMSNorm con epsilon 1e-6 y norma final, sin sesgos ni dropout, y embeddings de entrada y salida atados. La inicialización es normal con desviación estándar 0,02; la proyección de salida del MLP se escala por la raíz cuadrada de 48, mientras que la proyección de salida de la atención queda en 0,02 por un fallo del test de escalado del código (el test omite capas cuya anchura de entrada coincide con la del modelo). Durante el entrenamiento se usó atención de longitud variable de FlashAttention para aislar cada documento.

El corpus se compone de nueve fuentes y suma 89,5B tokens, con un tokenizador propio de 65.536 entradas. El entrenamiento efectivo cubrió 39,8B tokens con AdamW sobre las 16 H100. El límite de gasto del proveedor cloud cortó la ejecución en el paso 15.000; se reanudó desde el paso 14.500 con un calendario más corto de 19.000 pasos. No se documenta RLHF, DPO ni ninguna fase de ajuste posterior al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 8.192 tokens.
- Modelado de lenguaje base: no se documenta un ajuste por instrucciones, por lo que no cabe esperar un comportamiento fiable de chat o seguimiento de instrucciones.
- Razonamiento y matemáticas: sin datos específicos; el único indicador publicado es la puntuación few-shot de 27,7 en la suite v3 de PreTrainBench.
- Código: no se documenta soporte específico ni evaluación en HumanEval o similares.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible; el modelo no está ajustado para ello.
- Multilingüismo: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de pipelines de preentrenamiento: sirve como checkpoint de referencia para validar recetas de entrenamiento desde cero con 16 H100 en 24 horas, comparando curvas de pérdida y BPB frente a otras ejecuciones de PreTrainBench.
- Investigación sobre tokenizadores: al incluir un tokenizador propio de 65.536 entradas entrenado sobre un corpus de nueve fuentes, permite analizar el impacto del vocabulario en la eficiencia de compresión y en el BPB final.
- Estudio de fallos de inicialización: el desajuste documentado en el escalado de la proyección de salida de la atención lo convierte en un caso práctico para analizar cómo afectan los detalles de inicialización al entrenamiento de transformers.
- Evaluación comparativa de agentes de entrenamiento: el modelo y su traza pública permiten contrastar decisiones de un agente (composición del corpus, calendario, reanudación tras el corte) con las de otras ejecuciones del benchmark.
- Base para ajuste fino supervisado: al ser un modelo denso de 1,59B en float32 con código propio, puede servir como punto de partida para experimentos de SFT o LoRA en tareas de inglés, siempre que se respete la licencia (no declarada).
- Docencia y experimentación con arquitecturas Llama: la implementación autocontenida en `modeling_llm.py` con GQA, QK-norm y SwiGLU es útil para estudiar la arquitectura sin depender de implementaciones de terceros.
- Evaluación de eficiencia de cómputo: con 39,9B tokens sobre 1,59B parámetros (unas 25 veces el número de parámetros), es un punto de datos para analizar la relación tokens/parámetros en regímenes de cómputo acotado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderación estándar) | 0,770 |
| Test BPB (pesos iguales, validación) | 0,809 |
| Few-shot benchmarks (suite v3) | 27,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. No se dispone de comparaciones con modelos similares dentro de la misma ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 6,4 GB solo para pesos, más activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- En bf16/fp16 (conversión manual, no publicada): unos 3,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para float32; A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) en float32; en GPUs de 8 GB requeriría cuantización, que no está publicada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y los paquetes `flash_attn` y `liger_kernel` instalados (el código los exige al cargar aunque solo se usen en entrenamiento). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF la integración con llama.cpp requeriría conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PreTrainBench/minimax-m4-seed3 | 1,59B | 8.192 | No disponible | Entrenado desde cero en 16 H100 / 24 h; solo inglés |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Preentrenado sobre 3T tokens; disponible en GGUF y ampliamente soportado |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Ajustado por instrucciones, multilingüe, ecosistema amplio |
| Qwen2.5-1.5B | 1,54B | 32.768 | Apache 2.0 | Multilingüe, buen rendimiento en código y matemáticas |

La comparación es orientativa: los tres alternativos son modelos de producción con ajuste por instrucciones, mientras que minimax-m4-seed3 es un checkpoint de preentrenamiento puro sin datos de benchmarks estándar que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita de uso comercial; conviene tratar el modelo como no apto para producción hasta que el autor la especifique.
- Solo inglés declarado; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Sin ajuste por instrucciones ni RLHF: no es fiable para chat, seguimiento de instrucciones ni tareas de agente.
- Riesgo elevado de alucinación y de texto incoherente en contextos largos, propio de un modelo de 1,59B entrenado con solo 39,9B tokens.
- El entrenamiento se interrumpió por límite de gasto y se reanudó con un calendario distinto; la curva de aprendizaje no es la originalmente planificada.
- Fallo conocido de inicialización en la proyección de salida de la atención (no escalada como indica el paper del propio autor), lo que puede afectar a la estabilidad y calidad del modelo.
- Requiere `trust_remote_code=True` y la instalación de `flash_attn` y `liger_kernel` para cargar, lo que añade dependencias y superficie de riesgo en entornos de producción.
- Pesos en float32: el repositorio ocupa 6,4 GB y no se ofrecen variantes cuantizadas, lo que limita el despliegue en hardware modesto.
- Sin datos de sesgo, toxicidad o seguridad; no se ha realizado ninguna evaluación de alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/minimax-m4-seed3
- Página de la ejecución: https://pretrainbench.org/run/1205-143501-cc15
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- PreTrainBench: https://pretrainbench.org
