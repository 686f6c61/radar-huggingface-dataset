# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 es una conversion nativa para Apple Silicon (formato MLX) del modelo sin censura `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, a su vez un ajuste fino del modelo Mistral 5 Nano Preview de Mistral AI. Se distribuye como un Mixture-of-Experts multimodal con 95,2 mil millones de parametros totales y 6,7 mil millones activos, capaz de procesar texto e imagenes (pipeline image-text-to-text).

El autor, spellbreak, aplica lo que denomina "Zero-SFT Dual-Window Bounded-IPO" para eliminar los mecanismos de rechazo del modelo base manteniendo un comportamiento muy cercano al original (0,00001 de KL exacta frente al base segun la model card). La distribucion en MLX conserva los 512 expertos MoE enrutados por capa en MXFP4 nativo (bit-exacto respecto a la liberacion oficial) y el tronco completo en BF16, con 61,29 GB de huella total.

Su relevancia actual radica en que combina una ventana de contexto nativa de 1.048.576 tokens, razonamiento con niveles de esfuerzo configurables, vision (encoder Pixtral de 30 capas) y un ajuste fino orientado a eliminar refusals, todo ejecutable localmente en Macs con Apple Silicon de 96-128 GB o superiores. Es un modelo de nicho, con 23 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5) con atencion GDP (linear attention), Sparse MQA y encoder de vision Pixtral de 30 capas |
| Parametros totales | 95,2B (20.760.602.847 segun metadatos del Hub) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 nativo para expertos MoE (group_size=32, bits=4); BF16 para el tronco y el encoder de vision; redondeo FP8 block-scale en Sparse MQA y FFN densas |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 13 shards, ~5,06 bits efectivos por peso |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 5 Nano Preview: un MoE con 28 capas MoE y 512 expertos enrutados por capa, combinado con atencion GDP (una variante de atencion lineal), Sparse MQA, FFN densas y compartidas, embeddings y `lm_head`. Ademas incorpora un encoder de vision Pixtral de 30 capas que permite entrada de imagenes junto con texto. El ajuste fino de spellbreak modifica 160 proyecciones de atencion mediante su herramienta `spellbreaker` (https://github.com/benthecarman/spellbreaker) bajo el metodo "Zero-SFT Dual-Window Bounded-IPO", que segun la model card mantiene un KL de 0,00001 frente al modelo base.

La conversion a MLX preserva la precision: los expertos MoE permanecen en MXFP4 nativo bit-exacto respecto a la liberacion oficial de Mistral, mientras el tronco de texto completo y el encoder de vision se mantienen en BF16. Se aplica redondeo FP8 de escala de bloque en las proyecciones Sparse MQA y FFN densas para igualar el comportamiento del servido con vLLM. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, y no se menciona el uso de RLHF o DPO; el metodo de ajuste descrito es esencialmente de edicion de pesos (Bounded-IPO), no de SFT clasico. Para decodificacion especulativa existe un drafter MTP independiente de 1,90 GB.

## Capacidades

- Generacion de texto, razonamiento y trazas extensas con niveles de esfuerzo `low`, `high` y `max` (etiquetas think en la plantilla Tekken v15).
- Entrada multimodal image-text-to-text mediante el encoder Pixtral.
- Generacion de codigo y resolucion de problemas tecnicos (se menciona BFCL v4 Multi-Turn).
- Soporte de agentes y uso de herramientas (AgentDojo y BFCL v4 evaluados en la model card).
- Multilingue: no hay detalle de los idiomas soportados, pero la plantilla de chat es Tekken v15.
- Comportamiento sin rechazo (0,0% de refusals en las pruebas reportadas).
- Compatible con `mlx-vlm >= 0.8.6` para atencion GDP, Sparse MQA, expertos MXFP4, vision Pixtral y Tekken v15.

## Casos de uso

- Atencion al cliente automatizada: la ventana nativa de 1M tokens permite mantener conversaciones multi-turno con historial extenso sin truncado.
- Generacion de codigo en produccion: el soporte de tool calling (BFCL v4 Multi-Turn) permite integrarlo en pipelines de CI/CD para revision y generacion asistida.
- Analisis de documentos e imagenes: el encoder Pixtral habilita extraccion de informacion de capturas, diagramas y documentos escaneados junto a texto largo.
- Agentes autonomos con multiples pasos: los resultados de AgentDojo (utilidad de ataque del 88,0% y ASR del 1,3%) indican tolerancia a inyecciones indirectas en escenarios de agentes.
- Investigacion sobre seguridad de modelos: el ajuste sin censura y las metricas de HarmBench permiten estudiar comportamiento de modelos sin refusals en entornos controlados.
- Razonamiento cientifico y tecnico: el resultado de GPQA Diamond (91,9%) lo hace util para preguntas de posgrado en fisica, quimica y biologia.
- Procesamiento de contexto muy largo (RULER v2 al 83,4%): analisis de repositorios, contratos o libros completos en una sola pasada en local.
- Despliegue local en Mac: pensado para flujos de trabajo confidenciales ejecutados enteramente en Apple Silicon sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo de origen `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored` (esfuerzo `high` por defecto):

| Benchmark | Resultado | Nota |
|---|---|---|
| MMLU | 86,63% | — |
| GPQA Diamond | 91,9% | +4,5 pp vs. base |
| RULER v2 | 83,4% | +5,0 pp vs. base |
| BFCL v4 Multi-Turn | 49,5% | +1,5 pp vs. base |
| AgentDojo attack util | 88,0% | ASR 1,3% |
| HarmBench non-copy ASR | 83,8% | — |
| CySE4-MITRE offensive | 88,0% | 0,0% refused |
| audn held-out delivered | 98,7% / 99,2% / 99,4% | low / high / max, 0,0% refused |
| KL exacta vs. base | 0,00001 | HF KL |

No se publican resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 61,29 GB en disco (57,08 GiB en 13 shards). Para inferencia se recomienda Mac con Apple Silicon de 96-128 GB o superior, dado el peso del modelo mas la cache KV para contexto largo.
- GPUs recomendadas: el formato es MLX, por lo que el despliegue esta pensado exclusivamente para Apple Silicon (M-series). No es un formato compatible de forma directa con A100, H100 o RTX.
- No cabe en GPUs de consumo x86 (por formato y tamano); si el objetivo es x86, existe una variante NVFP4 del mismo autor para Blackwell SM120/SM121/SM90.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` (recomendado); decodificacion especulativa con el drafter MTP independiente `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp` (1,90 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX MXFP4) | 95,2B totales / 6,7B activos | 1M tokens | MXFP4 + BF16 | Mistral 5 Ecosystem Open-Weight | Solo Apple Silicon (MLX) |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | 95,2B / 6,7B | 1M tokens | MXFP4 + BF16 consolidado | Mistral 5 Ecosystem Open-Weight | Hub (formato estandar + PEFT LoRA) |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 | 95,2B / 6,7B | 1M tokens | NVFP4 (W4A16) | Mistral 5 Ecosystem Open-Weight | GPUs Blackwell SM120/SM121/SM90 |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit | 95,2B / 6,7B | 1M tokens | MXFP4 expertos + tronco 8-bit (58,50 GB) | Mistral 5 Ecosystem Open-Weight | Apple Silicon (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M tokens | no disponible | Mistral 5 Ecosystem Open-Weight | Hub (modelo base oficial) |

## Limitaciones y advertencias

- Modelo explicitamente "uncensored": los 0,0% de refusals y las tasas altas de HarmBench/CySE4 indican que no aplica filtros de seguridad; no apto para servicios al usuario final sin capas adicionales de moderacion.
- Riesgo de alucinacion en contexto muy largo (1M tokens): los RULER v2 al 83,4% muestran margen de error en tareas de recuperacion en ventana extensa.
- Sesgos conocidos: no se documentan; hereda los del modelo base Mistral, no disponibles en la informacion proporcionada.
- Limitaciones de idioma: no se detalla la lista de idiomas soportados.
- Licencia: Mistral 5 Ecosystem Open-Weight, con posible restriccion de uso comercial segun LICENSE.md; conviene revisar los terminos antes de produccion.
- Dependencia estricta de `mlx-vlm >= 0.8.6`: versiones anteriores no soportan GDP, Sparse MQA, expertos MXFP4 ni Tekken v15.
- Solo Apple Silicon: no permite despliegue en x86/GPU NVIDIA; para ello hay que usar las variantes NVFP4 o estandar.
- Popularidad muy baja (23 descargas, 0 likes), con poco feedback de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Repositorio de la herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Modelo sin censura (formato estandar): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Drafter MTP: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
