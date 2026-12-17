# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-Base-GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un modelo de lenguaje causal de 9B parametros desarrollado por el equipo Qwen, con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) y atencion con compuertas (gated attention), ademas de un codificador de vision en el modelo completo. Esta version GGUF omite el codificador de vision, aunque el autor proporciona ficheros mmproj separados para entrada multimodal.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B con contexto nativo de 262.144 tokens (extensible hasta 1.010.000) en GPUs de consumo de 24 GB o en Apple Silicon, gracias a la cuantizacion Q4_K_M de 5,78 GB. El modelo base esta pensado para fine-tuning, experimentos de in-context learning e investigacion, no para interaccion directa, y se distribuye bajo licencia Apache 2.0.

El repositorio acumula 2.454 descargas y fue creado el 15 de noviembre de 2026, con ultima actualizacion el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN; layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | No disponible (no se indica que sea MoE en los metadatos; la model card menciona "sparse Mixture-of-Experts" en las highlights generales de Qwen3.5, pero no confirma configuracion MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | Q4_K_M (5,78 GB); el repo incluye tambien mmproj en BF16 y Q8_0 para vision |
| Idiomas soportados | en, ko (segun metadatos del repo); la model card upstream menciona 201 idiomas y dialectos para la familia Qwen3.5 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida con 32 capas, dimension oculta 4096, embedding de 248.320 tokens (padded) y FFN de dimension intermedia 12.288. La capa de atencion alterna entre Gated DeltaNet (32 cabezas lineales para V y 16 para QK, dimension de cabeza 128) y Gated Attention (16 cabezas para Q y 4 para KV, dimension de cabeza 256, RoPE de 64 dimensiones). Incluye MTP (multi-token prediction) entrenado con multi-steps. El modelo completo incorpora un codificador de vision con fusion temprana de tokens multimodales.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con cerca del 100% de eficiencia respecto a texto solo. La model card upstream cita mejoras en razonamiento, codigo, agentes y comprension visual, con paridad respecto a Qwen3 y superacion de Qwen3-VL en varios benchmarks. No se detallan el numero exacto de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. Esta version GGUF es una conversion y cuantizacion Q4_K_M realizada por Xylolabs, sin reentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (modelo base, no instruct).
- Razonamiento, codigo, matematicas y comprension visual en el modelo base completo (la version GGUF omite el codificador de vision, pero se puede acompanar de mmproj para multimodal).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para el modelo base; la model card menciona agentes en las highlights de la familia, pero no detalla tool calling para esta variante.
- Razonamiento multi-paso y agentes: la familia Qwen3.5 se describe como orientada a agentes multimodales nativos; no hay detalle especifico para el modelo base.
- Capacidades multilingues: metadatos del repo limitan a en y ko; la familia declara 201 idiomas y dialectos.
- Modo thinking: no disponible en la informacion proporcionada.
- Contexto largo: 262.144 tokens nativos, extensible a 1.010.000.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA/PEFT eficiente con la plantilla de chat oficial.

## Casos de uso

- Fine-tuning y PEFT: el modelo base esta disenado para ajuste fino con LoRA; los tokens de control permiten adaptar el modelo a dominios concretos sin reentrenar embeddings, lo que reduce coste dado el vocabulario de 248.320 tokens.
- Experimentos de in-context learning: la ventana de 262.144 tokens permite incluir muchos ejemplos en el prompt para tareas de clasificacion o extraccion sin ajuste.
- Generacion de codigo en pipelines de investigacion: el modelo base puede continuar codigo en tareas de autocompletado; para produccion seria necesario un modelo instruct o fine-tuning previo.
- Analisis de documentos largos: con contexto extensible hasta 1M tokens, se pueden procesar libros, informes o repositorios completos en una sola pasada, aunque en Q4_K_M el contexto maximo practico en 24 GB se limita a unos 32K segun el autor.
- Investigacion multimodal: usando los ficheros mmproj BF16 o Q8_0 con `llama-mtmd-cli`, se puede experimentar con entrada de imagen y texto en el mismo modelo.
- Despliegue en Apple Silicon o GPUs de consumo: la cuantizacion Q4_K_M de 5,78 GB permite ejecutar el modelo en Macs con Apple Silicon o GPUs de 24 GB o mas, util para prototipado local y evaluacion.
- Evaluacion de cuantizaciones: el repo publica metricas de divergencia KL y top-1 frente a BF16 en WikiText-2, util para investigadores que comparan tecnicas de cuantizacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos GGUF BF16 en WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5,780 GB | 0,024531 | 92,309% | 0,027924 | 92,255% | no disponible |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante GGUF ni para el modelo base en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB para los pesos Q4_K_M, mas overhead de contexto KV; el autor indica que cabe en GPUs de 24 GB o mas y en Apple Silicon con contexto de hasta 32K.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090, A5000, A6000, L40S, A100, H100). En GPUs de menor VRAM seria necesario reducir contexto o usar cuantizaciones menores (no incluidas en este repo).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con contexto de hasta 32K segun el autor.
- Opciones de despliegue: llama.cpp (build concreto enlazado por el autor, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), `llama-completion` para continuacion de texto y `llama-mtmd-cli` para multimodal con mmproj. El modelo base original es compatible con Hugging Face Transformers, vLLM y SGLang, pero esta version GGUF esta pensada para llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-GGUF | 9B | 262.144 (ext. 1M) | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de Qwen3.5-9B-Base sin encoder de vision; 5,78 GB |
| Qwen/Qwen3.5-9B-Base | 9B | 262.144 (ext. 1M) | Apache 2.0 | Safetensors (Transformers) | Modelo base original, incluye encoder de vision; pesos completos |
| Qwen3-VL (familia) | No disponible | No disponible | No disponible | No disponible | La model card indica que Qwen3.5 supera a Qwen3-VL en varios benchmarks |
| Qwen3 (familia) | No disponible | No disponible | No disponible | No disponible | La model card indica paridad generacional con Qwen3 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no esta disenado para interaccion directa; su uso previsto es fine-tuning, in-context learning e investigacion.
- La version GGUF omite el codificador de vision; para multimodal hay que cargar los ficheros mmproj separados con `llama-mtmd-cli`.
- Los metadatos del repo limitan los idiomas a en y ko, aunque la familia declara 201 idiomas; el rendimiento real en otros idiomas no esta verificado en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base original y de los ficheros mmproj.
- Contexto practico: aunque el modelo soporta 262K tokens nativos, el autor indica que en Q4_K_M con 24 GB se alcanzan unos 32K de contexto; contextos mayores requieren mas VRAM o tecnicas de compresion de KV.
- La cuantizacion Q4_K_M introduce divergencia respecto a BF16 (KL 0,0245 en WikiText-2, top-1 92,3%); para tareas sensibles a precision puede ser preferible BF16 o una cuantizacion mayor.
- No se han publicado resultados de benchmarks de capacidades para esta variante; la evaluacion de calidad debe hacerse por cuenta propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card upstream (commit): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF/blob/main/BENCHMARKS.md
