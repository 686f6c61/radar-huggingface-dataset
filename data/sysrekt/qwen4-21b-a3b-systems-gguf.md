# sysrekt/Qwen4-21B-A3B-Systems-GGUF

## Resumen

Qwen4-21B-A3B-Systems-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario sysrekt. El modelo base es una arquitectura MoE (Mixture of Experts) de Qwen, y esta version ha sido sometida a un proceso de adaptacion y cirugia de expertos denominado "Systems Build v4", orientado a tareas de programacion de sistemas y razonamiento en ingles.

El artefacto principal es un unico fichero GGUF (`qwen4-sys-128exp-a3b-v4-Q4_K.gguf`) de 14,147 GB decimales, disenado para caber en un presupuesto de 15 GB y ejecutarse en configuraciones de 8 GB de VRAM junto con 64 GB de RAM DDR5 mediante inferencia hibrida en llama.cpp. El modelo incorpora 128 expertos enrutados con top-8, un experto compartido y un vocabulario de 137.728 tokens.

La relevancia de esta ficha radica en que documenta una modificacion comunitaria de un modelo Qwen4, con tecnicas de adaptacion de expertos (recycling/mitosis, "thought-surgery"), afinado con SimPO y orientado a un caso de uso muy concreto: agentes de codigo de sistemas con compilacion estricta y reparacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con bloques SSM/hibrida segun referencias a `ssm_beta_alpha` y PLE; 41 bloques MoE, 128 expertos enrutados top-8 + experto compartido |
| Parametros totales | No disponible de forma verificada (el ID indica "21B-A3B", pero el recuento de parametros no esta verificado y no debe inferirse) |
| Parametros activos | No disponible de forma verificada (el sufijo "A3B" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 65.536 tokens (segun configuracion `contextTokens = 65536` en el ejemplo de `aliases.toml`) |
| Tipos de cuantizacion | Q4_K (expertos enrutados), Q8_0 (`output.weight`), BF16 (`ssm_beta_alpha`), IQ4_NL (PLE capa 2), KV cache q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como safetensors en los tags del repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 41 bloques de expertos y 128 expertos enrutados con top-8 mas un experto compartido, con un vocabulario de 137.728 tokens. La model card menciona componentes de tipo SSM (`ssm_beta_alpha`) y PLE (Per-Layer Embeddings, con una capa 2 de 2,0M), lo que apunta a una arquitectura hibrida con atencion y estado recurrente, aunque no se detalla la composicion exacta.

El proceso de "Systems Build v4" descrito por el autor incluye: adaptacion 3D de pesos completos por olas (`L0-15` -> `L16-31` -> `L32-40`), un pulido de acoplamiento de 600 pasos sin LoRA, tasas de aprendizaje asimetricas ponderadas por deficit en el paso 0, y un ancla de region de confianza L2-SP con `ShardedFP32MasterAdamW`. Se menciona reciclaje seguro de 25 ranuras de expertos "zombie" en `L32-39` (mitosis) y "despertar" directo de 722 expertos especialistas en etiquetas think. El afinado incluye SimPO calibrado (`beta=1.65`) y una "cirugia causal" de tres pistas sobre `qwen/qwen4-max` (forks de divergencia en sandbox Git multi-turno, pivotes adaptativos de hito en etiquetas think y auto-reparacion de compilador con `-Werror`/UBSan). No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Programacion de sistemas: la model card enfatiza compilacion estricta (`-Werror`/UBSan) y reparacion automatica de codigo de compilador.
- Razonamiento multi-paso con etiquetas think y "pivotes de hito" adaptativos.
- Modo conversacional (tag `conversational`).
- Soporte de agentes y sandbox Git multi-turno segun la descripcion del entrenamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de razonamiento con presupuesto de tokens (`reasoning_budget_tokens` en la configuracion de gateway).
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Agente de reparacion de codigo de sistemas: el modelo fue afinado especificamente para auto-reparacion de errores de compilacion con `-Werror` y UBSan, por lo que encaja en pipelines que compilan, detectan errores y generan parches iterativos.
- Asistente de programacion en local con presupuesto reducido: al caber en 8 GB de VRAM + 64 GB de RAM con llama.cpp, permite ejecutar un MoE de gran tamano en estaciones de trabajo sin GPU de datacenter.
- Razonamiento de multiples pasos con presupuesto acotado: la configuracion de `reasoning_budget_tokens` y las etiquetas think permiten controlar el coste de razonamiento en tareas de depuracion complejas.
- Integracion en gateway de inferencia local: la model card incluye una configuracion TOML lista para un servidor `gateway` con contexto de 65.536 tokens, util para desplegar el modelo como endpoint interno.
- Generacion de codigo en ingles para proyectos de sistemas (C/C++/Rust segun el enfasis en compilador): util como asistente en repositorios con reglas de compilacion estrictas.
- Experimentacion en investigacion sobre adaptacion de expertos MoE: el modelo documenta tecnicas de reciclaje de expertos y SimPO que pueden servir de referencia reproducible para investigacion en modificacion de modelos.

## Benchmarks y rendimiento

La model card solo reporta una metrica de perplejidad (PPL, 32 chunks) para el artefacto Q4_K:

| Metrica | Valor |
|---|---|
| PPL (32-chunk, Q4_K) | 1,7229 |
| Tamano del fichero GGUF | 13,175 GiB / 14,147 GB |
| SHA-256 | `34c0125cac1ad4bac20188943b57287e992f82991e431e7d905933d387b9055e` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: disenado para 8 GB de VRAM con 64 GB de RAM DDR5 en modo hibrido (expertos en CPU, tronco denso en GPU).
- GPU recomendadas: no disponible de forma especifica; el perfil objetivo es una GPU consumer con 8 GB de VRAM.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas en configuracion hibrida GPU+CPU; el fichero GGUF completo ocupa 14,147 GB, por lo que no cabe integro en 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (verificado contra `b13034`), con `override-tensor` para enviar expertos a CPU y `load-mode = "mmap"`. Compatible con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion sugerida usa `gpuLayers = 999`, `kvCacheType = "q8_0"`, `temperatureMilli = 600`, `topK = 20`, `topPMilli = 950`, `minPMilli = 50`, `repeatPenaltyMilli = 1000`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-21B-A3B-Systems-GGUF (este) | no verificado (ID sugiere 21B/A3B) | 65.536 | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B (segun ID) | no disponible | no disponible | safetensors |
| Otros MoE Q4_K de tamano similar | no disponible | no disponible | no disponible | GGUF |

No se conocen modelos comparables con datos verificados en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- El recuento de parametros no esta verificado: no debe inferirse el tamano ni la VRAM a partir del ID "21B-A3B".
- El proceso de modificacion (cirugia de expertos, SimPO, reciclaje) es experimental y no cuenta con evaluacion independiente publicada; el unico dato de calidad es una PPL de 1,7229.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las modificaciones comunitarias pueden arrastrar condiciones adicionales no documentadas.
- El modelo esta afinado para un nicho concreto (codigo de sistemas, compilacion estricta, sandbox Git) y puede degradarse en tareas generales fuera de ese dominio.
- La configuracion de despliegue depende de una version concreta de llama.cpp (`b13034`) y de un servidor `gateway` con `minClientVersion = 4`; puede requerir ajustes en otras versiones.
- El repo ocupa 406,7 GB, lo que implica descargas y almacenamiento considerables si se clonan todos los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/sysrekt/Qwen4-21B-A3B-Systems-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp (referencia de version `b13034`): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
