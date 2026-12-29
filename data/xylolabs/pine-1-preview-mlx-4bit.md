# Xylolabs/Pine-1-Preview-MLX-4bit

## Resumen

Pine-1-Preview-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Pine-1-Preview de Xylolabs, distribuida en formato MLX para ejecucion en Apple Silicon. El modelo base es un MoE multimodal de 35B parametros totales con 3B activos (35B-A3B), afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, codigo y uso de herramientas, con soporte adicional de coreano. La cuantizacion reduce el peso de 61,15 GB (8 bits) a 36,15 GB (4 bits), lo que permite ejecutarlo en Macs de 48 a 64 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra una cuantizacion selectiva por modulo: los expertos enrutados usan 4/5 bits, el modulo PLE usa 4 bits, y atencion, DeltaNet, embeddings y LM head se mantienen en 8 bits, mientras que normas, routers y vision permanecen en BF16/FP32. El resultado es una perdida de fidelidad medida (KL de 0,032 en WikiText-2 frente a BF16, con 92,38 % de acuerdo top-1) que hace viable desplegar un MoE de 35B en hardware de consumo Apple.

El modelo conserva la arquitectura hibrida del base: 40 capas que combinan Gated DeltaNet y atencion dispersa, 256 expertos, una tabla de n-gramas de 20B, codificador de vision y decodificacion especulativa MTP nativa. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + atencion dispersa), multimodal con codificador de vision y tabla n-grama de 20B |
| Parametros totales | 35B (modelo base 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (expertos 4/5-bit affine con group_size=64, PLE 4-bit, atencion/DeltaNet/embeddings/LM head 8-bit, normas/routers/vision BF16/FP32) |
| Idiomas soportados | ingles y coreano (no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Pine-1-Preview se construye sobre Qwen/Qwen4-35B-A3B, un MoE de 35B parametros con 3B activos. La arquitectura combina 40 capas hibridas que alternan Gated DeltaNet (una variante de atencion lineal/SSM) y atencion dispersa, con 256 expertos enrutados y una tabla de n-gramas de 20B parametros. Incluye un codificador de vision para tareas multimodales y un drafter MTP (multi-token prediction) nativo que permite decodificacion especulativa. El modelo fue afinado por Xylolabs para razonamiento, generacion de codigo y uso de herramientas, con soporte anadido de coreano.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Esta version concreta es una cuantizacion MLX de 4 bits del checkpoint Pine-1-Preview (`a9d6b78afa0d`) con vision en BF16, PLE en BF16 y un drafter MTP en 8 bits; la cuantizacion se aplica de forma selectiva por tipo de modulo, tal como se detalla en la tabla de especificaciones.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento matematico y de proposito general (evaluado en AIME 2026, GPQA Diamond, MMLU-Pro, SuperGPQA).
- Generacion y comprension de codigo (LiveCodeBench v6, HumanEval+).
- Procesamiento de imagenes mediante codificador de vision (el modelo base es multimodal).
- Seguimiento de instrucciones (IFEval, IFBench).
- Uso de herramientas y automatizacion de tareas (AutomationBench).
- Decodificacion especulativa mediante drafter MTP nativo (con `oMLX >= 0.8.6rc1`).
- Capacidades de agente y razonamiento multi-paso, con soporte de "agentes de codigo" mediante prompt de inicio rapido documentado.
- No se mencionan de forma explicita el modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: ejecutar el modelo con `mlx-lm` u `oMLX` en un Mac de 48-64 GB para autocompletado, revision y generacion de codigo sin depender de la nube, aprovechando la cuantizacion de 4 bits que reduce el peso a 36,15 GB.
- Procesamiento de documentos con imagenes: al conservar el codificador de vision en BF16, el modelo puede describir capturas, diagramas o tablas en flujos de trabajo de oficina, siempre que se use `oMLX` con soporte de vision.
- Agente de automatizacion de tareas: integrable con flujos tipo Zapier o herramientas CLI mediante function calling; el modelo obtiene 26,7 % en AutomationBench (Zapier 60Q), por lo que es adecuado para tareas moderadas y no criticas.
- Atencion al cliente en coreano e ingles: conversaciones multi-turno en ambos idiomas, con la advertencia de que el contexto maximo no esta documentado y debe verificarse.
- Razonamiento tecnico asistido: apoyo en resolucion de problemas de matematicas y ciencias (83,3 % en AIME 2026, 86,4 % en GPQA Diamond) para investigacion interna o prototipado.
- Evaluacion de modelos en entornos sin GPU: investigadores que necesiten probar un MoE de 35B-A3B en hardware Apple sin acceso a A100/H100, usando MLX como backend.
- Despliegue en produccion local para privacidad: al ejecutarse integramente en el Mac, los datos no salen del dispositivo, lo que resulta adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (modelo base Pine-1-Preview frente a alternativas):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3 % / 86,4 % | 90,0 % / 86,9 % | 93,3 % / 80,3 % | 93,3 % / 85,1 % |
| MMLU-Pro / SuperGPQA | 83,6 % / 64,8 % | 82,7 % / 59,8 % | 80,4 % / 59,8 % | 84,6 % / 66,5 % |
| LiveCodeBench v6 / HumanEval+ | 53,7 % / 92,1 % | 71,4 % / 94,5 % | 55,4 %† / 95,1 % | 56,6 % / 91,8 % |
| IFEval (EN) / IFBench | 90,4 % / 50,9 % | 96,3 % / 86,9 % | 86,7 % / 81,1 % | 89,6 % / 45,9 % |
| CLIcK / KMMLU-Pro / KoBALT | 79,8 % / 70,2 % / 55,1 % | 90,8 % / 75,6 % / 65,4 % | 84,9 % / 72,5 % / 58,9 % | 82,7 % / 72,2 % / 60,1 % |
| AutomationBench (Zapier 60Q) | 26,7 % | 13,3 % | 1,7 % | 46,7 % |
| KoBALT-700 CJK Leak ↓ | 8,7 % | 13,7 % | 28,1 % | 59,4 % |

Fidelidad de la cuantizacion MLX 4-bit frente a BF16 (medido en PyTorch fp32):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 61,15 GB | 0,011627 | 95,37 % | 0,013437 | 0,011742 | 95,90 % |
| MLX 4-bit | 36,15 GB | 0,032334 | 92,38 % | 0,035053 | 0,038608 | 92,31 % |

Notas del autor: HumanEval+ y LiveCodeBench fueron recalificados tras un fallo de evaluacion; en LiveCodeBench Pine-1-Preview baja de 57,7 % a 53,7 %. La marca † puede estar infravalorada por el evaluador anterior. En el examen CSAT 2027 (358 preguntas de texto) el modelo obtiene 271,4 frente a Solar 327,7, Qwen4 304,4 y Mi:dm 303,7.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 36,15 GB para la cuantizacion 4 bits; el autor recomienda Macs con 48 a 64 GB o mas. En Macs de 96 GB sugiere la version MLX-8bit (61,15 GB).
- En Macs de 48 GB se puede activar `qwen4_ple_ssd_offload` en `oMLX` para descargar el modulo PLE a SSD.
- GPU recomendadas: Apple Silicon con 48-64 GB de memoria unificada (M-series Pro/Max/Ultra). No se ha documentado despliegue en GPU NVIDIA para esta cuantizacion MLX.
- Despliegue: `mlx-lm` (commit fijado 7b35ab57159442082a64f0a8282ea61b4940cd17 con MLX 0.32.5 o superior) para texto; `oMLX >= 0.8.6rc1` para vision, offload de PLE y MTP. El modelo base dispone de versiones GGUF y para vLLM 0.36.0 o nightly.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pine-1-Preview (base de esta ficha) | 35B-A3B | no disponible | 83,6 % | 92,1 % | Apache 2.0 | Hugging Face (GGUF, MLX 8/4-bit) |
| Qwen4-35B-A3B | 35B-A3B | no disponible | 84,6 % | 91,8 % | no disponible | Hugging Face |
| Solar Mini 4.5 | 34B-A3B | no disponible | 82,7 % | 94,5 % | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | 80,4 % | 95,1 % | no disponible | no disponible |

En automatizacion, Pine-1-Preview (26,7 %) supera a Solar Mini 4.5 (13,3 %) y Mi:dm K 3.0 Pro (1,7 %), pero queda por debajo de Qwen4-35B-A3B (46,7 %). En coreano (KMMLU-Pro, KoBALT) Solar Mini 4.5 lidera; Pine-1-Preview queda cerca de Qwen4 y por encima de Mi:dm en KoBALT. La cuantizacion MLX 4-bit es especifica de Apple Silicon y no tiene equivalente directo en las alternativas listadas.

## Limitaciones y advertencias

- Alucinacion: no se documentan tasas, pero al ser un modelo afinado sobre Qwen4-35B-A3B, persisten los riesgos habituales de los LLM en razonamiento y hechos.
- Sesgos: no se ha publicado analisis de sesgos; el soporte linguistico se limita a ingles y coreano (no se detalla la lista completa).
- Contexto maximo no disponible: no se puede planificar el uso en conversaciones largas sin verificar la ventana real.
- Restricciones de licencia: Apache 2.0 permite uso comercial; revisar NOTICE y las condiciones del modelo base (Qwen4-35B-A3B) por si anaden requisitos adicionales.
- Rendimiento inferior al modelo base Qwen4 en varias tareas (AIME 2026: 83,3 % frente a 93,3 %; LiveCodeBench v6: 53,7 % frente a 56,6 %); usar con cautela en contextos que exijan maximas cotas de razonamiento o codigo.
- Caveats de produccion: la cuantizacion 4-bit pierde fidelidad (KL 0,032) y el top-1 cae a 92,38 %, por lo que se recomienda validar tareas sensibles. Requiere versiones especificas de MLX y `mlx-lm` (o `oMLX` para vision), lo que complica el despliegue en entornos gestionados.
- El benchmark de coreano muestra una fuga CJK (8,7 %) inferior a la de Qwen4 (59,4 %), pero no nula; conviene revisar salidas en ese idioma.
- Los resultados del examen CSAT 2027 son inferiores a los de Solar y Qwen4, lo que sugiere cierta debilidad en razonamiento academico coreano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Version GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-preview-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de Xylolabs: https://xylolabs.com/en/
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
