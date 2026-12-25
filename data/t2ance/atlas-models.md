# t2ance/atlas-models

## Resumen

ATLAS es un archivo consolidado de modelos y adaptadores LoRA de la serie legacy pre-CoB de ATLAS, publicado por el usuario t2ance en Hugging Face. No se trata de un unico modelo entrenado sino de un repositorio de 431,7 GB que agrupa 44 repositorios anteriores, con adaptadores LoRA sin fusionar, checkpoints de parametros completos en formato FSDP, adaptadores embebidos y ficheros de evaluacion.

La mayor parte del contenido se basa en Qwen/Qwen3-8B y se organiza en fases de entrenamiento SFT, GRPO y PPO, con configuraciones LoRA de rango 64 a 128 y alpha entre 128 y 256. El archivo incluye instrucciones de reconstruccion para fusionar adaptadores y recuperar modelos `*_merged` omitidos, lo que resulta relevante para investigadores que necesiten reproducir experimentos de post-entrenamiento o auditar checkpoints intermedios.

Es un repositorio de investigacion sin pipeline declarado, sin descargas y sin likes en el momento de la consulta. Su interes practico radica en la trazabilidad de experimentos (tabla de mapeo con commits fijados) y en la disponibilidad de adaptadores y datos de evaluacion, no en su uso directo como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el conjunto; los checkpoints SFT/GRPO/PPO se basan en Qwen/Qwen3-8B (transformer decoder-only, segun la model card) |
| Parametros totales | No disponible (el modelo base citado es Qwen3-8B; el archivo contiene checkpoints y adaptadores, no un unico modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors en bfloat16; adaptadores LoRA en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, LoRA adapters (PEFT), shards FSDP `.pt` (`model_world_size_2_rank_{0,1}.pt`) y ficheros de evaluacion JSONL/PNG |

## Arquitectura y entrenamiento

El archivo no define una arquitectura unica: los modelos subyacentes derivan de Qwen/Qwen3-8B y se entrenan en fases encadenadas de SFT, GRPO y PPO/PPO5 sobre ese backbone. El README documenta el layout en `v1_archive/sft_lora/` (5 repos), `v1_archive/grpo_lora/` (12 repos), `v1_archive/ppo_lora/` (12 repos), `v1_archive/embedded_lora_stripped/` (4 repos), `v1_archive/full_param_and_unique_merged/` (10 repos) y `v1_archive/eval_only/` (1 repo). Los adaptadores LoRA varian entre r=64/alpha=128 y r=128/alpha=256, y se conservan checkpoints finales como `checkpoint-39`, `checkpoint-54`, `checkpoint-69`, `checkpoint-335` y `checkpoint-447`.

El post-entrenamiento alterna SFT (incluyendo variantes `firstcall`, `noconf`, `gpqa`, `lcb` y `pattern_teacher`) con RL (GRPO variantes `kl04`, niveles `level0` a `level5` y PPO cinco variantes). Diez repositorios `*_merged` redundantes (163,93 GB) se omitieron por duplicacion, y el README detalla como reconstruirlos fusionando Qwen3-8B con los adaptadores finales mediante `merge_and_unload()` en bfloat16, o ensamblando los shards FSDP. Cuatro repositorios con LoRA embebido se conservan sin `model.safetensors` (-65,53 GB) pero con `lora_adapter/` y metadatos completos. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni detalles de tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento sobre la base de Qwen3-8B (capacidades heredadas del backbone, no documentadas por separado en el README).
- Resolucion de problemas de opcion multiple de estilo GPQA, segun la nomenclatura de los experimentos archivados.
- Generacion de codigo en el contexto del experimento `lcb` (LiveCodeBench, por la abreviatura empleada).
- Post-entrenamiento con refuerzo mediante GRPO y PPO, con variantes de control `kl04` y `level0` a `level5`.
- Adaptadores LoRA reutilizables y fusionables sobre Qwen3-8B.
- Datos de evaluacion en `val_dumps/0.jsonl` y cuatro imagenes PNG para el experimento `grpo_qwen3_8b_pattern_gpqa_overall_level0`.
- Tool calling, function calling, agentes, vision, audio y modo thinking: no documentados en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de RLHF/GRPO: el archivo conserva adaptadores y checkpoints con commits fijados (`933c37715afd`, `c6a8a647bedc`, etc.), permitiendo reevaluar configuraciones `level0` a `level5` sobre GPQA y comparar curvas por paso.
- Auditoria de post-entrenamiento: los adaptadores `grpo_kl04_step{10,20,30}` y los logs de evaluacion en JSONL permiten trazar la evolucion del entrenamiento y verificar el efecto del coeficiente KL.
- Reconstruccion de modelos fusionados: siguiendo el README, un investigador puede regenerar los 10 `*_merged` omitidos fusionando Qwen3-8B con los adaptadores LoRA finales en bfloat16, o ensamblando los shards FSDP `rank_0.pt` y `rank_1.pt`.
- Investigacion sobre LoRA de rango variable: comparar r=64/alpha=128 frente a r=128/alpha=256 en las fases SFT (`pattern_teacher`, `gpqa`, `firstcall`, `noconf`, `lcb`) para estudiar el impacto del rango en tareas de razonamiento.
- Estudio de cadenas de entrenamiento encadenadas: la documentacion describe la cadena `firstcall_merged` → `grpo_step40/adapter` → `grpo_kl04_step{10,20,30}_merged/lora_adapter`, util para analizar degradacion acumulada al aplicar adaptadores sucesivos.
- Evaluacion comparativa de datasets: el dataset companion `t2ance/atlas-datasets` y los ficheros `val_dumps/0.jsonl` permiten reproducir evaluaciones sobre GPQA con los mismos prompts y semillas.
- Almacenamiento y catalogacion de checkpoints: el layout estandarizado (`v1_archive/...`) sirve como plantilla para archivar repositorios propios de investigacion con trazabilidad de commits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros de evaluacion (`val_dumps/0.jsonl` y cuatro PNG) del experimento `grpo_qwen3_8b_pattern_gpqa_overall_level0`, pero no se detallan cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el archivo en conjunto (431,7 GB en disco). Los adaptadores LoRA individuales ocupan entre 0,361 GB y 2,876 GB, por lo que requieren cargar aparte el backbone Qwen/Qwen3-8B.
- Para el backbone Qwen3-8B en bfloat16 se necesitarian aproximadamente 16 GB de pesos, mas overhead de contexto (estimacion estandar para un modelo de 8B; no confirmada en la model card).
- GPUs recomendadas: no disponibles. Por el tamano de los checkpoints FSDP (shards `model_world_size_2_rank_{0,1}.pt`), los experimentos de entrenamiento se ejecutaron en configuraciones multi-GPU (world size 2) y variantes `2gpu`/`3gpu` en la nomenclatura.
- Consumer GPU: no verificable sin datos de cuantizacion publicados; los adaptadores LoRA caben en cualquier GPU consumer, el backbone de 8B requiere en torno a 16 GB en bfloat16.
- Opciones de despliegue: no documentadas. Al estar en formato safetensors/PEFT y shards FSDP `.pt`, no hay GGUF ni integracion declarada con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ATLAS archive (t2ance/atlas-models) | Qwen3-8B base; archivo de 44 repos | No disponible | Apache 2.0 | Hugging Face, 431,7 GB, 0 descargas | Archivo legacy pre-CoB, adaptadores y checkpoints |
| Qwen/Qwen3-8B | 8B | No disponible en esta informacion | Apache 2.0 (segun repositorio base citado) | Hugging Face | Modelo base sobre el que se entrenan los adaptadores |
| t2ance/atlas-datasets | No aplica (dataset) | No disponible | No disponible | Hugging Face datasets | Datasets y logs companions del archivo |

No se dispone de informacion sobre modelos alternativos directamente comparables en rendimiento o arquitectura dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo desplegable directamente: contiene adaptadores LoRA, shards FSDP y configuraciones, no pesos completos de un unico modelo listo para inferencia en todos los casos.
- Diez modelos `*_merged` no estan presentes y deben reconstruirse manualmente siguiendo instrucciones del README; el proceso requiere `peft` y la fusion de Qwen3-8B, con riesgo de errores de version (se menciona `transformers=5.7.0` en una exportacion).
- Cuatro repositorios con LoRA embebido tienen `model.safetensors` eliminado; sus adaptadores requieren aplicar la cadena de fusion documentada para recuperar el modelo completo.
- No se documentan datos de entrenamiento, volumen de tokens, composicion del dataset ni metodologia de evaluacion; no es posible verificar sesgos ni calidad de las respuestas.
- Los benchmarks no estan publicados en la informacion disponible; no se puede validar el rendimiento de las variantes `level0` a `level5` frente a modelos comparables.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el archivo no garantiza que los datos de entrenamiento subyacentes lo hagan; no hay informacion sobre procedencia del dataset.
- Tamano de 431,7 GB en disco, lo que implica requisitos importantes de almacenamiento y ancho de banda para su descarga.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion ni comunidad activa.
- Repositorio creado y actualizado el 25 de diciembre de 2026, con estado de archivo legacy sin mantenimiento declarado.

## Enlaces

- [Repositorio en Hugging Face: t2ance/atlas-models](https://huggingface.co/t2ance/atlas-models)
- [Datasets companions: t2ance/atlas-datasets](https://huggingface.co/datasets/t2ance/atlas-datasets)
- Modelo base citado: [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- No se proporcionan enlaces adicionales (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
