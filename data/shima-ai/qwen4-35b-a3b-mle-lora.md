# shima-ai/Qwen4-35B-A3B-MLE-LoRA

## Resumen

Qwen4-35B-A3B-MLE-LoRA es un adaptador LoRA de bajo rango desarrollado por shima-ai que especializa el modelo base Qwen4-35B-A3B (un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) en tareas de Machine Learning Engineering, ciencia de datos y competiciones de Kaggle. El adaptador se distribuye en dos formatos: un GGUF LoRA de 3,29 MiB para su uso directo con llama.cpp y un conjunto PEFT safetensors de 6,57 MiB con r=8 y alpha=16.

El aspecto mas destacable es su metodo de entrenamiento: fue entrenado directamente sobre una cuantizacion GGUF `IQ2_S` del modelo base mediante entrenamiento LoRA empaquetado (`gguf_packed=True`) de Unsloth, completando 200 pasos en unos 39,5 minutos con un pico de 15,07 GiB de VRAM en una unica GPU de consumo RTX 5060 Ti de 16 GB. Esto demuestra que es posible ajustar un MoE de 35B en hardware consumer sin descomprimir los pesos a precision completa.

El adaptador esta orientado a mejorar la generacion ejecutable de codigo cientifico (NumPy, Pandas, PyTorch, SciPy, scikit-learn) y el razonamiento estrategico en competiciones de ML. Los resultados publicados por el autor muestran una mejora de +11,12 puntos porcentuales en DS-1000 respecto al modelo base en la misma cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; atencion en `q_proj`, `k_proj`, `v_proj`, `o_proj` de las 10 capas de atencion completa |
| Parametros totales | 1.720.320 parametros entrenables en el adaptador (0,014 % del modelo base); el modelo base tiene 35B totales |
| Parametros activos | 3B (modelo base, nomenclatura A3B) |
| Longitud de contexto | No disponible para el adaptador; `max_seq_len = 2048` durante el entrenamiento |
| Tipos de cuantizacion | GGUF LoRA en F16 (80 tensores); el modelo base se uso en `IQ2_S` durante el entrenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (LoRA F16, 3,29 MiB) y safetensors PEFT (6,57 MiB) |
| Rango LoRA | r = 8, alpha = 16, dropout = 0 |
| Modelo base | Qwen/Qwen4-35B-A3B; ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos. El LoRA se limita a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 10 capas con atencion completa, con rango 8 y alpha 16, lo que resulta en 1.720.320 parametros entrenables. El entrenamiento se realizo con SFT directo sobre GGUF empaquetado mediante Unsloth (`gguf_packed=True`), con `lr = 4e-5` y schedule coseno con 20 pasos de warmup, `max_seq_len = 2048`, batch efectivo de 8 (grad_accum = 8) y 200 pasos en aproximadamente 39,5 minutos con `adamw_8bit` y gradient checkpointing.

El corpus de entrenamiento consta de 4.501 ejemplos deduplicados y verificados contra contaminacion (sin solapamiento con DS-1000, KernelBench, openai/mle-bench ni el conjunto de test). La composicion es: 44,5 % (2.001 filas) de tareas MLE y Kaggle verificadas en sandbox con destilacion a nivel de secuencia (Kaggle MLE/CV/ensembling 801, Pandas 500, SciPy 400, NumPy 300); 44,4 % (2.000 filas) de codigo Python/PyTorch/MLE limpio con licencias permisivas (apache-2.0, cc-by-4.0, mit) procedente de BytedTsinghua-SIA/CUDA-Agent-Ops-6K, ise-uiuc/Magicoder-OSS-Instruct-75K, nvidia/OpenCodeInstruct, codeparrot/github-jupyter-code-to-text y m-a-p/CodeFeedback-Filtered-Instruction; y 11,1 % (500 filas) de razonamiento estructurado de estrategia MLE derivado de soluciones ganadoras de Kaggle 2023-2026. La perdida de validacion descendio de 2,3925 a 0,9430 en 100 ejemplos de validacion.

## Capacidades

- Generacion de codigo Python cientifico y de machine learning (NumPy, Pandas, PyTorch, SciPy, scikit-learn).
- Razonamiento estructurado de estrategia MLE: validacion cruzada, ensamblado, ablaciones y seleccion de features.
- Modo de razonamiento activable (`--reasoning on` en llama.cpp).
- Integracion directa con llama.cpp (`llama-server`, `llama-cli`) mediante `--lora` sobre cualquier cuantizacion GGUF de Qwen4-35B-A3B.
- Compatibilidad con Hugging Face PEFT (`PeftModel.from_pretrained`) y fusion en pesos BF16 con `merge_and_unload()`.
- Capacidades del modelo base: generacion de texto conversacional en ingles; el adaptador no anade capacidades multilingues, de vision ni de audio.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Generacion de codigo para analisis de datos en notebooks: el adaptador esta entrenado especificamente en Pandas, NumPy y SciPy, por lo que es adecuado para producir celdas ejecutables de carga, limpieza y agregacion de datos en entornos tipo Jupyter o Kaggle.
- Automatizacion de pipelines de modelado supervisado: puede generar codigo de entrenamiento y evaluacion con scikit-learn y PyTorch, incluyendo divisiones de datos y metricas, reduciendo el tiempo de iteracion en prototipos de ML.
- Asistencia en competiciones de Kaggle: la mezcla de entrenamiento incluye un 11,1 % de estrategia MLE derivada de soluciones ganadoras, lo que lo hace util para proponer validaciones, ensamblados y planes de ablacion.
- Generacion de codigo cientifico ejecutable en produccion de investigacion: los benchmarks DS-1000 muestran un 86,67 % de Pass@1 en ejecucion, con 100 % en NumPy y PyTorch, lo que lo hace viable para tareas de calculo numerico con verificacion en sandbox.
- Despliegue en hardware de consumo: al ser un adaptador de 3,29 MiB sobre una cuantizacion `IQ2_S`, puede servirse con llama.cpp en una GPU de 16 GB, adecuado para entornos de desarrollo individuales o estaciones de trabajo sin acceso a clusters.
- Evaluacion rapida de modelos en investigacion: el adaptador permite comparar el comportamiento del modelo base con y sin especializacion MLE sin reentrenar, util para estudios de ablation sobre adaptadores de bajo rango.
- Integracion en asistentes de codigo locales: mediante `llama-server` con `--jinja` y `--reasoning on`, puede exponerse como endpoint HTTP para editores o scripts de generacion de codigo cientifico.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados sobre Qwen4-35B-A3B en cuantizacion `IQ2_S` con decodificacion identica (`temperature=0.6`, `top_p=0.95`, `max_tokens=16384`, `--reasoning on`) y 3 semillas (42, 1337, 2026).

Suite externa DS-1000 (30 tareas estratificadas x 3 semillas = 90 evaluaciones por modelo):

| Modelo | Execution Pass@1 | AST valid | NumPy | Pandas | PyTorch | SciPy | Scikit-Learn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`IQ2_S`) | 75,55 % ± 5,66 % (68/90) | 87,8 % | 77,8 % | 72,2 % | 88,9 % | 55,6 % | 83,3 % |
| + MLE-LoRA (v3) | 86,67 % ± 2,72 % (78/90) | 87,8 % | 100,0 % | 72,2 % | 100,0 % | 72,2 % | 88,9 % |
| Delta | +11,12 pp | 0,0 pp | +22,2 pp | 0,0 pp | +11,1 pp | +16,6 pp | +5,6 pp |

Suite interna aislada por grupo (`corpus_test`, 27 tareas / 9 dominios x 3 semillas = 81 evaluaciones por modelo, sin solapamiento de `source_group` con el entrenamiento):

| Modelo | Sandbox passed | AST valid | Leakage-free | Tokens medios | Tiempo medio de evaluacion |
|---|---:|---:|---:|---:|---:|
| Base (`IQ2_S`) | 11,11 % ± 3,02 % (9/81) | 79,01 % | 96,30 % | 8.394 | 57,8 s |
| + MLE-LoRA (v3) | 28,40 % ± 3,49 % (23/81) | 87,66 % | 98,77 % | 2.317 | 13,0 s (4,4x mas rapido) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende de la cuantizacion del modelo base Qwen4-35B-A3B. El entrenamiento se realizo con `IQ2_S` en 15,07 GiB de pico, lo que sugiere que la inferencia con esa cuantizacion cabe en 16 GB.
- GPU recomendadas: no disponible; el autor uso una RTX 5060 Ti de 16 GB para el entrenamiento.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5060 Ti de 16 GB con cuantizacion `IQ2_S`.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli` con `--lora`), Hugging Face PEFT con `transformers` y `PeftModel`, y fusion en BF16 con `merge_and_unload()`.
- Latencia y throughput: no disponibles. El autor reporta un tiempo medio de evaluacion de 13,0 s por tarea en la suite interna con el adaptador, frente a 57,8 s del base, pero no se especifica throughput de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento DS-1000 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, `IQ2_S`) | 35B totales / 3B activos | No disponible | 75,55 % Pass@1 | No disponible | Hugging Face |
| Qwen4-35B-A3B-MLE-LoRA (este) | 35B totales / 3B activos + LoRA de 1,72M | No disponible | 86,67 % Pass@1 | No disponible | Hugging Face |
| Otros adaptadores MLE para modelos de 30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada modelos comparables adicionales de la misma categoria (adaptadores LoRA especializados en MLE sobre MoE de ~35B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el adaptador esta entrenado para generar codigo ejecutable, pero no hay evaluacion de alucinacion en texto libre.
- Limitaciones de contexto o idioma: el adaptador solo declara soporte de ingles (`en`); el entrenamiento se realizo con `max_seq_len = 2048`, aunque el contexto efectivo depende del modelo base.
- Restricciones de licencia: la licencia del adaptador no esta disponible, lo que impide confirmar si se permite uso comercial. El modelo base Qwen4-35B-A3B tiene su propia licencia, no detallada aqui.
- Caveat de produccion: el adaptador se entrena sobre una cuantizacion `IQ2_S`, por lo que su comportamiento puede variar con otras cuantizaciones del modelo base. Los benchmarks se obtuvieron con una configuracion de decodificacion concreta y 3 semillas; la varianza en DS-1000 es de ±2,72 pp.
- El adaptador solo modifica las proyecciones de atencion de las 10 capas con atencion completa, no las capas MoE ni las capas lineales, lo que limita el alcance de la especializacion.
- La model card no documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base GGUF GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset DS-1000: https://huggingface.co/datasets/xlangai/DS-1000
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
