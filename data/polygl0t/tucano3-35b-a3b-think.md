# Polygl0t/Tucano3-35B-A3B-Think

## Resumen

Tucano3-35B-A3B-Think es un modelo de razonamiento de tipo mixture-of-experts (MoE) desarrollado por Polyglot (Universidad de Bonn), orientado principalmente al portugues. Se construye a partir de Tucano3-35B-A3B-Base mediante SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento y posterior optimizacion de preferencias con APO sobre unas 339.000 parejas. El modelo escribe una traza de razonamiento en portugues entre etiquetas think antes de emitir la respuesta final, y el modo de razonamiento esta activado por defecto sin interruptor para desactivarlo.

Con 33.854.190.208 parametros totales y unos 2,65B activos por token, emplea una arquitectura hibrida decoder-only con atencion completa en 10 capas y atencion lineal en las otras 30, 256 expertos enrutados por capa con top-8 y un experto compartido. Su ventana de contexto alcanza los 131.072 tokens y su tokenizador (Tucano, 51.440 tokens) esta disenado con foco en portugues. Es relevante porque ofrece razonamiento de calidad en portugues con coste de inferencia reducido frente a modelos densos del mismo tamano, bajo licencia Apache 2.0 y con registros de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido decoder-only con mixture-of-experts (`Qwen3_5MoeForCausalLM`) |
| Parametros totales | 33.854.190.208 |
| Parametros activos | ~2,65B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (original), FP8 (variante), GGUF BF16 / Q8_0 / Q4_K_M (variante) |
| Idiomas soportados | Portugues (principal), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes FP8 y GGUF |
| Capas / tamano oculto | 40 / 2.048 |
| Atencion | 16 cabezas de consulta, 2 de KV (GQA), head dim 256; atencion completa en 10 capas (cada cuarta), lineal en 30 |
| Mezcla de expertos | 256 expertos enrutados por capa, top-8 por token, tamano de experto 512, mas experto compartido de 512 |
| Vocabulario | 51.440 tokens (tokenizador Tucano), embeddings de entrada/salida no atados |
| Precisión de entrenamiento | BF16 con matmuls TF32 |
| Librerias probadas | `transformers>=5.14.0`, `vllm>=0.28.0` |
| Plantilla de chat | Estilo ChatML (`<\|im_start\|>role` ... `<\|im_end\|>`) |
| Tokens especiales | `<\|im_start\|>` (BOS, id 1), `<\|im_end\|>` (EOS, id 2), `<\|pad\|>` (id 49109), `<\|unk\|>` (id 0) |
| Tamano del repo | 67,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido decoder-only que combina atencion completa en 10 de sus 40 capas (una de cada cuatro) con atencion lineal en las 30 restantes, lo que reduce el coste computacional en secuencias largas. La atencion usa GQA con 16 cabezas de consulta y 2 de KV, head dim 256. La capa MoE cuenta con 256 expertos enrutados por capa, top-8 por token, tamano de experto 512 y un experto compartido adicional de 512. El contexto de 131.072 tokens se logra mediante escalado RoPE lineal con factor 8, `rope_theta` = 10.000.000 y factor rotacional parcial de 0,25. Los embeddings de entrada y salida no estan atados y el tokenizador Tucano (51.440 tokens) esta optimizado para portugues.

El entrenamiento parte de Tucano3-35B-A3B-Base y aplica SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset `Polygl0t/gigaverbo-v3-sft`), seguido de optimizacion de preferencias APO sobre unas 339.000 parejas (`Polygl0t/gigaverbo-v3-preferences`). El modelo se entreno en precision mixta BF16 con matmuls TF32. La traza de razonamiento se genera en portugues y la plantilla de generacion termina con `<|im_start|>assistant\n` seguido de la etiqueta think de apertura, de modo que el modelo inicia la traza automaticamente. Los registros de entrenamiento por paso y las especificaciones se publican en la carpeta `logs/` del repositorio.

## Capacidades

- Generacion de texto en portugues e ingles, con foco en portugues.
- Razonamiento multi-paso mediante traza de pensamiento en portugues (etiquetas think), activada por defecto.
- Seguimiento de instrucciones y conversacion multi-turno con plantilla estilo ChatML.
- Tokenizacion eficiente en portugues gracias al tokenizador Tucano.
- Contexto extendido de hasta 131.072 tokens para documentos largos y conversaciones extensas.
- Capacidad de codigo (el modelo declara soporte de codigo entre sus idiomas).
- Inferencia economica gracias al enrutamiento MoE (solo ~2,65B parametros activos por token).
- No se indica soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en portugues: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos y documentacion de producto en la misma ventana.
- Asistentes de razonamiento en portugues: la traza de pensamiento en portugues hace al modelo adecuado para tutoria educativa y explicaciones paso a paso en ese idioma.
- Generacion y revision de codigo en entornos lusofonos: el soporte de codigo y el contexto largo permiten analizar repositorios o fragmentos extensos y proponer cambios.
- Procesamiento de documentos largos en portugues: resumen, extraccion de informacion y preguntas sobre contratos, informes o articulos que superen decenas de miles de tokens.
- Despliegue en infraestructura limitada: al activar solo ~2,65B parametros por token, el coste de inferencia es una fraccion del de un modelo denso de 34B, lo que facilita servir el modelo en GPUs de gama media con cuantizacion GGUF o FP8.
- Evaluacion e investigacion reproducible: los registros de entrenamiento publicados en `logs/` y los datasets abiertos permiten reproducir y auditar el proceso de SFT y APO.
- Chat conversacional en ingles: aunque el foco es portugues, el modelo declara soporte de ingles para instrucciones y conversacion.

## Benchmarks y rendimiento

El modelo se evalua en BF16 sobre nueve benchmarks de portugues con la misma configuracion de harness frente a seis modelos open-weight de otros laboratorios (con razonamiento activado). En la informacion proporcionada solo aparecen de forma completa los nombres de algunos comparadores (S5-nano, LFM2.5-24B-A2B, NVIDIA-Nemotron-3-Nano-30B-A3B-BF16); la tabla de resultados por benchmark esta truncada, por lo que no se dispone de las puntuaciones numericas.

| Benchmark | Tucano3-35B-A3B-Think | S5-nano | LFM2.5-24B-A2B | NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |
|---|---|---|---|---|
| Puntuaciones por benchmark | no disponible (tabla truncada en la informacion) | no disponible | no disponible | no disponible |
| Media de los nueve benchmarks | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 68 GB de pesos mas overhead de activaciones y KV cache; requiere al menos 80 GB para inferencia comoda.
- VRAM estimada en FP8: aproximadamente 34 GB de pesos, viable en GPUs con soporte nativo FP8 (H100, H200, L40S, etc.).
- VRAM estimada en GGUF Q4_K_M: aproximadamente 17-20 GB, lo que permite ejecucion en GPUs consumer de 24 GB (RTX 4090, RTX 3090).
- GPUs recomendadas: A100 80GB, H100 80GB o H200 para BF16; L40S o H100 para FP8; RTX 4090/3090 para cuantizaciones GGUF bajas.
- Opciones de despliegue: `transformers>=5.14.0`, `vllm>=0.28.0` (BF16 y FP8), llama.cpp y aplicaciones compatibles con GGUF (BF16, Q8_0, Q4_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tucano3-35B-A3B-Think | 33,9B | ~2,65B | 131.072 | Apache 2.0 | safetensors, FP8, GGUF |
| S5-nano | no disponible | no disponible | no disponible | no disponible | no disponible |
| LFM2.5-24B-A2B | 24B (segun nombre) | ~2B (segun nombre) | no disponible | no disponible | no disponible |
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B (segun nombre) | ~3B (segun nombre) | no disponible | no disponible | BF16 |

Los datos de rendimiento comparativo por benchmark no estan disponibles en la informacion proporcionada (tabla truncada). La comparativa se limita a parametros y formato segun los nombres de los modelos citados en la model card.

## Limitaciones y advertencias

- El razonamiento esta activado por defecto y no existe interruptor para desactivarlo; toda respuesta incluye una traza de pensamiento en portugues, lo que incrementa el numero de tokens generados y la latencia.
- El modelo esta orientado principalmente al portugues; su rendimiento en otros idiomas distintos del portugues e ingles no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas factuales.
- Sesgos conocidos no documentados en la informacion proporcionada.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar los terminos de los datasets de entrenamiento citados.
- El tamano del repositorio (67,7 GB) y los requisitos de VRAM en BF16 (~68 GB) limitan el despliegue a infraestructura de gama alta salvo que se use FP8 o GGUF.
- El modelo depende de versiones concretas de librerias (`transformers>=5.14.0`, `vllm>=0.28.0`); versiones anteriores pueden no soportar la arquitectura `Qwen3_5MoeForCausalLM`.
- No se indica soporte de tool calling, vision ni audio, por lo que no es adecuado para pipelines que requieran esas capacidades sin verificar previamente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Base
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think-FP8
- Variante GGUF: https://huggingface.co/Polygl0t/Tucano3-35B-A3B-Think-GGUF
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper (arXiv): https://arxiv.org/abs/2603.03543
