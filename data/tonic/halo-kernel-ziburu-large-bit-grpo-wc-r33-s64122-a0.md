# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0

## Resumen

`Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` mediante GRPO (Group Relative Policy Optimization) para la generacion de kernels de GPU en el esquema `task.yml` de gpu-mode. Lo publica el usuario Tonic (equipo liderado por @Josephrp) como participante de la White Circle Halo Competition, en la pista `ft-hf` con fecha limite de entrega el 10 de diciembre de 2026.

El adaptador se ha post-entrenado sobre tareas de escritura de kernels generadas de forma procedural con `competition/kernelgen2.py` (semilla 64122), cubriendo familias de workloads reales como softmax, layernorm, gelu, matmul, attention y reduce. La evaluacion se realiza sobre familias de workloads completamente excluidas del entrenamiento, de modo que el pass@1 held-out mide generalizacion a problemas de kernel no vistos y no memorizacion.

Su relevancia es acotada pero tecnica: es un ejemplo reproducible de refinamiento con RL sobre un modelo de 4B para una tarea de programacion de sistemas con verificacion automatica, y documenta de forma detallada el pipeline (semilla, hiperparametros, job id, comando de evaluacion) para que terceros puedan replicar y auditar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3 (modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | No disponible (parametros del adaptador no declarados; base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 para el adaptador; se aplican los terminos de la licencia del modelo base |
| Formato de pesos | Pesos PEFT/LoRA (libreria `peft`); no se especifica formato de exportacion a GGUF ni safetensors fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.000 millones de parametros de la familia Qwen3. El post-entrenamiento se realiza con GRPO, un algoritmo de RL sin critic que estima ventajas mediante comparacion relativa entre generaciones de un mismo prompt. En esta ejecucion concreta se usan 30 pasos, 2 generaciones por prompt y tamano de batch 2, con semilla 64122.

La variante corresponde a la rama "training arm" con VCV alpha 0. Segun la model card, `alpha=0` equivale a GRPO estandar: la variable de control a nivel de secuencia (sequence-level verifier control variate) resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, y con alpha 0 ese termino se anula. Los datos de entrenamiento se generan proceduralmente con `competition/kernelgen2.py` usando la semilla 64122, sin usar datasets de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), lo que evita obligaciones de licencias reciprocas. Cada tarea es una instancia aleatoria nueva de una familia de workload real expresada en el esquema `task.yml` de gpu-mode.

## Capacidades

- Generacion de codigo de kernels de GPU en el esquema `task.yml` de gpu-mode para familias de workloads como softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento orientado a tareas de programacion de sistemas con verificacion automatica (pass@1 sobre casos de prueba).
- Generacion de texto en ingles heredada del modelo base Qwen3-4B-Instruct-2507.
- No se declara soporte de tool calling, function calling, uso de agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- No se declara soporte de vision ni audio.

## Casos de uso

- Generacion automatizada de kernels de GPU para familias de workloads conocidas: el adaptador produce implementaciones en el esquema `task.yml` que pueden verificarse con un juez automatico, lo que permite integrarlo en pipelines de sintesis de kernels con validacion por casos de prueba.
- Evaluacion de generalizacion en RL para programacion: sirve como referencia reproducible (semilla, job id y comando de evaluacion publicados) para comparar tecnicas de RL como GRPO frente a variantes con control variate.
- Investigacion en post-entrenamiento con verificadores: el pipeline documentado permite reproducir el ciclo de generacion procedural de tareas, entrenamiento GRPO y evaluacion held-out sobre familias no vistas.
- Benchmarking de adaptadores LoRA sobre modelos de 4B: el adaptador puede cargarse con la libreria `peft` sobre el modelo base para medir el efecto del post-entrenamiento en tareas de codigo de sistemas.
- Servido con SGLang: la evaluacion declarada se realiza con SGLang, por lo que el adaptador es desplegable en ese stack para inferencia de generacion de texto.
- Auditoria de resultados de competicion: los traces por episodio (prompt, kernel generado, caso, semilla, veredictos completo y proxy, tiempos) permiten revisar y re-ejecutar la evaluacion con un proveedor compatible con OpenAI.

## Benchmarks y rendimiento

La model card declara una evaluacion de pass@1 sobre 8 casos de familias held-out (no incluidas en entrenamiento), servida con SGLang, pero los valores numericos no estan publicados: la tabla indica "see run logs" tanto para el modelo base como para este adaptador.

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | Held-out kernel pass@1 (SGLang) | kernelgen2 holdout | pass@1 | see run logs |
| este adaptador (seed 64122, alpha 0) | Held-out kernel pass@1 (SGLang) | kernelgen2 holdout | pass@1 | see run logs |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, el requisito dominante es el del modelo base (del orden de 8-10 GB en precision completa y menos con cuantizacion, aunque la ficha no declara cifras).
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion declarada se sirve con SGLang, que requiere GPU con soporte CUDA.
- Compatibilidad con GPU de consumo: no declarada; depende del modelo base y del backend de servido elegido.
- Opciones de despliegue: SGLang (usado en la evaluacion declarada) y carga mediante la libreria `peft` sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numerico de este adaptador ni de alternativas comparables en la misma categoria (adaptadores LoRA de RL para generacion de kernels de GPU) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (sobre Qwen3-4B-Instruct-2507) | 4B (base) + LoRA | no disponible | pass@1 held-out: see run logs | Apache-2.0 (adaptador) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | pass@1 held-out: see run logs | terminos del modelo base | Hugging Face |
| Alternativas de adaptadores RL para kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de evaluacion no estan publicados numericamente ("see run logs"), por lo que no es posible verificar el rendimiento del adaptador a partir de la ficha.
- El adaptador esta entrenado unicamente en ingles y sobre tareas generadas proceduralmente; su comportamiento fuera de las familias de workloads cubiertas (softmax, layernorm, gelu, matmul, attention, reduce) no esta caracterizado.
- El entrenamiento es muy corto (30 pasos, 2 generaciones por prompt, batch 2), lo que limita la magnitud esperable del refinamiento respecto al modelo base.
- La evaluacion se limita a 8 casos held-out, una muestra pequena que no permite estimar intervalos de confianza robustos.
- La licencia Apache-2.0 cubre el adaptador, pero los terminos del modelo base Qwen3-4B-Instruct-2507 se aplican a los pesos base; es necesario revisarlos antes de uso comercial.
- Riesgo de alucinacion en la generacion de kernels: el codigo producido debe validarse siempre con un juez automatico o casos de prueba antes de su uso en produccion.
- El modelo se publica en el contexto de una competicion (White Circle Halo Competition) y su mantenimiento posterior no esta garantizado; el repositorio asociado (`Josephrp/halo-1`, rama `submission`) es la referencia para reproducir el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio del pipeline: `Josephrp/halo-1`, rama `submission` (referenciado en la model card; no se proporciona URL directa)
- Demo de resultados de la competicion: `Tonic/halo-demo-v1` (referenciado en la model card; no se proporciona URL directa)
