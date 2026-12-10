# reaperdoesntknow/MoA-100M

## Resumen

MoA-100M (publicado en Hugging Face como `reaperdoesntknow/MoA-100M`, con arquitectura interna `moa_metric`) es un modelo de lenguaje causal decoder-only de aproximadamente 185 millones de parametros totales, desarrollado por el usuario independiente `reaperdoesntknow`. Su interes no reside en el rendimiento sino en la propuesta arquitectonica: sustituye la atencion por producto escalar clasica por un esquema de "mixture of attentions" en el que cuatro cabezas heterogeneas (convolucion local, atencion metrica multicabeza, atencion metrica multiquery y mezcla de canales) compiten por token mediante un router aprendido.

El modelo se entrena exclusivamente en CPU en FP32, con un presupuesto de unos 500 000 tokens procedentes de dos datasets publicos (`nvidia/Nemotron-Math-HumanReasoning` y `WeMake/Intelligent-Content-Understanding`), una longitud de contexto de 2048 tokens y tokenizador GPT-2. La perdida final de entrenamiento reportada es de aproximadamente 0,30, un valor que debe interpretarse con cautela dado el reducido volumen de datos y la ausencia de validacion externa.

Es relevante ahora como banco de pruebas reproducible para investigacion en atencion geometrica, esparsidad estructurada y enrutamiento por token. No es un modelo de proposito general: el propio autor lo enmarca como herramienta de investigacion y advierte de que no ha recibido alineamiento ni ajuste de seguridad. La licencia Apache-2.0 facilita su reutilizacion y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moa_metric` (transformer decoder-only con mixture of attentions y HyperFFN) |
| Parametros totales | ~185 M (≈100 M efectivos segun el autor, por el enrutamiento disperso) |
| Parametros activos | no disponible (no es MoE clasico; el router selecciona cabezas por token) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en el formato por defecto de Transformers; el autor no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch via `transformers` (tamano del repo: 1,3 GB) |

Parametros de configuracion adicionales: `dim` 768, 12 capas, 8 cabezas de atencion, 8 cabezas Q en MQA, `ffn_hidden` 3072, `mixer_hidden` 3072, `vocab_size` 50257 (GPT-2), metrica L2 por defecto (`l2`, alternativas `cosine` y `maha_diag`), `router_hidden` 128, `router_dropout` 0,1, `attn_drop` 0,1, `proj_drop` 0,1.

## Arquitectura y entrenamiento

Cada bloque Transformer combina cuatro cabezas que procesan la misma secuencia y cuya salida se mezcla mediante un router por token: una `LocalConvHead` (convolucion 1D depthwise-separable para contexto de corto alcance), una `MetricMHAttention` que sustituye el producto escalar por una afinidad basada en distancia (L2, coseno o Mahalanobis diagonal) con la forma `attn(i,j) ∝ exp(-α_h ||q_i - k_j||²)`, una `MetricMQA` con claves y valores compartidos en el mismo espacio metrico y una `ChannelMixHead` que mezcla dimensiones de canal sin mezclar posiciones. El router aplica compuertas tipo FiLM y sesgos por cabeza para escalar arriba o abajo la contribucion de cada una.

La FFN es una `HyperFFN` con tres ramas paralelas (MLP SwiGLU, convolucion separable y proyeccion de bajo rango) combinadas por un router de rama. El entrenamiento incorpora LayerScale y DropPath opcional para estabilidad, y ofrece dos regularizadores opcionales no activados por defecto en la configuracion publicada: una penalizacion de desigualdad triangular sobre tripletas muestreadas (para forzar comportamiento metrico real) y "ball pruning", en la que cada cabeza aprende un origen y un radio y enmascara las claves fuera de la bola, generando esparsidad estructurada.

El entrenamiento se realizo en CPU (Intel) en FP32, con AdamW, LR 5e-4, batch 4, secuencias de hasta 512 tokens y un total de 500 000 tokens (2 x ≈256 k por dataset). No se documenta RLHF, DPO ni ninguna fase de alineamiento. Tampoco se implementa cache KV: la generacion recalcula el contexto completo en cada paso, por lo que el coste crece linealmente con la longitud total.

## Capacidades

- Generacion de texto causal en ingles con tokenizador GPT-2.
- Razonamiento basico y continuacion de texto sobre dominios matematicos y de comprension de contenido, dado el origen de los datos de entrenamiento.
- Enrutamiento adaptativo por token entre mecanismos de atencion (capacidad arquitectonica, no una habilidad de usuario final).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Control de determinismo en generacion via `do_sample=False`; muestreo con temperatura si se activa.

## Casos de uso

- Investigacion en atencion geometrica: permite comparar empíricamente atencion por distancia L2, coseno y Mahalanobis diagonal frente a producto escalar en un modelo pequeno y reproducible en CPU.
- Estudio de enrutamiento por token: el router y los sesgos por cabeza son inspeccionables, lo que facilita analizar que mecanismo se activa en cada posicion y como evoluciona durante el entrenamiento.
- Experimentos de esparsidad estructurada: la funcionalidad de ball pruning permite medir el impacto del enmascarado por radio en calidad y coste computacional.
- Reproduccion de bajo coste: al entrenarse en CPU con 500 k tokens, sirve como base para replicar el pipeline completo en hardware modesto y validar variantes arquitectonicas.
- Docencia y formacion: ejemplo didactico de transformer no estandar con router, HyperFFN y regularizadores opcionales, adecuado para cursos de arquitecturas de modelos.
- Pruebas de integracion con `transformers`: al cargarse con `AutoModelForCausalLM`, permite validar pipelines propios de generacion, tokenizacion y evaluacion sin depender de modelos grandes.
- Baseline para ablaciones: punto de partida para comparar cambios en el numero de cabezas, la metrica o el tamano del router manteniendo el resto constante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida final de entrenamiento (≈0,30), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~185 M parametros; en FP32 ocupa aproximadamente 0,75 GB y en FP16/BF16 unos 0,4 GB, mas activaciones y cache de atencion (no hay cache KV implementada, lo que reduce memoria pero aumenta tiempo).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB o superior deja margen amplio. Tambien es viable en CPU, dado que el autor entreno en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien en iGPU y CPU.
- Opciones de despliegue: `transformers` con PyTorch es la via documentada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama no estan disponibles sin conversion manual.
- Latencia y throughput estimados: no disponible. La ausencia de cache KV implica que el tiempo de generacion crece linealmente con la longitud total del contexto, lo que penaliza conversaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoA-100M | ~185 M | 2048 | Mixture of attentions con router metrico | Apache-2.0 | Hugging Face, `transformers` |
| GPT-2 small | 124 M | 1024 | Transformer decoder-only clasico | MIT | Hugging Face, amplio ecosistema |
| TinyLlama-1.1B | 1,1 B | 2048 | Transformer decoder-only | Apache-2.0 | Hugging Face, GGUF, vLLM |
| SmolLM-135M | 135 M | 2048 | Transformer decoder-only | Apache-2.0 | Hugging Face, GGUF, llama.cpp |

La comparacion es estructural, no de rendimiento: no hay benchmarks publicados de MoA-100M que permitan situarlo frente a GPT-2 small o SmolLM-135M. La diferencia clave es la arquitectura experimental y la ausencia de ecosistema de cuantizacion y despliegue.

## Limitaciones y advertencias

- Sin alineamiento ni ajuste de seguridad: el autor advierte explicitamente de que las salidas pueden ser sesgadas o inexactas.
- Riesgo elevado de alucinacion: el presupuesto de entrenamiento (500 k tokens) es muy reducido y el modelo no es de proposito general.
- Sin cache KV: la generacion recalcula el contexto completo en cada paso, con coste lineal en la longitud total; inadecuado para cargas interactivas de contexto largo.
- Solo ingles: no se documenta soporte multilingue.
- Contexto limitado a 2048 tokens y secuencias de entrenamiento de solo 512 tokens, lo que puede degradar el comportamiento mas alla de esa longitud.
- Fuera de alcance para aplicaciones de alto riesgo (medico, legal, financiero) sin evaluacion adicional.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- Ecosistema limitado: sin pesos GGUF ni integracion documentada con vLLM, TGI, llama.cpp u Ollama.
- El propio autor lo enmarca como herramienta de investigacion sobre atencion geometrica y esparsidad estructurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-100M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Math-HumanReasoning
- Dataset de entrenamiento: https://huggingface.co/datasets/WeMake/Intelligent-Content-Understanding
- Tokenizador GPT-2: https://huggingface.co/gpt2
- Documentacion de Transformers: https://huggingface.co/docs/transformers
