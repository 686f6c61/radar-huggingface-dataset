# unamed12/reasoning-pdpo_sftcs1.9k__plus__mc-cl8192_cbase_lr5e-7_beta0.08_hf

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tuning) del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.777 millones de parametros derivado de la familia Qwen2. El autor, identificado en Hugging Face como unamed12, lo ha entrenado con LLaMA-Factory sobre un dataset de preferencias y respuestas ganadoras orientado a razonamiento, denominado dmmc_dapo_m5k_dapo_rest_dpo_reward_winners_sfts_r11p5b-t0.6_cl8192_base_total_le8192_rejected_base_1891, partiendo de un checkpoint intermedio de SFT propio.

El modelo mantiene la arquitectura del base (Qwen2 con decodificacion autoregresiva densa) y hereda su ventana de contexto y tokenizador, pero el proceso de entrenamiento introduce preferencias de tipo DPO/PD-DPO con ventana de contexto configurada a 8192 tokens. Es relevante porque representa un experimento reproducible de post-entrenamiento sobre un modelo de razonamiento pequeno y abierto, con hiperparametros explicitos (lr 5e-7, beta 0.08, 1 epoca, batch efectivo 16) que permite a otros investigadores replicar o comparar mejoras en tareas de razonamiento matematico y lógico en modelos de menos de 2B de parametros.

Al tratarse de un checkpoint recien creado (29 de diciembre de 2026), sin descargas ni validacion externa, debe considerarse un modelo experimental de investigacion mas que una opcion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen2 (deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en entrenamiento (ventana configurada en el nombre del experimento); contexto nativo del base: no disponible |
| Tipos de cuantizacion | no disponible en la model card; compatible con safetensors, por lo que puede cuantizarse a 8-bit y 4-bit con herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo, no LoRA, del checkpoint deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un Qwen2-1.5B destilado con datos de Razonamiento de DeepSeek-R1. La arquitectura es un transformer decoder-only denso con tokenizador Qwen, por lo que las mejoras respecto al base provienen del proceso de entrenamiento y no de cambios estructurales.

El entrenamiento se realizo con LLaMA-Factory en configuracion multi-GPU (2 dispositivos), con learning rate 5e-7, scheduler coseno con warmup del 10%, AdamW fused (betas 0.9 y 0.999, epsilon 1e-8), batch efectivo de 16 (batch 1 x grad accumulation 8 x 2 GPUs), una unica epoca y semilla 42. El dataset procede de un experimento de preferencias DPO (nombre del repositorio sugiere PD-DPO con beta 0.08) filtrado a respuestas ganadoras ("reward_winners") con restricciones de longitud de contexto de hasta 8192 tokens. La model card no documenta numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas adicionales de RLHF.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base (Qwen2 con datos de destilacion de razonamiento).
- Razonamiento paso a paso y cadenas de razonamiento, heredadas del modelo destilado de DeepSeek-R1 y reforzadas con los datos de preferencia de este ajuste. La model card no detalla el formato de las etiquetas think.
- Resolucion de problemas matematicos sencillos y logica de varios pasos, orientados por el dataset de preferencias de tipo DPO.
- Generacion de codigo basica, derivada de las capacidades del modelo Qwen2 subyacente.
- Conversacion de un solo turno o multi-turno corto (pipeline text-generation, caracteristica conversational).
- No hay soporte documentado de tool calling, function calling, agentes, vision, audio ni multimodalidad.
- No hay informacion publicada sobre capacidades multilingues especificas.

## Casos de uso

- Investigacion en post-entrenamiento: sirve como referencia reproducible para comparar tecnicas de DPO/PD-DPO aplicadas a modelos de razonamiento de ~1.8B con hiperparametros conocidos (lr 5e-7, beta 0.08, contexto 8192).
- Generacion de cadenas de razonamiento en problemas matematicos de nivel escolar: el ajuste sobre respuestas ganadoras de razonamiento favorece explicaciones paso a paso en tareas acotadas.
- Experimentos de destilacion comparada: puede compararse contra DeepSeek-R1-Distill-Qwen-1.5B para medir el efecto de las preferencias DPO sobre el rendimiento en tareas de razonamiento.
- Prototipos de asistente conversacional de bajo coste en una unica GPU: con 1.8B de parametros cabe en consumer GPUs y permite iterar rapidamente en entornos de investigacion.
- Generacion de codigo asistida para scripts y funciones pequenas: util como baseline de evaluacion de tecnicas de mejora sobre Qwen2-1.5B en benchmarks propios.
- Estudio de alucinacion y calidad de respuestas en modelos pequenos de razonamiento: al estar entrenado con preferencias filtradas por recompensa, permite analizar si disminuye la verbosidad o sesgos del base.
- Uso como punto de partida para nuevos ajustes: al ser un full fine-tuning con pesos safetensors, puede servir de base para LoRA posteriores o para tecnicas de cuantizacion a 8/4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un model-index vacio (`"results": []`), sin evaluaciones en MMLU, HumanEval, GSM8K u otros.

| Benchmark | Resultado | Disponibilidad |
|---|---|---|
| MMLU | no disponible | no reportado |
| HumanEval | no disponible | no reportado |
| GSM8K | no disponible | no reportado |

Se recomienda realizar evaluacion propia antes de cualquier uso intensivo, ya que no hay datos publicados que permitan recomendar el modelo por encima del base DeepSeek-R1-Distill-Qwen-1.5B.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 3,6 GB para pesos mas overhead de activaciones, KV-cache y frameworks (el repo pesa ~3,6 GB en safetensors).
- Cuantizacion a 4-bit o 8-bit via bitsandbytes o llama.cpp reduce el consumo a ~1 GB (4-bit) y ~2 GB (8-bit), permitiendo inferencia en GPUs consumer con 8 GB o incluso menos.
- GPUs recomendadas para servicio rapido: A100, H100 o L40S; para desarrollo y pruebas, RTX 4090, RTX 4080, RTX 3090 o GPUs Apple Silicon via llama.cpp.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas en bf16, y en 4GB o mas con cuantizacion 4-bit.
- Opciones de despliegue declaradas o compatibles: transformers, text-generation-inference (TGI, etiqueta text-generation-inference), endpoints-compatible en Hugging Face Inference Endpoints; tambien compatible con vLLM, llama.cpp/Ollama si se converte a GGUF.
- Latencia y throughput estimados: no disponible. En un 1.5B denso con contexto de 8k en A100/Uno tambien caben multiples replicas en H100 o A10G.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unamed12/reasoning-pdpo... (este modelo) | 1,78B | 8k en entrenamiento | other | Hugging Face (0 descargas) | Full fine-tuning experimental sin benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | no disponible (depende del base Qwen2) | MIT (Qwen2) | Amplia | Base de referencia, con benchmarks publicados por DeepSeek |
| Qwen/Qwen2-1.5B | 1,5B (aprox.) | 32k (contexto nativo Qwen2) | Apache 2.0 (qwen) | Amplia | Modelo base sin destilacion de razonamiento |
| Qwen2.5-1.5B | 1,5B (aprox.) | 32k | Apache 2.0+ | Amplia | Alternativa contemporanea con mejor cobertura multilingue |

Las cifras de contexto para DeepSeek-R1-Distill-Qwen-1.5B y Qwen2/2.5 variaron segun la fuente; se indican como contexto nativo del base Qwen2. En cualquier caso, el modelo aqui presentado no documenta su ventana maxima de inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no hay analisis de sesgos en la model card; el modelo hereda los sesgos del base DeepSeek-R1-Distill-Qwen-1.5B y los del dataset de preferencias no documentado.
- Riesgo de alucinacion: los modelos pequenos de razonamiento de ~1.5B tienden a producir cadenas de razonamiento plausibles pero incorrectas; no hay evaluacion publicada que cuantifique este riesgo.
- Contexto: el nombre del experimento sugiere un contexto de 8192 tokens, pero la ventana de inferencia real no esta documentada; comportamientos fuera de ese rango no estan validados.
- Idiomas: la model card no especifica si se conserva el multilingueje de Qwen2 o si el ajuste lo degrada; asumir uso en ingles o castellano sin pruebas.
- Licencia: "other" sin texto explicito en la card, heredada del modelo base. Verificar los terminos de DeepSeek y Qwen2 antes de uso comercial; este checkpoint no debe tratarse como automaticamente permisivo.
- Estado experimental: 0 descargas, 0 likes, creado el 29/12/2026, sin benchmark ni evaluacion; no recomendado para produccion sin validacion interna.
- Formato de razonamiento: no se documenta el formato esperado de las etiquetas think en la salida, por lo que el comportamiento en prompts conversacionales puede ser inconsistente.
- Entrenamiento en un unico epoch con batch efectivo 16 y lr muy bajo; el ajuste es ligero y las mejoras respecto al base probablemente sean pequenas, aunque no cuantificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.9k__plus__mc-cl8192_cbase_lr5e-7_beta0.08_hf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Pagina del paper DeepSeek-R1 (contexto del destilado): https://arxiv.org/abs/2501.12948 (no referenciado en la model card, enlace general del modelo base)
- LLaMA-Factory (framework de entrenamiento citado en los tags): https://github.com/hiyouga/LLaMA-Factory
- Checkpoint intermedio de SFT citado en la model card: ruta local /online1/ycsc_chenkh/chenkh_a100/jiangruili/LLaMA-Factory/saves/deepseek-r1-distill-qwen-1p5b/full/reasoning-sft_cbhint_cs1.3k+mc_bs16_lr5e-7 (no es una URL publica valida)
