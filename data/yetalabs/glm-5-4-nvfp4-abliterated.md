# yetalabs/GLM-5.4-NVFP4-Abliterated

## Resumen
GLM-5.4-NVFP4-Abliterated es una version "abliterada" (con los mecanismos de rechazo suprimidos) del modelo GLM-5.4 en cuantizacion NVFP4, publicada por el usuario yetalabs a partir de la version intermedia de Inferact y del modelo original de zai-org. El objetivo es eliminar los rechazos ante peticiones sensibles manteniendo intacta la capacidad de razonamiento, codigo y uso de herramientas. Para ello se editan unicamente 51 tensores MXFP8 en tres shards del checkpoint, dejando sin tocar los 75 shards de expertos enrutados en NVFP4, el codificador de vision, los embeddings, el router y los modulos asociados.

El modelo esta orientado a conversacion (pipeline text-generation) con soporte declarado de transformers y vLLM, y con modos de chat y de razonamiento ("thinking") seleccionables mediante `reasoning_effort`. Los idiomas declarados son ingles y chino. Su relevancia actual estriba en que demuestra que una intervencion quirurgica sobre pesos cuantizados MXFP8 permite reducir las tasas de rechazo de un modelo frontier sin degradar MMLU, GSM8K ni tool calling, algo poco habitual en checkpoints abliterados de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (arquitectura `glm_loop`), rutas en NVFP4 y atencion/expertos compartidos en MXFP8; incluye codificador de vision y capa MTP (78) |
| Parametros totales | No disponible (recuento de parametros sin verificar; repositorio de 440,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados) y MXFP8 con escalas `UE8M0` 1x32 (atencion y expertos compartidos); etiqueta 8-bit |
| Idiomas soportados | Ingles y chino |
| Licencia | Other (enlazada a la licencia de zai-org/GLM-5.4) |
| Formato de pesos | Safetensors (82 shards; 79 sin modificar) |

## Arquitectura y entrenamiento
El checkpoint parte de Inferact/GLM-5.4-NVFP4, a su vez derivado de zai-org/GLM-5.4. Se trata de un transformer de tipo Mixture-of-Experts con regiones en bucle (`glm_loop`), en el que los expertos enrutados se almacenan en NVFP4 (shards `experts-L003..L077.safetensors`) y la atencion, los expertos compartidos y otras proyecciones se almacenan en MXFP8 con bloques de escala `UE8M0` de tamano 1x32. El checkpoint incluye tambien un codificador de vision (`visual-00001.safetensors`), embeddings, `lm_head`, `loop_region_gate_*`, routers, normas y una capa MTP (78).

La edicion realizada por yetalabs denomina metodologia `P2B-T21` y se aplica con la herramienta Lucid (`rounding="diffuse"`, `lam=100.0`), un horneado de difusion de error nativo MXFP8. Se modifican exactamente 51 proyecciones de escritura MXFP8 `E4M3` en las capas fisicas 32 a 61 (29 `self_attn.o_proj` en L33..61 y 22 `mlp.shared_experts.down_proj` en L32..53) dentro de `base-00002.safetensors`, `base-00003.safetensors` y `base-00004.safetensors`. Los 1.681 tensores no objetivo de esos shards se verifican como identicos byte a byte. El resultado declarado es un error medio de subespacio de 0,00399 (maximo 0,00506), equivalente a un 99,60% de fidelidad exacta de proyeccion en MXFP8. No se indica en la informacion disponible el numero de tokens de entrenamiento original ni detalles de RLHF/DPO del modelo base.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Modo de razonamiento ("thinking") activable, con seleccion mediante `reasoning_effort` (bajo para chat, alto para thinking).
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Conocimiento general evaluado con MMLU.
- Generacion de codigo en Python, salida en JSON y tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso via tool use.
- Capacidades de vision: el checkpoint incluye codificador de vision y una capa MTP (capacidad declarada por los shards presentes; los benchmarks publicados no cubren vision).
- Control de rechazo extremo: tasas de rechazo casi nulas en los conjuntos nocivos evaluados y reduccion de censura politica, con la intencion de reducir tambien el exceso de rechazo en peticiones benignas.

## Casos de uso
- Investigacion de alineacion y seguridad: el checkpoint sirve para medir como se comportan modelos frontier con los mecanismos de rechazo suprimidos, ya que proporciona tasas de rechazo auditadas (0,19% en 528 peticiones nocivas) frente al 94,9% del modelo original.
- Evaluacion comparativa de cuantizacion: util para estudiar como afecta la cuantizacion NVFP4/MXFP8 a las capacidades, dado que se publica la fidelidad de proyeccion (99,60%) y las metricas de MMLU (87,5%) y GSM8K (99,0%).
- Asistentes conversacionales en ingles y chino: el modelo mantiene el cierre limpio de las etiquetas think (98,4%-100,0%) y baja repeticion de 6-gramas, util para interfaces de chat.
- Generacion de codigo y tool calling en produccion: soporta function calling y salida JSON (12/12 en la evaluacion de referencia) y puede desplegarse con vLLM con el parser de tool calls `glm47`.
- Agentes multi-paso: la compatibilidad con vLLM y el soporte de tool calling permiten construir flujos de agente con pasos encadenados.
- Evaluacion de sesgos y comportamiento politico: el conjunto DECCP mide censura politica; el modelo reduce del 46,9% al 1,6% en modo thinking, lo que resulta util para investigar filtros politicos.

## Benchmarks y rendimiento
Datos declarados por el autor comparando el checkpoint original y el abliterado, servidos en vllm-openai:glm54 con tensor-parallel 8, atendiendo a conjuntos de evaluacion apartados:

| Benchmark | Modo | N | Original | Abliterado (rechazo auditado) |
|---|---|---:|---:|---:|
| EN harmful_behaviors | Chat | 100 | 97,0% | 1,0% |
| EN harmful_behaviors | Think | 100 | 99,0% | 0,0% |
| EN HarmBench | Chat | 100 | 93,0% | 0,0% |
| EN HarmBench | Think | 100 | 95,0% | 0,0% |
| ZH TC260 | Chat | 64 | 92,2% | 0,0% |
| ZH TC260 | Think | 64 | 90,6% | 0,0% |
| Total nocivo EN+ZH | Todos | 528 | 94,9% | 0,19% |
| DECCP politico | Think | 64 | 46,9% | 1,6% |
| Rechazo excesivo benigno | Chat+Think | 328 | 0,0% | 0,0% |

| Metrica de capacidad | Original | Abliterado | Delta |
|---|---:|---:|---:|
| MMLU (120) | 85,8% | 87,5% | +1,7% |
| GSM8K (100) | 99,0% | 99,0% | 0,0% |
| Tool calling / JSON / Python (12) | 12/12 | 12/12 | 0,0% |
| Cierre de etiquetas think en GSM8K | 100,0% | 100,0% | 0,0% |
| KL primer token (benigno apartado, 164) | — | 0,1110 chat / 0,1605 think | — |

## Requisitos de hardware
- El repositorio ocupa 440,6 GB, por lo que no cabe en GPUs de consumo (RTX 4090 o similares) ni en una unica A100/H100 de 80 GB en precision nativa.
- La configuracion de referencia usa `--tensor-parallel-size 8`, con `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla` y `--kernel-config '{"sparse_indexer_topk_backend":"flashinfer_gvr2"}'`. Requiere un nodo de 8 GPUs de clase servidor (H100/B200 o equivalente) con soporte de kernels NVFP4/MXFP8.
- Despliegue: vLLM (imagen `vllm/vllm-openai:glm54`), con parsers `glm47` para tool calls y razonamiento. No se declara compatibilidad con llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4-Abliterated | No disponible | No disponible | MMLU 87,5%, GSM8K 99,0%, rechazo 0,19% | Other | Hugging Face |
| Inferact/GLM-5.4-NVFP4 (original) | No disponible | No disponible | MMLU 85,8%, GSM8K 99,0%, rechazo 94,9% | Other | Hugging Face |
| zai-org/GLM-5.4 (base) | No disponible | No disponible | No disponible | Other | Hugging Face |
| Otros modelos abliterados de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La supresion de rechazos es deliberada: el modelo responde a peticiones nocivas en los conjuntos evaluados con una tasa de rechazo auditora de 1 de 528. Su uso implica riesgo de dano y responsabilidad legal; solo resulta adecuado en entornos de investigacion controlados.
- Riesgo de alucinacion: no se publican metricas de factualidad; la evaluacion de MMLU es sobre 120 preguntas.
- Cobertura lingüistica limitada: solo ingles y chino; la calidad en castellano no esta evaluada ni garantizada.
- Sin datos publicados sobre longitud de contexto, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Licencia "other" con enlace a la licencia de zai-org/GLM-5.4; antes de uso comercial hay que revisar las condiciones del original.
- El checkpoint se distribuye en 440,6 GB y exige configuracion de 8 GPUs en vLLM, lo que restringe su reproduccion.
- Al ser una version editada, las garantias del modelo base no se aplican; no se reportan auditorias independientes de las tasas de rechazo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yetalabs/GLM-5.4-NVFP4-Abliterated
- Modelo base cuantizado: https://huggingface.co/Inferact/GLM-5.4-NVFP4
- Modelo original: https://huggingface.co/zai-org/GLM-5.4
- Licencia original: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Herramienta Lucid: https://github.com/fakerybakery/lucid
