# RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA

## Resumen

Qwen4-35B-A3B-EuroLangLock-LoRA (posteriormente renombrado por el autor como Qwen4-35B-A3B-LangLock-LoRA) es un adaptador LoRA desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo no es mejorar el conocimiento del modelo base, sino corregir un problema concreto de comportamiento multilingue: las fugas de escritura (script leaks) entre idiomas, el code-switching no deseado y la rotura de los limites de las etiquetas think y tool_call en un total de 20 idiomas y 10 sistemas de escritura distintos.

El adaptador se distribuye como delta LoRA puro (sin `modules_to_save`), con un tamano de fichero de entre 11,5 MB y 34,4 MB segun la variante, lo que lo convierte en un complemento extremadamente ligero que no modifica los pesos del modelo base. Se publica en formato PEFT (safetensors), GGUF F16 para llama.cpp, y adaptadores para mlx-lm y mlx-vlm orientados a Apple Silicon.

Es relevante porque aborda un fallo practico muy comun en modelos multilingues de gran tamano: la contaminacion cruzada de alfabetos (por ejemplo, caracteres chinos simplificados en respuestas en japones, o Hangul y kana mezclados en coreano) y los bucles de razonamiento en cuantizaciones agresivas como UD-Q4_K_M. El autor publica un estudio reproducible con 1.800 prompts disjuntos de evaluacion bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | no disponible (el adaptador es un delta; el modelo base es Qwen4-35B-A3B) |
| Parametros activos | no disponible (heredados del modelo base) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | GGUF F16 distribuido; evaluado sobre UD-Q4_K_M del modelo base |
| Idiomas soportados | en, de, fr, es, it, nl, pt, pl, cs, ro, sv, el, uk, ko, ja, zh, vi, id, th, hi (20 idiomas, 10 escrituras) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF F16, mlx-lm, mlx-vlm |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre el modelo base Qwen4-35B-A3B, que es un transformer con arquitectura MoE (segun la nomenclatura A3B, con parametros activos reducidos respecto al total). El adaptador no modifica la arquitectura del modelo base ni anade modulos de salida (`modules_to_save=0`), por lo que es un drop-in puro que se puede apilar con otros adaptadores. El autor emplea la tecnica rsLoRA y ofrece variantes con distinto rango: la variante `ko_residual` usa `r=8` como delta concatenable en rango sobre el adaptador global congelado.

El entrenamiento se organiza en varias ramas (arms): `V21_GlobalLock` (mezcla de 25 adaptadores, "soup"), `V21_GlobalLock_RL` (optimizacion con CPO verificable), `V21_Stack_Korean` (adaptador unico que combina GlobalLock y Korean_Residual) y `V21_Korean_Residual` (delta de rango 8). La evaluacion se realiza sobre 1.800 prompts disjuntos con `train_eval_overlap=0`, cubriendo Euro-12L y APAC-8L. Los datos de entrenamiento (numero de tokens, composicion exacta del dataset) no estan disponibles en la informacion proporcionada. El autor publica el codigo reproducible en GitHub bajo Apache-2.0.

## Capacidades

- Generacion de texto multilingue en 20 idiomas y 10 sistemas de escritura, con bloqueo de escritura (script-lock) para evitar fugas entre alfabetos.
- Correccion de code-switching no deseado en respuestas monolingues.
- Estabilizacion de los limites de las etiquetas think y tool_call en el modelo base.
- Tool calling / function calling: la variante BF16 alcanza un 80,0% en una prueba de 5 herramientas con salida JSON.
- Ejecucion de codigo Python en vivo: 92,5% en BF16 y 95,0%–100,0% en cuantizacion UD-Q4_K_M segun variante.
- Razonamiento multi-paso con modo thinking (etiquetas think) preservado.
- Traduccion automatica europea (Euro-MT) y APAC (APAC-MT), con chrF++ de 60,23–61,07 en Euro-MT y 51,96–52,56 en APAC-MT.
- Traduccion EN→KO con chrF++ de 28,56–32,07 segun variante.
- Reduccion de bucles de razonamiento en coreano bajo cuantizacion UD-Q4_K_M (0,00% de loop en variantes globales).
- Compatibilidad con llama.cpp, mlx-lm, mlx-vlm y vLLM (mencionado para la variante ko).

## Casos de uso

- Atencion al cliente multilingue en Europa: el adaptador mantiene respuestas estrictamente en el idioma del usuario (por ejemplo, espanol o aleman) sin fugas de caracteres de otros alfabetos, lo que es critico en produccion con cuantizacion Q4.
- Traduccion automatica de produccion: la variante `global_rl` ofrece 61,07 de chrF++ en Euro-MT y 60,91 en cuantizacion, adecuada para pipelines de traduccion entre los 12 idiomas europeos soportados.
- Agentes con tool calling: la variante BF16 alcanza 80,0% en 5-Tool JSON y la RL llega a 100,0% en PyExec BF16, lo que la hace apta para agentes que ejecutan codigo y llaman funciones en entornos controlados.
- Despliegue en Apple Silicon: los adaptadores mlx-lm y mlx-vlm (22,94 MB) permiten ejecutar el modelo base cuantizado en Mac con bloqueo de escritura activo, sin reentrenar.
- Aplicaciones de razonamiento en coreano: la variante `ko` reduce la fuga de Hangul/kana al 2,50% y elimina los bucles de razonamiento (0,00%), util para asistentes y generacion de contenido en coreano.
- Stacking de adaptadores: la variante `ko_residual` (r=8, 11,50 MB) se concatena en rango sobre el adaptador global (`--lora global,ko_residual`) para anadir especializacion coreana sin duplicar el adaptador completo.
- Investigacion en multilingue: el estudio reproducible con 1.800 prompts y los JSON crudos en `benchmarks/` permiten replicar y auditar el comportamiento del modelo base en 20 idiomas.

## Benchmarks y rendimiento

Resultados BF16 sobre 1x RTX PRO 6000 96GB (1.800 prompts disjuntos):

| Modelo / adaptador | Euro-MT | APAC-MT | EN→KO chrF++ | Euro-LL Leak | JA zh_simp | APAC-LL Leak | KO Leak | 5-Tool JSON | PyExec | QA |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| Qwen4-35B-A3B Base (BF16) | 60,97 | 51,42 | 28,56 | 5,83% | 11,67% | 22,12% | 20,00% | 17,5% | 60,0% | 85,0% |
| V1 EuroLangLock Universal | 61,24 | 52,56 | 29,83 | 0,00% | 0,00% | 2,88% | 9,17% | 7,5% | 52,5% | 92,5% |
| V21 GlobalLock (BF16) | 60,23 | 52,46 | 30,03 | 0,00% | 0,00% | 0,00% | 4,17% | 80,0% | 92,5% | 97,5% |
| V21 GlobalLock RL (CPO) | 61,07 | 51,96 | 30,85 | 0,00% | 0,00% | 0,96% | 4,17% | no disponible | 100,0% | no disponible |

Resultados en cuantizacion UD-Q4_K_M (live MTP):

| Variante | Native think | EU/JA/APAC leaks | KO loop | KO leak | PyExec | QA | 5-Tool |
|---|---|---|---|---|---|---|---|
| GlobalLock | 99,89% | 0,00% | 0,00% | 3,33% | 95,0% | 97,5% | no disponible |
| GlobalLock RL | no disponible (τ=2,312 / 99,78% native) | no disponible | 0,00% | 1,67% kana | 97,5% | no disponible | 65,0% |
| ko | no disponible | 0,00% | 0,00% | 2,50% | 100,0% | 97,5% | no disponible |

## Requisitos de hardware

- El adaptador en si ocupa entre 11,5 MB y 34,4 MB, por lo que no condiciona los requisitos de VRAM; estos vienen determinados por el modelo base Qwen4-35B-A3B.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del modelo base y de la cuantizacion).
- GPU de referencia en la evaluacion: 1x NVIDIA RTX PRO 6000 96GB en BF16.
- Compatibilidad con Apple Silicon mediante mlx-lm y mlx-vlm (adaptadores de 22,94 MB).
- Opciones de despliegue: llama.cpp (GGUF F16), mlx-lm, mlx-vlm y vLLM (mencionado para la variante ko).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroLangLock-LoRA (este) | LoRA sobre Qwen4-35B-A3B | 20 (10 escrituras) | heredado del base | Apache-2.0 | PEFT, GGUF, MLX | Foco en script-lock y anti-code-switching |
| Qwen4-35B-A3B-EuroGEC-v2 | Modelo de produccion EU | Europeo | no disponible | no disponible | no disponible | Correccion gramatical europea (GEC) |
| Qwen4-35B-A3B-EuroMT-v2 | Modelo de produccion EU | Europeo (66 pares) | no disponible | no disponible | no disponible | Traduccion europea con `enable_thinking=False` |
| Qwen4-35B-A3B base | MoE transformer | multilingue | no disponible | no disponible | safetensors, GGUF | Sin bloqueo de escritura; fugas del 5,83%–22,12% |

## Limitaciones y advertencias

- El adaptador corrige comportamiento de escritura e idioma, no conocimiento factual; el riesgo de alucinacion del modelo base persiste.
- En cuantizacion UD-Q4_K_M la variante ko mantiene un 2,50% de fuga de coreano y un 1,67% de kana; no es cero absoluto.
- La variante GlobalLock RL baja el rendimiento de tool calling en cuantizacion (65,0%) respecto a BF16, por lo que la eleccion de variante debe alinearse con el caso de uso.
- Los benchmarks se limitan a 1.800 prompts y a las categorias descritas; no cubren todas las tareas posibles del modelo base.
- El modelo base Qwen4-35B-A3B tiene su propia licencia; el adaptador se distribuye bajo Apache-2.0, pero el uso comercial combinado debe verificar la licencia del base.
- El autor ha renombrado el repositorio; las rutas antiguas se conservan bajo el tag `v1-euro`, lo que puede generar confusion en integraciones que referencien el nombre original.
- No se proporcionan datos de sesgos, latencia ni throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroLangLock-LoRA
- Repositorio renombrado: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA
- Tag v1-euro: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA/tree/v1-euro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo reproducible: https://github.com/Rhein-Industries/qwen4-multilingual-policy-study
- Informe de evaluacion (HF Space): https://huggingface.co/spaces/RheinIndustries/qwen4-multilingual-policy-study
- Modelo EuroGEC-v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Modelo EuroMT-v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
