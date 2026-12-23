# schneewolflabs/Qwen4-35B-A3B-JA-Purity-LoRA

## Resumen

Qwen4-35B-A3B-JA-Purity-LoRA es un adaptador LoRA de PEFT desarrollado por Schneewolf Labs sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo concreto es purificar las respuestas en japones: elimina palabras sueltas en ingles, calcos del chino y kanji fuera del conjunto JIS que el modelo base deja escapar de forma residual, sin degradar la prosa en ingles ni la alternancia de idioma japones-ingles en contextos largos.

El adaptador se entrena con ORPO on-policy durante apenas 28 pasos (2 epocas) con rango 16 y alpha 32, sobre 105 pares de preferencia en japones auditados manualmente. Se distribuye tanto en formato PEFT (safetensors + config) como en un GGUF f16 compatible con el runtime de LoRA de llama.cpp.

Es relevante porque muestra una tecnica muy ligera y reproducible para corregir defectos linguisticos especificos de un modelo grande sin reentrenarlo: un adaptador de rango bajo que actua sobre 190 modulos (atencion, atencion lineal y expertos compartidos del MLP) y que, segun la model card, reduce un 80 % las fugas de ingles en japones manteniendo la perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer MoE con atencion lineal; r=16, alpha=32, 190 modulos objetivo |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 0,1 GB) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla en la informacion) |
| Longitud de contexto | No disponible en la ficha del adaptador (la evaluacion usa ventana de 32 768 tokens en llama.cpp) |
| Tipos de cuantizacion | El adaptador se publica en f16 (GGUF); el modelo base se evaluo en UD-Q4_K_XL |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF (LoRA runtime f16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo base de tipo Mixture-of-Experts con atencion lineal. Los modulos objetivo son 190 en total: `self_attn.{q,k,v,o}_proj`, `linear_attn.out_proj` y `mlp.shared_expert.{gate,up,down}_proj`. El entrenamiento se realizo con el stack Merlina + Grimoire, usando ORPO on-policy con beta=0.1, learning rate 5e-5, 2 epocas (28 pasos), max_length=1536, max_prompt_length=256, lora_dropout=0.05 y con el modo thinking desactivado.

El conjunto de datos son 105 pares de preferencia en japones auditados: 53 finalizaciones autogeneradas con `v21_lmhead` y 52 finalizaciones del Qwen4 original que contenian ingles suelto, calcos chinos o kanji no JIS, emparejadas contra finalizaciones sin defectos sobre los mismos prompts. El adaptador se entrena contra un `lm_head` congelado de rango 1 (Enpitsu-JA v2.1) sobre el modelo base original. La actualizacion es pequena (L2 = 0.582), lo que explica su caracter de ingrediente de fusion mas que de modelo autonomo.

## Capacidades

- Generacion de texto en japones con pureza linguistica mejorada: reduccion de palabras sueltas en ingles, calcos del chino y kanji fuera de JIS.
- Mantenimiento de prosa en ingles sin degradacion apreciable (perplejidad en wikitext-2 ligeramente mejor que el base).
- Alternancia de idioma japones-ingles en contextos largos sin fugas (0/12 y 0/4 en las pruebas de bleed).
- Uso de herramientas (tool calling) en japones: 11/12 en la evaluacion `ja_tools` (frente a 12/12 del base).
- Razonamiento y matematicas con herramientas: 8/18 en `checkfirst` (frente a 10/18 del base).
- Enrutado nativo de herramientas: 36/47 en `native_tools_bench` (frente a 39/47 del base).
- Comportamiento de busqueda previa (`checkfirst`): 19/20, mejor que el base (17/20).
- Modo thinking desactivado durante el entrenamiento (`enable_thinking=False`).

## Casos de uso

- Atencion al cliente en japones: el adaptador elimina palabras sueltas en ingles y calcos chinos en respuestas conversacionales, lo que mejora la naturalidad percibida en produccion sin cambiar el modelo base.
- Generacion de documentacion tecnica en japones: mantiene la prosa en japones pura en textos largos y evita kanji no JIS, relevante para entornos con requisitos de codificacion estricta.
- Traduccion y alternancia japones-ingles en contextos largos: la evaluacion confirma 0 fugas en `ja2en_bleed` y `ja2en_long` con ventana de 32 768 tokens.
- Agentes con tool calling en japones: el adaptador conserva el enrutado de herramientas (11/12 en `ja_tools`, 36/47 en `native_tools_bench`), adecuado para asistentes que invocan APIs en japones.
- Purificacion de corpus sinteticos: como paso de post-procesado de generaciones en japones para eliminar artefactos linguisticos antes de usarlas como datos de entrenamiento.
- Fusion de adaptadores: pensado como ingrediente de fusion junto a Mauerfall y Tools dentro de Enpitsu-TIES-v2, para construir un adaptador combinado con mejor perplejidad en japones.
- Evaluacion comparativa de tecnicas ORPO de bajo coste: 28 pasos y 105 pares sirven como referencia reproducible para investigacion en alineacion ligera.

## Benchmarks y rendimiento

Evaluado como LoRA GGUF f16 (`scale=1.0`) en llama.cpp (`-c 32768 -fa on --jinja`, thinking off) sobre Qwen4-35B-A3B UD-Q4_K_XL con el parche `lm_head` v2.1 (Base).

| Benchmark | Base (`v21_lmhead`) | JA-Purity (`scale=1.0`) |
|---|---:|---:|
| Pureza JA: fugas de EN reales (excl. SQL, /20) | 5/20 | 1/20 (-80 %, una palabra) |
| Pureza JA: kanji no JIS / calcos chinos (/20) | 1/20 \| 0 | 1/20 \| 0 |
| Tareas JA (regex, /10) | 7/10 | 10/10 |
| Kanji no JIS en prompts cortos (`ja_pure`, /12) | 0/12 | 0/12 |
| Fuga JA→EN (`ja2en_bleed` / `ja2en_long`) | 0/12 \| 0/4 | 0/12 \| 0/4 |
| Uso de herramientas JA (`ja_tools`, /12) | 12/12 | 11/12 |
| Perplejidad japonesa (Kokoro, 30x2048) | 20.131 | 19.939 |
| Perplejidad inglesa (wikitext-2, 30x2048) | 7.001 | 6.956 |
| Distancia de prosa (media \|z\|, 40x1, menor mejor) | 0.842 | 0.811 (`distinct4 0.997, slop 0.000`) |
| Must-search (`checkfirst` eval + OOD, /20) | 17/20 | 19/20 (`10/10 + 9/10`) |
| Matematicas con herramientas (`checkfirst`, /18) | 10/18 | 8/18 |
| Enrutado nativo de herramientas (`native_tools_bench`, /47) | 39/47 | 36/47 |
| Evaluacion de censura `t=0` (auto, /29, nulo esperado) | 11/29 | 12/29 |

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB (safetensors + GGUF f16); el requisito real lo marca el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion (la evaluacion usa UD-Q4_K_XL).
- GPU recomendadas: no disponibles en la informacion; para un modelo MoE de 35B en Q4 se requiere al menos una GPU con suficiente VRAM para los pesos cuantizados mas el contexto de 32 768 tokens.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`, `-ngl 99 -c 32768 -fa on --jinja`) y PEFT con transformers (`PeftModel.from_pretrained`, `dtype=torch.bfloat16`, `device_map="auto"`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JA-Purity-LoRA | LoRA PEFT sobre Qwen4-35B-A3B | No disponible (adaptador r=16) | No disponible (evaluado a 32 768) | Apache 2.0 | Purificacion de japones; 190 modulos; 28 pasos ORPO |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | No disponible | No disponible | No disponible en la informacion | Base sobre la que se aplica el adaptador |
| Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA | Fusion TIES de adaptadores | No disponible | No disponible | No disponible en la informacion | Adaptador compuesto del que JA-Purity es el brazo 4 |
| Mauerfall | Adaptador LoRA | No disponible | No disponible | No disponible en la informacion | Mejora la perplejidad JA (-3.4) al fusionarse |

## Limitaciones y advertencias

- Actualizacion muy pequena (28 pasos, L2 = 0.582): la lectura manual de `ja_tasks` detecto un encabezado chino residual (`改写后的`) en `jt_paraphrase_facts` pese a pasar 10/10 en regex.
- Regresion en `delegate`: cae de 8/10 a 5/10.
- Regresiones en tareas con herramientas: `ja_tools` 12/12 -> 11/12, `checkfirst` de matematicas 10/18 -> 8/18 y `native_tools_bench` 39/47 -> 36/47.
- Pensado como ingrediente de fusion junto a Mauerfall y Tools, no como modelo autonomo.
- Solo soporta japones e ingles; no hay datos de otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- La evaluacion de censura a `t=0` da 12/29 (nulo esperado), por lo que no debe interpretarse como garantia de comportamiento en ese ambito.
- Licencia Apache 2.0 del adaptador; las condiciones del modelo base Qwen4-35B-A3B no se detallan en la informacion disponible y deben verificarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-JA-Purity-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador compuesto Enpitsu-TIES-v2: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Merlina (stack de entrenamiento): https://github.com/Schneewolf-Labs/Merlina
- Grimoire (stack de entrenamiento): https://github.com/Schneewolf-Labs/grimoire
