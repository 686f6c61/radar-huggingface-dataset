# wehhew/Qwen2.5-Coder-7B-MoonBit-1.0-GGUF

## Resumen

Qwen2.5-Coder-7B-MoonBit-1.0-GGUF es una compilación cuantizada en formato GGUF (Q4_K_M) de un ajuste fino del modelo Qwen/Qwen2.5-Coder-7B, especializado en el lenguaje de programación MoonBit 1.0. Lo desarrolla el usuario wehhew y se distribuye bajo licencia MIT. El modelo parte del checkpoint oficial de Alibaba Qwen y se adapta mediante un pipeline de entrenamiento en tres fases (CPT, SFT y RLVR) sobre el corpus propio wehhew/moonbit-corpus.

El problema que resuelve es la baja competencia de los modelos generalistas de código en un lenguaje emergente y de nicho como MoonBit: el modelo base obtiene un pass@1 del 2,17% en el conjunto de evaluación de 736 tareas, mientras que tras el ajuste alcanza el 42,12%. Con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones) y una arquitectura transformer decoder-only heredada de Qwen2.5, el modelo se orienta a generación de código, compilación estricta y tareas de razonamiento sobre el lenguaje MoonBit.

Es relevante ahora porque MoonBit 1.0 es un lenguaje joven con escaso soporte en asistentes de código, y este modelo ofrece una vía práctica de despliegue local vía Ollama o llama.cpp con un único archivo GGUF de 4,7 GB. La model card reporta métricas verificadas sobre un holdout sin filtración de documentos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador original se entrena en BF16 |
| Idiomas soportados | No disponible (orientado a codigo; MoonBit como lenguaje principal) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo); LoRA nativo en BF16 disponible en repo aparte |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. Sobre esa base se aplica un ajuste fino con LoRA de rango r=16 en BF16 nativo, sin pérdida por cuantización a 4 bits durante el entrenamiento. El pipeline consta de tres fases: continued pre-training (CPT) de 120 pasos sobre 3,93 millones de tokens del corpus MoonBit, supervised fine-tuning (SFT) de 200 pasos equivalente a 0,44 épocas, y reinforcement learning with verifiable rewards (RLVR) mediante 24 pasos de GRPO ejecutados en un sandbox Wasm sin privilegios.

La innovación destacable es el uso de RLVR con recompensas verificables en un entorno de ejecución aislado (Wasm sandbox), lo que permite validar la corrección del código generado durante el entrenamiento por refuerzo. El checkpoint BF16 del LoRA es el que se evalúa en la model card; la versión GGUF Q4_K_M es una cuantización posterior de ese checkpoint, por lo que las métricas reportadas corresponden al adaptador nativo antes de cuantizar.

## Capacidades

- Generación de código en MoonBit 1.0, incluyendo sintaxis de bucles iterativos y funciones tipadas.
- Compilación estricta: métrica strict_compile@1 del 65,49% con la opción --deny-warn.
- Razonamiento de código y resolución de tareas tipo HumanEval, MBPP y McEval en el dominio MoonBit.
- Ajuste por refuerzo con recompensas verificables (RLVR/GRPO), orientado a corrección funcional.
- Conversacional (tag conversational en el repo), apto para diálogo multi-turno.
- Compatible con endpoints (tag endpoints_compatible) y despliegue vía Ollama y llama.cpp.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Asistencia de código MoonBit en local: el modelo genera funciones y módulos MoonBit 1.0 con una tasa de compilación estricta del 65,49%, útil para desarrolladores que adoptan el lenguaje y necesitan autocompletado o generación de esqueletos en su IDE sin depender de la nube.
- Integración en pipelines de CI para MoonBit: dado su pass@1 del 42,12% en el holdout de 736 tareas, puede emplearse como generador de parches candidatos o tests que luego se validan con el compilador en el propio CI, filtrando los que no compilan.
- Migración y traducción de código: al estar ajustado sobre un corpus específico de MoonBit, sirve para convertir fragmentos de otros lenguajes a MoonBit 1.0 y para explicar diferencias de sintaxis, aprovechando su naturaleza conversacional.
- Formación y documentación técnica: puede generar ejemplos comentados y explicaciones de construcciones de MoonBit 1.0, útil en material didáctico o documentación interna de equipos que migran al lenguaje.
- Prototipado rápido en entornos con recursos limitados: el GGUF Q4_K_M de 4,7 GB permite ejecutar el modelo en portátiles y estaciones de trabajo sin GPU dedicada de gama alta mediante Ollama, facilitando pruebas exploratorias.
- Evaluación comparativa de modelos de código: al publicar métricas sobre HumanEval-MoonBit, MBPP-MoonBit y McEval-Hard-MoonBit, el modelo sirve como referencia para medir el salto de un modelo generalista a uno especializado en un lenguaje de nicho.
- Automatización de tareas de refactorización acotadas: con contexto conversacional y capacidad de compilación estricta, puede proponer refactorizaciones que se validan automáticamente antes de aplicarse.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el checkpoint BF16 del LoRA (greedy @1, sin reintentos), antes de la cuantización Q4_K_M:

| Metrica | Baseline | Tras CPT + SFT + RLVR |
|---|---:|---:|
| pass@1 global (736 tareas) | 2,17% | 42,12% (19,41x) |
| strict_compile@1 (--deny-warn) | — | 65,49% |
| HumanEval-MoonBit (154) pass@1 | — | 44,81% |
| MBPP-MoonBit (355) pass@1 | — | 55,77% |
| McEval-Hard-MoonBit (227) pass@1 | — | 18,94% |

No se dispone de resultados de benchmarks del archivo GGUF Q4_K_M tras la cuantización; las cifras corresponden al adaptador nativo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 4,5-5 GB de VRAM o RAM unificada, coherente con el tamaño del repo (4,7 GB).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) para Q4_K_M; para el adaptador BF16 completo se requieren en torno a 16 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en modelos con 8 GB o más usando Q4_K_M; también puede ejecutarse en CPU vía llama.cpp.
- Opciones de despliegue: Ollama (ollama run hf.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.0-GGUF:Q4_K_M) y llama.cpp (llama-cli -hf ...). No se documentan otras opciones como vLLM o TGI para este repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-MoonBit-1.0 (este) | 7,6 B | No disponible | Codigo MoonBit 1.0 | MIT | GGUF + LoRA |
| Qwen/Qwen2.5-Coder-7B (base) | 7,6 B | No disponible | Codigo general | Apache 2.0 (base) | Safetensors, GGUF oficiales |
| Otros ajustes de codigo de 7B | No disponible | No disponible | Codigo general | Variable | Variable |

El modelo base Qwen2.5-Coder-7B obtiene un 2,17% de pass@1 en el holdout MoonBit frente al 42,12% del ajuste, lo que cuantifica el beneficio de la especialización. No se dispone de datos de benchmarks de terceros para una comparación más amplia.

## Limitaciones y advertencias

- Las métricas de la model card corresponden al checkpoint BF16 del LoRA; el rendimiento real del GGUF Q4_K_M puede degradarse ligeramente por la cuantización y no se ha medido.
- pass@1 global del 42,12% implica que más de la mitad de las tareas del holdout no se resuelven correctamente; no es un modelo fiable sin validación posterior.
- McEval-Hard-MoonBit solo alcanza un 18,94% de pass@1, lo que indica dificultad en tareas de código complejas.
- El modelo está especializado en MoonBit 1.0 y puede degradar su rendimiento en otros lenguajes respecto al modelo base.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe en la información disponible.
- Riesgo de alucinación de APIs o sintaxis MoonBit no existentes; se recomienda validar siempre con el compilador (strict_compile).
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-7B del que deriva.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- No se documenta longitud de contexto efectiva tras el ajuste; asumir la del modelo base sin confirmación.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.0-GGUF
- Adaptador LoRA: https://huggingface.co/wehhew/Qwen2.5-Coder-7B-MoonBit-1.0-LoRA
- Dataset: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Dashboard interactivo: https://wehhew.github.io/moonbit-corpus-site/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
