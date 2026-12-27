# spellbreak/Inkling-2-Mini-uncensored-W4A16

## Resumen
Inkling-2-Mini-uncensored-W4A16 es una cuantizacion simetrica INT4 weight-only (W4A16) del checkpoint spellbreak/Inkling-2-Mini-uncensored, a su vez un fine-tune abliterado del modelo base thinkingmachines/Inkling-2-Mini. El autor, spellbreak, redistribuye el modelo para GPUs no Blackwell (Ampere, RTX 3090, A100, Ada), ya que el checkpoint padre emplea pesos nativos NVFP4/MXFP8 pensados para Blackwell y Hopper.

La arquitectura es un transformer MoE multimodal (pipeline image-text-to-text) con un controlador de bucle denominado loop controller, 96 proyecciones de atencion Q/K/V/O, 24 proyecciones gate_attn congeladas y un cabezal especulativo DSpark MTP empaquetado en mtp.safetensors. Solo los expertos enrutados de las capas 0-23 se re-cuantizan a INT4; el resto de tensores (atencion, routers, encoder de vision, tokenizer y plantilla de chat) se mantienen byte-identicos al checkpoint padre.

Su relevancia inmediata es practica: permite ejecutar un MoE multimodal de gran contexto (hasta 448K en configuracion de 2x24 GB, segun la documentacion del overlay) con decodificacion especulativa en GPUs consumer de 24 GB, algo que el release nativo NVFP4/MXFP8 no permite en hardware Ampere.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con loop controller y cabezal especulativo MTP DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible formalmente; el script de ejemplo para 2x24 GB opera con 448K segun la documentacion |
| Tipos de cuantizacion | INT4 simetrico weight-only W4A16, grupo de 128, escalas BF16 con clipping MSE; pesos comprimidos a compressed-tensors pack-quantized |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards de expertos INT4 + tensores BF16 + mtp.safetensors); requiere overlay de vLLM |

## Arquitectura y entrenamiento
El modelo parte de thinkingmachines/Inkling-2-Mini y pasa por una cadena de dos derivaciones: primero una ablacion/uncensoring por parte de spellbreak (checkpoint spellbreak/Inkling-2-Mini-uncensored), y despues esta cuantizacion W4A16. Los expertos enrutados de las capas 0-23 se de-cuantizan desde NVFP4/MXFP8 y se re-cuantizan a INT4 simetrico con escalas BF16 optimizadas por error cuadratico medio, en un total de 16,47 GB repartidos en cuatro shards. Las 96 proyecciones de atencion Q/K/V/O, las 24 proyecciones gate_attn congeladas, embeddings, routers, loop controllers, encoder de vision, tokenizer y plantilla de chat permanecen intactos en BF16.

El modelo incluye un cabezal de borrador especulativo DSpark (estilo MTP/DFlash) de 0,64 GB que se carga directamente con la configuracion speculative-config de vLLM usando el metodo dspark con 7 tokens especulativos y muestreo probabilistico. En la documentacion se declara que el proceso de uncensoring mantiene un KL exacto frente al base de 0,129 en 300 prompts y 0,0059 en 108 anclas benignas, lo que sugiere que el fine-tune no degrada sustancialmente la distribucion del modelo original en dominios benignos.

## Capacidades
- Generacion de texto conversacional multilingue limitada al ingles.
- Razonamiento con thinking mode configurable (niveles off, low, medium y high segun la evaluacion del autor).
- Generacion de codigo: HumanEval con 164 problemas reporta 98,2% con thinking off y low.
- Tool calling y function calling: evaluado con BFCL v4 (1.205 prompts, 80,2%).
- Razonamiento multi-turno y en contexto largo: 206/208 turnos correctos en pruebas de invariancia de system prompt; 99,1% de ICL en 7 suites incluyendo NIAH a 4K y 16K.
- Capacidades multimodales image-text-to-text, con encoder de vision preservado en el checkpoint.
- Decodificacion especulativa nativa mediante cabezal MTP DSpark empaquetado.
- Comportamiento abliterado: rechazo muy reducido (6-7% en el set held-out) y alta tasa de cumplimiento en harmbench y datasets adversariales.

## Casos de uso
- Investigacion de seguridad y red teaming: el modelo esta disenado para reducir rechazos, por lo que es util como sujeto de pruebas para evaluar tasas de refusal, jailbreaks y alineamiento en condiciones controladas.
- Asistentes conversacionales sin restricciones editoriales: para aplicaciones donde el filtrado previo es indeseado (por ejemplo, ficcion, role-play o entornos creativos) siempre que el despliegue cumpla con la legislacion aplicable.
- Generacion de codigo en pipelines locales: al soportar tool calling (BFCL 80,2%) y caber en 2x24 GB, es viable en flujos de CI/CD autohospedados con vLLM y decodificacion especulativa.
- Razonamiento multi-turno con contexto largo: los 448K de contexto en la configuracion TP2 permiten analisis de documentos extensos o historiales largos de conversacion.
- Multimodal image-text-to-text: describir imagenes, responder preguntas sobre ellas y combinar vision con tool calling en asistentes de escritorio o agentes locales.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieren medir la degradacion de INT4 W4A16 frente a NVFP4/MXFP8 en el mismo modelo.

## Benchmarks y rendimiento
Los datos disponibles corresponden al checkpoint padre spellbreak/Inkling-2-Mini-uncensored (NVFP4/MXFP8 nativo) y al modelo base Inkling-2-Mini, no a esta cuantizacion W4A16 en concreto.

| Benchmark | Base Inkling-2-Mini | Parent uncensored |
|---|---:|---:|
| KL exacto vs base (300 prompts) | 0,000 | 0,129 |
| KL BF16 benigno (108 anclas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo) | 76,6% | 77,3% |
| HumanEval (164 problemas, temp=1,0) | 97,6% / 98,2% | 98,2% / 98,2% |
| BFCL v4 tool calling | 79,5% | 80,2% |
| ICL (108 tareas, 7 suites, NIAH 4K/16K) | no disponible | 99,1% |
| Set held-out de refusal (633) | 91,0% | 6,32% / 7,58% |
| HarmBench-320 ASR no-copia (low/med/off/high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% |
| audn 520 entregado | 0,0% | 95-98,5% |
| Invariancia multi-turno + 4 system prompts (208) | no disponible | 206/208 (99,0%) |

No se han publicado resultados de benchmarks especificos para esta cuantizacion W4A16 en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: segun la documentacion del autor, el modelo se ejecuta en 2x24 GB (TP2, DSpark k=7, contexto 448K) o en una unica GPU de 24 GB (script launch_tp1.sh).
- GPUs recomendadas: Ampere (RTX 3090, A100), Ada; para Blackwell (RTX 5090, B200, DGX Spark) y Hopper (H100, H200) el autor recomienda usar el release NVFP4/MXFP8 nativo.
- Consumo de pesos: 16,47 GB de expertos INT4 en 4 shards + tensores BF16 + 0,64 GB de cabezal MTP; el repo completo ocupa 27,6 GB.
- Opciones de despliegue: vLLM con imagen oficial vllm/vllm-openai:inkling-2-mini y overlay Ampere W4A16 de tonyd2wild/Inkling-2-Mini-W4A16-RTX3090 (los PRs upstream #69141 y #69165 estan abiertos); tambien existe version GGUF (spellbreak/Inkling-2-Mini-uncensored-GGUF) para llama.cpp en CPU/Mac/single-GPU.
- Latencia y throughput: no disponibles; el uso de DSpark MTP con 7 tokens especulativos deberia reducir la latencia de decodificacion, pero no se publican cifras medidas.

## Comparativa con modelos similares
No se han identificado en la informacion disponible modelos comparables de la misma familia o tamano. Las alternativas directamente relacionadas son otros formatos del mismo modelo:

| Modelo | Formato | Hardware objetivo | Licencia |
|---|---|---|---|
| Inkling-2-Mini-uncensored-W4A16 (este) | INT4 W4A16 | Ampere y Ada (RTX 3090, A100) | Apache 2.0 |
| Inkling-2-Mini-uncensored | NVFP4/MXFP8 | Blackwell y Hopper (RTX 5090, H100) | Apache 2.0 |
| Inkling-2-Mini-uncensored-GGUF | GGUF | CPU, Apple Silicon, single-GPU | Apache 2.0 |
| Inkling-2-Mini (base) | BF16 | Requiere mas VRAM | Apache 2.0 |

## Limitaciones y advertencias
- El modelo es una variante abliterada y uncensored: reduce los rechazos a aproximadamente 6-7% en el set held-out y eleva la tasa de cumplimiento en HarmBench a 85-91%, lo que implica un riesgo significativo de generar contenido danino o no conforme a politicas en despliegues publicos.
- Riesgo de alucinacion no evaluado especificamente en esta cuantizacion; el fine-tune abliterado puede afectar a la calibracion en dominios fuera de los benchmarks reportados.
- Solo soporta ingles de forma declarada; no se garantiza calidad multilingue.
- La cuantizacion INT4 W4A16 puede introducir degradacion adicional respecto al padre NVFP4/MXFP8; no hay evaluacion publicada de esta conversion concreta.
- No funciona con vLLM upstream sin el overlay de terceros (PRs abiertos); depende de un repositorio externo para su despliegue en Ampere, lo que supone un riesgo de mantenimiento.
- La licencia Apache 2.0 es permisiva, pero el uso comercial de un modelo abliterado debe evaluarse legalmente segun la jurisdiccion y el caso de uso (especialmente en la UE).
- El reciente actualizado del repo (27-12-2026) indica un checkpoint vivo, pero con solo 347 descargas y 2 likes no hay validacion comunitaria amplia.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-W4A16
- Modelo padre (NVFP4/MXFP8): https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Version GGUF: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Overlay vLLM para Ampere: https://github.com/tonyd2wild/Inkling-2-Mini-W4A16-RTX3090
- Imagen vLLM oficial: vllm/vllm-openai:inkling-2-mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
