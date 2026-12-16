# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (MoAMetricLM-100M) es un modelo de lenguaje causal decoder-only de aproximadamente 185 millones de parametros (unos 100 millones efectivos gracias al uso de mezcla de mecanismos de atencion) desarrollado por el usuario reaperdoesntknow y publicado bajo licencia Apache-2.0. Su propuesta principal es sustituir la atencion clasica por producto escalar por una atencion basada en metricas geometricas (L2, coseno o Mahalanobis diagonal) combinada con cuatro tipos de cabezas por bloque transformer que un router decide usar token a token.

El modelo es un experimento de investigacion sobre atencion geometrica, sparsity estructurada y arquitecturas mixture-of-attentions, no un modelo de proposito general. Se entreno exclusivamente en CPU (Intel) en FP32 con un presupuesto de unos 500.000 tokens procedentes de dos datasets (nvidia/Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding), lo que da una perdida final de entrenamiento de aproximadamente 0,30. Su contexto maximo es de 2048 tokens y su tokenizador es el de GPT-2.

Es relevante ahora como referencia tecnica para quienes exploran alternativas a la atencion dot-product, mecanismos de enrutamiento por token o FFNs hibridas, y como ejemplo reproducible de arquitectura personalizada integrada en la libreria Transformers. No obstante, su volumen de entrenamiento es muy reducido y carece de KV-cache y de alineacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (`moa_metric`) con mezcla de cabezas de atencion y HyperFFN |
| Parametros totales | ~185 M (~100 M efectivos por la mezcla) |
| Parametros activos | No disponible (no es un MoE clasico; el router selecciona cabezas, no expertos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (entrenado y publicado en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors / PyTorch via Transformers (tamano del repo: 1,3 GB) |

## Arquitectura y entrenamiento

Cada bloque transformer de MoA sustituye la atencion dot-product por una mezcla de cuatro cabezas: LocalConvHead (convolucion 1D depthwise-separable para contexto de corto alcance), MetricMHAttention (atencion multi-cabeza con distancia L2, coseno o Mahalanobis diagonal y soft-min sobre distancias), MetricMQA (multi-query con K/V compartidas en el mismo espacio metrico) y ChannelMixHead (MLP por token que mezcla dimensiones de canal sin mezclar posiciones). Un router por token decide que cabeza o cabezas aplicar, con feature-gates estilo FiLM y bias-gates para escalado. La FFN es una HyperFFN con tres ramas paralelas (SwiGLU, convolucion separable y low-rank) combinadas por un branch router. Se usan LayerScale y DropPath opcional para estabilidad.

El entrenamiento se realizo en CPU con FP32, LR 5e-4 (AdamW), batch 4, secuencia <=512 y un total de unos 500.000 tokens (2 x ~256k) extraidos de nvidia/Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding. No se documenta RLHF, DPO ni ajuste por instrucciones. Como regularizacion opcional se describe una penalizacion de desigualdad triangular sobre triples muestreados y un mecanismo de ball pruning: cada cabeza aprende un origen y un radio, enmascarando las claves fuera de la bola para conseguir sparsity estructurada. La configuracion por defecto usa `metric: l2`, `alpha_init: 1.0`, `use_balls: true`, `radius_init: 3.0`, `dim: 768`, 12 capas, 8 cabezas y `ffn_hidden: 3072`.

## Capacidades

- Generacion de texto autoregresiva en ingles con vocabulario GPT-2 (50257 tokens).
- Razonamiento basico y resolucion de problemas matematicos simples, dado que uno de los datasets de entrenamiento es de matematica y razonamiento humano.
- Aprendizaje y reproduccion de patrones textuales del dominio de entrenamiento (contenido estructurado y matematicas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo thinking, vision, audio ni otras modalidades.
- Capacidad experimental: enrutamiento por token entre mecanismos de atencion y ramas de FFN, con sparsity por bolas metricas.

## Casos de uso

- Investigacion sobre atencion geometrica: el modelo sirve como banco de pruebas reproducible para comparar metricas (L2, coseno, Mahalanobis) y radios de bola frente a atencion dot-product clasica en tareas de modelado de lenguaje a pequena escala.
- Estudio de routers por token: permite analizar como un router decide entre LocalConvHead, MetricMHAttention, MetricMQA y ChannelMixHead, y como se distribuye la carga entre cabezas en funcion del contexto.
- Experimentos de HyperFFN: util para evaluar el impacto de combinar ramas SwiGLU, convolucional y low-rank con un branch router en modelos de ~100-200 M de parametros.
- Prototipado de sparsity estructurada: el mecanismo de ball pruning puede estudiarse como alternativa a tecnicas de pruning tradicionales en modelos pequenos.
- Docencia y divulgacion: por su tamano reducido y su entrenamiento en CPU, es adecuado para explicar en aula o tutorial como se implementa una arquitectura custom en Transformers con `model_type` propio.
- Generacion de texto de dominio restringido en ingles: puede usarse para completar fragmentos dentro de los dominios de sus datasets (matematicas y contenido estructurado), siempre con revision humana.
- Evaluacion de coste de inferencia sin KV-cache: util para medir empiricamente el impacto de recomputar el contexto completo en cada paso de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (aproximadamente 0,30 en train), que no es comparable directamente con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,7-0,8 GB solo para pesos (185 M x 4 bytes), mas activaciones y el coste de recomputar el contexto completo en cada paso por ausencia de KV-cache.
- En FP16/BF16: alrededor de 0,4 GB de pesos, si se convierte manualmente (no se distribuyen pesos cuantizados).
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM es suficiente (RTX 3050, RTX 3060, RTX 4060, RTX 4090). Tambien funciona en CPU, dado que se entreno en CPU.
- Cabe holgadamente en GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`) es la via documentada. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura custom (`moa_metric`), la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput: no disponibles. La model card advierte que, al no implementar KV-cache, el tiempo de generacion crece linealmente con la longitud total del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M | ~185 M (~100 M efectivos) | 2048 | Mixture of Attentions con atencion metrica y HyperFFN | Apache-2.0 | Hugging Face (Transformers) |
| GPT-2 small | 124 M | 1024 | Transformer clasico dot-product | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1024 | Transformer clasico dot-product | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Transformer destilado | Apache-2.0 | Hugging Face |

La comparativa se limita a modelos de tamano y categoria similares (LMs causales pequenos en ingles). MoA-100M se diferencia por su arquitectura experimental de mezcla de atenciones y su entrenamiento muy reducido (~500k tokens), frente a los cientos de miles de millones de tokens usados en GPT-2 o DistilGPT-2. No se dispone de benchmarks comparativos publicados para MoA-100M.

## Limitaciones y advertencias

- Sin KV-cache: la generacion recomputa el contexto completo en cada paso, por lo que la latencia crece linealmente con la longitud de la secuencia.
- Presupuesto de entrenamiento muy pequeno (~500.000 tokens): no es un modelo de proposito general y su calidad de generacion sera limitada fuera de los dominios de entrenamiento.
- Sin alineacion ni fine-tuning de seguridad: las salidas pueden ser sesgadas, inexactas o inapropiadas.
- Riesgo elevado de alucinacion por el bajo volumen de datos y la ausencia de RLHF/DPO.
- Solo ingles; no se documenta soporte multilingue.
- Contexto maximo de 2048 tokens; el entrenamiento se hizo con secuencias <=512, por lo que el rendimiento mas alla de 512 tokens no esta validado.
- Uso fuera de alcance: aplicaciones de alto riesgo (medico, legal, financiero) sin evaluacion adicional.
- Arquitectura custom (`moa_metric`): la integracion con motores de inferencia optimizados (vLLM, llama.cpp, TGI) no esta documentada y puede requerir codigo a medida.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni mantenimiento garantizado.
- El modelo esta pensado para investigacion sobre atencion geometrica y sparsity, no para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset nvidia/Nemotron-Math-HumanReasoning: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizador GPT-2: https://huggingface.co/gpt2
