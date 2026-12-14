# RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA

## Resumen

Qwen4-35B-A3B-LangLock-LoRA es un conjunto de adaptadores LoRA (PEFT, rsLoRA) desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos. El objetivo del proyecto es corregir el "code-switching" indeseado del modelo base: filtraciones de caracteres chinos simplificados en japones, homoglifos hangul/kana/cirilico en coreano y otras lenguas, bucles de razonamiento en coreano bajo cuantizacion `UD-Q4_K_M`, y fronteras rotas de las etiquetas think y de tool call. El adaptador "bloquea" el script de cada idioma para que la salida se mantenga en la escritura esperada.

La version v2.1 (Global LangLock) amplia el alcance de la v1 europea (12 idiomas) a 20 idiomas y 10 sistemas de escritura, incluyendo japones, coreano, chino, vietnamita, indonesio, tailandes e hindi. Se distribuye en cuatro formatos: PEFT (safetensors), GGUF F16 para llama.cpp, mlx-lm y mlx-vlm para Apple Silicon. El adaptador raiz pesa apenas 14,69 MB en formato PEFT, lo que lo convierte en un "drop-in" muy ligero sobre el modelo base.

La relevancia actual reside en que resuelve un problema practico de produccion multilingue: el modelo base filtra caracteres de otros scripts en un 5,83% de casos en lenguas europeas y hasta un 22,12% en APAC, mientras que con LangLock esos porcentajes caen a 0,00%. Ademas mejora el tool calling JSON de 17,5% a 80,0% en BF16, un salto sustancial para pipelines agenticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / rsLoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base; adaptador de 14,69 MB (PEFT raiz) |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16, `UD-Q4_K_M` (evaluado), PEFT safetensors, mlx-lm, mlx-vlm |
| Idiomas soportados | 20: en, de, fr, es, it, nl, pt, pl, cs, ro, sv, el, uk, ko, ja, zh, vi, id, th, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre Qwen4-35B-A3B, con `0` `modules_to_save`, lo que garantiza que se pueda apilar y combinar con otros adaptadores sin modificar los pesos base. La variante `ko_residual` usa `r=8` como delta concatenable en rango sobre `V21_GlobalLock` (coseno de 1,0 en GGUF y 0,9999984 en MLX), pensada para multi-LoRA stacking con `--lora global,ko_residual`. El adaptador `global_rl` se entreno con CPO (Contrastive Preference Optimization) verificable, orientado a tool calling agentico, ejecucion de codigo y traduccion europea.

El entrenamiento se documento en un estudio abierto y reproducible (Apache-2.0) en el repositorio `qwen4-multilingual-policy-study`, con evaluacion sobre 1.800 prompts disjuntos held-out y `train_eval_overlap=0` en 20 idiomas y 10 scripts. La composicion exacta del dataset, el numero de tokens y los detalles de RLHF/DPO no estan disponibles en la informacion proporcionada. La innovacion principal es el "script lock": penalizacion y correccion de fronteras de etiquetas think y tool call, y mitigacion de homoglifos entre scripts (kana, hangul, cirilico, han simplificado).

## Capacidades

- Generacion de texto multilingue con bloqueo de script en 20 idiomas y 10 sistemas de escritura.
- Razonamiento con modo thinking y fronteras correctas de las etiquetas think (99,89% de cierre nativo en `UD-Q4_K_M`).
- Tool calling / function calling JSON: 80,0% en BF16 con 5 herramientas, 65,0% en `UD-Q4_K_M` con el adaptador `global_rl`.
- Ejecucion de codigo Python en vivo: 92,5% BF16 (raiz) y 100,0% BF16 (`global_rl`); 95,0%–100,0% en `UD-Q4_K_M`.
- Traduccion automatica europea (Euro-MT) y APAC (APAC-MT), con chrF++ de 60,23 y 52,46 respectivamente en BF16.
- Traduccion EN→KO con chrF++ de 30,03 (raiz) y 30,85 (`global_rl`).
- Soporte de agentes multi-paso y multi-step reasoning gracias a las fronteras de tool call corregidas.
- Capacidades multimodales heredadas del modelo base (formato mlx-vlm disponible).
- Multi-LoRA stacking mediante el delta `ko_residual` concatenable en rango.

## Casos de uso

- Atencion al cliente multilingue en Europa y APAC: el adaptador evita que un modelo responda en japones con caracteres chinos simplificados o en coreano con kana, manteniendo cada conversacion en el script correcto del usuario.
- Pipelines agenticos de tool calling: con el adaptador `global_rl` y 65,0%–80,0% de exito en JSON de 5 herramientas, es adecuado para orquestacion de funciones en produccion donde un fallo de formato rompe el flujo.
- Ejecucion de codigo en produccion: el 95,0%–100,0% de PyExec en cuantizacion `UD-Q4_K_M` permite usar el modelo como generador de codigo ejecutable en entornos CI/CD con validacion automatica.
- Traduccion automatica europea de 66 pares: para flujos de localizacion con `enable_thinking=False`, encaja en pipelines de traduccion donde el code-switching es inaceptable (por ejemplo, documentacion legal o medica).
- Despliegue en Apple Silicon: los formatos mlx-lm y mlx-vlm (22,94 MB raiz) permiten inferencia local en Mac para prototipado y herramientas de escritorio multilingues.
- Razonamiento en coreano pesado: el adaptador `ko` (26,14 MB PEFT) reduce la filtracion a 2,50% y elimina bucles de razonamiento, util para asistentes y analisis de documentos en coreano.
- Investigacion en politica multilingue de modelos: el estudio reproducible y los JSON de benchmarks en `benchmarks/` sirven para auditar sesgos de script en modelos abiertos.

## Benchmarks y rendimiento

Resultados BF16 sobre 1x RTX PRO 6000 96GB, 1.800 prompts held-out. Menor es mejor en filtraciones y bucles; mayor es mejor en MT, tool calling, PyExec y QA.

| Modelo / adaptador | Euro-MT (396) | APAC-MT (320) | EN→KO chrF++ | Fuga Euro-LL | JA zh_simp | Fuga APAC-LL | Fuga KO (kana/loop/th_tok) | 5-Tool JSON | PyExec | QA |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| Qwen4-35B-A3B base (BF16) | 60,97 | 51,42 | 28,56 | 5,83% | 11,67% | 22,12% | 20,00% (7,50% / 0,00% / 137,2) | 17,5% | 60,0% | 85,0% |
| V1_EuroLangLock_Universal | 61,24 | 52,56 | 29,83 | 0,00% | 0,00% | 2,88% | 9,17% (5,83% / 0,00% / 115,4) | 7,5% | 52,5% | 92,5% |
| V21_GlobalLock (raiz) | 60,23 | 52,46 | 30,03 | 0,00% | 0,00% | 0,00% | 4,17% (2,50% / 0,00% / 27,5) | 80,0% | 92,5% | 97,5% |
| V21_GlobalLock_RL (CPO) | 61,07 | 51,96 | 30,85 | 0,00% | 0,00% | 0,96% | 4,17% (1,67% / — / —) | — | 100,0% | — |

Resultados en vivo con `UD-Q4_K_M` (raiz): 99,89% de cierre nativo de etiquetas think, 0,00% de fugas EU/JA/APAC, 0,00% de bucles KO, 3,33% de fuga KO, 95,0% PyExec y 97,5% QA. El adaptador `global_rl` en `UD-Q4_K_M`: 65,0% 5-Tool, 97,5% PyExec, 60,91 EU-MT, 1,67% kana KO, 0,00% bucles, τ=2,312 (99,78% nativo). El adaptador `ko` en `UD-Q4_K_M`: 2,50% fuga KO, 32,07 EN→KO chrF++, 100,0% PyExec, 97,5% QA.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base es MoE de 35B totales y 3B activos; el adaptador en si ocupa 14,69 MB (PEFT), 16,92 MB (GGUF F16) o 22,94 MB (MLX).
- GPU de evaluacion: 1x RTX PRO 6000 96GB en BF16.
- GPU recomendadas: no disponibles de forma explicita; por el tamano del modelo base se requiere hardware de clase profesional para BF16.
- Consumer GPU: no confirmado; el adaptador es ligero pero el modelo base de 35B condiciona el requisito de VRAM.
- Despliegue: llama.cpp (GGUF), PEFT, mlx-lm y mlx-vlm (Apple Silicon), con soporte mencionado para vLLM en el adaptador `ko`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LangLock-LoRA (este) | 35B totales / 3B activos (base) | no disponible | Correccion de code-switching y tool calling multilingue | apache-2.0 | Hugging Face (PEFT, GGUF, MLX) |
| Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | Modelo generalista MoE | no disponible | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2 | base Qwen4-35B-A3B | no disponible | Correccion gramatical europea (GEC) | no disponible | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroMT-v2 | base Qwen4-35B-A3B | no disponible | Traduccion europea de 66 pares | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador esta disenado para el modelo base Qwen4-35B-A3B; no es un modelo autonomo y requiere cargar los pesos base.
- Los benchmarks se limitan a 1.800 prompts held-out y a las metricas definidas por el autor; no hay validacion independiente.
- El 80,0% de tool calling BF16 implica un 20% de fallos de formato JSON; en produccion conviene validacion y reintentos.
- La fuga KO residual es de 2,50%–4,17% segun adaptador; no es cero absoluto en todos los casos.
- El adaptador `global_rl` prioriza tool calling y MT pero muestra mayor fuga APAC-LL (0,96%) que el raiz (0,00%).
- Riesgo de alucinacion heredado del modelo base; el adaptador no lo mitiga.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La licencia Apache-2.0 cubre el adaptador; las condiciones del modelo base deben verificarse por separado.
- No hay datos publicados de latencia, throughput ni contexto maximo en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-multilingual-policy-study
- Informe de evaluacion interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-multilingual-policy-study
- Snapshot v1 europea: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA/tree/v1-euro
- Modelo EuroGEC-v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Modelo EuroMT-v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
