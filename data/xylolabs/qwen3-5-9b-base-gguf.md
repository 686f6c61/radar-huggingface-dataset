# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-Base-GGUF es una conversion a formato GGUF del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje causal de 9.197 millones de parametros (aproximadamente 9B) con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) y atencion con compuertas, disenada por el equipo Qwen para inferencia de alto rendimiento con baja latencia. El modelo original es multimodal (incluye codificador de vision) y soporta teoricamente 201 idiomas y dialectos, aunque esta ficha se centra en la version cuantizada en GGUF.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados (Q4_K_M, Q8_0 y BF16 para proyectores de vision) listos para ejecutarse en GPUs de consumo de 12 GB o superiores y en Apple Silicon, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000. El modelo base esta pensado para fine-tuning, aprendizaje en contexto e investigacion, no para interaccion directa, segun indica la model card del autor original.

La licencia Apache 2.0 permite uso comercial y modificacion, lo que facilita su adopcion en entornos de produccion y proyectos de investigacion. La version GGUF incluye tambien proyectores multimodales cuantizados (Q8_0 y BF16) para entrada de imagenes mediante llama-mtmd-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida: Gated DeltaNet (atencion lineal) + Gated Attention + FFN |
| Parametros totales | 9.197.093.888 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica si es MoE; la arquitectura menciona "sparse Mixture-of-Experts" en las notas generales de Qwen3.5, pero no se detalla para este 9B) |
| Longitud de contexto | 262.144 tokens nativa; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | Q4_K_M (5.780 GB), Q8_0, BF16 (proyectores de vision); otros formatos en BENCHMARKS.md |
| Idiomas soportados | en, ko (segun tags de Hugging Face); el modelo original declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida denominada "Efficient Hybrid Architecture" que combina Gated Delta Networks (un mecanismo de atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) con capas de Gated Attention tradicional (16 cabezas para Q, 4 para KV, dimension 256, RoPE de 64). El layout de 32 capas se organiza como 8 bloques de 3 x (Gated DeltaNet -> FFN) seguidos de 1 x (Gated Attention -> FFN). La dimension oculta es 4096, la dimension intermedia del FFN es 12288 y el vocabulario tiene 248.320 tokens (padded). Incluye Multi-Token Prediction (MTP) entrenado con multiples pasos.

El entrenamiento original de Qwen3.5-9B-Base se realizo en dos fases: pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (early fusion) para lograr paridad con Qwen3 y superar a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. Se aplico aprendizaje por refuerzo escalado en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. Los tokens de control (como etiquetas im_start e im_end) fueron entrenados para permitir PEFT estilo LoRA eficiente con la plantilla de chat oficial.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo base, no instruct).
- Razonamiento, codigo y matematicas, segun las mejoras declaradas por Qwen3.5.
- Capacidades multimodales: el modelo original incluye codificador de vision; la version GGUF incluye proyectores de vision cuantizados (Q8_0 y BF16) para entrada de imagenes con llama-mtmd-cli.
- Soporte de tool calling / function calling: no se menciona explicitamente en la informacion disponible para el modelo base.
- Soporte de agentes y razonamiento multi-paso: el modelo original fue entrenado con RL en entornos de agentes, aunque la model card no detalla capacidades especificas de agente para esta version base.
- Capacidades multilingues: el modelo original declara 201 idiomas y dialectos; los tags de esta version GGUF listan en y ko.
- Modo de pensamiento (thinking): no se menciona en la informacion disponible; el modelo es base, no instruct.
- Multi-Token Prediction (MTP): entrenado con multiples pasos, lo que puede habilitar decodificacion especulativa.

## Casos de uso

- Fine-tuning y PEFT: el modelo base esta pensado para fine-tuning con LoRA o PEFT, aprovechando los tokens de control entrenados para reducir la necesidad de reentrenar embeddings con el vocabulario grande (248.320 tokens).
- Investigacion en aprendizaje en contexto (in-context learning): la ventana de 262.144 tokens permite experimentos con prompts muy largos y muchos ejemplos en contexto.
- Continuacion de texto y generacion de codigo en pipelines de investigacion: mediante llama-completion con un prefijo de texto, util para experimentos de generacion controlada.
- Procesamiento multimodal de documentos: con el proyector de vision (mmproj) y llama-mtmd-cli, se pueden analizar imagenes y documentos escaneados junto con texto, por ejemplo para extraccion de informacion o descripcion de imagenes.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (5,78 GB) permite ejecutar el modelo en GPUs de 12 GB o Apple Silicon, adecuado para prototipos y demos locales.
- Evaluacion comparativa de cuantizaciones: el repo incluye BENCHMARKS.md con metricas de WikiText-2 (KL, top-1) frente a pesos BF16, util para investigar el impacto de la cuantizacion en la calidad.
- Generacion de texto multilingue (en, ko): aunque el modelo original soporta 201 idiomas, esta version GGUF esta etiquetada para ingles y coreano, por lo que es adecuada para tareas en esos idiomas.

## Benchmarks y rendimiento

La model card proporciona datos de precision para la cuantizacion Q4_K_M frente a los pesos GGUF BF16, evaluados con WikiText-2 en llama.cpp:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5.780 GB | 0.024531 | 92.309% | 0.027924 | 92.255% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El archivo BENCHMARKS.md del repo contiene datos adicionales de todas las cuantizaciones y competidores, pero no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 5,78 GB de pesos; con el proyector de vision Q8_0 (0,62 GB) el total ronda los 6,4 GB. La model card indica que cabe en GPUs de 12 GB o superiores y en Apple Silicon Macs con hasta 32K de contexto.
- GPU recomendadas: no se especifican modelos concretos; por el tamano, GPUs de 12 GB o mas (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4090) y Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o superiores con la cuantizacion Q4_K_M; el contexto de 32K requiere margen adicional de memoria KV.
- Opciones de despliegue: llama.cpp (llama-completion, llama-mtmd-cli para multimodal); el modelo original es compatible con Hugging Face Transformers, vLLM y SGLang, pero esta version GGUF esta orientada a llama.cpp. Tambien es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-GGUF (esta ficha) | 9.197.093.888 (aproximadamente 9B) | 262.144 nativa, hasta 1.010.000 | Apache 2.0 | GGUF en Hugging Face; 2.539 descargas |
| Qwen/Qwen3.5-9B-Base (original) | 9B | 262.144 nativa, hasta 1.010.000 | Apache 2.0 | Safetensors en Hugging Face; compatible con Transformers, vLLM, SGLang |
| Qwen3-VL (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta version cuantizada y los modelos originales o alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base (pre-trained only), no un modelo instruct o de chat: no esta destinado a interaccion directa, sino a fine-tuning, aprendizaje en contexto e investigacion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje base sin post-entrenamiento de alineacion.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Limitaciones de idioma: aunque el modelo original declara 201 idiomas, esta version GGUF esta etiquetada solo para en y ko; el rendimiento en otros idiomas no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de cuantizacion: la cuantizacion Q4_K_M introduce una divergencia KL de 0,024531 y una coincidencia top-1 del 92,309% frente a BF16 en WikiText-2; para tareas sensibles a la precision puede ser preferible Q8_0 o BF16.
- El modelo original menciona "sparse Mixture-of-Experts" en las notas generales de Qwen3.5, pero no se especifica si esta variante de 9B es MoE ni sus parametros activos; no asumir comportamiento MoE sin verificacion.
- La arquitectura hibrida con Gated DeltaNet puede no ser compatible con todos los backends; se requiere una version de llama.cpp igual o posterior al commit cd959bae99ff4bed22bef2604f45241c09bbb8c8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card del modelo base (commit 68c46c4b3498): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-gguf/
- llama.cpp (build recomendado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
