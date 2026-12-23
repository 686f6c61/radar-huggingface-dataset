# open-sci/sft__ot30k_open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-longsft_16k-SFT-Tulu3

## Resumen

`sft__ot30k_open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-longsft_16k-SFT-Tulu3` es un checkpoint de ajuste supervisado (SFT) publicado por la organizacion `open-sci` en Hugging Face. El nombre del repositorio y los metadatos de entrenamiento indican que parte de una base de aproximadamente 1.700 millones de parametros (1.714.377.728 pesos completos segun los metadatos del Hub) y que fue entrenado con `llama-factory` en modo `full` (ajuste completo de pesos, no LoRA), sobre un dataset de `open-thoughts` con 30.000 muestras y un regimen de contexto largo (`longsft_16k`, `300B` de tokens de referencia en el nombre).

El modelo se publica con la etiqueta de pipeline `feature-extraction`, lo que resulta llamativo para un checkpoint SFT orientado a generacion; conviene tratarlo con cautela hasta que el autor documente su uso previsto. La model card es la plantilla autogenerada por el `Trainer` de Hugging Face y no contiene descripcion funcional, datos de evaluacion ni guia de uso. Se trata, por tanto, de un artefacto de investigacion reproducible mas que de un modelo listo para produccion.

Su relevancia actual es limitada pero real: forma parte de una familia de experimentos de `open-sci` sobre ajuste supervisado a escala con datos de razonamiento (`open-thoughts`), y su interes principal es metodologico (hiperparametros, configuracion de entrenamiento distribuido y trazabilidad del dataset) mas que de rendimiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun el nombre del checkpoint y el ecosistema `llama-factory`); detalles exactos no disponibles |
| Parametros totales | 1.714.377.728 (aprox. 1,7 B) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible de forma explicita; el nombre del checkpoint sugiere entrenamiento SFT con secuencias de 16k tokens (`longsft_16k`) |
| Tipos de cuantizacion | No disponible (solo pesos `safetensors` en el repo; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | `other` (licencia personalizada no detallada en la model card) |
| Formato de pesos | `safetensors` (repo de 3,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura mas alla de lo que se deduce del ecosistema de entrenamiento: `transformers` 4.57.3, `llama-factory` con ajuste `full`, y un tamaño de 1,7 B de parametros compatible con un transformer decoder-only de la familia Llama. El checkpoint incluye `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` y que puede haber modificaciones respecto a una implementacion estandar.

El entrenamiento se realizo "from scratch" segun la model card sobre el dataset `open-thoughts_open_thoughts3-1.2_m_30000_samples` (30.000 muestras de `open-thoughts`), con los siguientes hiperparametros declarados: `learning_rate` 4e-5, `train_batch_size` 1, `eval_batch_size` 8, `gradient_accumulation_steps` 4, batch total 128, 32 dispositivos en modo multi-GPU, semilla 42, optimizador `ADAMW_TORCH_FUSED` (betas 0,9 y 0,999, epsilon 1e-8), scheduler coseno con `warmup_ratio` 0,1 y 5 epocas. No se documenta el numero total de tokens efectivos, la composicion del dataset, ni si hubo etapas de RLHF, DPO o preferencias. Tampoco se describe ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto autoregresiva (inferida por la arquitectura; no confirmada en la model card).
- Razonamiento y cadenas de pensamiento: el entrenamiento sobre `open-thoughts` sugiere ajuste sobre trazas de razonamiento, aunque el autor no lo documenta.
- Extraccion de caracteristicas: es la etiqueta de pipeline declarada en el Hub (`feature-extraction`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste supervisado de modelos pequenos: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de SFT con datos de razonamiento a 1,7 B de parametros, gracias a hiperparametros y versiones de framework documentados.
- Experimentos de contexto largo: el sufijo `longsft_16k` sugiere entrenamiento con ventanas de 16k tokens, util para validar tecnicas de extension de contexto en modelos pequenos antes de escalar a modelos mayores.
- Base para evaluacion comparativa de datasets: al estar entrenado sobre `open-thoughts` con 30.000 muestras, permite comparar contra checkpoints entrenados con otros datasets o configuraciones dentro de la misma familia `open-sci`.
- Generacion de caracteristicas para pipelines de recuperacion: la etiqueta `feature-extraction` permitiria, en principio, usar el modelo como extractor de representaciones, aunque no hay evaluacion publicada que lo respalde.
- Prototipado en entornos con recursos limitados: con 1,7 B de parametros y pesos `safetensors` de 3,4 GB, es viable ejecutarlo en una GPU de consumo para pruebas de generacion y ajuste ligero.
- Reproduccion de experimentos de entrenamiento distribuido: la configuracion de 32 dispositivos, batch total 128 y optimizador fusionado documenta un esquema replicable para laboratorios academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada (`sft__f679a5c592c8dffb__open-sci-re-87408630__sdpa-open-sci-steps`) con la lista `results` vacia, por lo que no hay metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en `fp16`/`bf16`: aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, en torno a 1 GB (requiere convertir los pesos, ya que no se publican versiones cuantizadas).
- GPU recomendadas: cualquier GPU con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para entrenamiento o secuencias de 16k, A100/H100 o GPUs con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en `fp16` para contexto corto; con cuantizacion, en tarjetas de 4 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por `custom_code`); `vLLM` y `TGI` no estan confirmados para este checkpoint; `llama.cpp`/`Ollama` requeririan conversion previa a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

No hay datos suficientes para una comparativa rigurosa, ya que el modelo no publica evaluaciones ni documenta su arquitectura exacta. Como referencia de categoria (modelos decoder-only de ~1,7 B con licencia permisiva y soporte en `transformers`), podrian considerarse alternativas como Qwen2.5-1.5B, SmolLM2-1.7B o Llama-3.2-1B, pero la comparacion de rendimiento no es posible sin benchmarks del checkpoint `open-sci`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| open-sci SFT 1.7B (este) | 1,71 B | No disponible (sugerido 16k en entrenamiento) | `other` | Hugging Face | No disponible |
| Qwen2.5-1.5B | 1,54 B | 32k | Apache 2.0 | Hugging Face | Si |
| SmolLM2-1.7B | 1,71 B | 8k | Apache 2.0 | Hugging Face | Si |
| Llama-3.2-1B | 1,24 B | 128k | Llama 3.2 Community | Hugging Face | Si |

## Limitaciones y advertencias

- Model card autogenerada y sin completar: no describe uso previsto, datos de entrenamiento ni limitaciones; cualquier despliegue se basa en suposiciones.
- Sin evaluaciones publicadas: no hay evidencia cuantitativa de calidad, razonamiento ni seguridad.
- Licencia `other` sin texto explicito en la model card: es imprescindible revisar los terminos del repositorio antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` por `custom_code`, lo que implica ejecutar codigo no auditado del autor.
- Etiqueta de pipeline `feature-extraction` en lugar de `text-generation`: puede indicar un uso previsto distinto al de un modelo conversacional o un error de configuracion.
- Riesgo de alucinacion: inherente a modelos de 1,7 B sin ajuste de preferencias documentado (no se menciona RLHF ni DPO).
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Contexto no confirmado: aunque el nombre sugiere 16k, no se documenta la ventana efectiva ni el metodo de extension.
- Sesgos: no hay analisis de sesgos ni de datos de entrenamiento; el dataset `open-thoughts` puede introducir sesgos propios de su composicion.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/open-sci/sft__ot30k_open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-longsft_16k-SFT-Tulu3
- Organizacion `open-sci` en Hugging Face: https://huggingface.co/open-sci
- Dataset `open-thoughts` (referenciado en la model card): https://huggingface.co/datasets/open-thoughts/OpenThoughts-1.2
- `llama-factory` (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- `transformers` (libreria): https://github.com/huggingface/transformers
- No se han encontrado papers, blogs ni demos adicionales especificos de este checkpoint en la busqueda web.
