# Xylolabs/GLM-5.4-NVFP4

## Resumen

GLM-5.4-NVFP4 es la versión cuantizada a NVFP4 (4 bits en punto flotante con formato de bloque, generada con NVIDIA Modelopt) del modelo multimodal GLM-5.4-BF16 de Z.ai, publicada por Xylolabs para su despliegue en vLLM. El modelo original es el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, un diseño con capas recurrentes en bucle que, según el autor, alcanza niveles de capacidad comparables a modelos de 2 a 3 billones de parámetros. La variante NVFP4 conserva el pipeline image-text-to-text y reduce el peso de descarga a 466,1 GB en safetensors.

Esta ficha cubre la conversión de Xylolabs, pensada para servidores con GPUs NVIDIA H200: la model card documenta un despliegue con tensor-parallel de 4 GPUs, 109,2 GiB de memoria por GPU y 142.662 tokens de contexto efectivos con `--max-model-len 131072`. La cuantización NVFP4 mantiene una divergencia KL de 0,0216 (respuestas A), 0,0211 (respuestas B), 0,0440 (WikiText-2) y 0,0378 (held-out) frente al modelo BF16, con un 96,3% de coincidencia top-1.

Es relevante ahora porque permite servir un modelo de razonamiento y multimodalidad de escala muy grande en un nodo de 4 H200, algo inviable en BF16, y porque la propia model card documenta la receta exacta de vLLM, incluido el uso de decodificación especulativa MTP para subir de 65 a 127-168 tokens por segundo en peticiones individuales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (bucle recurrente) con mezcla de expertos (MoE), multimodal image-text-to-text; librería `glm_loop` |
| Parámetros totales | No disponible (el recuento de parámetros sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens configurados; 142.662 tokens de margen real con 4 H200 a 109,2 GiB por GPU |
| Tipos de cuantización | NVFP4 (4 bits, block floating point, generada con Modelopt); etiqueta adicional "8-bit" en los tags de Hugging Face; el modelo base está en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | `glm-5.4` (licencia "other", personalizada; ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors, cuantizados en NVFP4; requiere vLLM |
| Tamaño del repositorio | 466,2 GB (descarga indicada: 466,1 GB) |
| Desarrollador de la cuantización | Xylolabs |
| Desarrollador del modelo base | Z.ai (zai-org) |
| Fecha de creación / actualización | 2026-12-24 / 2026-12-28 |

## Arquitectura y entrenamiento

GLM-5.4 es el primer modelo insignia de Z.ai basado en la arquitectura Loop Transformer, en la que un bloque de capas se reutiliza de forma recurrente (looped) antes de producir la salida final. Combina esa recurrencia con un diseño de mezcla de expertos y con capacidades multimodales de entrada de imagen y texto. El repositorio declara la arquitectura como `glm_loop` y el pipeline como `image-text-to-text`; la model card del modelo base remite al informe técnico (arXiv:2602.15763, "GLM-5: from Vibe Coding to Agentic Engineering") para los detalles de diseño y entrenamiento.

La versión publicada aquí es una cuantización NVFP4 de los pesos BF16 de `zai-org/GLM-5.4-BF16`, producida con NVIDIA Modelopt. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Sí está documentado el mecanismo de decodificación especulativa MTP (multi-token prediction), activable con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, que en un solo H200 cuadruplica el throughput de una petición individual (de 65 a 127-168 tokens/s) a costa de reducir el contexto máximo a 65.536 tokens. También se documenta un modo de razonamiento abreviado mediante `"chat_template_kwargs": {"reasoning_effort": "low"}`, lo que indica que el modelo usa etiquetas think para el razonamiento.

## Capacidades

- Generación de texto conversacional y multimodal: acepta imágenes y texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento explícito (etiquetas think) y control de esfuerzo de razonamiento (`reasoning_effort`).
- Generación y razonamiento de código: el modelo base se presenta como el punto de partida de "Generalized Coding" de Z.ai.
- Tool calling y function calling nativo, con parsers dedicados en vLLM (`--tool-call-parser glm47`, `--enable-auto-tool-choice`).
- Flujos agénticos multi-paso (el informe técnico se titula "from Vibe Coding to Agentic Engineering").
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa con capas MTP para acelerar la inferencia.
- Servido con API compatible con OpenAI mediante vLLM.

## Casos de uso

- Asistente de programación agéntico: el modelo puede ejecutar bucles de razonamiento con tool calling sobre herramientas de edición de código y terminal, con 131.072 tokens de contexto para mantener ficheros y trazas largas en la ventana, usando los parsers de tool calling y reasoning integrados en vLLM.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con contexto largo y entrada de imágenes (capturas, documentos), servidas con la API OpenAI-compatible de vLLM y `reasoning_effort: low` para latencia reducida.
- Análisis de documentos e imágenes: clasificación y extracción de información de capturas o páginas escaneadas combinando la entrada de imagen con razonamiento de texto dentro de la misma petición.
- Automatización de pipelines de CI/CD con un agente de código: integrado tras el endpoint de vLLM, el modelo puede revisar diffs, proponer parches y llamar a herramientas de compilación o test mediante function calling.
- Investigación sobre cuantización de modelos gigantes: la model card publica métricas reproducibles de divergencia KL y coincidencia top-1 frente al BF16, lo que permite usarlo como referencia para estudiar el impacto de NVFP4 en modelos MoE de gran escala.
- Servicio de razonamiento de alto rendimiento en un solo nodo: con 4 H200, 109,2 GiB por GPU y MTP activado, es adecuado para cargas de inferencia con muchas secuencias concurrentes (`--max-num-seqs 16`) donde se prioriza el throughput agregado sobre el contexto máximo.
- Evaluación comparativa de arquitecturas recurrentes: útil para investigadores que quieran medir el comportamiento de un Loop Transformer con contexto largo en tareas de razonamiento y código.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.); únicamente métricas de fidelidad de la cuantización frente al modelo BF16 en H200.

| Métrica | Xylolabs NVFP4 | Tamaño |
|---|---:|---:|
| KL, respuestas A | 0,0216 | 466,1 GB |
| KL, respuestas B | 0,0211 | 466,1 GB |
| KL, WikiText-2 | 0,0440 | 466,1 GB |
| KL, held-out | 0,0378 | 466,1 GB |
| Coincidencia top-1 | 96,3% | 466,1 GB |

Rendimiento declarado: 65 tokens/s por petición individual sin MTP; 127-168 tokens/s con MTP (`num_speculative_tokens: 3`) y `--max-model-len 65536` en una H200. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 109,2 GiB por GPU en una configuración de 4 GPUs en paralelo tensorial (tensor-parallel 4) con `--gpu-memory-utilization 0.92`, suficiente para 142.662 tokens de contexto con `--max-model-len 131072`.
- GPU recomendadas: 4x NVIDIA H200 en una misma máquina (configuración documentada por el autor); no se documentan otras configuraciones.
- GPU de consumo: no cabe; el tamaño del repositorio es de 466,2 GB y se requiere un nodo multi-GPU de datacenter.
- Despliegue: vLLM (imagen `vllm/vllm-openai:glm54`), con `VLLM_USE_RUST_FRONTEND=1` obligatorio para imágenes y `VLLM_ENGINE_READY_TIMEOUT_S=3600` para el primer arranque. El modelo base declara además soporte en SGLang, TokenSpeed y Transformers. No se documenta soporte de llama.cpp, Ollama ni TGI para esta cuantización NVFP4.
- Latencia y throughput: 65 tokens/s en una petición individual; 127-168 tokens/s con decodificación especulativa MTP. No se publican cifras de throughput agregado con `--max-num-seqs 16`.
- Nota: el autor indica que ninguna release oficial de vLLM carga todavía este modelo; se necesita un build que lo soporte.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-5.4-NVFP4 | No disponible | 131.072 tokens configurados | safetensors NVFP4, vLLM | `glm-5.4` (other) | Hugging Face, 171 descargas, 1 like |
| zai-org/GLM-5.4-BF16 | No disponible | No disponible en la información | BF16 | `glm-5.4` (other) | Hugging Face (modelo base) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (mismo tamaño o misma tarea) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo admite inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar su rendimiento frente a otros modelos con datos del repositorio.
- La cuantización NVFP4 introduce divergencia respecto al BF16 (KL de hasta 0,0440 en WikiText-2 y 3,7% de discrepancias top-1); en tareas sensibles a la precisión conviene validar frente al modelo original.
- La licencia `glm-5.4` es una licencia personalizada ("other"): es obligatorio revisar LICENSE y NOTICE antes de cualquier uso comercial o redistribución.
- Requiere hardware de datacenter (4x H200) y una build de vLLM que soporte el modelo; el autor advierte de que ninguna release oficial lo carga todavía.
- El contexto máximo con MTP activado se reduce a 65.536 tokens, la mitad que sin especulación.
- El repositorio indica "Alcance del recuento de parámetros sin verificar": no se deben inferir el tamaño de parámetros ni los requisitos de VRAM a partir de ese dato.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones específicas en la información disponible.
- El modo de razonamiento (etiquetas think) puede aumentar la latencia si no se ajusta `reasoning_effort`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Guía de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/glm-5.4-nvfp4/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Recetas de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para GLM-5.4: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Recetas de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Transformers (documentación glm_loop): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv:2602.15763): https://arxiv.org/abs/2602.15763
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Repositorio GLM-5 de Z.ai: https://github.com/zai-org/GLM-5
- Discord de la comunidad: https://discord.gg/QR7SARHRxK
- Detalles de benchmarks y método: ./BENCHMARKS.md (en el repositorio de Hugging Face)
