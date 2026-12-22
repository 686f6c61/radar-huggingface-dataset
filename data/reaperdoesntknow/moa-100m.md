# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (MoAMetricLM-100M) es un modelo de lenguaje causal decoder-only de aproximadamente 185 millones de parametros (unos 100 millones efectivos gracias al enrutado por mezcla) desarrollado por el usuario reaperdoesntknow. Su propuesta principal es sustituir la atencion dot-product clasica por una mezcla de cuatro mecanismos de atencion por bloque (convolucion local, atencion metrica multi-cabeza, MQA metrica y mezcla de canales), seleccionados token a token mediante un router con compuertas FiLM.

El modelo emplea un tokenizador GPT-2 con vocabulario de 50.257 tokens, una dimension oculta de 768, 12 capas y una longitud de contexto de 2.048 tokens. Fue entrenado exclusivamente en CPU (Intel) en FP32 sobre unos 500.000 tokens procedentes de los datasets nvidia/Nemotron-Math-HumanReasoning y WeMake/Intelligent-Content-Understanding, con una perdida final de entrenamiento de aproximadamente 0,30.

Es relevante ahora como pieza de investigacion sobre atencion geometrica y esparsidad estructurada, no como modelo de proposito general: su presupuesto de entrenamiento es muy reducido y carece de alineacion o ajuste de seguridad. La licencia Apache-2.0 facilita su reutilizacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (custom, decoder-only, mezcla de atenciones) |
| Parametros totales | ~185 M (≈ 100 M efectivos) |
| Parametros activos | no disponible (no es MoE clasico; el router selecciona cabezas por token) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (entrenado en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch via transformers (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El bloque Transformer de MoA combina cuatro cabezas por capa: LocalConvHead (convolucion 1-D depthwise-separable para contexto de corto alcance), MetricMHAttention (atencion multi-cabeza con distancias L2, coseno o Mahalanobis diagonal, con la forma attn_h(i,j) proporcional a exp(-alpha_h * ||q_i - k_j||^2)), MetricMQA (multi-query con K/V compartidas en el mismo espacio metrico) y ChannelMixHead (MLP por token que mezcla dimensiones de canal sin mezclar posiciones). Un router por token decide que cabeza(s) usar y aplica feature-gates estilo FiLM y sesgos de router. La FFN es una HyperFFN con tres ramas paralelas (SwiGLU, convolucion separable y low-rank) combinadas por un branch router, con LayerScale y DropPath opcionales.

Como regularizacion opcional se documentan una penalizacion de desigualdad triangular sobre triples muestreados (para forzar comportamiento de metrica real) y ball pruning: cada cabeza aprende un origen y un radio, enmascarando las claves fuera de la bola para lograr esparsidad estructurada. La configuracion de ejemplo incluye dim=768, 12 capas, 8 cabezas de atencion, 8 cabezas de consulta MQA, hidden de FFN y mixer de 3072, metrica L2, alpha inicial 1,0 aprendible, radios iniciales de 3,0 aprendibles, router_hidden=128 y dropout de router 0,1.

El entrenamiento se realizo solo en CPU, con AdamW, LR 5e-4, batch de 4, secuencias de hasta 512 tokens y un total de 500.000 tokens (dos pasadas de aproximadamente 256.000 tokens). No se documenta RLHF, DPO ni ninguna fase de alineacion.

## Capacidades

- Generacion de texto causal en ingles (decoder-only).
- Razonamiento y matematicas basicas derivadas de los datasets de entrenamiento (Nemotron-Math-HumanReasoning), limitadas por el escaso presupuesto de tokens.
- Atencion geometrica experimental con seleccion de mecanismo por token mediante router.
- Ball pruning con esparsidad estructurada aprendida por cabeza.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre atencion metrica: permite experimentar con distancias L2, coseno y Mahalanobis diagonal en un modelo pequeno y entrenable en CPU, comparando su comportamiento frente a atencion dot-product.
- Estudio de enrutado por token: el router y las feature-gates FiLM se pueden analizar para entender que mecanismo elige el modelo en cada posicion y como afecta a la perplejidad.
- Experimentos de esparsidad estructurada: el ball pruning con origen y radio aprendibles sirve para medir el impacto de enmascarar claves fuera de una bola en calidad y coste computacional.
- Prototipado de penalizacion de desigualdad triangular: util para validar si forzar propiedades de metrica real mejora la estabilidad o la interpretabilidad de la atencion.
- Base para ablaciones de HyperFFN: las tres ramas (SwiGLU, convolucion y low-rank) permiten estudiar el efecto de cada componente con un coste de entrenamiento bajo.
- Docencia y divulgacion: al ser un modelo de ~185 M en FP32 y entrenado en CPU, sirve como ejemplo reproducible de arquitectura custom integrada en transformers.
- Evaluacion de cuellos de botella de inferencia: la ausencia de KV-cache permite medir empiricamente el coste de recomputar el contexto completo en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida final de entrenamiento, aproximadamente 0,30 sobre los 500.000 tokens de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,75 GB solo para pesos (~185 M parametros), mas activaciones y contexto; en FP16/BF16 bajaría a unos 0,4 GB, aunque no se documentan pesos en esos formatos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090 o superiores. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (AutoModelForCausalLM) es la via documentada. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la arquitectura custom `moa_metric` probablemente requiera codigo remoto o confianza en el repositorio.
- Latencia y throughput: no disponible. La model card advierte de que, al no haber KV-cache implementada, el tiempo de generacion crece linealmente con la longitud total del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoA-100M | ~185 M (~100 M efectivos) | 2048 | Apache-2.0 | Hugging Face (transformers) | Arquitectura experimental de mezcla de atenciones, sin KV-cache |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face (transformers) | Referencia clasica de atencion dot-product, ampliamente soportado |
| GPT-2 medium | 355 M | 1024 | MIT | Hugging Face (transformers) | Mayor escala, mismo tokenizador GPT-2 |
| Pythia-160M | 160 M | 2048 | Apache-2.0 | Hugging Face (transformers) | Entrenado sobre The Pile con datos y checkpoints publicos |

No se dispone de datos de benchmarks del modelo que permitan comparar rendimiento numerico con estas alternativas.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (500.000 tokens): no es un modelo de proposito general y su calidad de generacion sera baja fuera de los dominios de entrenamiento.
- Sin KV-cache: la generacion recomputa todo el contexto en cada paso, con coste lineal en la longitud total.
- Sin alineacion ni ajuste de seguridad: las salidas pueden ser sesgadas o inexactas.
- Riesgo alto de alucinacion por el escaso entrenamiento y la ausencia de datos de refuerzo.
- Solo ingles; sin capacidades multilingues documentadas.
- Arquitectura custom (`moa_metric`): requiere `trust_remote_code` o codigo propio para cargar el modelo, con el riesgo de seguridad asociado.
- Uso fuera de alcance: aplicaciones de alto riesgo (medico, legal) sin evaluacion adicional.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental del modelo desaconseja produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset nvidia/Nemotron-Math-HumanReasoning: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset WeMake/Intelligent-Content-Understanding: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
