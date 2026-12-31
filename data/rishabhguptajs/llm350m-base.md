# rishabhguptajs/llm350m-base

## Resumen

`llm350m-base` es un modelo de lenguaje de 349 millones de parametros entrenado desde inicializacion aleatoria (sin pesos preentrenados) por el desarrollador rishabhguptajs. Se trata de un ejercicio de entrenamiento "from scratch" de bajo presupuesto: 2.300 millones de tokens procesados en 3,96 horas sobre una unica H100 en Modal, con un coste total estimado de 21 dolares. El modelo emplea una arquitectura Llama estandar (`LlamaForCausalLM`) con 29 capas, anchura de 1.024 y GQA con 16 cabezas de consulta y 4 de clave/valor.

Es relevante como artefacto de investigacion y aprendizaje: demuestra que un transformer de 349M puede entrenarse de cero con recursos minimos y publicar todos los artefactos (codigo, pipeline de datos, logs, checkpoint intermedio con estado del optimizador). No obstante, con solo 2,3B tokens de entrenamiento, el modelo esta ampliamente subentrenado y sus resultados en benchmarks se situan cerca del azar en la mayoria de tareas de conocimiento.

Este repositorio contiene la version base: dada una entrada de texto, continua la secuencia. Existe una version ajustada para chat, `llm350m-sft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`): 29 capas, RoPE (theta 10.000), RMSNorm, SwiGLU, sin sesgos, embeddings atados |
| Parametros totales | 349.105.152 (349M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card; requiere exportacion manual a GGUF con `export_gguf.py` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (tokenizador derivado de tiktoken, MIT) |
| Formato de pesos | safetensors (fp32), ademas `llm350m-base.pt` y `pre_decay.pt` (PyTorch) |

Detalles adicionales de arquitectura: anchura 1.024, 16 cabezas de consulta y 4 de clave/valor (GQA), feed-forward SwiGLU con tamano oculto 2.688, tokenizador `cl32k-v1` (los primeros 32.767 merges de `cl100k_base` de tiktoken mas `<|endoftext|>`).

## Arquitectura y entrenamiento

La arquitectura replica un transformer decoder-only tipo Llama estandar. El tokenizador es una truncacion del vocabulario de `cl100k_base` de tiktoken a 32.767 merges mas un token de fin de texto en el id 32767.

El entrenamiento duro 4.381 pasos de 524.288 tokens cada uno (2,30B tokens en total) con longitud de secuencia 1.024. Optimizador AdamW (betas 0,9 y 0,95), LR pico 6e-4, weight decay 0,1, 250 pasos de warmup, fase constante y decaimiento lineal en el ultimo 20%. Se uso autocast en bf16 y `torch.compile`, alcanzando unos 166.000 tokens/s (41% de MFU). La distribucion de datos en el primer 80% fue: web 46%, codigo 18%, libros de texto sinteticos 12%, matematicas 8%, libros de texto 7%, matematicas con codigo 5%, chat 2% y ejercicios de codigo 2%; el ultimo 20% emplea una mezcla tipo "annealing" con mas ejercicios de codigo, matematicas y chat. Loss de validacion final: 2,143.

Datasets de origen: `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smollm-corpus`, `HuggingFaceTB/cosmopedia`, `common-pile/stackv2_edu_filtered`, `OpenCoder-LLM/opc-annealing-corpus`, `HuggingFaceTB/finemath`, `nvidia/OpenMathReasoning`, `AI-MO/NuminaMath-TIR`, `nvidia/OpenMathInstruct-1` y `HuggingFaceTB/smoltalk`. No consta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles: continuacion de prompts, fluentemente y con gramatica correcta.
- Capacidades basicas de conocimiento factual, aritmetica y codigo, aunque con alta tasa de error (ver benchmarks).
- No es un modelo de chat: no tiene ajuste instruccional, es un modelo base de continuacion.
- No soporta tool calling ni function calling de forma fiable (no hay ajuste para ello).
- No soporta razonamiento multi-paso ni modo de pensamiento.
- Idioma: unicamente ingles (segun metadatos y model card).
- Entrada y salida solo de texto; sin vision, audio ni modalidades adicionales.
- Compatible con `text-generation-inference` (tag del Hub) y con vLLM por ser `LlamaForCausalLM` estandar.

## Casos de uso

- Investigacion academica y aprendizaje sobre entrenamiento desde cero: el repo incluye codigo, pipeline de datos, logs y un checkpoint `pre_decay.pt` con estado del optimizador (AdamW) para continuar el preentrenamiento sin rehacer el warmup; es util como plantilla reproducible para clase o curso.
- Experimentacion con preentrenamiento continuado: `pre_decay.pt` permite extender el entrenamiento sobre datos nuevos con el estado del optimizador ya caliente, algo poco frecuente en modelos publicados.
- Evaluacion comparativa de tecnicas de preentrenamiento a escala reducida: sirve como baseline de 349M para medir el efecto de cambios en mezcla de datos, learning rate o longitud de contexto.
- Desarrollo de prototipos de generacion de texto: para tareas triviales de continuacion (sugerencias, autocompletado de texto generico, demos de APIs) en entornos sin GPU grande, dado su tamano de 349M y fp32 en repo de 7 GB (pesos del modelo en si, ~1,4 GB).
- Benchmarking de infraestructura de inferencia: util para validar pipelines de despliegue con transformers, vLLM, TGI o llama.cpp (tras exportar a GGUF) y medir latencias sin consumir presupuesto en modelos grandes.
- Generacion de datos sinteticos de baja exigencia: por ejemplo, parrafos de continuacion en ingles sobre temas web generales, sabiendo que la calidad factual es limitada y requiere filtrado posterior.
- Base para fine-tuning de tareas concretas: al estar disponible con licencia Apache 2.0 y arquitectura Llama estandar, puede adaptarse a tareas especificas de dominio pequeno en ingles con datasets modestos.
- Casos no recomendados: atencion al cliente, asistencia en codigo de produccion, matematicas aplicadas o cualquier aplicacion donde la precision factual o aritmetica sea critica.

## Benchmarks y rendimiento

Resultados publicados con EleutherAI `lm-evaluation-harness` 0.4.13:

| Tarea | Shots | Resultado | Azar |
|---|---|---|---|
| MMLU | 5 | 25,2 | 25 |
| ARC-Easy (acc_norm) | 0 | 44,9 | 25 |
| ARC-Challenge (acc_norm) | 0 | 25,1 | 25 |
| HellaSwag (acc_norm) | 0 | 31,2 | 25 |
| PIQA (acc_norm) | 0 | 62,2 | 50 |
| WinoGrande | 0 | 49,6 | 50 |
| BoolQ | 0 | 62,2 | 62,2 (mayoria) |
| OpenBookQA (acc_norm) | 0 | 29,0 | 25 |
| GSM8K (flexible) | 5 | 1,7 | 0 |
| MATH-500 | 4 | 1,8 | 0 |
| HumanEval pass@1 | 0 | 6,1 | 0 |
| MBPP pass@1 | 3 | 1,4 | 0 |

Nota importante: los datos de entrenamiento se filtraron para eliminar solapamientos de 13 palabras con GSM8K, MATH, MATH-500, HumanEval, MBPP y HellaSwag. MMLU, ARC, PIQA, WinoGrande, BoolQ y OpenBookQA no se filtraron. Segun la propia model card, MMLU, ARC-Challenge, WinoGrande y BoolQ estan al nivel del azar. No se han publicado comparativas directas con modelos similares dentro de la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 1,4 GB (349M parametros x 4 bytes); el repo completo pesa 7 GB porque incluye varios checkpoints (`.safetensors`, `.pt` y `pre_decay.pt` con estado del optimizador).
- En bf16/fp16 serian unos 0,7 GB de pesos; con cuantizacion a 8 bits rondaria 0,35 GB y a 4 bits unos 0,18 GB, mas overhead de KV cache y activaciones (no se publican cifras exactas).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4070, RTX 4090, etc.; tambien en CPU por su reducido tamano.
- Para entrenamiento, la model card indica que se uso una unica H100 en Modal (3,96 horas, coste de 21 dolares).
- Opciones de despliegue: `transformers`, vLLM, TGI (el tag `text-generation-inference` aparece en el Hub), y llama.cpp/Ollama tras exportar a GGUF con `export_gguf.py` del repositorio de GitHub.
- Latencia y throughput en inferencia: no disponible en la informacion proporcionada. Durante el entrenamiento se alcanzaron ~166.000 tokens/s (41% MFU) en H100.

## Comparativa con modelos similares

No se proporcionan comparativas directas con modelos similares en la informacion disponible. Por categoria (modelos pequenos ~300-400M tipo Llama), se podria situar frente a opciones como SmolLM-360M o Qwen2.5-0.5B, pero no hay datos de benchmark comparativas en la informacion facilitada; cualquier comparacion tendria que hacerse con evaluaciones propias o fuentes externas no incluidas aqui.

| Modelo | Parametros | Contexto | Licencia | Datos en la informacion |
|---|---|---|---|---|
| llm350m-base | 349M | 1.024 | Apache 2.0 | Si (model card) |
| SmolLM-360M | no disponible | no disponible | no disponible | No |
| Qwen2.5-0.5B | no disponible | no disponible | no disponible | No |

## Limitaciones y advertencias

- Modelo ampliamente subentrenado: 2,3B tokens para 349M parametros es muy poco; escribe ingles fluido pero comete errores frecuentes en hechos, aritmetica y codigo.
- Sin ajuste de seguridad ni alineacion: no tiene safety tuning; puede generar contenido inapropiado o danino.
- Contexto muy limitado: 1.024 tokens, insuficiente para tareas de razonamiento largo o documentos extensos.
- Solo ingles; no cubre otros idiomas.
- Es un modelo base, no un asistente: no sigue instrucciones ni formatos de chat ni tool calling.
- Rendimiento en benchmarks al nivel del azar en MMLU, ARC-Challenge, WinoGrande y BoolQ; precision muy baja en GSM8K (1,7), MATH-500 (1,8), HumanEval (6,1) y MBPP (1,4).
- Riesgo alto de alucinacion: el propio autor lo describe como "artefacto de investigacion y aprendizaje", no apto para producir resultados fiables.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los datasets de origen deben verificarse en `DATA_CREDITS.md` del repositorio de GitHub. El tokenizador deriva de tiktoken (MIT).
- El repositorio pesa 7 GB, de los cuales solo una parte son pesos del modelo; revisar antes de descargar.
- Estado del Hub: 0 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabhguptajs/llm350m-base
- Version SFT (chat): https://huggingface.co/rishabhguptajs/llm350m-sft
- Repositorio GitHub (codigo, pipeline, logs): https://github.com/rishabhguptajs/llm350m
- Creditos y licencias de datos: https://github.com/rishabhguptajs/llm350m/blob/main/DATA_CREDITS.md
