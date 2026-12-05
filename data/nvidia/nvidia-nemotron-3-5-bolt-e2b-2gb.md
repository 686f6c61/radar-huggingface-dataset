# nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-2GB es un modelo de lenguaje pequeno (SLM) desarrollado por NVIDIA Corporation como parte de la familia Nemotron. Se trata de un ajuste fino post-entrenamiento sobre Gemma-4-E2B-it de Google, orientado a asistentes locales de voz y dispositivos, personas interactivas e interfaces embebidas. El modelo conserva las capacidades conversacionales de Gemma y las mejora en uso de herramientas multi-turno, seguimiento de instrucciones y anclaje de entrada (input grounding).

La particularidad de esta publicacion es su formato: se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de aproximadamente 2 GB, lo que lo hace apto para ejecucion en hardware de consumo y en el borde (edge). El modelo declara 5B parametros totales con 2B efectivos, siguiendo la arquitectura Gemma-4-E2B, y una ventana de contexto de hasta 64K tokens tanto de entrada como de salida.

Es relevante ahora porque combina un tamano reducido, contexto largo y modos de razonamiento y conversacion controlables mediante plantilla de chat, lo que permite desplegar agentes rapidos con bajo tiempo hasta el primer token (TTFT) en entornos con memoria limitada. La licencia OpenMDW-1.1 permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E2B (transformer, segun model card) |
| Parametros totales | 5B (2B efectivos); el repo safetensors declara 4.647.450.147 parametros |
| Parametros activos | 2B efectivos (segun model card) |
| Longitud de contexto | Entrada hasta 64K tokens; salida hasta 64K tokens |
| Tipos de cuantizacion | Q4_K_M (este repo); existe version BF16 en el repo base |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW-1.1 (con terminos de Apache 2.0 heredados de Gemma 4) |
| Formato de pesos | GGUF (Q4_K_M); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-E2B-it, un transformer de Google con 5B parametros totales y 2B efectivos. NVIDIA aplica un post-entrenamiento adicional cuyo objetivo declarado es mejorar el uso de herramientas multi-turno, el seguimiento de instrucciones y el anclaje de la entrada, manteniendo las capacidades conversacionales del modelo original. La model card indica que los datos de post-entrenamiento tienen fecha de corte en mayo de 2026 y que el modelo se entreno entre diciembre de 2025 y mayo de 2026.

Entre las innovaciones destacables de la publicacion estan los controles en la plantilla de chat: un modo de razonamiento activable mediante `enable_thinking=True/False` con presupuesto de pensamiento en tiempo de ejecucion, y un modo conversacional mediante `conversational_mode=True/False`. El muestreo recomendado es temperatura 1.0 y top_p 0.95 en ambos modos de razonamiento. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; solo se referencian los datasets `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-datasets`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Razonamiento controlable mediante modo thinking activable y presupuesto de pensamiento en tiempo de ejecucion.
- Modo conversacional conmutable por plantilla de chat.
- Uso de herramientas (tool calling) multi-turno mejorado respecto al modelo base.
- Seguimiento de instrucciones y anclaje de entrada (input grounding) reforzados.
- Capacidades multilingues en 34 idiomas, incluidos espanol, ingles, aleman, frances, italiano, portugues, chino, japones, coreano, arabe, hindi y turco.
- Orientado a asistentes de voz y dispositivos, personas interactivas e interfaces embebidas.
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistentes de voz locales: el modelo puede gestionar conversaciones multi-turno con baja latencia de primer token gracias a su tamano efectivo de 2B y su cuantizacion Q4_K_M, adecuado para ejecucion en dispositivos sin GPU dedicada.
- Personas interactivas para juegos o interfaces: los benchmarks RoleBench Custom y RoleMRC sugieren buen rendimiento en mantenimiento de rol, por lo que encaja en chatbots de personaje con contexto largo de 64K tokens.
- Interfaces embebidas y edge computing: al ocupar aproximadamente 2 GB en GGUF, puede desplegarse en dispositivos con memoria limitada dejando margen para otras aplicaciones o pipelines adyacentes.
- Agentes con tool calling en local: el post-entrenamiento especifico en uso de herramientas multi-turno permite construir agentes que invocan funciones en entornos de escritorio o domoticos sin depender de la nube.
- Asistencia multilingue en dispositivo: con soporte para 34 idiomas, puede emplearse en aplicaciones de traduccion o atencion al usuario en mercados con varios idiomas sin cambiar de modelo.
- Razonamiento con presupuesto controlado: el modo thinking con presupuesto en tiempo de ejecucion permite ajustar el coste computacional segun la dificultad de la consulta, util en entornos con bateria o CPU limitada.
- Prototipado rapido de agentes conversacionales: la disponibilidad en GGUF y su integracion con llama.cpp facilitan pruebas locales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16 y Q4_K_M frente a Gemma4-E2B-it y Qwen3.5-2B):

| Benchmark | Bolt-E2B BF16 | Gemma4-E2B-it BF16 | Qwen3.5-2B BF16 | Bolt-E2B Q4_K_M | Gemma4-E2B-it Q4_K_M | Qwen3.5-2B Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| MultiChallenge | 36,13 | 29,09 | 26,99 | 33,69 | 28,76 | 30,16 |
| RoleBench Custom | 39,56 | 39,35 | 18,93 | 39,45 | 35,66 | 28,10 |
| RoleMRC | 74,68 | 69,99 | no disponible | no disponible | no disponible | no disponible |

La model card se trunca tras la fila RoleMRC; no se dispone del resto de resultados en la informacion proporcionada. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo Q4_K_M, mas overhead de contexto KV; con 64K de contexto el consumo crece de forma notable y conviene reservar 4-6 GB adicionales segun implementacion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contexto moderado; A100, H100 o RTX 4090 para maximizar throughput y contexto completo.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para contexto corto o medio.
- Opciones de despliegue: llama.cpp (receta oficial con `llama.cpp:server-cuda13-b11459` y flag `--jinja`); el modelo base BF16 esta en transformers. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: la model card enfatiza bajo TTFT y bajo consumo de memoria, pero no se proporcionan cifras concretas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento (MultiChallenge BF16) |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E2B | 5B totales / 2B efectivos | 64K entrada / 64K salida | OpenMDW-1.1 | GGUF Q4_K_M, BF16 | 36,13 |
| Gemma4-E2B-it | 2B efectivos (segun model card) | no disponible | Apache 2.0 (Gemma 4) | BF16 y Q4_K_M | 29,09 |
| Qwen3.5-2B | 2B | no disponible | no disponible | BF16 y Q4_K_M | 26,99 |

Nemotron-3.5-Bolt-E2B supera a Gemma4-E2B-it y Qwen3.5-2B en MultiChallenge, RoleBench Custom y RoleMRC en la comparativa publicada, tanto en BF16 como en Q4_K_M. La licencia OpenMDW-1.1 es mas permisiva que algunas alternativas para uso comercial, aunque hereda terminos de Apache 2.0 de Gemma 4.

## Limitaciones y advertencias

- Al ser un ajuste fino sobre Gemma-4-E2B, hereda los sesgos y limitaciones del modelo base; no se detallan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion inherente a los SLM; el modo thinking no elimina este riesgo y puede aumentar la latencia si el presupuesto es alto.
- La ventana de 64K es nominal; el rendimiento en contextos muy largos puede degradarse y el consumo de memoria KV crece con el contexto.
- La licencia OpenMDW-1.1 convive con los terminos Apache 2.0 de Gemma 4; es necesario revisar ambas antes de uso comercial.
- La receta de despliegue con llama.cpp figura como "pending" en la model card, por lo que la integracion puede requerir ajustes.
- Los benchmarks publicados estan truncados y no cubren tareas de codigo o matematicas, lo que limita la evaluacion en esos dominios.
- El modelo esta pensado para asistentes locales y personas; no se declaran capacidades de vision, audio o agentes de largo horizonte.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Modelo original Gemma-4-E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico (familia Bolt E4B-4GB): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog de la familia Bolt: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
