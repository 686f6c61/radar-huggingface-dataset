# wehhew/Seed-Coder-8B-MoonBit-1.0-GGUF

## Resumen

Seed-Coder-8B-MoonBit-1.0-GGUF es una compilación cuantizada en Q4_K_M del modelo ByteDance-Seed/Seed-Coder-8B-Base, especializada en el lenguaje de programación MoonBit 1.0 mediante un pipeline de entrenamiento en tres fases (CPT, SFT y RLVR). El modelo lo publica el usuario wehhew y parte del checkpoint base de 8.250.462.208 parámetros de ByteDance, sobre el que se aplicó un adaptador LoRA nativo en BF16 con rango 16.

El problema que aborda es la escasez de soporte de modelos de código para MoonBit, un lenguaje relativamente nuevo con poca representación en los corpus de entrenamiento generalistas. El ajuste se realizó sobre el corpus wehhew/moonbit-corpus, con 120 pasos de continued pre-training (3,93 millones de tokens), 200 pasos de SFT (0,44 épocas) y 24 pasos de GRPO bajo RLVR en un sandbox Wasm sin privilegios.

La relevancia actual reside en que demuestra una mejora sustancial en tareas de código MoonBit: el pass@1 global sobre un holdout de 736 tareas pasa del 3,26 % en el baseline al 41,03 % tras el ajuste, un factor de 12,59x. La licencia MIT y el formato GGUF facilitan su despliegue inmediato con Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Seed-Coder-8B-Base); no se detalla en la informacion disponible |
| Parametros totales | 8.250.462.208 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo GGUF) |
| Idiomas soportados | no disponible (orientado a codigo; el lenguaje diana es MoonBit 1.0) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 5,1 GB); adaptador LoRA en BF16 disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de ByteDance-Seed/Seed-Coder-8B-Base, un transformer decoder-only de 8.250 millones de parámetros. Sobre ese checkpoint se aplicó un adaptador LoRA nativo en BF16 con rango 16, sin pérdida por cuantización a 4 bits durante el entrenamiento. El pipeline consta de tres fases: continued pre-training (CPT) de 120 pasos sobre 3,93 millones de tokens del corpus MoonBit, SFT de 200 pasos equivalente a 0,44 épocas, y RLVR con 24 pasos de GRPO ejecutados en un sandbox Wasm sin privilegios.

La innovación técnica destacable es el uso de RLVR (reinforcement learning with verifiable rewards) con GRPO sobre ejecución real en sandbox, lo que permite optimizar directamente contra la compilación y ejecución correcta del código MoonBit. El autor indica que se verificó la ausencia de documentos de entrenamiento filtrados (0 leaked training docs) en el holdout de evaluación. Las métricas reportadas se midieron sobre el checkpoint LoRA nativo en BF16, antes de la cuantización Q4_K_M.

## Capacidades

- Generación de código en MoonBit 1.0, incluyendo sintaxis de bucles iterativos y funciones tipadas.
- Compilación estricta: métrica strict_compile@1 del 61,41 % con la opción --deny-warn.
- Resolución de problemas de programación estilo HumanEval, MBPP y McEval en su variante MoonBit.
- Razonamiento de código y corrección guiada por ejecución, fruto del entrenamiento con RLVR en sandbox.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código MoonBit en el IDE: el modelo genera funciones MoonBit 1.0 correctas y compilables, lo que permite autocompletado y generación de fragmentos con validación inmediata mediante el compilador.
- Generación de tests unitarios en MoonBit: dado que el modelo se entrenó con recompensas verificables de compilación y ejecución, es adecuado para producir casos de prueba que compilen bajo --deny-warn.
- Migración de código a MoonBit: traducción asistida de fragmentos desde otros lenguajes al estilo idiomático de MoonBit 1.0, aprovechando el corpus especializado.
- Educación y onboarding en MoonBit: explicación y generación de ejemplos de sintaxis (funciones tipadas, bucles iterativos) para desarrolladores nuevos en el lenguaje.
- Integración en pipelines de CI/CD: uso del GGUF con llama.cpp u Ollama para validar y autogenerar código MoonBit antes de la revisión humana, con la ventaja de ejecución local sin dependencia de API.
- Prototipado rápido en entornos con recursos limitados: al ser un GGUF Q4_K_M de 5,1 GB, puede desplegarse en estaciones de trabajo sin GPU dedicada de gama alta.
- Benchmarking interno de modelos de código para lenguajes de nicho: sirve como referencia para comparar el rendimiento en MoonBit frente a modelos generalistas.

## Benchmarks y rendimiento

Resultados verificados sobre el holdout de 736 tareas MoonBit 1.0 (LoRA BF16, greedy @1, 0 reintentos), medidos antes de la cuantización Q4_K_M:

| Metrica | Baseline | Tras CPT + SFT + RLVR |
|---|---:|---:|
| pass@1 global (736 tareas) | 3,26 % | 41,03 % (12,59x) |
| strict_compile@1 (--deny-warn) | — | 61,41 % |
| HumanEval-MoonBit (154) pass@1 | — | 48,70 % |
| MBPP-MoonBit (355) pass@1 | — | 52,39 % |
| McEval-Hard-MoonBit (227) pass@1 | — | 18,06 % |

No se han publicado resultados de benchmarks en la informacion disponible para tareas fuera de MoonBit (MMLU, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 5,1 GB en Q4_K_M; la inferencia completa requiere aproximadamente 5-6 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en consumer GPU de gama media.
- Cabe en consumer GPU: sí, en GPUs con 8 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (ollama run hf.co/wehhew/Seed-Coder-8B-MoonBit-1.0-GGUF:Q4_K_M) y llama.cpp (llama-cli -hf ...). vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Seed-Coder-8B-MoonBit-1.0 (este) | 8,25 B | no disponible | MoonBit 1.0 | MIT | GGUF Q4_K_M, LoRA BF16 |
| ByteDance-Seed/Seed-Coder-8B-Base | 8,25 B | no disponible | Codigo general | no disponible en la informacion | safetensors |
| Modelos generalistas de codigo de ~7-8 B (p. ej. Qwen2.5-Coder-7B) | ~7 B | no disponible | Codigo multilingue | no disponible en la informacion | safetensors, GGUF |

La comparación cuantitativa directa con alternativas no está disponible en la información proporcionada; el único dato contrastable es la mejora frente al propio baseline (3,26 % a 41,03 % en pass@1 MoonBit).

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se centra en MoonBit 1.0; el rendimiento en otros lenguajes puede degradarse respecto al modelo base.
- Las métricas reportadas (41,03 % pass@1 global) se midieron en el checkpoint LoRA BF16, no en el GGUF Q4_K_M publicado, por lo que puede existir una ligera pérdida por cuantización.
- McEval-Hard-MoonBit presenta un pass@1 de solo 18,06 %, lo que indica dificultad en tareas de mayor complejidad.
- Riesgo de alucinación en APIs o construcciones de MoonBit no cubiertas por el corpus de entrenamiento; se recomienda validar siempre con el compilador.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; el modelo está orientado a código y no se documentan capacidades de lenguaje natural.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base ByteDance-Seed/Seed-Coder-8B-Base, cuya licencia no se detalla en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación muy reciente y poco validada por la comunidad.
- Longitud de contexto no documentada: planificar despliegues con prompts cortos o verificar empíricamente el límite efectivo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/wehhew/Seed-Coder-8B-MoonBit-1.0-GGUF
- Adaptador LoRA: https://huggingface.co/wehhew/Seed-Coder-8B-MoonBit-1.0-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/wehhew/moonbit-corpus
- Dashboard interactivo: https://wehhew.github.io/moonbit-corpus-site/
- Modelo base: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base
