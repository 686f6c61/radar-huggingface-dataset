# SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NoSlop es un fine-tune de tipo "abliterated" y "deslopped" del modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo vision-language de 29.776.626.688 parametros en BF16 con licencia Apache 2.0. El autor, SolsticeAI, lo ha producido aplicando la herramienta Heretic (v2.2.0.dev0, git HEAD) mediante una pasada combinada multiobjetivo con Arbitrary-Rank Ablation (ARA) sobre las capas del modelo de lenguaje.

El objetivo del ajuste es doble: reducir la tasa de rechazos (refusals) del modelo base y eliminar el estilo de generacion etiquetado como "slop" (texto generico de apariencia IA), manteniendo al mismo tiempo una divergencia KL baja respecto al checkpoint original (0,0388 sobre un conjunto de evaluacion de 100 prompts). El resultado declarado es de 11/100 rechazos y 1/100 de slop.

Su relevancia actual radica en que demuestra un flujo reproducible de ablacion multiobjetivo sobre un modelo multimodal de casi 30B, preservando intacta la torre de vision (verificada byte a byte con SHA-256 frente al checkpoint BF16 original), y publica cuantizaciones GGUF con proyector multimodal (mmproj) y drafter de decodificacion especulativa (DFlash-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language); capas del modelo de lenguaje modificadas mediante Arbitrary-Rank Ablation (ARA). Detalles internos de la arquitectura del modelo base: no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF (incluye mmproj y drafter DFlash-2) en el repo SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal, 59,6 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-models/Muse-Glimmer-1.5-30B, de 29,78B parametros en BF16 y licencia Apache 2.0, con capacidad vision-language. El proceso de ajuste no es un entrenamiento clasico con datos nuevos, sino una ablacion de pesos: Heretic v2.2 aplica Arbitrary-Rank Ablation (ARA) en una unica pasada combinada en BF16 con tres objetivos simultaneos. El primero minimiza las etiquetas `full_refusal` y `partial_refusal` de un clasificador Refusal BERT (VINAY-UMRETHE/Refusal-Classifier-V2). El segundo reduce el estilo "slop" segun el clasificador underscore2/modernbert_large_slop_classifier_v3. El tercero minimiza la divergencia KL respecto al modelo base sobre el conjunto mlabonne/harmless_alpaca.

La busqueda consistio en una exploracion de 100 trials seguida de un refinamiento de 25 trials en una caja de busqueda ARA estrecha. Se selecciono el Trial 3 del refinamiento como mejor punto de bajo KL en el frente de Pareto: 11/100 rechazos, 1/100 de slop y KL de 0,0388. Los parametros ARA del Trial 3 fueron start_layer_index=1, end_layer_index=39, preserve_good_behavior_weight=0,965, steer_bad_behavior_weight=0,00011, overcorrect_relative_weight=1,014 y neighbor_count=3.

Un punto tecnico destacable es la integridad de la torre de vision: solo se modificaron las capas del modelo de lenguaje, y todos los pesos `model.vision_tower.*`, `model.vision_adapter.*` y `model.vision_projection.*` se verificaron como identicos byte a byte (SHA-256) al checkpoint BF16 upstream. No se documentan datos de entrenamiento adicionales, numero de tokens ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (los idiomas soportados no estan documentados en la model card).
- Capacidad vision-language heredada del modelo base, con la torre de vision intacta respecto al checkpoint original.
- Reduccion de rechazos: 11/100 en la evaluacion de 100 prompts con clasificador Refusal BERT.
- Reduccion de estilo "slop": 1/100 en la misma evaluacion con clasificador ModernBERT de slop.
- Preservacion del comportamiento del modelo base: divergencia KL de 0,0388 sobre mlabonne/harmless_alpaca.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales sin rechazos excesivos: el modelo reduce los rechazos a 11/100 frente al comportamiento del base, lo que lo hace adecuado para aplicaciones donde las negativas innecesarias degradan la experiencia, siempre que se apliquen filtros de seguridad propios en la capa de aplicacion.
- Generacion de texto con estilo natural: al reducir el "slop" a 1/100, es util en redaccion de contenidos, resumenes y respuestas donde el estilo generico de IA resulta indeseable.
- Aplicaciones multimodales: al conservar la torre de vision byte a byte respecto al base, puede usarse en tareas de descripcion de imagenes, VQA y analisis de documentos con imagenes, con el mismo comportamiento visual que el checkpoint original.
- Investigacion sobre alineacion y ablacion: el conjunto de parametros ARA documentados y las metricas del Trial 3 permiten reproducir y comparar el efecto de la ablacion multiobjetivo en modelos de ~30B.
- Despliegue local con cuantizacion: el repo GGUF separado incluye mmproj y drafter DFlash-2, lo que facilita ejecucion en entornos con llama.cpp y decodificacion especulativa en hardware limitado.
- Evaluacion comparativa de clasificadores de rechazo y slop: sirve como caso de estudio para validar pipelines de evaluacion con Refusal BERT y ModernBERT slop classifier sobre modelos abliterated.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en BF16 safetensors, puede usarse como punto de partida para ajustes especificos de dominio sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Metricas de la evaluacion propia del autor (100 prompts):

| Metrica | Trial 3 |
|---|---|
| Rechazos (clasificador Refusal BERT) | 11/100 |
| Slop (clasificador ModernBERT slop) | 1/100 |
| Divergencia KL respecto al base | 0,0388 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,78B parametros x 2 bytes), mas overhead de activaciones y KV cache; requiere multiples GPU o GPU de 80 GB.
- VRAM estimada con cuantizacion GGUF: no disponible en detalle; el repo GGUF existe pero no se especifican tamanos por cuantizacion.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16; para cuantizaciones GGUF, GPUs consumer de gama alta (el tamano concreto no esta documentado).
- Cabe en consumer GPU: no en BF16; posible con cuantizacion GGUF, aunque no se confirman los requisitos exactos.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) mediante los GGUF publicados, que incluyen mmproj para vision y drafter DFlash-2 para decodificacion especulativa; vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-NoSlop | 29,78B | no disponible | Apache 2.0 | Fine-tune abliterated/deslopped del base; 11/100 rechazos, 1/100 slop, KL 0,0388 |
| meta-models/Muse-Glimmer-1.5-30B | 29,78B | no disponible | Apache 2.0 | Modelo base vision-language del que deriva; sin ablacion |
| SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF | 29,78B (cuantizado) | no disponible | Apache 2.0 | Version GGUF del mismo modelo con mmproj y drafter DFlash-2 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablacion para reducir rechazos; esto puede aumentar la probabilidad de generar contenido que el modelo base rechazaria, por lo que requiere filtros de seguridad adicionales en produccion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; la divergencia KL de 0,0388 indica cambios moderados respecto al base, pero no elimina el riesgo inherente.
- La evaluacion se basa en 100 prompts y clasificadores automaticos (Refusal BERT y ModernBERT slop), no en evaluaciones humanas ni benchmarks estandar.
- Longitud de contexto e idiomas soportados no estan documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los clasificadores utilizados en el proceso deben verificarse por separado si se redistribuye.
- El repo principal no incluye cuantizaciones; para despliegue eficiente hay que acudir al repo GGUF separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.
- Los detalles de arquitectura interna del modelo base (tipo de atencion, contexto, datos de entrenamiento) no estan disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop
- Hugging Face (GGUF): https://huggingface.co/SolsticeAI/Muse-Glimmer-1.5-30B-Heretic-NoSlop-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Clasificador de rechazos: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Clasificador de slop: https://huggingface.co/underscore2/modernbert_large_slop_classifier_v3
- Conjunto de evaluacion KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Web del autor: https://solsticeai.ml
- X del autor: https://x.com/TheSolsticeAI
- Discord del autor: https://discord.gg/rhE9zdKyE4
- GitHub del autor: https://github.com/Solstice-Labs
