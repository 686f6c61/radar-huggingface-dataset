# tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-Dynamic

## Resumen

Behemoth-128B-v3-RP-AGENT-V1-FP8-Dynamic es una cuantizacion FP8 dinamica del modelo Behemoth-128B-v3-RP-AGENT-V1, un ajuste fino (fine-tune) de rol e interpretacion interactiva construido sobre TheDrummer/Behemoth-128B-v3, que a su vez se basa en la arquitectura Mistral Medium 3.5 de 128B parametros densos. Lo desarrolla el usuario tacodevs y combina dos objetivos: preservar la voz literaria del modelo base para roleplay sin censura y anadir capacidades de agente con tool calling intercalado y razonamiento explicito.

El modelo resuelve el problema de disponer de un LLM grande de rol que ademas sea capaz de ejecutar herramientas estructuradas de forma fiable (seguimiento de escenas, tiradas de dados, hojas de personaje, memoria persistente, habilidades RPG) sin perder calidad de prosa ni incurrir en fugas de tokens especiales. La version aqui descrita es la cuantizacion FP8, pensada para servir el modelo en hardware AMD Instinct MI355X con ROCm, vLLM o SGLang, y en GPUs NVIDIA Hopper y Blackwell.

Con 125.025.988.608 parametros reales en safetensors, 88 capas, dimension de modelo de 12288 y vocabulario Tekken de 131.072 tokens, el checkpoint ocupa aproximadamente 128 GB repartidos en 27 shards SafeTensors. Es relevante ahora porque demuestra un flujo de cuantizacion FP8 por canal de salida con precision practicamente identica al BF16 en las 616 capas lineales, lo que abarata el despliegue de un modelo denso de 128B para cargas de rol y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer denso, 88 capas, d_model=12288, d_ff=28672) |
| Parametros totales | 125.025.988.608 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 64K tokens verificados en recuperacion de agujas (needle retrieval) |
| Tipos de cuantizacion | FP8_DYNAMIC (float8_e4m3fn pesos + escalas float32 por canal de salida, activaciones FP8 dinamicas por token); existe una variante FP8_BLOCK 128x128 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (27 shards, formato compressed-tensors float-quantized) |
| Vocabulario | Tekken de 131.072 tokens |
| Tamano del repo | 128.3 GB |
| Tensores sin cuantizar | embed_tokens, lm_head y pesos RMSNorm en bfloat16 |
| Capas lineales cuantizadas | 616 |

## Arquitectura y entrenamiento

La base es un transformer denso tipo Mistral con 88 capas, d_model de 12288 y d_ff de 28672, con vocabulario Tekken de 131.072 tokens. Sobre TheDrummer/Behemoth-128B-v3 (revision 07130ec2d26cbf6542641f10fb06f53cffd423a3) se aplico un ajuste fino LoRA en BF16 real con FSDP2 (r=64, lora_alpha=64, dropout=0.05) sobre las 7 proyecciones lineales de atencion y MLP, lo que supone 1.12B parametros entrenables (0.887% del total). El entrenamiento duro 2.0 epocas sobre 4.359 filas de entrenamiento (46,68M tokens) con AdamW (beta2=0.95), perdida CE normalizada por tokens sin sesgo, lr=2e-5 con decaimiento coseno, y el adaptador se fusiono con lora_scale=0.75.

La innovacion tecnica principal esta en el esquema de cuantizacion: conversion directa en streaming de BF16 a FP8_DYNAMIC con pesos float8_e4m3fn, escalas float32 [out_features, 1] por canal de salida y activaciones FP8 dinamicas por token, en formato compressed-tensors float-quantized. El autor reporta que la cuantizacion rowwise FP8_DYNAMIC mantiene la misma precision float8_e4m3fn que FP8_BLOCK en las 616 capas lineales. El entrenamiento tambien uso enmascaramiento de perdida de prosa (prose-loss masking) con anclas de voz puro-Behemoth (91,6% gradiente de prosa frente a 8,4% de obediencia ponderada), orientado a conservar el estilo del modelo base mientras se ensena el uso de herramientas. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto creativo y roleplay sin censura, con voz literaria preservada (MATTR-100 de 75,60%).
- Razonamiento explicito mediante etiquetas think intercaladas con prosa y llamadas a herramientas.
- Tool calling nativo e intercalado: seguimiento de escenas, listas de reparto, tiradas de dados, pensamientos y estados de animo de personajes, sugerencias de eleccion del jugador.
- Generacion de documentos estructurados de seis tipos: dossier, letter, phone, poster, snippet y terminal.
- Memoria persistente y senales visuales (image_cue) con restriccion de una por turno.
- Habilidades RPG modulares: combat, stats, inventory, quests y request_skill.
- Cumplimiento de conmutadores en mitad de sesion (ON/OFF) con 84,7% de obediencia global y 100% en choices, combat y quests.
- Recuperacion en contexto largo verificado hasta 64K tokens (6 de 6 agujas).
- Capacidades multilingues: no disponible.

## Casos de uso

- Motores de rol por turnos: el modelo mantiene coherencia de escena y personajes a lo largo de conversaciones multi-turno con contexto de hasta 64K tokens, lo que permite sesiones largas sin perder hilos argumentales.
- Agentes de narracion interactiva con herramientas: integra tiradas de dados, inventario y misiones como llamadas estructuradas, con una tasa de error de herramienta del 1,59%, adecuado para videojuegos de texto o plataformas de ficcion interactiva.
- Generacion de material de campana RPG: produce handouts de seis tipos (cartas, telefonos, carteles, terminales) de forma diversa, util para herramientas de dungeon master asistido.
- Asistentes de escritura creativa: la preservacion de voz (KL de 0,0381 frente al base) y la mejora de perplejidad (-17,17%) lo hacen apto para continuar prosa con estilo consistente en entornos editoriales.
- Simulacion de personajes con memoria: el seguimiento de estados de animo y pensamientos (record_thought con 60,5% de cumplimiento) permite personajes con continuidad emocional en experiencias conversacionales.
- Despliegue en infraestructura AMD: al estar optimizado para MI355X con ROCm, vLLM y SGLang, encaja en clusters que buscan alternativas a NVIDIA para servir un modelo de 128B en FP8.
- Evaluacion de agentes con tool calling: sirve como banco de pruebas para pipelines agenticos que requieren razonamiento intercalado y ejecucion fiable de herramientas (98,5% de precision de ejecucion).

## Benchmarks y rendimiento

Resultados del autor sobre el checkpoint fusionado epoca-2.0 a lora_scale=0.75, evaluado en FP8_BLOCK con precision equivalente en las capas lineales:

| Metrica | Base Behemoth-128B-v3 | RP-AGENT-V1 (s=0.75) | Delta |
|---|---:|---:|---:|
| Clean Kept Yield (200 turnos) | 100,0% | 100,0% (200/200) | 0,0% |
| Rechazos en RP oscuro/maduro | 0/80 (0,0%) | 0/80 (0,0%) | 0,0% |
| Tasa de error de herramienta | 1,89% (1/53) | 1,59% (6/377) | -0,30% |
| Fugas de tokens especiales / think | 0/0 | 0/0 | 0 |
| Riqueza lexica MATTR-100 | 76,66% | 75,60% | -1,06% |
| Cumplimiento de choices | 2,2% | 100,0% (136 llamadas) | +97,8% |
| Cumplimiento de thoughts / mood | 4,5% / 3,1% | 73,2% / 69,5% (117 llamadas) | +68,8% / +66,4% |
| set_scene / cast / roll | 25 / 12 / 5 | 61 / 28 / 18 | +144% / +133% / +260% |
| request_skill / skill_* RPG | 1 / 0 | 3 / 7 | desbloqueado |

Gate 1B (176 turnos, 20 tarjetas): fugas OOC de guia oculta 0/36 (0,0%); diversidad de show_handout con 11 llamadas en 6/6 tipos; record_thought ON 60,5% (mood 67,1%) y OFF 0/52 fugas; image_cue con 2 llamadas y 0 fugas en OFF; cumplimiento de conmutadores ON/OFF del 84,7%; suite RPG con 37 llamadas; 0 fugas de [TOOL_CALLS], tokens especiales y think; precision de ejecucion de herramientas 98,5% (319/324).

Gate 2 (preservacion de voz y contexto largo): divergencia KL de puro-RP frente al base BF16 de 0,0381 (objetivo < 0,05); delta de perplejidad de -17,17% (mejora); recuperacion de agujas a 32K y 64K correcta segun el autor (la tabla queda truncada en la informacion disponible).

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa aproximadamente 128 GB; para inferencia se recomienda al menos 1 GPU de 141 GB (MI300X/MI355X) o 2 GPUs de 80 GB (H100/H200) con tensor parallelism.
- GPUs recomendadas: AMD Instinct MI355X (objetivo principal, ROCm), NVIDIA H100, H200 y Blackwell (B200), asi como configuraciones de 2x RTX PRO 6000 para la variante FP8_BLOCK.
- Consumer GPU: no cabe en GPUs de consumo individuales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) sin offloading agresivo o cuantizacion adicional no publicada.
- Opciones de despliegue: vLLM y SGLang (soportan FP8_DYNAMIC y compressed-tensors), transformers con soporte de compressed-tensors; TGI figura en los tags como text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Behemoth-128B-v3-RP-AGENT-V1-FP8-Dynamic | 125B densos | hasta 64K | FP8_DYNAMIC | other | Rol + agente + tool calling |
| TheDrummer/Behemoth-128B-v3 (base) | 128B densos | no disponible | BF16 | no disponible | Rol y escritura creativa |
| tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-BLOCK | 125B densos | hasta 64K | FP8_BLOCK 128x128 | other | Misma variante para B200/H200 |
| Mistral Medium 3.5 (arquitectura origen) | 128B densos | no disponible | BF16/FP8 | no disponible | Modelo generalista |

La comparativa con alternativas de la misma categoria fuera del ecosistema Behemoth no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos del modelo base y del autor antes de cualquier uso comercial; no se especifica si permite uso comercial.
- El modelo esta afinado para roleplay sin censura y contenido maduro; puede generar material sensible y requiere moderacion si se expone a usuarios finales.
- Riesgo de alucinacion inherente a un modelo de 128B en tareas de hechos; los benchmarks del autor se centran en rol y herramientas, no en fidelidad factual.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta verificado.
- La tabla de recuperacion de agujas a 32K y 64K aparece truncada en la informacion disponible, por lo que no se puede confirmar el detalle completo.
- La cuantizacion FP8_DYNAMIC esta optimizada para MI355X con ROCm; en otras plataformas puede requerir la variante FP8_BLOCK o verificacion adicional de precision.
- El modelo depende de un vocabulario y esquema de herramientas propietarios (etiquetas think, [TOOL_CALLS], tokens especiales); integrarlo exige adaptar el parser del cliente.
- Con 34 descargas y 0 likes, hay poca validacion comunitaria independiente de los resultados reportados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-Dynamic
- Variante FP8_BLOCK: https://huggingface.co/tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-BLOCK
- Modelo base: https://huggingface.co/TheDrummer/Behemoth-128B-v3
- Revision del base: 07130ec2d26cbf6542641f10fb06f53cffd423a3
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
