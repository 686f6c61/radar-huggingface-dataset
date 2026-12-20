# suheeyoon/loopabl-8b-noloop

## Resumen

`loopabl-8b-noloop` es un checkpoint de ajuste fino supervisado (SFT) del modelo base Qwen3-8B, desarrollado por el usuario `suheeyoon` (proyecto MolDesignAgent, con trazas de wandb asociadas a `ku-agi-mol-agent`). Forma parte de un experimento de ablacion sobre el bucle de razonamiento/edicion de un agente de diseno molecular: la variante "Direct" (`noloop`) elimina por completo los turnos de `suggest_edits`, revision y `edit_fragment`, de modo que el agente produce una respuesta directa sin iteraciones de refinamiento.

El entrenamiento se realizo durante 10 epocas y 27.870 pasos sobre 8 GPU H200, con un dataset SFT de contexto completo (`sftdata_fullctx_noloop_shufprompt/generation_2m_scaffold_naive_satonly_n72`). El resultado es un artefacto de investigacion que mide el rendimiento del agente cuando se suprime el bucle iterativo, con tasas de exito (`overall_success`) de 0,187-0,233 en validacion, 0,199-0,206 en test in-domain y 0,073-0,093 en test out-of-domain.

Es relevante ahora porque documenta una ablacion concreta sobre Qwen3-8B en un dominio especializado (diseno molecular) y porque sus checkpoints estan en formato distribuido de entrenamiento (`.distcp` + `.metadata`), no en formato Hugging Face, lo que condiciona su reutilizacion. El repositorio ocupa 639,1 GB y es privado: requiere solicitar acceso al propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen/Qwen3-8B) |
| Parametros totales | 8B (segun backbone Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el config se denomina `fullctx`, sin cifra explicita) |
| Tipos de cuantizacion | no disponible (solo checkpoints de entrenamiento en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoints distribuidos `.distcp` + `.metadata` (8 shards, ~46 GB por checkpoint); no es formato HF (`from_pretrained` no funciona sin consolidacion) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros. Sobre ese backbone se aplica SFT con el config `qwen3-8b-fullctx-noloop-full.yaml`, en la rama `icml2027` (commit `3625878`, derivada de `hanbum/loopabl-transfer-1216`). El dataset de entrenamiento es `sftdata_fullctx_noloop_shufprompt/generation_2m_scaffold_naive_satonly_n72`. El entrenamiento duro 10 epocas y 27.870 pasos en 8xH200 (nodo `oct-2`), finalizado el 2026-12-18. Se aplicaron parches locales para H200 sobre el config padre compartido: `gradient_checkpointing_every_n: 1` y `gen_eval.vllm_gpu_mem_util: 0.65`.

La innovacion tecnica del experimento no es arquitectonica sino de flujo del agente: la variante `noloop` suprime los turnos de `suggest_edits`, revision y `edit_fragment` del bucle MolDesignAgent, de modo que se compara una politica directa frente a una politica iterativa. Los checkpoints distribuidos contienen tanto `state_dict` (399 claves) como `optimizer_0` (1210 claves), lo que permite reanudar el entrenamiento. No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento dentro del dominio de diseno molecular (MolDesignAgent).
- Ejecucion de la politica "Direct" del agente: respuesta sin turnos de edicion iterativa (`suggest_edits`, revision, `edit_fragment`).
- Capacidades heredadas del backbone Qwen3-8B (generacion, codigo, matematicas, multilingue), aunque no se documenta su evaluacion en este checkpoint.
- Soporte de tool calling / function calling: no documentado de forma explicita en la informacion disponible.
- Soporte de agentes multi-paso: precisamente la ablacion elimina el bucle multi-paso, por lo que esta variante esta orientada a una unica pasada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Ablacion academica del bucle de agente: comparar la variante `noloop` frente a la variante iterativa (GEV) con el mismo backbone y dataset, para medir el coste/beneficio de los turnos de edicion en MolDesignAgent.
- Reanudacion de entrenamiento: los checkpoints incluyen `optimizer_0` (1210 claves), por lo que se pueden retomar desde el paso 15.935 o 27.870 con el script `training/train.py` y el config proporcionado.
- Analisis de curvas de rendimiento: los `gen_dumps/` (unos 100 MB) permiten re-puntuar sin descargar los pesos, util para estudiar la evolucion de `overall_success` por rollout en valset, test_id, test_ood y train.
- Investigacion de generalizacion out-of-domain: la brecha entre test_id (~0,20) y test_ood (~0,09) sirve como caso de estudio de sobreajuste a distribucion en agentes de diseno molecular.
- Reproducibilidad de experimentos ICML: el repositorio fija commit, rama, config y dataset, lo que facilita replicar la ablacion en un entorno con 8 GPU H200.
- Base para consolidar a formato HF: tras convertir los `.distcp` a safetensors, el checkpoint podria servir como punto de partida para SFT adicional o para evaluacion con vLLM (el propio config usa `vllm_gpu_mem_util`).

## Benchmarks y rendimiento

| Conjunto | Primer eval | Ultimo eval | Mejor |
|---|---|---|---|
| valset | 0,188 | 0,187 | 0,233 |
| test_id | 0,199 | 0,202 | 0,206 |
| test_ood | 0,093 | 0,073 | 0,093 |

Metrica: `overall_success` de generacion-evaluacion. Solo se ejecutaron 3 gen-evals (`every_n_vals: 3`); las puntuaciones son planas desde la epoca 2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; para un backbone de 8B en precision completa se situaria en torno a 16-20 GB, y en cuantizacion de 4 bits en torno a 5-6 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en 8xH200; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: no confirmado; por tamano del backbone (8B) seria viable en RTX 4090 (24 GB) en cuantizacion, pero el checkpoint distribuido no es directamente cargable.
- Opciones de despliegue: no hay formato GGUF ni safetensors listo; el config de evaluacion usa vLLM (`gen_eval.vllm_gpu_mem_util: 0.65`) tras consolidar los `.distcp`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loopabl-8b-noloop | 8B | no disponible | overall_success 0,187-0,233 (valset) | other | repo privado, acceso bajo solicitud |
| Qwen/Qwen3-8B (backbone) | 8B | no disponible en esta ficha | no disponible | no disponible | publico en Hugging Face |
| Variante GEV (bucle completo) del mismo proyecto | 8B | no disponible | no disponible en esta ficha | other | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no se puede completar.

## Limitaciones y advertencias

- El repositorio es privado: requiere solicitar acceso de colaborador al propietario (`suheeyoon`) antes de descargar.
- Los checkpoints no estan en formato Hugging Face: `from_pretrained` no funciona sin consolidar los `.distcp` y `.metadata`.
- El tamano del repositorio es de 639,1 GB, lo que exige almacenamiento considerable.
- La variante `noloop` elimina el bucle de edicion del agente, por lo que no puede ejecutar `suggest_edits`, revision ni `edit_fragment`; no es un agente iterativo.
- El rendimiento out-of-domain es bajo (0,073-0,093), con degradacion respecto al in-domain (~0,20).
- Las puntuaciones son planas desde la epoca 2 y solo se ejecutaron 3 gen-evals, lo que limita la resolucion de la curva de aprendizaje.
- Licencia "other" sin terminos detallados en la informacion disponible: el uso comercial no esta aclarado.
- No se documentan sesgos, idiomas soportados ni riesgo de alucinacion especifico de este checkpoint.
- Advertencia operativa de la model card: no establecer `GEN_EVAL_GEN_ARM=1` para esta variante, ya que ese flag es solo para el brazo GEV.

## Enlaces

- Hugging Face: https://huggingface.co/suheeyoon/loopabl-8b-noloop
- Backbone: https://huggingface.co/Qwen/Qwen3-8B
- Proyecto wandb: `ku-agi-mol-agent/MolDesignAgent` (no se proporciona URL directa)
- Repositorio de codigo: rama `icml2027`, commit `3625878` (no se proporciona URL directa)
