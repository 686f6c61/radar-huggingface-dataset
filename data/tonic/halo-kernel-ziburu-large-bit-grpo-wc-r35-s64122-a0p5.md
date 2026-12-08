# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5

## Resumen

Halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 mediante GRPO (Group Relative Policy Optimization) con una variante de control de varianza a nivel de secuencia (VCV, alpha 0.5). Lo desarrolla el usuario Tonic para la competicion White Circle Halo Competition (pista `ft-hf`, fecha limite el 10 de diciembre de 2026), y su proposito es generar kernels de GPU correctos y eficientes para familias de workloads como softmax, layernorm, gelu, matmul, attention y reduce, expresados en el esquema `task.yml` de gpu-mode.

El adaptador no es un modelo de proposito general: es un artefacto de investigacion en RL para generacion de codigo de bajo nivel. El entrenamiento se realizo sobre tareas generadas proceduralmente por `competition/kernelgen2.py` con semilla fija 64122, y las familias de workloads se mantuvieron separadas entre entrenamiento y evaluacion (held-out), de modo que el pass@1 sobre el holdout mide generalizacion a problemas de kernel no vistos y no memorizacion.

Es relevante ahora porque documenta un pipeline reproducible de RL aplicado a generacion de kernels CUDA/Triton con verificacion de ejecucion real, un dominio donde los modelos generalistas fallan con frecuencia. El repositorio ocupa 0,1 GB (solo los pesos del adaptador, no los del modelo base), esta etiquetado en ingles y se distribuye bajo licencia Apache-2.0, con los terminos del modelo base aplicandose a los pesos originales de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene aproximadamente 4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); los terminos de Qwen aplican al modelo base |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parametros. El entrenamiento utiliza GRPO con generaciones por prompt igual a 2, batch de 2 y 30 pasos, sobre tareas de escritura de kernels generadas proceduralmente por `competition/kernelgen2.py` con semilla 64122. La innovacion tecnica principal es el uso de una control variate de verificador a nivel de secuencia (VCV) con alpha 0.5: se resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, donde alpha=0 corresponde a GRPO plano. El objetivo es reducir la varianza del estimador de ventaja usando una senal proxy del verificador de ejecucion.

Los datos de entrenamiento son instancias aleatorias frescas de familias de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode. No se utilizo ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no aplica reciprocidad de licencias. El commit del repositorio es `e07e458446c9abc4dfa349915329829939e19fdc` y el job de HF Jobs es `6b173e98ee3e16bc21b22ae2`.

## Capacidades

- Generacion de kernels de GPU para familias de workloads concretas: softmax, layernorm, gelu, matmul, attention y reduce, en el esquema `task.yml` de gpu-mode.
- Razonamiento de bajo nivel sobre codigo paralelo y memoria de GPU, orientado a correccion funcional y eficiencia.
- Generacion de codigo condicionada a especificaciones de tarea estructuradas (prompt + `task.yml`).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la generacion de un kernel por episodio.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Generacion de kernels para softmax y layernorm en pipelines de entrenamiento: el adaptador produce implementaciones para estas familias de workloads a partir de una especificacion `task.yml`, utiles para prototipado rapido de operaciones de normalizacion en frameworks propios.
- Evaluacion de tecnicas de RL para codigo de bajo nivel: sirve como referencia reproducible (semilla, commit y job id documentados) para comparar GRPO plano frente a GRPO con control variate VCV en tareas de kernel.
- Aumento de datos para entrenamiento de modelos de codigo GPU: los kernels generados pueden filtrarse por verificador de ejecucion y usarse como datos sinteticos etiquetados en pipelines de destilacion.
- Investigacion en generalizacion a familias no vistas: el diseno held-out por familia de workload permite medir si el modelo transfiere patrones de optimizacion entre problemas estructuralmente distintos.
- Integracion en entornos de evaluacion tipo gpu-mode: el adaptador se sirve con SGLang y se evalua mediante `competition.eval_kernel_api` contra un proveedor compatible con OpenAI, lo que facilita su uso en harnesses de benchmark existentes.
- Reproduccion de experimentos de la competicion White Circle Halo: cualquier equipo puede reejecutar el comando de evaluacion con `--holdout 8 --seed 64122` y comparar sus resultados con los trazas por episodio en `completions/`.

## Benchmarks y rendimiento

La model card declara una evaluacion de pass@1 sobre 8 casos de familias held-out servidas con SGLang, pero los valores no estan publicados: aparecen como "see run logs" tanto para el modelo base como para este adaptador.

| Modelo | pass@1 (holdout) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | see run logs |
| Este adaptador (seed 64122, alpha 0.5) | see run logs |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; al ser un LoRA sobre un modelo de aproximadamente 4 mil millones de parametros, los requisitos son los del modelo base en la cuantizacion elegida (tipicamente entre 8 y 16 GB en fp16 y menos en cuantizaciones de 4-8 bits).
- GPU recomendadas: no especificadas en la model card; el modelo base Qwen3-4B es ejecutable en GPUs de consumo.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un modelo de 4B; no se documenta una lista concreta.
- Opciones de despliegue: SGLang (usado en la evaluacion oficial); el adaptador es compatible con el ecosistema PEFT, por lo que puede cargarse sobre el modelo base en otros servidores compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5 | adaptador LoRA sobre Qwen3-4B | no disponible | RL (GRPO+VCV) para generacion de kernels GPU | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | LLM generalista de instrucciones | terminos de Qwen | Hugging Face |
| Otros adaptadores de la misma competicion (p. ej. variantes de seed y alpha) | adaptador LoRA sobre Qwen3-4B | no disponible | RL para generacion de kernels GPU | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador esta especializado en generacion de kernels para las familias de workloads del entrenamiento; su comportamiento fuera de ese dominio no esta caracterizado.
- Los resultados de pass@1 no estan publicados ("see run logs"), por lo que no es posible verificar la mejora frente al modelo base a partir de la informacion disponible.
- Entrenamiento muy corto (30 pasos, 2 generaciones por prompt, batch 2): el ajuste puede ser limitado y sensible a la semilla.
- Idioma soportado: solo ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en la generacion de codigo: los kernels pueden compilar pero producir resultados incorrectos si no se validan con un verificador de ejecucion.
- La licencia Apache-2.0 cubre el adaptador, pero los terminos de Qwen/Qwen3-4B-Instruct-2507 aplican al modelo base y deben respetarse en uso comercial.
- El modelo se creo para una competicion con fecha limite (10 de diciembre de 2026); su mantenimiento posterior no esta garantizado.
- No se documentan sesgos especificos, pero al entrenarse solo con datos generados proceduralmente en ingles, la cobertura linguistica y de dominios es estrecha.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de la competicion (referenciado en la model card): `Josephrp/halo-1`, rama `submission`
- Plan de ejecucion completo: `competition/FULL_RUN_PLAN.md` en el repositorio anterior
- Script de generacion de tareas: `competition/kernelgen2.py`
- Script de evaluacion: `competition.eval_kernel_api`
