# RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA

## Resumen

Qwen4-35B-A3B-LangLock-LoRA es un adaptador LoRA (PEFT) desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El adaptador no es un modelo autonomo: se aplica sobre el modelo base para corregir fugas de script (caracteres chinos en japones, homoglifos hangul/kana/cirilicos), bucles de razonamiento en coreano y fronteras defectuosas de las etiquetas think y tool_call en 20 idiomas y 10 sistemas de escritura.

La version 2.1 amplia el alcance de la v1 (12 idiomas europeos) a un bloque global de 20 idiomas que cubre Europa, Asia-Pacifico y coreano, manteniendo los adaptadores por idioma originales bajo la etiqueta git v1-euro. El adaptador pesa apenas 8,86 millones de parametros (14,69 MB en PEFT, 16,92 MB en GGUF F16) y se distribuye tambien en formato MLX para Apple Silicon, lo que lo convierte en una pieza ligera y desplegable en llama.cpp, MLX y vLLM.

Su relevancia actual reside en que resuelve un problema practico de produccion multilingue: los modelos base tienden a mezclar escrituras y a romper el formato de llamadas a herramientas cuando se les exige operar en varios idiomas simultaneamente. El adaptador demuestra mejoras medibles en fidelidad de script, ejecucion de codigo Python y llamadas a herramientas JSON sin sacrificar calidad de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 8.859.648 (adaptador); modelo base: 35B totales |
| Parametros activos | no disponible para el adaptador; modelo base ~3B activos |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF F16, UD-Q4_K_M (evaluado); PEFT BF16; MLX |
| Idiomas soportados | en, de, fr, es, it, nl, pt, pl, cs, ro, sv, el, uk, ko, ja, zh, vi, id, th, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF, MLX (mlx-lm, mlx-vlm) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo con variante rsLoRA, sin modulos modules_to_save (0 modulos), lo que garantiza que se pueda apilar y combinar con otros adaptadores sin reescritura de pesos base. Se ofrece en varias ramas: la rama global (V21_GlobalLock, fusion de tipo soup sobre el brazo a25), la rama global_rl (entrenada con CPO verificable), la rama coreana apilada (GlobalLock + Korean_Residual en un unico fichero) y la rama ko_residual (delta de rango r=8 concatenable en rango, con coseno de 1,0 en GGUF y 0,9999984 en MLX respecto al adaptador global congelado).

El entrenamiento se documenta en un estudio abierto y reproducible (repositorio qwen4-multilingual-policy-study, Apache-2.0) con evaluacion sobre 1.800 prompts disjuntos retenidos y train_eval_overlap=0, cubriendo Euro-12L y APAC-8L. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal es el bloqueo de script e idioma (language-lock y script-lock) para evitar code-switching no deseado y preservar las fronteras de las etiquetas think y tool_call.

## Capacidades

- Generacion de texto multilingue en 20 idiomas y 10 sistemas de escritura.
- Bloqueo de script: elimina fugas de caracteres ZH-Hans en japones y homoglifos hangul/kana/cirilicos.
- Correccion de bucles de razonamiento en coreano (KO loop reducido a 0,00% en varias ramas).
- Preservacion de fronteras de las etiquetas think y tool_call.
- Llamada a herramientas JSON (5-Tool JSON calling) con hasta 80,0% en BF16 en la rama global.
- Ejecucion de codigo Python en vivo (PyExec) con 92,5%–100% segun rama y cuantizacion.
- Traduccion europea (Euro-MT) y Asia-Pacifico (APAC-MT) con metricas chrF++ documentadas.
- Apilamiento multi-LoRA (rama ko_residual concatenable en rango).
- Despliegue en llama.cpp, MLX (mlx-lm, mlx-vlm) y vLLM.

## Casos de uso

- Atencion al cliente multilingue en Europa y Asia: el adaptador evita que el modelo base mezcle escrituras al responder en japones, coreano o griego, manteniendo respuestas coherentes en el idioma del usuario dentro de una misma conversacion multi-turno.
- Pipelines de agentes con tool calling: la rama global_rl alcanza 65,0% en 5-Tool JSON en UD-Q4_K_M y 100,0% en PyExec en BF16, adecuada para orquestadores que encadenan llamadas a funciones y ejecucion de codigo.
- Traduccion automatica de produccion: las metricas Euro-MT (60,23–61,07 chrF++) y APAC-MT (51,96–52,56) permiten integrar el adaptador en sistemas de traduccion de 66 pares sin cambiar el modelo base.
- Localizacion de software y documentacion: el bloqueo de script garantiza que la UI traducida al japones no contenga caracteres chinos simplificados ni que el coreano introduzca kana, reduciendo revisiones manuales.
- Despliegue en Apple Silicon: los formatos MLX (22,94 MB) permiten ejecutar el modelo base cuantizado con el adaptador en portatiles y estaciones Mac para prototipado y demos locales.
- Investigacion sobre politicas multilingues: el estudio abierto y los JSON de benchmarks bajo benchmarks/ permiten reproducir y comparar variantes de bloqueo de idioma en entornos academicos.
- Servicios de soporte tecnico con ejecucion de codigo: la rama ko_residual apilada sobre la global permite cargas coreanas intensivas con un unico adaptador drop-in en vLLM o llama.cpp.

## Benchmarks y rendimiento

Evaluacion sobre 1.800 prompts disjuntos retenidos (train_eval_overlap=0), 20 idiomas y 10 scripts. En negrita, mejor resultado por columna cuando la informacion lo indica.

| Modelo / adaptador | Euro-MT (396) | APAC-MT (320) | EN→KO chrF++ | Euro-LL Leak | JA zh_simp | APAC-LL Leak | KO Leak (Kana/Loop/th_tok) | 5-Tool JSON | PyExec | QA |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| Qwen4-35B-A3B Base (BF16) | 60,97 | 51,42 | 28,56 | 5,83% | 11,67% | 22,12% | 20,00% (7,50%/0,00%/137,2) | 17,5% | 60,0% | 85,0% |
| V1_EuroLangLock_Universal (v1-euro) | 61,24 | 52,56 | 29,83 | 0,00% | 0,00% | 2,88% | 9,17% (5,83%/0,00%/115,4) | 7,5% | 52,5% | 92,5% |
| V21_GlobalLock (v2.1 por defecto) | 60,23 | 52,46 | 30,03 | 0,00% | 0,00% | 0,00% | 4,17% (2,50%/0,00%/27,5) | 80,0% | 92,5% | 97,5% |
| V21_GlobalLock_RL (CPO) | 61,07 | 51,96 | 30,85 | 0,00% | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | 100,0% (BF16) | no disponible en el extracto |

Metricas en vivo con UD-Q4_K_M para ramas adicionales:

| Rama | KO leak | KO kana | KO loop | PyExec | QA | 5-Tool | EU-MT |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global (live UD-Q4_K_M) | 3,33% | no disponible | 0,00% | 95,0% | 97,5% | no disponible | no disponible |
| Global RL (live UD-Q4_K_M) | no disponible | 1,67% | 0,00% | 97,5% | no disponible | 65,0% | 60,91 |
| ko (live UD-Q4_K_M) | 2,50% | 1,67% | no disponible | 100,0% | 97,5% | no disponible | no disponible |

Nota: el extracto de la model card se interrumpe en la fila de V21_GlobalLock_RL de la tabla BF16; los valores marcados como no disponibles no aparecen en la informacion proporcionada.

## Requisitos de hardware

- El adaptador en si ocupa 14,69 MB (PEFT), 16,92 MB (GGUF F16) o 22,94 MB (MLX), por lo que la VRAM adicional es despreciable.
- El requisito real lo marca el modelo base Qwen4-35B-A3B: en BF16 necesita del orden de 70 GB de VRAM; las evaluaciones se realizaron en 1x RTX PRO 6000 de 96 GB.
- En cuantizacion UD-Q4_K_M el modelo base se reduce a aproximadamente 20-22 GB, lo que permite ejecutarlo en GPUs consumer de 24 GB (RTX 4090, RTX 3090) y en estaciones Apple Silicon con memoria unificada suficiente.
- GPUs recomendadas: RTX PRO 6000 96GB o A100/H100 para BF16; RTX 4090/3090 para cuantizaciones Q4.
- Opciones de despliegue: llama.cpp (GGUF), MLX (mlx-lm, mlx-vlm) en Apple Silicon, vLLM y PEFT sobre transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LangLock-LoRA (este) | 8,86M adaptador sobre 35B MoE | no disponible | Bloqueo de idioma/script, tool calling, 20 idiomas | Apache-2.0 | HF, GGUF, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | Modelo generalista multilingue | no disponible | HF |
| RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2 | adaptador sobre 35B MoE | no disponible | Correccion gramatical europea (GEC) | no disponible | HF |
| RheinIndustries/Qwen4-35B-A3B-EuroMT-v2 | adaptador sobre 35B MoE | no disponible | Traduccion europea de 66 pares (MT) | no disponible | HF |

Los dos modelos EuroGEC-v2 y EuroMT-v2 son alternativas del mismo autor orientadas a tareas estrechas (gramatica y traduccion) con enable_thinking=False, mientras que LangLock actua como capa siempre activa de bloqueo de idioma y formato.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar Qwen/Qwen4-35B-A3B y aplicar el LoRA; su rendimiento depende del modelo base.
- Las metricas de benchmark proceden del propio autor y del estudio asociado; no se han replicado de forma independiente en la informacion disponible.
- Persisten tasas residuales de fuga: KO leak del 2,50%–4,17% y KO kana del 1,67%–2,50% segun rama, por lo que no elimina por completo el code-switching.
- El extracto de la model card esta incompleto en la tabla BF16 de la rama global_rl; faltan datos de varias columnas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo mitiga.
- La licencia Apache-2.0 del adaptador no exime de verificar la licencia del modelo base para uso comercial.
- El soporte de 20 idiomas no implica calidad uniforme; las metricas se concentran en bloques europeo y APAC.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-multilingual-policy-study
- Informe de evaluacion interactivo (HF Space): https://huggingface.co/spaces/RheinIndustries/qwen4-multilingual-policy-study
- Etiqueta v1 europea: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA/tree/v1-euro
- Modelo EuroGEC-v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Modelo EuroMT-v2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
