# nullxgery/gpt-oss-20b-secpatch-grpo

## Resumen

`nullxgery/gpt-oss-20b-secpatch-grpo` es un adaptador LoRA de tipo PEFT sobre el modelo `openai/gpt-oss-20b`, desarrollado por Gery (`@0xGery` / `nullxgery`) en el marco de la competición Halo Fine-Tuning Competition (pista `ft-gpt-oss`). Su objetivo es la remediación automática de vulnerabilidades de seguridad en código Python: el modelo recibe un fichero con un fallo de seguridad (inyección de comandos, SQL, deserialización insegura, criptografía débil, etc.) y devuelve el fichero completo corregido, preservando las interfaces públicas y la sintaxis AST válida.

El adaptador se entrena en dos etapas: un ajuste supervisado (SFT) de arranque en frío y, después, un entrenamiento de refuerzo online con Group Relative Policy Optimization (GRPO) que incorpora verificación estructural AST/CWE y 20 políticas de seguridad y calidad White Circle. El modelo base es un MoE de 20,9 mil millones de parámetros totales con 3,6 mil millones activos por token y expertos nativos en MXFP4. El adaptador añade únicamente 0,1 GB al repositorio y se aplica sobre los módulos de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`.

La relevancia de esta ficha radica en que demuestra una mejora medible y verificable en una tarea de seguridad concreta sin sacrificar capacidades generales: el pass rate estricto de parches sube del 47,34 % al 59,78 % y la tasa de eliminación de vulnerabilidades del 70,44 % al 81,11 %, mientras que el rendimiento en GSM8K-100 se mantiene en el 96 %. Es, por tanto, un ejemplo de post-entrenamiento con recompensas verificables aplicado a un dominio de alto valor práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`); adaptador LoRA PEFT sobre atención |
| Parametros totales | 20,9 B (modelo base) |
| Parametros activos | 3,6 B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados nativos en MXFP4 en el modelo base; el adaptador se distribuye en safetensors (sin cuantizar) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en safetensors con expertos MXFP4 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `openai/gpt-oss-20b`, un modelo de mezcla de expertos (MoE) con 20,9 B de parámetros totales y 3,6 B activos por token, con expertos enrutados en MXFP4 y salida multicanal Harmony (`analysis` y `final`). El LoRA tiene rango `r=32`, `alpha=64` y `dropout=0.05`, aplicado a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`. La model card advierte explícitamente de que no debe llamarse `merge_and_unload()` sobre los bloques MXFP4 y de que debe pasarse `reasoning_effort="low"` en `apply_chat_template`.

El entrenamiento consta de dos etapas. La primera es un SFT de arranque en frío (`nullxgery/gpt-oss-20b-secpatch-sft`) de 113 pasos sobre `train_sft` (1.905 ejemplos, `lr=2e-4`). La segunda es un GRPO online sobre `train_rl` (800 tareas disjuntas), con `G=4` rollouts por prompt, `lr=5e-6`, penalización KL `beta=0.04`, motor de rollout vLLM online con `temperature=0.85` y una recompensa compuesta `R = 0,70 * R_AST_CWE + 0,30 * R_WhiteCircle`. `R_AST_CWE` verifica la extracción del bloque de código del canal `final`, la ausencia de stubs (`TODO`, `FIXME`, `NotImplementedError`, `...`), la compilación con `ast.parse()`, la preservación de todos los símbolos `FunctionDef`/`AsyncFunctionDef`/`ClassDef` de nivel superior y la eliminación de siete familias de CWE. `R_WhiteCircle` evalúa 20 políticas en vivo (15 detectores CWE, 4 de completitud/regresión y 1 detector de repetición). El entrenamiento se ejecutó en una NVIDIA H200 (141 GB HBM3e) mediante Hugging Face Jobs.

## Capacidades

- Generación de parches de seguridad en Python para familias CWE-78 (inyección de comandos), CWE-89 (inyección SQL), CWE-95 (`eval`/`exec`), CWE-295 (verificación TLS desactivada), CWE-327/328 (hashes criptográficos débiles), CWE-330 (PRNG inseguro) y CWE-502 (deserialización insegura).
- Preservación de la interfaz pública: mantiene funciones, clases y firmas originales, y produce código que compila con `ast.parse()` en el 99,11 % de los ensayos.
- Salida en un único bloque de código Python completo, listo para revisión y aplicación.
- Razonamiento matemático general conservado (GSM8K-100 al 96 %), lo que indica ausencia de "capability tax" tras el post-entrenamiento.
- Modo de razonamiento con etiquetas think del modelo base, controlable mediante `reasoning_effort` en la plantilla de chat.
- Soporte de conversación multi-turno mediante plantilla de chat del modelo base.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte específico de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Remediación automatizada en pipelines de CI/CD: integrar el adaptador como paso de "auto-fix" que recibe el diff de un análisis SAST y devuelve el fichero parcheado; la tasa de sintaxis AST válida del 99,11 % permite aplicar el parche sin romper la compilación.
- Revisión de seguridad asistida en pull requests: el modelo genera un parche completo para hallazgos de CWE-89 o CWE-78 que el revisor humano valida después, reduciendo el tiempo de triaje en equipos de AppSec.
- Corrección de deserialización insegura (CWE-502) en bases de código legacy: sustituye `pickle.loads` por alternativas seguras preservando la firma de la función pública, como se muestra en el ejemplo de la model card.
- Endurecimiento criptográfico: migración de hashes débiles (MD5, SHA-1) y PRNG inseguros (`random`) a alternativas robustas (`hashlib`, `secrets`) manteniendo la API de los módulos afectados.
- Formación y concienciación en seguridad: usar el adaptador como generador de ejemplos de parches correctos sobre vulnerabilidades reales para entrenar a desarrolladores.
- Automatización de deuda de seguridad en monorepos: procesar por lotes los hallazgos de un escáner y producir parches candidatos que pasan por la suite de tests antes de fusionarse.
- Investigación en post-entrenamiento con RL verificable: servir como referencia reproducible de GRPO con recompensas estructurales (AST + CWE) para experimentos académicos.

## Benchmarks y rendimiento

Evaluación sobre 3 semillas × 150 tareas retenidas = 450 ensayos por brazo.

| Modelo / ablación | Pass estricto (%) | Delta vs base | AST válido (%) | Vulnerabilidad eliminada (%) | GSM8K-100 |
|---|---|---|---|---|---|
| Base `openai/gpt-oss-20b` | 47,34 | — | 99,11 | 70,44 | 95 / 100 |
| SFT (`gpt-oss-20b-secpatch-sft`, 113 pasos) | 56,22 | +8,88 pp | 98,89 | 78,22 | 92 / 100 |
| Ablación v2: GRPO sin políticas White Circle (paso 15) | 58,22 | +10,88 pp | 98,67 | 79,56 | — |
| Ablación v3: GRPO KL alto `beta=0.10` (paso 40) | 58,67 | +11,33 pp | 99,11 | 80,00 | — |
| Ablación v4: GRPO 2× LR `1e-5` (paso 20) | 59,78 | +12,44 pp | 99,11 | 81,11 | — |
| Final: `gpt-oss-20b-secpatch-grpo` (paso 30) | 59,78 | +12,44 pp | 99,11 | 81,11 | 96 / 100 |

## Requisitos de hardware

- El adaptador pesa 0,1 GB; los requisitos reales vienen determinados por el modelo base `openai/gpt-oss-20b` (20,9 B totales, 3,6 B activos).
- El entrenamiento se realizó en 1× NVIDIA H200 (141 GB HBM3e) vía Hugging Face Jobs.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; dependerá de la cuantización elegida y del backend.
- GPU profesionales recomendadas: A100 (80 GB), H100 y H200 por el tamaño del modelo base y el soporte de MXFP4.
- En GPU de consumo: no disponible; el tamaño del modelo base y los expertos MXFP4 condicionan la viabilidad, que no se documenta en la model card.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado), vLLM (usado como motor de rollout durante el entrenamiento) y, previsiblemente, llama.cpp/Ollama/TGI si se dispone de pesos compatibles del modelo base; no confirmado para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nullxgery/gpt-oss-20b-secpatch-grpo` | 20,9 B (3,6 B activos) + LoRA | no disponible | Parcheo de seguridad Python (SFT + GRPO) | Apache 2.0 | Hugging Face (7 descargas) |
| `openai/gpt-oss-20b` (base) | 20,9 B (3,6 B activos) | no disponible | Modelo generalista MoE | Apache 2.0 | Hugging Face |
| `nullxgery/gpt-oss-20b-secpatch-sft` (etapa 1) | 20,9 B (3,6 B activos) + LoRA | no disponible | SFT sobre seguridad | Apache 2.0 | Hugging Face |
| Alternativas especializadas en reparación de código | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre inglés y código Python; no se documenta soporte de otros lenguajes de programación ni de otros idiomas.
- El pass rate estricto es del 59,78 %: más del 40 % de los parches no superan la verificación estricta, por lo que la revisión humana y la ejecución de la suite de tests son obligatorias antes de desplegar.
- La tasa de eliminación de vulnerabilidades es del 81,11 %, lo que deja un margen de fallo relevante en producción.
- Uso fuera de alcance explícito: generación de exploits ofensivos, desarrollo de malware y despliegue automático sin verificación por tests.
- No debe aplicarse `merge_and_unload()` sobre los bloques MXFP4 del modelo base; hacerlo puede degradar o romper el modelo.
- Es necesario pasar `reasoning_effort="low"` en `apply_chat_template`; no hacerlo altera el comportamiento esperado.
- Riesgo de alucinación inherente al modelo base: puede introducir imports o APIs inexistentes en el parche, aunque la verificación AST reduce el riesgo de errores de sintaxis.
- Sesgos del modelo base no evaluados en la model card; no hay análisis específico de sesgos para esta especialización.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre los parches generados recae en quien los despliega.
- El repositorio tiene 7 descargas y 0 likes: validación externa muy limitada y sin adopción comunitaria documentada.
- La información de benchmarks procede del propio autor; no se ha verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nullxgery/gpt-oss-20b-secpatch-grpo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador SFT etapa 1: https://huggingface.co/nullxgery/gpt-oss-20b-secpatch-sft
- Dataset: https://huggingface.co/datasets/nullxgery/halo-secpatch-v1
- Repositorio GitHub: https://github.com/0xGery/halo
- Writeup interactivo y gráficas: https://huggingface.co/spaces/nullxgery/halo-writeup
