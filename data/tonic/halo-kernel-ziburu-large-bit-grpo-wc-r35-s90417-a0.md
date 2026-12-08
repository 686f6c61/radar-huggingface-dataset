# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0` es un adaptador LoRA de tipo PEFT (no un modelo completo) entrenado sobre `Qwen/Qwen3-4B-Instruct-2507` mediante GRPO para la generacion de kernels de GPU. Lo desarrolla el usuario Tonic en el marco de la White Circle Halo Competition (pista `ft-hf`, cierre el 10 de diciembre de 2026), y su proposito es resolver tareas de escritura de kernels CUDA/Triton a partir de especificaciones generadas proceduralmente.

El adaptador se entrena sobre instancias aleatorizadas de familias de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode, generadas por `competition/kernelgen2.py` con semilla fija 90417. La evaluacion se hace sobre familias de workloads completamente excluidas del entrenamiento, de modo que el pass@1 held-out mide generalizacion a problemas de kernel no vistos y no memorizacion.

Es relevante porque ejemplifica el uso de RL (GRPO con control variate a nivel de secuencia) para post-entrenar modelos pequenos (4B) en dominios de codigo de sistemas con verificacion automatica, un area donde los modelos generalistas suelen fallar. El repo pesa 0,1 GB y solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre la base |
| Parametros totales | no disponible (adaptador LoRA; base Qwen3-4B-Instruct-2507 de ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (los adaptadores PEFT se sirven normalmente en precision del base; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de aproximadamente 4 mil millones de parametros. El entrenamiento es un post-entrenamiento con GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels generadas proceduralmente por `competition/kernelgen2.py` con semilla 90417. Cada tarea es una instancia aleatorizada nueva de una familia de workload real (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode.

La variante concreta es la "arm" con `alpha=0`, es decir, GRPO plano: el control variate a nivel de secuencia (VCV) resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, y con `alpha=0` ese termino se anula. Los hiperparametros documentados son 30 pasos, 2 generaciones por prompt y batch de 2. No se uso ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad. El commit del repo es `e07e458446c9abc4dfa349915329829939e19fdc` y el job de HF Jobs es `6b173e98ee3e16bc21b22ae2`.

## Capacidades

- Generacion de codigo de kernels de GPU (CUDA/Triton) a partir de especificaciones en el esquema `task.yml` de gpu-mode.
- Cobertura de familias de workloads: softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento de codigo orientado a verificacion automatica (el entrenamiento usa un verificador de correctitud por episodio).
- Generacion de texto en ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue: limitada al ingles segun la model card.

## Casos de uso

- Generacion automatica de kernels en pipelines de investigacion: el adaptador puede producir implementaciones de softmax, layernorm o matmul a partir de una especificacion `task.yml`, util para prototipar kernels rapidamente antes de optimizarlos a mano.
- Evaluacion de tecnicas de RL para codigo: sirve como punto de comparacion reproducible (semilla 90417, alpha 0) frente a otras arms del mismo experimento para medir el efecto del control variate.
- Benchmarking de generalizacion en generacion de kernels: al evaluarse sobre familias held-out, es adecuado para estudiar si el modelo generaliza a workloads no vistos en lugar de memorizar.
- Educacion e investigacion en compilacion y GPU: permite generar ejemplos de kernels de referencia para comparar con implementaciones de bibliotecas como PyTorch o Triton.
- Servido via API compatible con OpenAI: la evaluacion documentada usa un proveedor compatible (OpenRouter) con el adaptador montado, lo que facilita integrarlo en flujos de evaluacion existentes.
- Experimentacion con PEFT sobre modelos de 4B: el tamano reducido del adaptador (0,1 GB) permite iterar rapidamente en entornos con recursos limitados.

## Benchmarks y rendimiento

La model card declara una evaluacion de pass@1 sobre 8 casos held-out (familias no incluidas en entrenamiento), servida con SGLang, pero los valores no estan publicados: aparecen como "see run logs" tanto para el modelo base como para este adaptador. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Modelo | pass@1 (holdout) |
|---|---|
| Base Qwen/Qwen3-4B-Instruct-2507 | see run logs (no publicado) |
| Este adaptador (seed 90417, alpha 0) | see run logs (no publicado) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al ser un adaptador LoRA sobre un base de ~4B, los requisitos son los del modelo base (tipicamente entre 8 y 10 GB en FP16, menos con cuantizacion del base).
- GPU recomendadas: no documentadas; por tamano del base, una RTX 4090 o A100/H100 son suficientes, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, dado el tamano del base (~4B), pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: SGLang (usado en la evaluacion documentada) y proveedores compatibles con OpenAI con soporte de adaptadores (por ejemplo, OpenRouter con el adaptador montado). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de otros adaptadores de la misma competicion ni de modelos comparables con resultados numericos en la informacion proporcionada. La model card menciona otras "arms" del mismo experimento (por ejemplo, `halo-kernel-vcv-grpo-wc-r35-s90417-a0`) pero sin valores de rendimiento publicados.

| Modelo | Parametros | Contexto | pass@1 holdout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | LoRA sobre ~4B | no disponible | no publicado | Apache-2.0 | Hugging Face |
| Base Qwen3-4B-Instruct-2507 | ~4B | no disponible | no publicado | terminos del base | Hugging Face |
| Otras arms del experimento | LoRA sobre ~4B | no disponible | no publicado | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base `Qwen/Qwen3-4B-Instruct-2507` y montar el adaptador; no funciona de forma aislada.
- Los resultados de evaluacion no estan publicados ("see run logs"), por lo que no es posible verificar el rendimiento real frente al base.
- Entrenamiento muy corto (30 pasos, batch 2): el alcance de la mejora sobre el base es incierto y puede ser marginal.
- Solo declarado para ingles; no se garantiza comportamiento en castellano u otros idiomas.
- Dominio muy estrecho (kernels de GPU en el esquema gpu-mode); el riesgo de alucinacion en codigo fuera de ese dominio es alto y no se documenta mitigacion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 cubre el adaptador, pero los terminos del modelo base se aplican a los pesos base; conviene revisarlos para uso comercial.
- Producido para una competicion con fecha de cierre (10 de diciembre de 2026); puede quedar sin mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de la competicion (mencionado en la model card): `Josephrp/halo-1`, rama `submission` (ruta `competition/FULL_RUN_PLAN.md`)
- Los resultados de busqueda web no aportan enlaces relevantes al modelo (corresponden a entidades no relacionadas).
