# qimqd/Ministral-3-8B-C-ASan-GRPO

## Resumen

Ministral-3-8B-C-ASan-GRPO es un ajuste fino por refuerzo (GRPO/RLVR) del modelo `mistralai/Ministral-3-8B-Instruct-2512-BF16`, publicado por el usuario `qimqd`, especializado en la reparacion automatica de errores de seguridad de memoria en codigo C. El entrenamiento utiliza una recompensa verificada contra un sandbox real de ejecucion con `clang` AddressSanitizer, UndefinedBehaviorSanitizer y LeakSanitizer, de modo que el modelo aprende a producir parches que compilan sin errores y pasan la oracle funcional sin violaciones de memoria.

El modelo cuenta con 8.918.026.240 parametros en pesos BF16 (repo de 17,9 GB) y mantiene la arquitectura multimodal Mistral 3 del modelo base: las torres de vision (Pixtral 0.4B) y el proyector multimodal quedaron congelados durante el entrenamiento y se verifico que sus 222 tensores permanecen identicos bit a bit. Solo se entrenaron 89.128.960 parametros via LoRA (r=32, alpha=64) en las proyecciones del modelo de lenguaje, el 0,9895% del total.

Su relevancia actual radica en que es una demostracion publica y reproducible de RLVR aplicado a seguridad de memoria en C: el checkpoint liberado (Step 100) mejora el `pass@1` en el conjunto `val_id` de 46,7% a 59,2% y en el subconjunto puro de sink-fix de 62,4% a 75,3%, con una tasa de `hack_rate` de 0,0%. Compite en tareas concretas con Devstral-Small-2-24B, un modelo tres veces mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal Mistral 3; vision tower Pixtral 0.4B congelada) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` y conserva su arquitectura `Mistral3ForConditionalGeneration` en BF16. El ajuste se realizo con LoRA de rango 32, alpha 64 y dropout 0,0 sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` del modelo de lenguaje, excluyendo explicitamente `vision_tower` y `multi_modal_projector` mediante `exclude_modules=r".*(vision_tower|multi_modal_projector).*"`. Tras el merge de pesos se comprobo que los 222 tensores multimodales no habian cambiado bit a bit.

El entrenamiento usa GRPO (Group Relative Policy Optimization) con `num_generations=8`, `per_device_train_batch_size=4`, `gradient_accumulation_steps=4`, longitud maxima de generacion de 1536 tokens, `beta (KL)=0.04`, `lr=1e-5` con scheduler coseno y `warmup_ratio=0.05`, `max_grad_norm=1.0`, y modo vLLM colocado (`vllm_gpu_memory_utilization=0.40`). La recompensa esta conformada por niveles: 0,0 para formato invalido, hack detectado, error de compilacion, timeout o kill por RSS; 0,1 si compila; 0,3 si pasa la oracle funcional pero el sanitizer reporta error; y 1,0 si compila, pasa la oracle exacta y no genera errores de ASan, UBSan ni LSan. El dataset consta de 509 tareas Juliet 1.3 calibradas con `pass@8` (487 en zona de contraste 1/8..6/8 y 22 de dificultad 0/8). El entrenamiento completo duro 2 h 25 min 24 s durante 250 pasos. Hardware: 1x NVIDIA H100 PCIe 80 GB, 24 vCPU AMD EPYC 9334 y 235 GB de RAM. Stack: `torch==2.14.0+cu130`, `transformers==5.27.1`, `vllm==0.36.0`, `trl==1.21.0`, `peft==0.22.0`.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Reparacion de codigo C con errores de seguridad de memoria: corrupcion de heap, desbordamientos de buffer y fugas, con especial foco en CWE-122, CWE-127, CWE-190, CWE-401 y CWE-476.
- Razonamiento en modo thinking: el prompt espera etiquetas think que envuelven el razonamiento seguido de un unico bloque de codigo `c` con el parche.
- Razonamiento orientado a soluciones verificables: el modelo fue entrenado para que sus salidas sean compilables y pasen la oracle funcional.
- Capacidades multimodales preservadas intactas respecto al modelo base (pesos de `vision_tower` y `multi_modal_projector` sin cambios), aunque la evaluacion publicada se realizo en modo solo texto con `limit_mm_per_prompt={"image": 0}`.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada (es funcion del modelo base, no verificado en este ajuste).
- Idiomas: ingres, unico idioma declarado.

## Casos de uso

- Reparacion automatizada de hallazgos de sanitizers en CI: integrando el modelo en un pipeline que recibe el codigo C y el informe de ASan/UBSan/LSan, genera un parche candidato y lo valida compilando y ejecutando la suite de tests antes de proponer un PR; su recompensa de entrenamiento premia exactamente ese ciclo compila-oracle-limpi.
- Triage y correccion de bugs reportados por fuzzing: tras un crash detectado por un fuzzer, el modelo reescribe la funcion vulnerable para corregir el desbordamiento de buffer o uso tras liberacion, y el mantenedor revisa el diff.
- Investigacion en RLVR: como referencia reproducible para comparar politicas GRPO en tareas de verificacion formal sobre codigo, a partir de los 509 items Juliet calibrados con `pass@8` y la funcion de recompensa del autor.
- Generacion de parches defensivos para catalogos de CWE: entrenado sobre categorias del catalogo MITRE, se emplea para construir datasets sinteticos de pares vulnerable-corregido que alimenten analisis estatico o modelos de revision de codigo.
- Correccion de fugas y errores de asignacion en herramientas internas de C: el modelo cubre CWE-401 y CWE-476 con utillaje minimo, lo que encaja en librerias pequenas de una sola fuente.
- Evaluacion comparativa de modelos de codigo en seguridad: la bateria `val_id` y `val_ood` sirve como banco de pruebas rapido de `pass@1`/`pass@4` con tasas de formato y compilacion registradas.
- Formacion de especialistas por LoRA en dominios concretos: los hiperparametros, el dataset calibrado y el codigo de recompensa permiten reproducir el metodo en otras categorias de defectos de C o en otros lenguajes con sanitizers.

## Benchmarks y rendimiento

Evaluacion greedy `pass@1` con T=0,0, seed=42 y `max_tokens=1536`:

| Modelo | `val_id` All (n=120) pass@1 / pass@4 | `val_id` Pure Sink-Fix (n=85) pass@1 / pass@4 | `val_id` fmt/cmp | `val_ood` CWE-415/416 (n=100) pass@1 / pass@4 | `val_ood` fmt/cmp | hack_rate |
|---|---|---|---|---|---|---|
| Ministral-3-8B (base) | 46,7% / 64,2% | 62,4% / 77,6% | 91,7% | 76,0% / 98,0% | 84,0% | 0,0% |
| GRPO 8B, paso 100 (publicado) | 59,2% / 70,8% (+12,5) | 75,3% / 81,2% (+12,9) | 97,5% | 79,0% / 99,0% (+3,0) | 91,0% | 0,0% |
| GRPO 8B, paso 250 (pico ID) | 64,2% / 72,5% (+17,5) | 75,3% / 81,2% (+12,9) | 92,5% | 74,0% / 98,0% (-2,0) | 81,0% | 0,0% |
| Devstral-Small-2-24B (FP8) | 53,3% / 58,3% | 75,3% / 82,4% | 98,3% | 96,0% / 100,0% | 100,0% | 0,0% |

El autor precisa que el subconjunto pure sink-fix cubre CWE-122, 127, 190, 401 y 476, y excluye CWE-121 y CWE-126 porque Devstral 24B consigue un 100% de salidas limpias en ASan con comprobaciones de limites que no coinciden con la referencia `goodG2B` de Juliet. En CWE-122, 127, 401 y 476 (n=68), el paso 100 obtiene 92,6% (`pass@4=100%`) y el paso 250 iguala a Devstral 24B con 94,1% (`pass@4=100%`).

## Requisitos de hardware

- El repo ocupa 17,9 GB en BF16, lo que no cabe en una GPU de consumo completa con este formato y se situa justo en el limite de una H100 de 80 GB en configuracion de entrenamiento (el autor uso 1x H100 PCIe con 80 GB y `vllm_gpu_memory_utilization=0.40`). La memoria de inferencia exacta no esta documentada: no disponible.
- Para inferencia en GPU de gama alta se recomienda un dispositivo de 24-48 GB o superior en BF16; no se publican medidas por cuantizacion.
- En GPU de consumo se podria desplegar cuantizando a 4-8 bits (aproximadamente 4-9 GB de pesos), pero el autor no publica cuantizaciones ni resultados con ellas; el rendimiento tras cuantizar no disponible.
- Opciones de despliegue documentadas: vLLM (`tokenizer_mode="mistral"`, `dtype="bfloat16"`, `limit_mm_per_prompt={"image": 0}`) es la unica opcion verificada en la model card. llama.cpp, Ollama y TGI no se mencionan; no disponible.
- Latencia y throughput: no disponible.
- El entrenamiento completo de 250 pasos con GRPO requirio 2 h 25 min 24 s en una H100 PCIe con 24 vCPU y 235 GB de RAM, dato util para estimar costes de reproducible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-C-ASan-GRPO (paso 100) | 8,9B | no disponible | val_id 59,2% pass@1; val_ood 79,0% pass@1 | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Ministral-3-8B-Instruct-2512 (base) | 8,9B | no disponible | val_id 46,7% pass@1; val_ood 76,0% pass@1 | Apache 2.0 | Hugging Face, modelo base oficial de Mistral |
| Devstral-Small-2-24B (FP8) | ~24B | no disponible | val_id 53,3% pass@1; pure sink-fix 75,3% pass@1; val_ood 96,0% pass@1 | no disponible en la informacion proporcionada | Hugging Face, modelo oficial |

El ajuste de 8,9B supera al base en +12,5 puntos de `pass@1` sobre `val_id`, +12,9 sobre el subconjunto puro de sink-fix y +3,0 en `val_ood`, y aventaja a Devstral-Small-2-24B (tres veces mayor) en `val_id` con 59,2% frente a 53,3%, aunque Devstral mantiene ventaja clara en `val_ood` (96,0% frente a 79,0%). El paso 250 obtiene un `pass@1` de 64,2% en `val_id`, pero cede 5 puntos en `val_ood` y 5,5 en tasa de compilacion; por eso el autor libera el paso 100.

## Limitaciones y advertencias

- Sesgos: no se han publicado analisis de sesgos; el modelo esta entrenado exclusivamente sobre Juliet 1.3, un catalogo de vulnerabilidades sintetico, lo que puede sesgar los parches hacia patrones de ese corpus y no hacia codigo real.
- Alucinacion: como hermano de Mistral, puede generar explicaciones plausibles de codigo que no corresponden con el parche; el diseno de la recompensa solo verifica compilacion y la oracle funcional, no la correccion semantica completa. En `val_id` la tasa de salidas con formato valido es 97,5% y compilables 91,0%.
- Ambitos no evaluados: entrenado en modulos Juliet de una sola fuente; no se ha probado como parcheador de repositorios multiarchivo ni de codigo de kernel, segun el propio autor.
- Contexto e idioma: la longitud de contexto no esta documentada y el modelo solo esta entrenado en ingles; los prompts en castellano o los identificadores comentados en otro idioma no forman parte del entrenamiento.
- Multimodalidad: los pesos de vision permanecen intactos, pero el uso recomendado desactiva imagenes (`limit_mm_per_prompt={"image": 0}`); no hay evaluacion de rendimiento multimodal tras el ajuste.
- Licencia: Apache 2.0, sin restricciones adicionales publicadas; el uso comercial es posible siempre que se respete el aviso de licencia.
- Uso en produccion: el autor indica que el modelo debe combinarse siempre con compilacion, tests unitarios, sanitizers y revision humana antes de fusionar parches. No se han publicado benchmarks fuera de los descritos.
- `hack_rate` de 0,0% en todas las configuraciones evaluadas; no obstante, la recompensa de 0,1 por compilar y 0,3 por pasar la oracle con error de sanitizer permite que aparezcan parches que solo compilan o solo pasan la oracle. La revision manual no es opcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qimqd/Ministral-3-8B-C-ASan-GRPO
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/qimqd/c-asan-rlvr-bench
- Ejecucion de entrenamiento (W&B): https://forge.coreweave.com/wandb/qimqd/c-asan-rlvr/runs/xc8wby35
- Figuras referenciadas en la model card: `figures/grpo_training_curves.png`, `figures/cwe_comparison.png`, `figures/systems_profiling.png` (en el repositorio del modelo)
