# shardiolabs/Qwen4-35B-A3B-FP8

## Resumen

`shardiolabs/Qwen4-35B-A3B-FP8` es un reempaquetado de compatibilidad del modelo `Qwen/Qwen4-35B-A3B-FP8` de Qwen, publicado por el usuario shardiolabs. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son una copia byte a byte de los 33 shards `.safetensors` originales, sin ninguna modificacion. El objetivo es que el modelo cargue en versiones estandar de vLLM 0.35.0 y SGLang 1.0.0 sin necesidad de `trust_remote_code=True`.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 35B de parametros totales y 3B activos por token (segun la nomenclatura A3B del nombre), cuantizado en FP8. Los metadatos del Hub reportan 56.823.261.843 parametros en los pesos completos, aunque la ficha del autor no detalla la configuracion exacta de expertos ni la longitud de contexto.

Su relevancia es practica: permite desplegar un MoE de gran tamano en infraestructura de produccion con kernels FP8 nativos de vLLM y SGLang, evitando dependencias de codigo remoto y facilitando pipelines reproducibles y auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con subconfiguracion de texto y vision (`qwen4_exp_text`, `qwen4_exp_vision`) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | 3B (segun la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con modulos separados de texto y vision, segun los campos `text_config` y `vision_config` del `config.json`. El reempaquetado renombra `model_type` de `qwen4_moe` a `qwen4_exp`, `architectures` de `Qwen4MoeForConditionalGeneration` a `Qwen4ExpForConditionalGeneration`, y los `model_type` internos de texto y vision a `qwen4_exp_text` y `qwen4_exp_vision`, para coincidir con el registro nativo de modelos de vLLM 0.35.0 y SGLang 1.0.0.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion disponible. El unico cambio tecnico verificable respecto al modelo original es la promocion de los ficheros de tokenizer de `tokenizer-compat/` (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.jinja`) a la raiz del repositorio, eliminando los ficheros `.py` personalizados para evitar ejecucion de codigo remoto.

## Capacidades

- Generacion de texto y razonamiento, por tratarse de un modelo de lenguaje de gran escala con arquitectura MoE.
- Procesamiento multimodal: el `config.json` incluye un `vision_config`, lo que indica soporte de entrada de imagenes.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking mode): no confirmado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue en produccion con vLLM 0.35.0: el repo esta disenado para cargar directamente con `trust_remote_code=False`, lo que simplifica la integracion en entornos donde no se permite ejecucion de codigo remoto y facilita auditorias de seguridad.
- Servicio de inferencia con SGLang 1.0.0: la compatibilidad nativa con SGLang permite aprovechar su scheduler y sus optimizaciones de batching para servir el modelo en escenarios de alta concurrencia.
- Pipelines reproducibles con revision fijada: el autor indica que el repackaging esta anclado a la revision `96ea0a8503cae69ab63ba4710bce595e50d2998e` del modelo original, lo que permite fijar una version concreta en despliegues y evitar cambios inesperados.
- Evaluacion comparativa de modelos MoE en FP8: al ser byte-identico al original, sirve como referencia para medir el rendimiento de la cuantizacion FP8 en tareas de generacion de texto y vision sin introducir variaciones por pesos distintos.
- Procesamiento de documentos con imagenes: el subconfiguracion de vision permite escenarios de extraccion de informacion de capturas, graficos o documentos escaneados, aunque la model card no detalla las capacidades exactas de vision.
- Integracion en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, lo que lo hace apto para productos derivados sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se necesita al menos una GPU con 80 GB de memoria (A100 80GB, H100 80GB) para cargar los pesos completos sin cuantizacion adicional.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para despliegue en una sola GPU; configuraciones multi-GPU para escenarios de mayor throughput.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en FP8 sin cuantizacion adicional a formatos de menor precision (por ejemplo, 4 bits), que no estan publicados en este repo.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 con soporte nativo; llama.cpp, Ollama y TGI no estan confirmados para este formato FP8.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shardiolabs/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Hugging Face, 53 descargas |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otros MoE de ~35B en FP8 | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado es el modelo base `Qwen/Qwen4-35B-A3B-FP8`, del que este repo es una copia byte-identica con cambios solo en `config.json` y tokenizer. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una copia del modelo base, hereda los sesgos del mismo, que no se documentan en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveat importante: el repo depende de las versiones concretas vLLM 0.35.0 y SGLang 1.0.0; versiones distintas pueden no reconocer los `model_type` renombrados (`qwen4_exp`, `qwen4_exp_text`, `qwen4_exp_vision`).
- El nombre del modelo indica 35B de parametros, pero los metadatos del Hub reportan 56,8B; esta discrepancia no se explica en la model card y debe verificarse antes de dimensionar infraestructura.
- El modelo esta cuantizado en FP8; no se publican variantes GGUF ni de menor precision en este repo, lo que limita su uso en hardware consumer.
- El repo tiene 53 descargas y 0 likes, lo que indica una adopcion muy baja y ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shardiolabs/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revision fijada del modelo base: `96ea0a8503cae69ab63ba4710bce595e50d2998e`
