# ZETIC-ai/Qwen4-35B-A3B-Korean

## Resumen

Qwen4-35B-A3B-Korean es un ajuste fino en coreano del modelo multimodal Qwen4-35B-A3B de Alibaba, desarrollado por ZETIC-ai. El modelo parte de la arquitectura MoE de Qwen4 (35B parametros totales, 3B activos) y aplica un proceso de ajuste supervisado (SFT), optimizacion por preferencias (DPO) y RPO sobre pesos rsLoRA en 3D-MoE, fusionados posteriormente en un unico checkpoint BF16 standalone sin necesidad de adaptadores PEFT.

El objetivo principal del ajuste es corregir el sesgo hacia el chino en el razonamiento y las respuestas del modelo base, mejorando la pureza del razonamiento en coreano y eliminando las fugas de texto chino en las respuestas. Segun la model card, el modelo pasa de un 0% a un 100% de razonamiento interno en coreano y reduce la tasa de fuga de chino del 25% al 0%.

El modelo conserva la estructura completa de Qwen4MoeForConditionalGeneration, incluyendo la torre de vision, el modulo MTP (multi-token prediction), el tokenizador y el procesador, por lo que puede desplegarse con transformers, vLLM, SGLang y llama.cpp de forma identica al modelo upstream. Esta pensado para aplicaciones de chat, generacion de codigo y razonamiento en coreano con soporte secundario de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal hibrida, torre de vision y modulo MTP; incluye tabla de embeddings N-gram PLE |
| Parametros totales | 56.823.261.843 (~56,8B segun metadatos del Hub; 35B MoE + 20B PLE N-gram Embedding) |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se confirma un maximo oficial distinto) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (33 shards, repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parametros totales y 3B activos por token, al que se anade una tabla de embeddings N-gram PLE (N-gram Embedding) de 20B parametros y 38,15 GiB en BF16. Incorpora una torre de vision para entradas image-text-to-text, un modulo MTP (multi-token prediction) y atencion con implementacion SDPA; la model card menciona la dependencia flash-linear-attention, lo que sugiere componentes de atencion lineal en la arquitectura. El checkpoint fusiona bit-exactamente los pesos rsLoRA de un "Model Soup 35%" (0,65 SFT + 0,35 DPO) en las 33 shards del modelo base Qwen/Qwen4-35B-A3B.

El entrenamiento combina SFT, DPO y RPO sobre datos en coreano, con el objetivo declarado de eliminar el razonamiento y las respuestas en chino del modelo base. La evaluacion se realizo con semillas fijas (seed=42), prompts y plantillas identicas, y una verificacion de contaminacion por hash del 0% sobre 7.911 items de benchmark. El modelo soporta un parametro `reasoning_effort` en la plantilla de chat ("high" activa razonamiento interno en coreano con etiquetas think; "off" da respuestas directas) y requiere al menos 1.536 tokens nuevos cuando el razonamiento esta activado.

## Capacidades

- Generacion de texto y razonamiento multi-paso en coreano e ingles, con modo de razonamiento explicito controlable mediante `reasoning_effort`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante Qwen4MoeForConditionalGeneration y AutoProcessor.
- Generacion de codigo y matematicas heredada del modelo base Qwen4.
- Prediccion multi-token (MTP) integrada en la arquitectura.
- Soporte de plantilla de chat con control de preservacion del razonamiento (`preserve_thinking`).
- Capacidades multilingues limitadas a coreano e ingles; el ajuste elimina deliberadamente la salida en chino.
- Compatibilidad con tool calling y function calling a traves del servidor OpenAI-compatible de vLLM/SGLang (no se detalla esquema especifico en la model card).

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y respuestas sin fugas de chino, adecuado para chatbots de soporte en empresas coreanas.
- Generacion de correos y documentos comerciales: la model card incluye un ejemplo de redaccion de un correo de disculpa por retraso en una entrega, un caso realista para backends de aplicaciones via API OpenAI-compatible.
- Razonamiento logico y acertijos en coreano: el ejemplo de la model card (problema de asientos en una mesa redonda) muestra el uso del modo `reasoning_effort="high"` para tareas de deduccion con respuesta razonada.
- Evaluacion academica y profesional en coreano: los benchmarks KMMLU-Pro-2026 (68 asignaturas) y HAE_RAE 1.1 indican utilidad para preguntas tipo examen y tareas de conocimiento especializado.
- Asistente multimodal con imagenes: al conservar la torre de vision, puede responder preguntas sobre imagenes con texto en coreano o ingles en aplicaciones moviles o web.
- Backend de aplicaciones via API OpenAI-compatible: el despliegue con vLLM o SGLang permite integrar el modelo en stacks existentes (Python, Node, movil) sin cambiar el SDK del cliente.
- Generacion de codigo asistida en entornos coreanos: el modelo base Qwen4 aporta capacidad de codigo, y el ajuste mantiene el soporte de ingles tecnico para documentacion y comentarios.

## Benchmarks y rendimiento

| Metrica | Baseline Qwen4-35B-A3B | Qwen4-35B-A3B-Korean | Delta |
|---|---:|---:|---:|
| KMMLU-Pro-2026 (340 items, 68 asignaturas) | 58,24% (198) | 62,65% (213) | +4,41 pts |
| HAE_RAE_BENCH 1.1 | 63,64% (segun delta +2,27) | 65,91% | +2,27 pts |
| Pureza de razonamiento en coreano (etiquetas think) | 0% | 100% | +100 pts |
| Tasa de fuga de chino en respuestas | 25% | 0% | -25 pts |

Los datos de HAE_RAE 1.1 se derivan del delta indicado en la model card; el valor absoluto del baseline no aparece explicito en la informacion disponible. La evaluacion se realizo con seed=42, prompts y plantillas identicas y 0% de contaminacion por hash sobre 7.911 items.

## Requisitos de hardware

- Inferencia en BF16 completa: aproximadamente 103,4 GiB para la torre de texto (Qwen4MoeForCausalLM); el checkpoint completo con vision ocupa mas.
- GPU de 120 GB o superior para BF16 sin offload (por ejemplo, H100 141 GB o A100 80 GB en configuracion TP=2).
- En una GPU de 80 GB: es posible ejecutar BF16 completo dejando la tabla PLE de 38,15 GiB en RAM de host y moviendo los 65,26 GiB restantes a GPU; se recomienda al menos 128 GiB de RAM de host.
- No se documenta despliegue en GPUs de consumo (RTX 4090 de 24 GB) en BF16; no hay cuantizaciones oficiales publicadas que lo permitan.
- Opciones de despliegue: transformers (>=5.27.0), vLLM, SGLang y llama.cpp; aceleracion con flash-linear-attention >=0.6.1 y xgrammar >=0.2.9.
- vLLM con `--max-model-len 32768` en una GPU de 120 GB+ o TP=2 en BF16; se puede exponer un endpoint OpenAI-compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ZETIC-ai/Qwen4-35B-A3B-Korean | ~56,8B (35B MoE + 20B PLE) | 3B | 32.768 | no disponible | Ajuste coreano, vision, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | 3B | no disponible | no disponible | Modelo upstream sin ajuste coreano; 58,24% en KMMLU-Pro-2026 |
| ZETIC-ai/Qwen4-35B-A3B-Korean-LoRA | 35B MoE | 3B | no disponible | no disponible | Adaptadores LoRA con variantes dpo-best y sft-best para elegir |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta orientado a coreano e ingles; el rendimiento en otros idiomas, incluido el espanol, no esta documentado y probablemente sea deficiente tras eliminar la salida en chino.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks academicos no garantizan fiabilidad factual en produccion.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es imprescindible verificar los terminos antes de desplegar.
- El checkpoint requiere code personalizado (`trust_remote_code=True`) y versiones especificas de transformers, accelerate, safetensors, tiktoken, xgrammar y flash-linear-attention; la model card advierte de posibles incompatibilidades de ABI entre PyTorch local y las librerias mamba-ssm del Hub.
- El modo de razonamiento con etiquetas think requiere al menos 1.536 tokens nuevos; con limites menores se pueden truncar las respuestas.
- El despliegue en BF16 exige hardware de gama alta (120 GB+ de VRAM o estrategias de offload de la tabla PLE), lo que limita su uso a infraestructura especializada.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que restringe las opciones de despliegue en hardware modesto.
- El modelo conserva la torre de vision del base, pero no se detallan limitaciones especificas de rendimiento multimodal en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- Adaptadores LoRA (dpo-best / sft-best): https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
