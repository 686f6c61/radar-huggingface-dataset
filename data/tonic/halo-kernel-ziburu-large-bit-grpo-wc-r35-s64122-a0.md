# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario Tonic en Hugging Face. Su proposito es la generacion de kernels de GPU (softmax, layernorm, gelu, matmul, attention, reduce) descritos en el esquema `task.yml` de gpu-mode, mediante ajuste fino con GRPO sobre tareas generadas de forma procedural.

El adaptador se desarrollo para la White Circle Halo Competition (pista `ft-hf`, fecha limite 10 de diciembre de 2026) y emplea un brazo de entrenamiento con semilla 64122 y VCV alpha 0, es decir, GRPO plano sin variante de control. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, no los del modelo base.

Su relevancia es acotada: se trata de un artefacto de competicion con 0 descargas y 0 likes en el momento de la consulta, orientado a evaluar generalizacion a familias de kernels no vistas durante el entrenamiento, no a un uso generalista en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer Qwen3; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base es Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con GRPO sobre `Qwen/Qwen3-4B-Instruct-2507`. Cada tarea de entrenamiento es una instancia aleatorizada de una familia de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode, generada por `competition/kernelgen2.py` con semilla fija 64122. Familias completas de workloads quedan fuera del entrenamiento, de modo que el pass@1 en holdout mide generalizacion a problemas de kernel no vistos y no memorizacion.

Los hiperparametros declarados son: 30 pasos, 2 generaciones por prompt y batch de tamano 2. El brazo usa VCV alpha 0, lo que equivale a GRPO plano (la variante de control por verificador a nivel de secuencia resta `alpha * (proxy_q - mean(proxy_q))` a la ventaja leave-one-out). Los datos se generaron proceduralmente sin usar datasets de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay obligaciones de licencia reciproca derivadas. El commit del repositorio es `e07e458446c9abc4dfa349915329829939e19fdc` y el job de HF Jobs es `6b173e98ee3e16bc21b22ae2`.

## Capacidades

- Generacion de codigo de kernels de GPU para familias de workloads concretas: softmax, layernorm, gelu, matmul, attention y reduce.
- Produccion de kernels conformes al esquema `task.yml` de gpu-mode.
- Razonamiento orientado a tareas de programacion de kernels, entrenado mediante refuerzo con verificador (GRPO).
- Capacidad multilingue limitada al ingles.
- No se documentan soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de kernels de referencia para benchmarking interno: el adaptador puede producir implementaciones de softmax, layernorm o matmul en el esquema `task.yml` para comparar su rendimiento frente a bibliotecas existentes.
- Evaluacion de generalizacion en investigacion de RL: sirve como brazo experimental (semilla 64122, alpha 0) para medir pass@1 en familias de kernels no vistas frente al modelo base.
- Prototipado rapido de kernels en pipelines de investigacion: permite obtener una primera implementacion de un kernel de workload conocido antes de optimizarla manualmente.
- Reproduccion de experimentos de la White Circle Halo Competition: el comando de evaluacion `competition.eval_kernel_api` con `--holdout 8 --seed 64122` permite replicar los resultados declarados.
- Estudio de tecnicas de GRPO aplicadas a generacion de codigo: el adaptador documenta hiperparametros y semilla, lo que facilita analisis comparativos entre brazos.
- Base para ajuste adicional en tareas de kernel: al ser un adaptador PEFT ligero (0,1 GB), puede combinarse o reentrenarse con coste reducido sobre Qwen3-4B.

## Benchmarks y rendimiento

Los resultados declarados en el model-index no incluyen valores numericos: ambas metricas remiten a "see run logs". La evaluacion se realiza con pass@1 sobre 8 casos de familias en holdout, servido con SGLang.

| Modelo | Metrica | Valor |
|---|---|---|
| Base Qwen/Qwen3-4B-Instruct-2507 | pass@1 (holdout) | see run logs |
| Este adaptador (semilla 64122, alpha 0) | pass@1 (holdout) | see run logs |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el adaptador sobre Qwen3-4B, el requisito dominante es el del modelo base (aproximadamente 8 GB en fp16, no confirmado en la informacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se evalua con SGLang; tambien se menciona un proveedor compatible con OpenAI (OpenRouter) en el comando de evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para generacion de kernels de GPU).

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en generacion de kernels de GPU; su utilidad fuera de ese dominio no esta documentada.
- Los resultados de benchmarks no tienen valores numericos publicados ("see run logs") y las metricas del model-index figuran como no verificadas (`verified: false`).
- El idioma soportado es unicamente ingles.
- La licencia Apache-2.0 cubre el adaptador, pero los terminos del modelo base Qwen3-4B-Instruct-2507 se aplican a los pesos base y deben revisarse antes de uso comercial.
- Artefacto de competicion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- El repositorio solo contiene el adaptador (0,1 GB); es imprescindible disponer del modelo base para su uso.
- Riesgo de alucinacion en la generacion de codigo de kernels no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: Tonic/halo-kernel-mt-data (referenciado en la model card, sin URL directa en la informacion)
- Repositorio de codigo: Josephrp/halo-1, rama `submission` (referenciado en la model card, sin URL directa en la informacion)
- Demo: Tonic/halo-demo-v1 (referenciado en la model card, sin URL directa en la informacion)
