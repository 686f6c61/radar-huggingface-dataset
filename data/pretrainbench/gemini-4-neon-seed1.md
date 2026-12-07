# PreTrainBench/gemini-4-neon-seed1

## Resumen

Gemini 4 Neon (seed 1) es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por el agente Gemini 4 Neon (Antigravity CLI, modo de razonamiento xhigh) dentro de un único ciclo de PreTrainBench, un banco de pruebas que estandariza el entrenamiento de modelos desde cero. El resultado es un decodificador de 4.330 millones de parámetros totales que activa aproximadamente 990 millones por token, con 24 capas, anchura de 1.792 y un vocabulario de 49.152 entradas. El entrenamiento se realizó sobre 32.200 millones de tokens en 16 GPU H100 repartidas en dos máquinas durante 24 horas.

El modelo no parte de pesos preentrenados: toda la arquitectura y el proceso de entrenamiento fueron decididos por el agente durante la ejecución, incluyendo seis oleadas de pilotos mientras se tokenizaban 83.000 millones de tokens. Está pensado como referencia reproducible de investigación: cada ejecución queda documentada con su traza completa y una semilla distinta, lo que permite comparar decisiones de diseño y resultados de forma controlada.

Su relevancia actual reside en dos factores. Por un lado, demuestra qué nivel de calidad se puede alcanzar con un presupuesto de cómputo acotado (16 H100 durante 24 horas) cuando un agente autónomo toma las decisiones de arquitectura. Por otro, incorpora innovaciones poco habituales en modelos de este tamaño, como residuales de atención por bloques, mezcla softmax aprendida de salidas intermedias y una puerta sigmoide por cabeza de atención, que lo convierten en un objeto de estudio interesante para quienes investigan arquitecturas MoE eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (mezcla de expertos) con atención de consultas agrupadas (GQA), QK-norm, RoPE base 500.000 y residuales de atención por bloques |
| Parametros totales | 4.326.299.918 (4,33B) |
| Parametros activos | 0,99B por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors con código propio (custom_code); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un decodificador MoE de 24 capas con anchura 1.792. La atención usa 14 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones (GQA), con QK-norm y una puerta sigmoide aprendida sobre la salida de cada cabeza. A partir de la segunda capa, cada capa mezcla los valores de la capa 0 (value residual). La capa 0 incorpora un MLP denso ReLU² de anchura 7.168; las capas 1 a 23 contienen una mezcla de 32 expertos ReLU² de anchura 1.408, de los que se seleccionan 4 por token mediante un router sigmoide con sesgo de equilibrio, más un experto compartido siempre activo de anchura 2.816. Los residuales de atención por bloques sustituyen la suma acumulada clásica por una mezcla softmax aprendida de la embedding, las salidas de bloques anteriores de 4 capas y la suma parcial del bloque actual. Se aplica RMSNorm antes de cada subcapa y las embeddings de entrada y salida no están atadas.

El entrenamiento se realizó desde cero sobre 32.200 millones de tokens, en tres etapas, sobre 16 GPU H100 y promediando los dos últimos checkpoints. Durante la fase de tokenización (83.000 millones de tokens) el agente ejecutó seis oleadas de pilotos para decidir la configuración. No se documenta el uso de RLHF ni DPO en la información disponible. El resultado de validación es un BPB (bits por byte) de 0,728 con la ponderación estándar y 0,765 con ponderaciones iguales.

## Capacidades

- Generación de texto autoregresiva en inglés, con un vocabulario de 49.152 tokens.
- Razonamiento de nivel básico y tareas de conocimiento general, limitado por el tamaño efectivo de 0,99B parámetros activos.
- Capacidad de ajuste fino para tareas específicas mediante el código de modelado incluido en el repositorio.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo no incluye modo de pensamiento explícito.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: ninguna documentada (sin visión, audio ni modo thinking).

## Casos de uso

- Investigación en arquitecturas MoE: el modelo sirve como referencia reproducible para estudiar el efecto de residuales de atención por bloques y routers sigmoides en modelos de menos de 5B parámetros, gracias a la traza pública de la ejecución.
- Experimentos controlados por semilla: al publicarse ejecuciones con semillas distintas (seed 1 en este caso), se puede comparar la varianza de resultados entre configuraciones idénticas, útil para estudiar la estabilidad del entrenamiento desde cero.
- Ajuste fino para clasificación o extracción de información en inglés: con 4,33B parámetros totales y 0,99B activos, cabe en una GPU de 24 GB en bfloat16 (8,7 GB de pesos) y permite fine-tuning con LoRA sobre dominios concretos.
- Generación de texto en pipelines de bajo presupuesto: el coste de inferencia por token es bajo al activar solo ~1B parámetros, adecuado para tareas de completado o resumen en inglés donde no se requiera máxima calidad.
- Evaluación comparativa de agentes de AutoML: el modelo y su traza permiten medir cómo distintas estrategias de agente afectan al BPB final en un presupuesto fijo de 16 H100 durante 24 horas.
- Docencia y divulgación: al ser un modelo pequeño, entrenado desde cero y con código de modelado legible, resulta adecuado para explicar el funcionamiento interno de un MoE con GQA y expertos compartidos en cursos de aprendizaje automático.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderación estándar) | 0,728 |
| Test BPB (ponderaciones iguales, validación) | 0,765 |
| Few-shot benchmarks v3 | 36,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 8,7 GB solo para pesos; con caché KV para 8.192 tokens y activaciones, entre 10 y 12 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) en bfloat16; en GPUs de 8 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía soportada; al usar código propio, vLLM, TGI o llama.cpp no están garantizados sin adaptación. Ollama no es compatible de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemini 4 Neon seed 1 | 4,33B | 0,99B | 8.192 | no disponible | Hugging Face |
| Qwen2.5-3B | 3,1B | denso | 32.768 | Apache 2.0 | Hugging Face |
| Phi-3.5-mini | 3,8B | denso | 128.000 | MIT | Hugging Face |
| OLMoE-1B-7B | 6,9B | 1,3B | 4.096 | Apache 2.0 | Hugging Face |

La comparación con modelos de referencia es orientativa: no se dispone de resultados de benchmarks estándar del modelo de PreTrainBench que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Ventana de contexto de 8.192 tokens, inferior a la de modelos contemporáneos de tamaño similar.
- Al entrenarse sobre 32.200 millones de tokens, el volumen de datos es reducido frente a modelos comerciales, lo que aumenta el riesgo de alucinación y de conocimiento factual limitado.
- No se documenta la licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo; conviene revisar `configuration_atlas.py` y `modeling_atlas.py` antes de desplegarlo en producción.
- El tokenizador requiere Transformers 5; versiones anteriores pueden fallar al cargarlo.
- El modelo es el resultado de una ejecución experimental de un agente autónomo; no ha pasado por un proceso de alineación documentado (RLHF/DPO), por lo que puede producir contenido inapropiado o poco fiable.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed1
- Página de la ejecución: https://pretrainbench.org/run/1120-133756-ee57
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
