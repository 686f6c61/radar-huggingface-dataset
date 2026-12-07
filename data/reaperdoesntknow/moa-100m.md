# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (MoAMetricLM-100M) es un modelo de lenguaje causal decoder-only desarrollado por el usuario independiente reaperdoesntknow, publicado en Hugging Face bajo licencia Apache-2.0. Su interes no reside en el rendimiento como modelo de proposito general, sino en la propuesta arquitectonica: sustituye la atencion clasica por producto escalar por un esquema de "mixture of attentions" (MoA) en el que cuatro cabezas heterogeneas conviven en cada bloque y un router por token decide cuales activar. La atencion principal se formula como una atencion metrica basada en distancias (L2, coseno o Mahalanobis diagonal) en lugar de similitud por producto interno.

El modelo declara aproximadamente 185 millones de parametros (unos 100 millones "efectivos" segun el autor, debido al enrutamiento disperso), con una dimension oculta de 768, 12 capas, 8 cabezas de atencion y una ventana de contexto de 2048 tokens. El tokenizador es el de GPT-2 con vocabulario de 50 257 entradas. El entrenamiento se realizo exclusivamente en CPU (Intel) en FP32, con un presupuesto total de aproximadamente 500 000 tokens y una perdida final de entrenamiento en torno a 0,30.

Es relevante ahora como banco de pruebas reproducible para investigacion sobre atencion geometrica, sparsity estructurada y enrutamiento condicional, no como modelo listo para produccion. Sus limitaciones son explicitas en la model card: no implementa cache KV, el presupuesto de entrenamiento es minimo y no ha recibido alineamiento ni ajuste de seguridad. La ficha siguiente recoge unicamente los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (Transformer decoder-only con mixture of attentions y HyperFFN) |
| Parametros totales | ~185 M (≈100 M efectivos segun el autor) |
| Parametros activos | No disponible (enrutamiento por token, sin cifra publicada) |
| Longitud de contexto | 2048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors / PyTorch via `transformers` (repo de 1,3 GB) |
| Tokenizador | GPT-2 (`gpt2`), vocab 50 257, `pad_token = eos_token` |
| Dimension del modelo | 768 (`dim`) |
| Capas | 12 (`num_layers`) |
| Cabezas de atencion | 8 (`attn_heads`), 8 en MQA (`mqa_q_heads`) |
| FFN hidden | 3072 (`ffn_hidden`), mixer 3072 (`mixer_hidden`) |
| Router | `router_hidden` 128, dropout 0,1, temperatura 1,0 |
| Cache KV | No implementada (generacion recomputa el contexto completo) |
| Entrenamiento | CPU Intel, FP32, AdamW, LR 5e-4, batch 4, seq <= 512, ~500 k tokens |
| Perdida final (train) | ≈0,30 |

## Arquitectura y entrenamiento

Cada bloque Transformer combina cuatro cabezas en paralelo: LocalConvHead (convolucion 1D depthwise-separable para contexto de corto alcance), Metric Multi-Head Attention (atencion metrica con soft-min sobre distancias L2, coseno o Mahalanobis diagonal, con la forma `attn_h(i,j) ∝ exp(-alpha_h ||q_i - k_j||^2)`), Metric MQA (multi-query con K/V compartidas en el mismo espacio metrico) y ChannelMixHead (MLP por token que mezcla dimensiones de canal sin mezclar posiciones). Un router por token decide que cabezas usar y aplica compuertas tipo FiLM y sesgos de enrutamiento para escalar arriba o abajo. La FFN es una HyperFFN con tres ramas paralelas (SwiGLU, convolucion separable y low-rank) combinadas por un router de rama, con LayerScale y DropPath opcional para estabilidad.

El entrenamiento uso aproximadamente 500 000 tokens en total, extraidos de los datasets `nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding`, con secuencias de hasta 512 tokens y batch de 4. No se documenta RLHF, DPO ni ninguna fase de alineamiento. Como regularizacion opcional el autor describe una penalizacion de desigualdad triangular sobre tripletas muestreadas (para forzar comportamiento metrico real) y "ball pruning": cada cabeza aprende un origen y un radio, y las claves fuera de la bola se enmascaran, produciendo sparsity estructurada. En la configuracion de ejemplo ambas regularizaciones aparecen desactivadas (`ti_reg_weight: 0.0`, `ti_reg_samples: 0`), aunque `use_balls` esta activo con radio inicial 3,0 y `learn_radius` a verdadero.

## Capacidades

- Generacion de texto causal en ingles (decoder-only, `text-generation`).
- Modelado de lenguaje basico; no se documentan capacidades de razonamiento avanzado, matematicas o codigo mas alla de lo que permita un entrenamiento de 500 k tokens.
- Enrutamiento condicional por token entre cuatro mecanismos de atencion y tres ramas de FFN (capacidad arquitectonica, no una habilidad de usuario final).
- Atencion metrica configurable en tres variantes: L2, coseno y Mahalanobis diagonal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Integracion con `transformers` (`AutoModelForCausalLM`) y endpoint compatible segun tags.

## Casos de uso

- Investigacion sobre atencion metrica: replicar y extender el esquema de atencion basada en distancias (L2, coseno, Mahalanobis) para estudiar si el comportamiento metrico mejora la generalizacion en tareas sinteticas de corto alcance.
- Estudio de enrutamiento por token: analizar como el router distribuye tokens entre LocalConvHead, MetricMHAttention, MetricMQA y ChannelMixHead, y si emerge especializacion por posicion o tipo de token.
- Experimentos de sparsity estructurada: usar `ball pruning` (origen y radio aprendidos por cabeza) para medir el efecto de enmascarar claves fuera de la bola sobre la perdida y la velocidad.
- Ablacion de HyperFFN: comparar las tres ramas (SwiGLU, convolucion separable, low-rank) y el router de rama frente a una FFN estandar en modelos pequenos.
- Docencia y prototipado de arquitecturas: servir como ejemplo didactico reproducible (entrenamiento en CPU, 500 k tokens) para cursos sobre mecanismos de atencion alternativos.
- Pruebas de integracion con `transformers`: validar pipelines de carga, generacion determinista y tokenizador GPT-2 en entornos de investigacion antes de portar la arquitectura a modelos mayores.
- Benchmark de coste de generacion sin cache KV: medir la penalizacion de recomputar el contexto completo en cada paso como referencia para justificar la implementacion de cache en variantes futuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (≈0,30 en train), que no es comparable con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB en FP32 para los pesos (~185 M parametros); en FP16 ~0,4 GB. No se documentan pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para los pesos; el cuello de botella es la ausencia de cache KV, que hace crecer el coste con la longitud total del contexto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para contextos cortos.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo); vLLM, llama.cpp, Ollama y TGI no estan documentados para esta arquitectura custom y probablemente requieran portabilidad.
- Latencia y throughput: no disponibles; el autor advierte que el tiempo de generacion crece linealmente con la longitud del contexto por la falta de cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M (este) | ~185 M (≈100 M efectivos) | 2048 | MoA metrica + HyperFFN, sin cache KV | Apache-2.0 | Hugging Face, `transformers` |
| GPT-2 small | 124 M | 1024 | Transformer clasico | MIT | Amplia, ecosistema maduro |
| GPT-2 medium | 355 M | 1024 | Transformer clasico | MIT | Amplia |
| DistilGPT-2 | 82 M | 1024 | Transformer destilado | Apache-2.0 | Amplia |

No se dispone de benchmarks comparativos publicados para MoA-100M, por lo que la comparacion se limita a parametros, contexto y licencia. Frente a GPT-2 small, MoA-100M ofrece el doble de contexto (2048 frente a 1024) y una arquitectura experimental, pero carece de cache KV y de un entrenamiento a escala, por lo que no es un sustituto funcional en tareas de proposito general.

## Limitaciones y advertencias

- Sin cache KV: la generacion recomputa el contexto completo en cada paso, con coste lineal en la longitud total; inadecuado para cargas interactivas o contextos largos.
- Presupuesto de entrenamiento minimo (~500 k tokens): no es un modelo de proposito general y su calidad linguisticasera limitada.
- Sin alineamiento ni ajuste de seguridad: los outputs pueden ser sesgados, inexactos o inapropiados.
- Solo ingles declarado; sin capacidades multilingues documentadas.
- Riesgo alto de alucinacion por el escaso entrenamiento y la ausencia de RLHF/DPO.
- Arquitectura custom (`moa_metric`): no compatible con runtimes estandar como vLLM, llama.cpp, Ollama o TGI sin trabajo de portabilidad.
- Fuera de alcance: aplicaciones de alto riesgo (medico, legal, financiero) sin evaluacion adicional.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta validado para produccion; la licencia no implica idoneidad tecnica.
- Las regularizaciones opcionales (penalizacion TI) aparecen desactivadas en la configuracion de ejemplo, por lo que el comportamiento metrico real de las cabezas no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset de entrenamiento: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizador GPT-2: https://huggingface.co/gpt2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
