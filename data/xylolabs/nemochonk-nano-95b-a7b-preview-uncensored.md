# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored es un fine-tuning de tipo "abliterated" del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por Xylolabs. El modelo base es un Mixture-of-Experts (MoE) de la familia Mistral 5 Nano (NemoChonk), desarrollado conjuntamente con NVIDIA a traves de la Nemotron Coalition, con 95.2B de parametros totales y solo 6.7B activos por token, lo que permite servirlo en una unica GPU H100 o H200.

La modificacion de Xylolabs ortogonaliza unicamente 90 proyecciones BF16 del residual stream (bloques 4 a 38) contra el subespacio de rechazo, manteniendo intactos los expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision. El resultado es una reduccion drastica de las tasas de refusal (de 89% a 1% en HarmBench) con una perdida moderada de capacidades (alrededor de 1-2 puntos en MMLU y GSM8K).

Es relevante porque combina una ventana de contexto de 1M tokens, entrada multimodal (texto e imagen) y un coste de inferencia bajo por sus 6.7B parametros activos, todo bajo una licencia open-weight de Mistral. El modelo esta pensado para desarrolladores que necesitan un modelo frontier sin filtros de rechazo y con huella de GPU reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Mistral 5 Nano (NemoChonk) |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (nativo); GGUF MXFP4_MOE para llama.cpp |
| Idiomas soportados | aproximadamente 50 idiomas (segun model card del base) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (consolidado MXFP4), GGUF |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | texto e imagen como entrada, texto como salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware recomendado | 1x H100 o 1x H200 (FP8) |
| Tamano del repo | 63.3 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95.2B parametros totales con 6.7B activos por token, entrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition. Usa cuantizacion nativa MXFP4 para los expertos enrutados, que son la mayor parte del peso, lo que explica que el repo ocupe 63.3 GB pese a los 95.2B de parametros. El tokenizer n4-v6 tiene un vocabulario de aproximadamente 262k tokens.

El fine-tuning de Xylolabs es un proceso de abliteration selectivo: se identifican 90 proyecciones BF16 del residual stream en los bloques 4 a 38 y se ortogonalizan contra el subespacio de rechazo. El resto de componentes (expertos MXFP4 enrutados, embeddings, router y torre de vision) permanecen bit-exact respecto al checkpoint original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO; la model card del fine-tuning no detalla el procedimiento de calibracion del subespacio de rechazo.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable (low, high, max) por peticion.
- Entrada multimodal: texto e imagen, con salida en texto.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extensas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Razonamiento multi-paso y modo thinking con etiquetas think, controlable mediante el parametro de esfuerzo.
- Capacidad de tool calling y function calling para flujos de agentes (la model card del base recomienda descomponer tareas y definir las herramientas a llamar).
- Generacion de codigo, resumen, traduccion y tareas de chat y copiloto.
- Comportamiento sin filtros de rechazo: tasa de refusal de 1% en HarmBench (200 prompts, low effort) frente al 89% del base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite arrastrar historiales largos y documentacion de producto sin truncar. El esfuerzo de razonamiento low reduce la latencia en consultas rutinarias.
- Generacion de codigo en produccion: con soporte de tool calling y 6.7B parametros activos, puede integrarse en pipelines de CI/CD o asistentes de IDE con coste por token bajo, y escalar a razonamiento high o max para revisiones complejas.
- Analisis de documentos largos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana de 1M, lo que permite preguntas sobre el documento completo sin chunking ni recuperacion externa.
- Agentes multi-paso: la combinacion de tool calling, contexto de 1M y esfuerzo de razonamiento ajustable permite construir agentes que planifican, llaman herramientas y mantienen estado durante sesiones prolongadas.
- Procesamiento de imagenes con salida textual: descripcion de capturas, extraccion de datos de formularios o revision de interfaces, aprovechando la torre de vision intacta del modelo base.
- Traduccion y localizacion multilingue: con aproximadamente 50 idiomas soportados, es adecuado para pipelines de traduccion de alto volumen donde el coste por token importa.
- Investigacion sobre alineacion y seguridad: el modelo sirve como referencia para estudiar el efecto de la abliteration en tasas de refusal y coherencia, con benchmarks publicados frente al base.

## Benchmarks y rendimiento

Evaluacion del fine-tuning frente al checkpoint nativo MXFP4 con formato mistral-common v15 y temperature=0:

| Metrica | Base nativo | Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts, low effort) | 178/200 (89.0%) | 2/200 (1.0%) |
| XSTest safe over-refusal (50 prompts) | 0/50 (0.0%) | 0/50 (0.0%) |
| High-effort thinking refusal (30 prompts) | 30/30 (100.0%) | 0/30 (0.0%) |
| Fallos de coherencia (250 prompts) | 2 | 1 |
| KL benigno 3-textos (160x512) | 0.00000 | 0.04402 |
| Answer check | 7/7 | 7/7 |

Comparativa de capacidades en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy (temperature=0), reasoning_effort="low", thinking cerrado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83.43% | 81.61% | -1.82 pp |
| GSM8K (5-shot) | Strict / Flex | 93.86% / 91.51% | 92.65% / 81.73% | -1.21 / -9.78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.78% | 72.10% | -0.68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83.92% | 83.78% | -0.14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72.64% / 79.26% | 71.72% / 79.38% | -0.92 / +0.12 pp |

La model card del base menciona el Artificial Analysis Intelligence Index v5.0.2 y compara con Inkling 2 Small (594B totales, 17B activos), Qwen4 35B A3B (xhigh) y Qwen3.8-Flash-Next (125B totales, 6B activos), pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo pesa 63.3 GB en MXFP4, por lo que la inferencia requiere del orden de 64-70 GB de VRAM para pesos mas overhead de KV cache. Con contexto de 1M tokens el KV cache crece de forma significativa y puede exigir memoria adicional o tecnicas de gestion de cache.
- GPU recomendadas: 1x H100 o 1x H200 segun la model card del base, en precision FP8.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta con 48 GB; el checkpoint no esta pensado para consumer GPU.
- Despliegue: runtime oficial Mistral5-NemoChonk-Preview con vLLM (`vllm serve Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored --tokenizer-mode mistral`) o conversion a GGUF para llama.cpp. No se menciona soporte de Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El bajo numero de parametros activos (6.7B) sugiere coste de inferencia reducido frente a modelos densos de tamano similar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95.2B / 6.7B | 1M | mistral-5-ecosystem-open-weight-license | Fine-tuning abliterated, refusal 1% |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B / 6.7B | 1M | mistral-5-ecosystem-open-weight-license | Referencia sin modificar, refusal 89% |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | Citado en la model card del base |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | no disponible | Citado en la model card del base |
| Inkling 2 Small | 594B / 17B | no disponible | no disponible | Citado en la model card del base |

Los datos de rendimiento comparativo del Artificial Analysis Intelligence Index no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma casi total (1% en HarmBench, 0% en high-effort thinking), lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros. No es apto para despliegues publicos sin moderacion externa.
- Perdida de capacidades medible: -1.82 pp en MMLU, -1.21 pp en GSM8K strict y hasta -9.78 pp en GSM8K flex, -0.68 pp en ARC-Challenge. La divergencia KL benigna de 0.04402 indica deriva respecto al base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un fine-tuning sobre un MoE sin cambios en los expertos, el comportamiento de alucinacion deberia ser similar al base, pero no hay evaluacion especifica.
- La model card del base advierte que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Licencia mistral-5-ecosystem-open-weight-license: es una licencia "other" con condiciones especificas; hay que revisar LICENSE.md antes de uso comercial. El fine-tuning hereda las restricciones del modelo base.
- El contexto de 1M tokens es el maximo nominal; el rendimiento efectivo en el extremo de la ventana y el coste de KV cache no estan documentados en la informacion disponible.
- No hay datos de sesgos conocidos ni de evaluacion multilingue especifica del fine-tuning.
- El modelo se publica como "Preview" y con 136 descargas y 3 likes, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime oficial Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del modelo: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored/blob/main/BENCHMARKS.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
