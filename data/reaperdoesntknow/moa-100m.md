# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (MoAMetricLM-100M) es un modelo de lenguaje causal decoder-only de aproximadamente 185 millones de parametros (≈100 M efectivos segun el autor) desarrollado por el usuario reaperdoesntknow. Su proposito no es competir como modelo de proposito general, sino servir como plataforma de investigacion sobre atencion geometrica: sustituye la atencion dot-product clasica por atencion basada en metricas (L2, coseno o Mahalanobis diagonal) y mezcla cuatro cabezas distintas por bloque mediante un router por token.

La arquitectura, denominada `moa_metric`, combina cabezas de convolucion local, atencion multi-cabeza metrica, atencion multi-query metrica y mezcla de canales, todo ello con un FFN de tipo HyperFFN de tres ramas. El entrenamiento se realizo exclusivamente en CPU con FP32 sobre unos 500 000 tokens procedentes de dos datasets de Hugging Face, lo que lo convierte en un modelo de escala experimental mas que en una herramienta de produccion.

Es relevante ahora porque explora lineas de investigacion activas como la atencion basada en distancia, la esparsidad estructurada mediante "ball pruning" y el enrutamiento condicional por token, con una licencia permisiva Apache-2.0 y codigo compatible con la libreria Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (Transformer decoder-only con mezcla de atenciones y router por token) |
| Parametros totales | ~185 M (≈100 M efectivos segun el autor) |
| Parametros activos | no disponible (no es un MoE clasico; el router selecciona cabezas por token) |
| Longitud de contexto | 2048 tokens (entrenado con secuencias ≤512) |
| Tipos de cuantizacion | no disponible (pesos en FP32; compatible con cuantizacion estandar de PyTorch/Transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch (libreria transformers) |
| Tokenizer | GPT-2 (`gpt2`), vocab_size 50257, pad_token = eos_token |
| Dimension del modelo | 768 |
| Numero de capas | 12 |
| Cabezas de atencion | 8 (MHA) + 8 (MQA) |
| FFN hidden | 3072 (HyperFFN: SwiGLU + conv separable + low-rank) |
| Metricas de atencion | L2, coseno, Mahalanobis diagonal |
| Tamano del repo | 1.3 GB |

## Arquitectura y entrenamiento

Cada bloque Transformer sustituye la atencion dot-product por cuatro cabezas paralelas: LocalConvHead (convolucion 1-D depthwise-separable para contexto de corto alcance), MetricMHAttention (atencion soft-min sobre distancias L2, coseno o Mahalanobis diagonal con formulacion `exp(-alpha_h * ||q_i - k_j||^2)`), MetricMQA (multi-query con K/V compartidas en el mismo espacio metrico) y ChannelMixHead (MLP por token sin mezcla posicional). Un router por token decide que cabezas activar y aplica feature-gates tipo FiLM y sesgos de router para escalado arriba/abajo. El FFN es un HyperFFN con tres ramas paralelas (SwiGLU MLP, convolucion separable y low-rank) combinadas por un branch router. Se aplican LayerScale y DropPath opcional para estabilidad.

El entrenamiento se realizo solo en CPU (Intel) en FP32, con AdamW, LR 5e-4, batch 4, secuencias de hasta 512 tokens y un presupuesto total de 500 000 tokens procedentes de `nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding` (≈256 k tokens cada uno). La perdida final de entrenamiento fue ≈0.30. Como regularizacion opcional el modelo soporta una penalizacion de desigualdad triangular sobre triples muestreados (para forzar comportamiento metrico real) y "ball pruning", donde cada cabeza aprende un origen y un radio que enmascara claves fuera de la bola, generando esparsidad estructurada. No se aplico RLHF, DPO ni fine-tuning de alineacion.

## Capacidades

- Generacion de texto causal en ingles (decoder-only).
- Razonamiento basico y matematicas a escala muy limitada, condicionado por el pequeno presupuesto de entrenamiento.
- Enrutamiento condicional por token entre cuatro mecanismos de atencion distintos.
- Esparsidad estructurada mediante ball pruning (claves fuera de la bola se enmascaran).
- Atencion geometrica configurable: L2, coseno o Mahalanobis diagonal con alpha aprendible.
- Compatible con la API estandar de Transformers (`AutoModelForCausalLM`, `generate`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue practicamente inexistente: solo ingles.

## Casos de uso

- Investigacion academica sobre atencion basada en metricas: el modelo sirve como banco de pruebas reproducible para comparar L2 frente a coseno o Mahalanobis diagonal en un Transformer pequeno y entrenable en CPU.
- Experimentos de esparsidad estructurada: permite validar tecnicas de ball pruning y medir el impacto del radio aprendido en la calidad de la generacion y en el coste computacional.
- Estudio de routing condicional: util para analizar como un router por token distribuye carga entre cabezas de atencion y ramas de FFN, y para disenar nuevas politicas de gating.
- Prototipado rapido de arquitecturas hibridas: al ser un modelo de ~185 M con configuracion JSON completamente expuesta, se puede modificar `metric`, `use_balls`, `router_hidden` o `ffn_hidden` para iterar sobre variantes sin reescribir el codigo.
- Docencia y formacion en arquitecturas Transformer: su tamano reducido y su entrenamiento en CPU lo hacen adecuado para demostrar conceptos de atencion, routing y regularizacion en cursos o talleres.
- Generacion de texto muy acotada en ingles para tareas de baja exigencia (completar frases cortas, generar descripciones breves) siempre que se asuma la falta de alineacion y la ausencia de KV-cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida final de entrenamiento (≈0.30) sobre el conjunto de entrenamiento, que no es comparable con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 740 MB solo de pesos (185 M × 4 bytes), mas activaciones y contexto; en la practica, menos de 2 GB para secuencias de 2048 tokens.
- VRAM estimada en FP16/BF16: aproximadamente 370 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con ≥2 GB de VRAM.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), PyTorch nativo. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; la ausencia de KV-cache y la arquitectura custom (`moa_metric`) complican su integracion en servidores de inferencia estandar.
- Latencia y throughput: no disponibles. El autor advierte que, al no implementar KV-cache, la generacion recalcula el contexto completo en cada paso, por lo que el tiempo crece linealmente con la longitud total del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M | ~185 M (≈100 M efectivos) | 2048 | Mezcla de atenciones con router por token | Apache-2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | Transformer decoder-only clasico | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | Transformer decoder-only clasico | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Destilacion de GPT-2 | Apache-2.0 | Hugging Face |

La comparativa es puramente estructural: MoA-100M no esta pensado para competir en calidad de generacion con GPT-2 o DistilGPT-2, sino para explorar un mecanismo de atencion distinto. Su ventaja diferencial es la exposicion de metricas de atencion y routing configurables; su desventaja es el presupuesto de entrenamiento extremadamente reducido (500 k tokens frente a los cientos de miles de millones de GPT-2).

## Limitaciones y advertencias

- Sin alineacion ni fine-tuning de seguridad: las salidas pueden ser sesgadas, inexactas o inapropiadas.
- Presupuesto de entrenamiento muy bajo (500 k tokens): no es un modelo de proposito general y su calidad de generacion es limitada.
- Sin KV-cache: la generacion es lenta y el coste crece linealmente con el contexto.
- Entrenado unicamente en ingles; no hay soporte multilingue.
- Contexto maximo de 2048 tokens, pero entrenado con secuencias de hasta 512, por lo que el rendimiento mas alla de 512 tokens no esta validado.
- Arquitectura custom (`moa_metric`): requiere `trust_remote_code` o versiones especificas de Transformers, y no es compatible con motores de inferencia estandar.
- Uso fuera de alcance: aplicaciones de alto riesgo (medico, legal, financiero) sin evaluacion adicional.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo no esta disenado ni validado para produccion.
- El tokenizer GPT-2 requiere configurar `pad_token = eos_token` manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset de entrenamiento 1: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset de entrenamiento 2: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizer GPT-2: https://huggingface.co/gpt2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
