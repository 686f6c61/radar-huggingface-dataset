# ZerosCODEXD/varmaan-24b-v1-lora

## Resumen

Varmaan-24B v1 es un adaptador LoRA (formato PEFT) publicado por ZerosCODEXD sobre el modelo base `mistralai/Devstral-Small-2507`, un transformer denso de Mistral AI orientado a ingenieria de software agente. El adaptador se ha entrenado con un pipeline de dos fases: SFT con QLoRA en 4 bits y, a continuacion, un pase offline de DPO implementado en PyTorch puro para evitar problemas de dispositivo con `DPOTrainer` de TRL. El objetivo declarado es que el modelo navegue repositorios bajo limites estrictos de observacion (150 lineas o 4.000 caracteres por resultado de herramienta), localice causas raiz, aplique parches quirurgicos y verifique cada cambio contra tests reales.

El repositorio pesa 0,8 GB, lo que corresponde a los pesos del adaptador y no al modelo completo. La model card reporta resultados en HumanEval, MBPP+ y un conjunto agente limpio de 11 tareas, donde el adaptador queda ligeramente por debajo del base en tasa de exito (89/101 frente a 92/101) pero reduce un 20 % el numero medio de pasos agente (5,89 frente a 7,40). Es relevante como ejemplo de adaptador especializado en tool calling y verificacion de codigo con licencia Apache 2.0, aunque su rendimiento bruto no supera al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Devstral-Small-2507); adaptador LoRA sobre atencion y proyecciones del base |
| Parametros totales | No disponible en la informacion proporcionada (el nombre comercial indica 24B, no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_seq_len=2048`; la ventana nativa del base no se indica) |
| Tipos de cuantizacion | Base entrenado en 4 bits (`unsloth/Devstral-Small-2507-unsloth-bnb-4bit`); el adaptador se distribuye en safetensors PEFT. No se listan cuantizaciones GGUF del adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); exportacion a Modelfile de Ollama incluida en el repo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Devstral-Small-2507, un transformer denso de Mistral AI disenado para tareas de ingenieria de software agente con formato de tool calling nativo de Mistral Tekken (`[TOOL_CALLS]` y turnos `tool`). El entrenamiento se dividio en dos etapas. La primera es un SFT con QLoRA en 4 bits sobre dos Tesla T4 en fp16, con rango `r=32`, `lora_alpha=32`, `lr=1e-5`, enmascarado de tokens no asistente (`-100`) y `max_seq_len=2048`. El conjunto consta de 682 trazas multi-turno validadas procedentes de SWE-bench/SWE-smith-trajectories (301), deepmind/code_contests (230), bigcode/bigcodebench (149) y 2 trazas de persona, con eliminacion de entradas que filtrarian benchmarks y sustitucion por tareas Python/JS verificadas en sandbox. Se reporta `eval_loss=0.3749`, `train_loss=0.4749` y un 26,1 % de tokens supervisados.

La segunda etapa es un pase offline de DPO en PyTorch puro sobre 120 pares verificados en sandbox (30 pasos con `grad_accum=4`), tras precalcular las log-probabilidades de referencia en 761,9 s. La perdida baja de 0,3844 en el paso 1 a 0,0849 en el paso 30, con precision de preferencia 1,00 y margen 5,9707. Una innovacion operativa destacable es la alineacion de truncado entre entrenamiento e inferencia: cada salida historica de herramienta se recorta a 150 lineas o 4.000 caracteres, igual que en el runtime en vivo, lo que reduce el desajuste distribucional al desplegar.

## Capacidades

- Generacion de codigo y aplicacion de parches quirurgicos sobre repositorios multi-archivo.
- Tool calling y function calling con el formato nativo de Mistral (`[TOOL_CALLS]`).
- Razonamiento agente multi-paso con bucle de observacion, edicion y verificacion.
- Verificacion de cambios ejecutando tests unitarios o compiladores antes de concluir.
- Navegacion eficiente de repositorios bajo topes de observacion estrictos (150 lineas / 4.000 caracteres por resultado).
- Soporte de herramientas web con proteccion SSRF en el harness del autor (`allow_web=True`).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reparacion automatica de tests fallidos en CI: el agente recibe un repositorio y un comando de verificacion (`pytest -q`), localiza la causa raiz con lecturas dirigidas, aplica un parche y valida el resultado antes de cerrar la tarea.
- Integracion en pipelines de revision de codigo: el adaptador puede invocarse desde un cliente compatible con OpenAI (Ollama, vLLM o llama.cpp) para proponer y verificar parches sobre un checkout de PR.
- Asistente de desarrollo local con Ollama: la exportacion a Modelfile permite ejecutar `ollama run varmaan-24b` en estaciones de trabajo con GPU consumer, sin depender de APIs externas.
- Migracion y refactorizacion multi-archivo: el entrenamiento con trazas SWE-smith y el truncado alineado favorecen tareas que requieren leer varios ficheros sin desbordar el contexto.
- Generacion de codigo en Python y JavaScript con verificacion en sandbox: los datos de `code_contests` y `bigcodebench` cubren ambos lenguajes y el harness permite ejecutar tests antes de aceptar el cambio.
- Automatizacion de tareas de mantenimiento de repositorios: busqueda de regresiones, localizacion de simbolos y aplicacion de cambios acotados mediante el bucle CLI (`varmaan --repo ... --task ... --verify ...`).

## Benchmarks y rendimiento

Resultados reportados por el autor en ejecuciones en Kaggle con 2x Tesla T4, con proteccion contra fuga de train set y grader EvalPlus MBPP+:

| Suite | Base Devstral-24B | Varmaan-24B (v19 SFT+DPO) | Notas |
|---|---:|---:|---|
| HumanEval (40 tareas) | 40/40 (100,0 %) | 39/40 (97,5 %) | Fallo en HumanEval/32 |
| MBPP+ (50 tareas, EvalPlus) | 42/50 (84,0 %) | 41/50 (82,0 %) | Fallo en la tarea 71 |
| Clean Agent Suite (11 tareas) | 10/11 (90,9 %) | 9/11 (81,8 %) | `avg_steps=5,89` frente a 7,40 (aprox. 20 % menos pasos) |
| Combinado (101 tareas) | 92/101 (91,1 %) | 89/101 (88,1 %) | `no_tool=12` frente a 11; `loops=1` en ambos |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa 0,8 GB, pero la inferencia requiere cargar el modelo base Devstral-Small-2507; con cuantizacion 4 bits el base de ~24B suele caber en 16-24 GB de VRAM, aunque el dato no esta confirmado en la ficha.
- GPU recomendadas: el autor entreno en 2x Tesla T4 (fp16, base en 4 bits). Para inferencia se puede usar A100, H100, RTX 4090 o RTX 3090 con cuantizacion adecuada.
- GPU consumer: probablemente viable en RTX 4090 (24 GB) con base en 4 bits; en GPUs de 16 GB la viabilidad no esta confirmada.
- Despliegue: Ollama (via `Modelfile` exportado), vLLM, llama.cpp y cualquier servidor compatible con OpenAI. El repo incluye `OpenAICompatClient` y `VarmaanAgent`.
- Latencia y throughput: no disponibles. El autor reporta 5h 50m de SFT y 55m 45s de DPO en 2x T4, pero no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Varmaan-24B v1 (LoRA) | ~24B (base) | No disponible | 89/101 combinado; 5,89 pasos agente | Apache 2.0 | Hugging Face (PEFT) |
| Devstral-Small-2507 (base) | ~24B | No disponible en la ficha | 92/101 combinado; 7,40 pasos agente | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-32B | 32B | No disponible en la ficha | No comparable en los mismos suites | Apache 2.0 (variantes) | Hugging Face |
| Codestral-22B | 22B | No disponible en la ficha | No comparable en los mismos suites | Licencia Mistral no comercial | Hugging Face |

La comparativa directa mas relevante es con su propio base: Varmaan-24B pierde 1 tarea por suite pero reduce un 20 % los pasos agente en tareas multi-archivo. Frente a Qwen2.5-Coder-32B o Codestral-22B no hay datos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Tasa de exito bruta inferior al base: 89/101 frente a 92/101 en el combinado; el beneficio medido es eficiencia de pasos, no precision.
- Entrenado solo en ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- El conjunto de entrenamiento es pequeno (682 trazas SFT, 120 pares DPO), con riesgo de sobreajuste a dominios concretos de Python/JS.
- El adaptador depende del modelo base `mistralai/Devstral-Small-2507`; no es un modelo autonomo.
- La rama experimental `v20 UI` no se publico como pesos principales por bucles de repeticion en CSS/base64 con decodificacion greedy.
- Riesgo de alucinacion en tool calling no cuantificado; el harness incluye comprobaciones de inspeccion y proteccion SSRF, pero no se reportan tasas de fallo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben respetar tambien la licencia de Mistral AI.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ZerosCODEXD/varmaan-24b-v1-lora
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2507
- Repositorio GitHub: https://github.com/Zeros-CodeXD/Varmaan
- Dataset de entrenamiento: `zerosg5/varmaan-qwen3-30b-coder-train` (Kaggle)
- Adaptador DPO: `zerosg5/varmaan-devstral-dpo-only` (Kaggle)
- Benchmark: `zerosg5/varmaan-swe-bench-lite-and-humaneval-benchmark` (Kaggle)
