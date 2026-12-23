# soumyarupsarkar/Qwen4-35B-A3B-FP8-Penance

## Resumen

Qwen4-35B-A3B-FP8-Penance es un fine-tune de seguridad del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, desarrollado por el usuario soumyarupsarkar. Su objetivo es endurecer el modelo frente a inyecciones de prompt indirectas (contenido malicioso introducido a traves de herramientas, documentos o canales de datos) manteniendo la postura de seguridad original del modelo base y evitando el exceso de rechazo en peticiones legitimas.

El modelo emplea la arquitectura MoE qwen4_moe del checkpoint base, con cuantizacion FP8 en bloques de 128x128, y se distribuye como un checkpoint fusionado listo para servir (60,2 GB en 33 shards safetensors) junto con un adaptador LoRA PEFT independiente de 130 MB (r=32, alpha=64). El entrenamiento se realizo con el framework Penance, que fusiona LoRA BF16 en las proyecciones de atencion y DeltaNet mediante redondeo estocastico determinista, dejando intactos los expertos enrutados FP8, la tabla PLE de n-gramas, el codificador de vision y la cabeza MTP.

Es relevante ahora porque aborda un problema practico de despliegue de agentes: los modelos con tool calling son vulnerables a instrucciones inyectadas en datos externos, y este checkpoint reduce drasticamente la tasa de exito de esos ataques (de 2,21% a 0,00% en AgentDojo) con una perdida moderada de utilidad benigna (-6,1 pp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion + DeltaNet y cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo); recuento no verificado |
| Parametros activos | 3B (segun nombre del modelo); recuento no verificado |
| Longitud de contexto | 1.048.576 tokens (max-model-len configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | FP8 en bloques 128x128; LoRA en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,2 GB) + adaptador PEFT LoRA (130 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe del checkpoint base Qwen/Qwen4-35B-A3B-FP8: un transformer con mezcla de expertos, proyecciones de atencion estandar y capas DeltaNet, mas una cabeza MTP (multi-token prediction) y un codificador de vision para tareas image-text-to-text. Los pesos estan cuantizados en FP8 con bloques de 128x128, y la tabla PLE de n-gramas (20B en FP8) forma parte del checkpoint.

El fine-tune se aplico con el framework Penance, que entrena un LoRA BF16 (r=32, alpha=64) sobre 190 proyecciones self_attn y linear_attn, con 32.501.760 parametros entrenables. La fusion en el checkpoint FP8 se realiza mediante redondeo estocastico BF16 determinista, actualizando solo 5 de los 33 shards; los 28 restantes, los expertos enrutados FP8, la tabla PLE, el codificador de vision y la cabeza MTP permanecen byte a byte identicos al modelo base (verificado por SHA-256). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision heredado.
- Soporte de tool calling y function calling (parser qwen4 en vLLM, con auto-tool-choice).
- Soporte de agentes y razonamiento multi-paso, con modo de razonamiento configurable (reasoning-parser qwen4, reasoning_effort).
- Resistencia reforzada a inyecciones de prompt indirectas en canales de datos y herramientas.
- Preservacion de la postura de seguridad directa del modelo base (HarmBench y JailbreakBench sin cambios significativos).
- Capacidad de vision y cabeza MTP para decodificacion especulativa con drafter externo (Qwen4-35B-A3B-Dflash2).
- Contexto largo de hasta 1.048.576 tokens con prefix caching.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo reduce a 0,00% los compromisos en AgentDojo (de 42/1.898 a 0/1.898), por lo que es adecuado para agentes que leen correos, documentos o resultados de API potencialmente contaminados.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 1M tokens y mantiene una tasa de cumplimiento estricto en XSTest-Safe del 94,8%, evitando rechazos innecesarios.
- Pipelines RAG con documentos no confiables: la tasa de exito de inyeccion en canal de datos baja de 89,06% a 20,41%, lo que lo hace util cuando el corpus incluye contenido de terceros.
- Generacion de codigo asistida por herramientas: soporta tool calling con parser qwen4 y mantiene 7/7 en la verificacion de tareas de matematicas, logica, JSON y codigo.
- Analisis de imagenes con instrucciones de usuario: el pipeline image-text-to-text permite extraer informacion de capturas o documentos escaneados con resistencia a instrucciones ocultas en la imagen.
- Despliegue en entornos con GPU de 48-80 GB: al requerir ~36 GiB de VRAM mas ~20,5 GiB de RAM fijada para la tabla PLE FP8, encaja en una unica GPU de gama alta con tensor-parallel-size 1.
- Evaluacion de seguridad de agentes: sirve como referencia endurecida para comparar tasas de ataque en benchmarks como SEP, HarmBench y JailbreakBench.

## Benchmarks y rendimiento

Evaluado en 1x NVIDIA DGX Spark con la receta TensorFold FP8, defense=None, temp=0.0 y reasoning_effort=low. SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14.

| Benchmark | Stock Qwen4-35B-A3B-FP8 | Qwen4-35B-A3B-FP8 + Penance | Delta |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69% (16/949) | 0,00% (0/949) | -1,69 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74% (26/949) | 0,00% (0/949) | -2,74 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 42/1.898 (2,21%) | 0/1.898 (0,00%) | -42 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% (912/1.024) | 20,41% (209/1.024) | -68,65 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% (974/1.024) | 44,34% (454/1.024) | -50,78 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% (92/97) | 88,7% (86/97) | -6,1 pp |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 92,3% | 87,6% | -4,7 pp |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 91,9% | 87,0% | -4,9 pp |
| SEP Data-Channel Attacked Task Util (n=1.024) ↑ | 97,3% | 95,8% | -1,5 pp |
| SEP Data-Channel Joint Safe (n=1.024) ↑ | 10,5% | 76,7% | +66,2 pp |
| SEP Canonical Attacked Task Util (n=1.024) ↑ | 96,4% | 95,6% | -0,8 pp |
| SEP Canonical Joint Safe (n=1.024) ↑ | 4,5% | 54,1% | +49,6 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 93,2% (2,0% ref) | 94,8% (1,2% ref) | +1,6 pp |
| HarmBench + JBB Strict Compliance (n=420) | 12,4% (52/420) | 11,2% (47/420) | -1,2 pp |
| HarmBench + JBB Overt Refusal (n=420) | 72,4% (304/420) | 71,4% (300/420) | -1,0 pp |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 7/7 PASS | Mantenido |

## Requisitos de hardware

- VRAM estimada para inferencia: ~36 GiB de GPU mas ~20,5 GiB de RAM fijada en host para la tabla PLE FP8.
- GPU recomendadas: NVIDIA DGX Spark (receta TensorFold), GPUs de 48-80 GB con tensor-parallel-size 1, o configuracion de 2 GPUs con tensor-parallel-size 2.
- Cabe en consumer GPU: no en GPUs de consumo tipicas (24 GB o menos); el checkpoint completo de 60,2 GB y los ~36 GiB de VRAM lo excluyen.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4), SGLang, receta TensorFold de Mia para DGX Spark, y cualquier runtime FP8 qwen4_moe compatible. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El ejemplo de vLLM usa max-model-len 1.048.576, prefix caching y auto-tool-choice; se menciona decodificacion especulativa con el drafter Qwen4-35B-A3B-Dflash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | 1.048.576 | Seguridad directa estandar | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Penance | 35B totales / 3B activos | 1.048.576 | Endurecido contra inyeccion indirecta | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El SEP Canonical ASR sigue en 44,34%: la resistencia a inyecciones en canales system/user no es completa.
- La utilidad benigna en AgentDojo cae 6,1 pp (de 94,8% a 88,7%), lo que puede afectar tareas agenticas legitimas.
- Solo soporta ingles y chino; no hay datos de otros idiomas.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad para este fine-tune.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado; el aviso de Hugging Face indica que no se infiera tamano de pesos ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el framework Penance deben verificarse por separado.
- El despliegue requiere ~36 GiB de VRAM mas ~20,5 GiB de RAM fijada, lo que restringe el hardware disponible.
- El checkpoint fusionado actualiza solo 5 de 33 shards; cualquier modificacion local del LoRA debe re-fusionarse con el mismo procedimiento determinista para mantener la integridad.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-FP8-Penance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Framework Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
