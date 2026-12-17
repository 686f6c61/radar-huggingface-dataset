# Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Qwen. La cuantizacion ha sido realizada por Xylolabs mediante ModelOpt con el esquema W4A16_NVFP4, es decir, pesos en 4 bits con formato de coma flotante NVFP4 y activaciones en 16 bits. El resultado es un checkpoint de 2,184 GB en un unico shard, con los embeddings (`embed_tokens` y `lm_head` atados) y las layer norms mantenidos en BF16.

El modelo base es un transformer decoder-only de 3B parametros especializado en generacion de codigo y conversacion tecnica, con soporte para tool calling y contexto largo segun la arquitectura Qwen2.5. Esta variante cuantizada esta pensada para despliegues en GPUs NVIDIA que soporten NVFP4 (arquitecturas Blackwell y posteriores), reduciendo el peso en memoria respecto al BF16 original con una degradacion de precision medida y documentada por el autor.

La relevancia actual radica en que NVFP4 es un formato nativo de las nuevas generaciones de aceleradores NVIDIA, y este checkpoint permite evaluar el impacto real de esa cuantizacion sobre un modelo de codigo pequeno pero ampliamente usado, con metricas de divergencia KL y acuerdo top-1 publicadas frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con ModelOpt W4A16_NVFP4 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16), pesos 4 bits, activaciones 16 bits; embeddings y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | other (ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors (1 shard, 2,184 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen2.5-Coder-3B-Instruct (revision `488639f1ff808d1d3d0ba301aef8c11461451ec5`). La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con `embed_tokens` y `lm_head` atados. La cuantizacion se ha aplicado con ModelOpt en el esquema W4A16_NVFP4: los pesos lineales se representan en NVFP4 (4 bits, formato de coma flotante de NVIDIA) mientras que las activaciones permanecen en 16 bits, y tanto los embeddings como las layer norms se conservan en BF16 para preservar precision en esas capas sensibles.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La model card remite a la model card original de Qwen para esos detalles. La innovacion tecnica destacable de esta variante es precisamente el esquema de cuantizacion NVFP4 con evaluacion de precision publicada: el autor reporta divergencia KL y acuerdo top-1 frente al modelo BF16 en tres conjuntos (WikiText-2, chat y texto held-out), lo que permite cuantificar la perdida de fidelidad de la cuantizacion.

## Capacidades

- Generacion de texto y codigo en el dominio de programacion, heredadas del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento tecnico y conversacion multi-turno en formato instruct.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen2.5-Coder-Instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero no se detalla aqui).
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente en esta ficha.
- Modo thinking, vision o audio: no disponibles en esta variante.
- Inferencia compatible con text-generation-inference y endpoints compatibles segun los tags del repositorio.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y explicar codigo en conversaciones multi-turno, integrandose en extensiones de editor mediante la API de transformers o TGI. Su tamano cuantizado (2,184 GB) facilita el despliegue en GPUs con soporte NVFP4.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling heredado del modelo base, puede invocarse para generar tests, parches o revisiones automatizadas dentro de flujos de integracion.
- Chat tecnico de atencion al desarrollador: conversaciones sobre APIs, errores de compilacion y documentacion, aprovechando el formato instruct y el contexto del modelo base.
- Evaluacion de cuantizacion NVFP4: este checkpoint sirve como referencia para medir el impacto de NVFP4 en modelos de codigo de 3B, comparando las metricas KL y top-1 publicadas frente a BF16 en tareas propias.
- Prototipado en GPUs Blackwell: despliegue en entornos con aceleradores NVIDIA que soporten NVFP4 para validar latencia y throughput antes de escalar a modelos mayores.
- Generacion de documentacion tecnica y comentarios de codigo: el modelo puede redactar docstrings y explicaciones a partir de fragmentos de codigo, en un entorno de bajo consumo de memoria.
- Educacion y tutoria de programacion: respuestas explicativas sobre conceptos y ejercicios, con la ventaja de un checkpoint ligero que cabe en una sola GPU.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 en modo W4A16:

| Metrica | Xylolabs NVFP4 (2,184 GB) |
|---|---|
| WikiText-2 KL | 0.017687 |
| WikiText-2 top-1 | 93.22% |
| Chat KL | 0.015892 |
| Chat top-1 | 94.49% |
| Held-out KL | 0.017772 |
| Held-out top-1 | 93.25% |
| Answer check | 26/33 (BF16: 26/33) |

No se han publicado en la informacion disponible resultados de benchmarks estandar de codigo (HumanEval, MBPP, GSM8K, MMLU) para esta variante cuantizada. El autor remite a BENCHMARKS.md y accuracy-by-size.csv del repositorio para comparaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,184 GB en disco; en inferencia W4A16 se requiere aproximadamente esa cantidad mas el overhead de activaciones y KV cache, por lo que se estima un rango de 3 a 5 GB de VRAM segun longitud de contexto y batch (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell). El formato NVFP4 puede no ser ejecutable en GPUs anteriores sin emulacion o conversion.
- Cabe en GPU consumer: no disponible de forma directa, ya que las GPUs consumer actuales no soportan NVFP4 de forma nativa; seria necesario convertir el checkpoint a otro formato.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags. No se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 | 3B (base) | No disponible | NVFP4 (W4A16) | other | Hugging Face, 88 descargas |
| Qwen/Qwen2.5-Coder-3B-Instruct (BF16) | 3B | No disponible aqui | BF16 | Qwen license (segun modelo base) | Hugging Face, modelo oficial |
| Otras cuantizaciones GGUF/AWQ de Qwen2.5-Coder-3B | 3B | No disponible | GGUF, AWQ, GPTQ | Segun autor de la cuantizacion | Hugging Face (comunidad) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de esta variante frente a modelos de distinto origen. La diferencia clave frente al BF16 oficial es el formato NVFP4 y el menor tamano en disco (2,184 GB), con la contrapartida de requerir hardware compatible con NVFP4.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medible: KL de aproximadamente 0.016-0.018 y acuerdo top-1 del 93-94% frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- El formato NVFP4 requiere hardware NVIDIA compatible (Blackwell o posterior); en GPUs anteriores puede no ser ejecutable sin conversion.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas de razonamiento complejo o codigo poco comun.
- La licencia es "other" y remite a LICENSE y NOTICE del repositorio; es necesario revisar las condiciones antes de uso comercial, ya que puede heredar restricciones del modelo base Qwen.
- No se dispone de informacion sobre idiomas soportados ni longitud de contexto en esta ficha; deben consultarse en la model card del modelo base.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El modelo tiene un numero muy bajo de descargas (88) y cero likes, por lo que su validacion en produccion por parte de la comunidad es limitada.
- No se han publicado benchmarks estandar de codigo para esta variante cuantizada, solo metricas de fidelidad frente a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/NOTICE
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
