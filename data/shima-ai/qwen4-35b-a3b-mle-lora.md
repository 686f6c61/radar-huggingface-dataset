# shima-ai/Qwen4-35B-A3B-MLE-LoRA

## Resumen

Qwen4-35B-A3B-MLE-LoRA es un adaptador LoRA de bajo rango orientado a ingenieria de machine learning (MLE) y competiciones de Kaggle, desarrollado por el usuario shima-ai sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un adaptador PEFT de rango 8 (`r=8`, `alpha=16`) con 1.720.320 parametros entrenables (un 0,014% del total del modelo base), que se aplica sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 10 capas de atencion completa del transformer MoE subyacente.

El adaptador se entreno mediante SFT directo sobre GGUF empaquetado (`gguf_packed=True`) con la libreria Unsloth, partiendo de la cuantizacion `IQ2_S` publicada por ISTA-DASLab. El entrenamiento se completo en aproximadamente 39,5 minutos con un pico de 15,07 GiB de VRAM en una unica GPU de consumo NVIDIA RTX 5060 Ti de 16 GB, lo que lo convierte en un ejemplo practico de ajuste fino de un modelo MoE de 35B en hardware de gama alta de consumo.

Su relevancia radica en dos factores: por un lado, demuestra que es viable especializar un modelo grande mediante LoRA entrenado directamente sobre pesos cuantizados a 2 bits sin descomprimir el modelo completo; por otro, los resultados reportados por el autor muestran una mejora de +11,12 puntos porcentuales en ejecucion Pass@1 sobre DS-1000 y de +17,29 puntos en un suite MLE retenido, con una reduccion del 72% en tokens generados. El adaptador esta pensado para tareas de ciencia de datos, analisis con Pandas/NumPy/SciPy, codigo PyTorch y estrategia de competicion Kaggle, y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 1.720.320 (adaptador); modelo base 35B-A3B (3B activos) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso `max_seq_len = 2048`) |
| Tipos de cuantizacion | Adaptador en F16 GGUF y safetensors BF16; base en IQ2_S, IQ3_XXS y otras quants GGUF |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA F16, 80 tensores) |
| Rango LoRA | r=8, alpha=16, dropout=0 |
| Capas objetivo | q_proj, k_proj, v_proj, o_proj (10 capas de atencion completa) |
| Tamano del adaptador | 6,57 MiB (PEFT) / 3,29 MiB (GGUF F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos por token. La intervencion LoRA es deliberadamente minima: solo afecta a las cuatro proyecciones de atencion de las 10 capas con atencion completa, dejando intactas las capas de atencion lineal y las capas MLP/MoE. Esta eleccion reduce el adaptador a 1,72M parametros y permite entrenarlo sobre pesos GGUF cuantizados a 2 bits sin necesidad de materializar el modelo en BF16.

El entrenamiento se realizo con Unsloth mediante SFT sobre GGUF empaquetado, con `lr=4e-5` (cosine, 20 pasos de warmup), `max_seq_len=2048`, batch efectivo de 8 (`grad_accum=8`) y 200 pasos. La perdida de validacion bajo de 2,3925 a 0,9430 sobre 100 ejemplos MLE retenidos. El corpus de entrenamiento consta de 4.501 ejemplos deduplicados y verificados contra contaminacion: un 44,5% son tareas MLE y Kaggle verificadas en sandbox (CV/ensembling, Pandas, SciPy, NumPy), un 44,4% es codigo Python/PyTorch/MLE con licencias permisivas procedente de datasets como Magicoder, OpenCodeInstruct y CUDA-Agent-Ops, y un 11,1% son estrategias estructuradas de soluciones ganadoras de Kaggle 2023-2026.

## Capacidades

- Generacion de codigo Python para ciencia de datos: Pandas, NumPy, SciPy, PyTorch y scikit-learn.
- Resolucion de tareas de ingenieria de machine learning: validacion cruzada, ensembling, feature engineering y seleccion de modelos.
- Razonamiento estrategico de competicion Kaggle, incluyendo analisis de ablaciones y planes de solucion.
- Ejecucion de codigo con estructura AST valida (87,66% en el suite retenido, frente al 79,01% del base).
- Modo de razonamiento activable (`--reasoning on` en llama.cpp), con etiquetas think.
- Integracion con llama.cpp mediante `--lora` sobre cualquier cuantizacion GGUF del modelo base.
- Integracion con Hugging Face PEFT mediante `PeftModel.from_pretrained` y fusion opcional a BF16.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado de forma especifica en el adaptador.
- Capacidades de agente multi-paso: no documentadas de forma especifica para el adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion de codigo de analisis de datos en produccion: el adaptador produce scripts de Pandas y NumPy con una tasa de ejecucion correcta del 100% en DS-1000 para esos dominios, lo que lo hace adecuado para pipelines de analisis automatizado donde el codigo debe ejecutarse sin intervencion.
- Asistente de competiciones Kaggle: puede proponer pipelines completos de validacion cruzada, ensembling y feature engineering, apoyandose en el 11,1% del corpus dedicado a estrategias de soluciones ganadoras.
- Automatizacion de notebooks de ciencia de datos: con una media de 2.317 tokens generados frente a los 8.394 del base, reduce el coste de generacion en entornos con limite de tokens o latencia estricta.
- Ajuste fino sobre hardware de consumo: sirve como receta reproducible para especializar modelos MoE de 35B en una unica GPU de 16 GB, util para equipos con presupuesto limitado.
- Despliegue en local con llama.cpp: el adaptador GGUF de 3,29 MiB se acopla a cualquier cuantizacion del base mediante `llama-server --lora`, lo que permite servir el modelo especializado en estaciones de trabajo sin GPU de datacenter.
- Evaluacion de codigo cientifico: con un 87,66% de AST valido, puede emplearse para generar y validar expresiones y scripts de SciPy y PyTorch en entornos de CI que requieran comprobacion sintactica previa a la ejecucion.
- Prototipado rapido de soluciones MLE: el adaptador reduce el tiempo medio de evaluacion de 57,8 s a 13,0 s por tarea, lo que acelera los ciclos de iteracion en experimentacion.

## Benchmarks y rendimiento

Resultados reportados por el autor, con decodificacion identica (`temperature=0.6`, `top_p=0.95`, `max_tokens=16384`, razonamiento activado) y 3 semillas (42, 1337, 2026).

DS-1000 (30 tareas estratificadas x 3 semillas = 90 evaluaciones por modelo):

| Modelo | Pass@1 ejecucion | AST valido | NumPy | Pandas | PyTorch | SciPy | Scikit-learn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 75,55% ± 5,66% (68/90) | 87,8% | 77,8% | 72,2% | 88,9% | 55,6% | 83,3% |
| + MLE-LoRA (v3) | 86,67% ± 2,72% (78/90) | 87,8% | 100,0% | 72,2% | 100,0% | 72,2% | 88,9% |
| Delta | +11,12 pp | 0,0 pp | +22,2 pp | 0,0 pp | +11,1 pp | +16,6 pp | +5,6 pp |

Suite MLE retenido con grupos aislados (`corpus_test`, 27 tareas / 9 dominios x 3 semillas = 81 evaluaciones por modelo):

| Modelo | Sandbox superado | AST valido | Sin fuga | Tokens medios | Tiempo medio |
|---|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 11,11% ± 3,02% (9/81) | 79,01% | 96,30% | 8.394 | 57,8 s |
| + MLE-LoRA (v3) | 28,40% ± 3,49% (23/81) | 87,66% | 98,77% | 2.317 | 13,0 s (4,4x mas rapido) |

## Requisitos de hardware

- VRAM para el adaptador: 3,29 MiB (GGUF F16) o 6,57 MiB (PEFT safetensors); el coste real lo determina el modelo base.
- VRAM para el modelo base: depende de la cuantizacion; con IQ2_S el autor reporta un pico de 15,07 GiB durante el entrenamiento en una RTX 5060 Ti de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (validada por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 para servir el modelo completo en BF16.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF de 2-3 bits en GPUs de 16 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con `--lora`, Hugging Face PEFT con transformers, fusion a BF16 y exportacion posterior a otros formatos. vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: en el suite MLE el tiempo medio de evaluacion baja de 57,8 s a 13,0 s por tarea (4,4x mas rapido) gracias a la reduccion de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 DS-1000 | Licencia | Formato |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B (base, IQ2_S) | 35B totales / 3B activos | no disponible | 75,55% | no disponible | GGUF |
| Qwen4-35B-A3B-MLE-LoRA | 35B totales / 3B activos + 1,72M adaptador | no disponible | 86,67% | no disponible | GGUF, safetensors |
| Alternativas MLE especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros adaptadores o modelos especializados en MLE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar al autor o al modelo base.
- El adaptador se entreno sobre la cuantizacion `IQ2_S`; su comportamiento sobre otras cuantizaciones (IQ3_XXS, Q4, Q8) no ha sido verificado y puede degradarse.
- La ventana de entrenamiento fue de 2048 tokens; tareas que requieran contexto largo no estan cubiertas por el ajuste.
- Riesgo de alucinacion en APIs y funciones de librerias no presentes en el corpus; la validacion en sandbox es recomendable antes de ejecutar codigo generado.
- El adaptador no modifica las capas MLP/MoE ni las capas de atencion lineal, por lo que su efecto se limita a la atencion.
- Los benchmarks son autoinformados por el autor, con 90 y 81 evaluaciones por modelo, lo que implica intervalos de confianza amplios (±2,72% y ±3,49%).
- El modelo base es un Qwen4 de 35B-A3B; la fecha de creacion del repositorio (2026-12-13) y la denominacion Qwen4 no pueden contrastarse con informacion independiente en la documentacion disponible.
- No hay datos de uso en produccion, descargas ni validacion externa (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset DS-1000: https://huggingface.co/datasets/xlangai/DS-1000
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
