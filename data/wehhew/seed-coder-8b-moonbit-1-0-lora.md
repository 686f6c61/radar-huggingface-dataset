# wehhew/Seed-Coder-8B-MoonBit-1.0-LoRA

## Resumen

Seed-Coder-8B-MoonBit-1.0-LoRA es un adaptador LoRA de PEFT entrenado sobre el modelo base ByteDance-Seed/Seed-Coder-8B-Base para especializarlo en la generacion de codigo en MoonBit 1.0, un lenguaje de programacion moderno orientado a WebAssembly. Lo desarrolla el usuario wehhew como un proyecto de investigacion aplicada centrado en un unico lenguaje, con un pipeline de entrenamiento progresivo en cuatro etapas (baseline, continued pre-training, supervised fine-tuning y RLVR con GRPO) verificado mediante compilador y sandbox Wasm.

El adaptador resuelve un problema concreto: los modelos de codigo generalistas apenas generan codigo MoonBit valido. Segun los datos de la model card, el modelo base solo alcanza un 3,26% de pass@1 en un holdout de 736 tareas MoonBit 1.0, mientras que tras el entrenamiento completo el adaptador llega al 41,03%, un incremento de 12,59 veces. La evaluacion se realizo con decodificacion greedy determinista y sin reintentos ni feedback del compilador.

El adaptador tiene un tamano de repositorio de 0,2 GB, usa LoRA con r=16 y alpha=32 en todos los modulos lineales principales, y se distribuye bajo licencia Apache-2.0. El modelo base mantiene su propia licencia, por lo que el uso comercial esta sujeto a ambas. Los idiomas declarados son ingles y chino, coherente con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Seed-Coder-8B-Base) |
| Parametros totales | no disponible (adaptador LoRA r=16, alpha=32; el base tiene 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite BF16 nativo, cuantizacion 4-bit mencionada solo como referencia de entrenamiento |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (adaptador); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Seed-Coder-8B-Base, un transformer decoder-only de 8.000 millones de parametros. El LoRA usa r=16 y alpha=32 sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, atencion completa y MLP. El entrenamiento se realizo en una unica NVIDIA L4 de 24 GB en BF16 nativo con Liger-Kernel, sin perdida por cuantizacion 4-bit.

El pipeline tiene cuatro etapas progresivas. La etapa de continued pre-training (CPT) duro 120 pasos y consumio 3,93 millones de tokens de un total de 47,63 millones (8,2% de una epoca). La etapa de supervised fine-tuning (SFT) duro 200 pasos (0,44 epocas). La etapa final de RLVR uso GRPO con 24 pasos, grupo G=2, max_completion_length=768 y recompensas obtenidas de la ejecucion real de `moon test` en un sandbox Wasm. El corpus de entrenamiento, wehhew/moonbit-corpus v1, esta verificado por compilador y sandbox Wasm y restringido a particiones con licencias permisivas verificadas por SPDX. La evaluacion se hizo con decodificacion greedy, max_new_tokens=512, sin feedback del compilador ni reintentos, y con leaked_training_docs=0 (5/5 puertas de QA de nivel 5 superadas).

## Capacidades

- Generacion de codigo en MoonBit 1.0: completado de funciones, generacion de codigo compilable y con cero warnings del compilador.
- Generacion de codigo orientado a WebAssembly (wasm), coherente con el enfoque del lenguaje.
- Razonamiento de codigo multi-paso limitado, reforzado mediante RLVR con recompensas de ejecucion real.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y zh segun la model card; el foco funcional es MoonBit.
- Capacidad especial: el adaptador esta entrenado para producir codigo que pasa `moon test` en sandbox Wasm, no solo codigo sintacticamente plausible.

## Casos de uso

- Generacion de funciones MoonBit en produccion: el adaptador produce codigo que compila con `--deny-warn` en el 61,41% de las tareas del holdout, lo que permite usarlo como asistente de completado en editores para proyectos MoonBit con revision humana posterior.
- Migracion de codigo a MoonBit: dado que el modelo base apenas genera MoonBit valido (3,26% pass@1) y el adaptador alcanza 41,03%, resulta util para traducir fragmentos de otros lenguajes a MoonBit 1.0 en tareas de modernizacion.
- Generacion de codigo para WebAssembly: el entrenamiento esta verificado en sandbox Wasm, por lo que es adecuado para generar modulos MoonBit destinados a compilar a wasm en pipelines de build.
- Docencia y ejemplos de MoonBit 1.0: el modelo puede generar ejemplos de codigo idiomático para tutoriales y documentacion, con la ventaja de que el codigo tiende a compilar y pasar tests.
- Pruebas automatizadas de codigo MoonBit: integrado en un pipeline de CI, puede generar candidatos de implementacion que se validan con `moon test` antes de aceptarse, reduciendo el coste de escritura manual.
- Investigacion en RLVR para lenguajes de nicho: el pipeline CPT -> SFT -> GRPO con recompensas de compilador y test sirve como receta reproducible para adaptar modelos de codigo a lenguajes con pocos datos publicos.
- Fine-tuning posterior: al ser un adaptador LoRA ligero (0,2 GB), se puede combinar o seguir entrenando sobre el mismo base para ampliar cobertura a otras APIs o versiones de MoonBit.

## Benchmarks y rendimiento

Resultados del holdout verificado de 736 tareas MoonBit 1.0, decodificacion greedy, max_new_tokens=512, sin feedback ni reintentos:

| Etapa | val_ppl | compile@1 | strict_compile@1 | pass@1 (736) | HumanEval (154) | MBPP (355) | McEval-Hard (227) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline (Seed-Coder-8B-Base) | 1,35 | 5,71% | 4,35% | 3,26% (24/736) | 6,49% | 2,82% | 1,76% |
| +CPT (120 pasos) | 1,28 | 6,52% | 1,09% | 4,35% | 14,29% | 1,13% | 2,64% |
| +SFT (200 pasos) | 1,28 | 63,04% | 60,19% | 39,95% | 46,75% | 52,68% | 15,42% |
| +RLVR (24 pasos GRPO, este adaptador) | 1,28 | 64,67% | 61,41% | 41,03% | 48,70% | 52,39% | 18,06% |

El adaptador final mejora el pass@1 global de 3,26% a 41,03% (12,59x) y McEval-Hard de 1,76% a 18,06% (10,26x). El strict_compile@1 pasa de 4,35% a 61,41%.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga junto al base de 8B; en BF16 el conjunto requiere aproximadamente 16 GB de VRAM mas overhead de activaciones. El entrenamiento se realizo en una unica NVIDIA L4 de 24 GB.
- GPU recomendadas: NVIDIA L4 (24 GB) validada en entrenamiento; A100, H100 o RTX 4090 (24 GB) son suficientes para inferencia en BF16.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (RTX 3090, RTX 4090, L4). En GPUs de 16 GB seria necesario cuantizar el base.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 MoonBit (736) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seed-Coder-8B-MoonBit-1.0-LoRA | 8B + LoRA r=16 | no disponible | 41,03% | Apache-2.0 | Hugging Face |
| Seed-Coder-8B-Base (baseline) | 8B | no disponible | 3,26% | licencia ByteDance-Seed | Hugging Face |
| Alternativas especializadas en MoonBit | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables especializados en MoonBit en la informacion proporcionada.

## Limitaciones y advertencias

- El pass@1 global en el holdout es del 41,03%, por lo que mas de la mitad de las generaciones no pasan los tests; requiere validacion automatica y revision humana en produccion.
- El adaptador depende del modelo base Seed-Coder-8B-Base; la licencia del base se aplica adicionalmente a la Apache-2.0 del adaptador y puede imponer restricciones al uso comercial.
- Idiomas declarados limitados a en y zh; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada.
- Riesgo de alucinacion de APIs o funciones de MoonBit 1.0 no existentes, especialmente fuera del corpus de entrenamiento.
- El corpus CPT cubre solo el 8,2% de una epoca (3,93M de 47,63M tokens), lo que limita la cobertura de casos poco frecuentes.
- El entrenamiento se realizo en una unica L4 de 24 GB con un presupuesto reducido (120 + 200 + 24 pasos); no hay datos de robustez ante prompts fuera de distribucion.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni comportamiento en tool calling o uso agéntico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wehhew/Seed-Coder-8B-MoonBit-1.0-LoRA
- Modelo base: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Dashboard de benchmarks: https://wehhew.github.io/moonbit-corpus-site/
- Repositorio de pipeline y evaluacion: https://github.com/wehhew/moonbit-corpus
