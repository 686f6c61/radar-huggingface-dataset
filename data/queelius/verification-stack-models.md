# queelius/verification-stack-models

## Resumen

`queelius/verification-stack-models` es un repositorio de checkpoints "campeones" promocionados del programa de investigacion `verification-stack` (antes `big-probs`), desarrollado por el usuario queelius. No es un modelo base nuevo, sino un conjunto de adaptaciones y pesos completos derivados de `Qwen/Qwen2.5-1.5B` que documentan resultados de experimentos de aprendizaje por refuerzo centrados en verificacion, anti-goodhart y prediccion entre pares.

El repositorio agrupa tres pistas experimentales: RL on-policy con contexto antepuesto (pesos completos en bf16), GRPO con conjunto Test + 4-Null sobre MBPP (LoRA r=16) y RL retardado con CCMV acotado sobre GSM8K (LoRA r=16). Su relevancia es metodologica: cada checkpoint va acompanado de metricas verificadas, semillas y claims trazables en un ledger con hashes SHA-256, lo que permite auditar la reproducibilidad de los resultados.

El tamano del repo es de 3,2 GB y la libreria es PyTorch. El modelo base subyacente es un transformer de 1.500 millones de parametros con contexto de 32.768 tokens (caracteristicas de Qwen2.5-1.5B), aunque la model card no las detalla explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen2.5-1.5B) |
| Parametros totales | 1.500 millones (modelo base); checkpoints LoRA de r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bf16 y adaptadores LoRA) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16 completo y LoRA r=16) |

## Arquitectura y entrenamiento

Los checkpoints se construyen sobre `Qwen/Qwen2.5-1.5B`, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento se realiza mediante tecnicas de aprendizaje por refuerzo: RL on-policy con contexto antepuesto (Track 1), GRPO con conjunto Test + 4-Null sobre MBPP (Track 2) y RL retardado con CCMV acotado sobre GSM8K (Track 3). El programa incluye mecanismos anti-goodhart, prediccion entre pares (peer-prediction) y razonamiento latente (latent-cot).

Los checkpoints promocionados se archivan solo tras superar ablaciones multi-semilla; las ablaciones rutinarias permanecen en el ledger de GitHub. Cada checkpoint incluye metricas verificadas como GSM8K, SVAMP OOD, MBPP, ECE, correlacion r y decaimiento de bloat, con semillas y claims asociados (EXP-049/CLM-089, EXP-045/CLM-083, EXP-046/CLM-084).

## Capacidades

- Generacion de texto y razonamiento matematico (GSM8K, SVAMP).
- Generacion de codigo (MBPP) con control de "spec-echo" y bloat de docstrings.
- Razonamiento con cadena de pensamiento latente (latent-cot).
- Mecanismos anti-goodhart y prediccion entre pares.
- Aprendizaje por refuerzo verificado con metricas de calibracion (ECE).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag `en`.
- Modo thinking: no disponible explicitamente; el programa usa latent-cot.

## Casos de uso

- Investigacion en RL con verificacion: usar los checkpoints como referencia reproducible para comparar tecnicas de RL on-policy, GRPO y CCMV acotado, con metricas y semillas trazables.
- Evaluacion de calibracion y anti-goodhart: emplear el checkpoint Track 3 (ECE=0.135, r=+0.776) para estudiar como el RL retardado afecta la calibracion en tareas aritmeticas.
- Generacion de codigo controlada: el checkpoint Track 2 (LoRA r=16, 36 MB) sirve para experimentos de generacion de codigo en MBPP con control de bloat (0.0% spec-echo AST docstring bloat).
- Razonamiento matematico con generalizacion OOD: el checkpoint Track 1 alcanza 86.7% en SVAMP OOD, util para estudiar transferencia fuera de distribucion.
- Reproduccion de experimentos: el ledger con 55 ejecuciones y 97 claims permite replicar resultados y auditar hashes SHA-256.
- Estudio de adaptadores LoRA: los checkpoints Track 2 y Track 3 (36 MB cada uno) permiten analizar el impacto de LoRA r=16 frente a pesos completos bf16.
- Base para fine-tuning posterior: al derivar de Qwen2.5-1.5B con licencia MIT, se puede reutilizar en pipelines de investigacion propios.

## Benchmarks y rendimiento

| Track / Checkpoint | Metrica | Resultado |
|---|---|---|
| Track 1 (RL on-policy, bf16) | GSM8K | 51.0% |
| Track 1 | SVAMP OOD | 86.7% (+20.6 pp vs SFT) |
| Track 1 | Cloze | 82.0% |
| Track 1 | relL2 / CKA | 0.0464 / 0.9991 |
| Track 2 (GRPO MBPP, LoRA r=16) | MBPP-100 greedy | 42.0% |
| Track 2 | MBPP-100 sampled | 38.25% |
| Track 2 | spec-echo AST docstring bloat | 0.0% |
| Track 3 (CCMV, LoRA r=16) | GSM8K-100 EM | 64.0% (vs 41.0% base) |
| Track 3 | ECE / r / w4 | 0.135 / +0.776 / 0.0052 (98.3% bloat decay) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en bf16 para el checkpoint Track 1 (3,09 GB de pesos); los adaptadores LoRA de 36 MB requieren cargar el modelo base Qwen2.5-1.5B (unos 3 GB en bf16).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; RTX 3060/4060 o superiores son suficientes. A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16; con cuantizacion (no documentada) cabria en menos.
- Opciones de despliegue: al ser safetensors PyTorch, es compatible con vLLM, TGI y transformers; llama.cpp/Ollama requeririan conversion a GGUF (no documentada en la informacion disponible).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| queelius/verification-stack-models (Track 1) | 1.5B | no disponible | GSM8K 51.0%, SVAMP 86.7% | MIT | Hugging Face |
| Qwen/Qwen2.5-1.5B (base) | 1.5B | 32.768 | GSM8K base ~41.0% (segun Track 3) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | no disponible en la informacion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado explicitamente; los benchmarks se centran en GSM8K, SVAMP y MBPP.
- Limitaciones de contexto o idioma: solo ingles (tag `en`); la longitud de contexto no se detalla en la model card.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-1.5B tiene su propia licencia (Apache 2.0) que debe respetarse.
- Caveats para produccion: son checkpoints de investigacion con 0 descargas y 0 likes; no hay garantias de robustez en produccion. Los checkpoints Track 2 y Track 3 son adaptadores LoRA que requieren el modelo base. Las metricas provienen de conjuntos de evaluacion acotados (GSM8K-100, MBPP-100) y semillas especificas, por lo que la generalizacion no esta garantizada.
- El repositorio incluye pesos completos bf16 (3,09 GB) y adaptadores LoRA (36 MB), con un total de 3,2 GB; verificar que el checkpoint descargado corresponde al track deseado.

## Enlaces

- Hugging Face: https://huggingface.co/queelius/verification-stack-models
- Repositorio GitHub del programa: https://github.com/queelius/verification-stack
- Dataset de benchmarks: https://huggingface.co/datasets/queelius/verification-stack-data
