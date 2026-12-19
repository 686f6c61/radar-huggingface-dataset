# Tonic/halo-kernel-ziburu-large-bit-s731-a0

## Resumen

`Tonic/halo-kernel-ziburu-large-bit-s731-a0` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` mediante GRPO (Group Relative Policy Optimization) para la generacion de kernels de GPU. Lo desarrolla el usuario Tonic en el contexto de la competicion White Circle Halo Competition (track `ft-hf`, fecha limite 10 de diciembre de 2026), con el objetivo de especializar un modelo de 4.000 millones de parametros en tareas de escritura de kernels CUDA/Triton verificables.

El adaptador se post-entrena sobre tareas generadas proceduralmente por `competition/kernelgen2.py` con semilla 731: cada tarea es una instancia aleatorizada de una familia de cargas de trabajo reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode. Familias completas se reservan fuera del entrenamiento para medir generalizacion a problemas de kernel no vistos, no memorizacion.

Es relevante ahora porque demuestra un flujo de RL verificable (GRPO con verificador secuencial) aplicado a un modelo pequeno y abierto, lo que permite iterar rapidamente sobre generacion de codigo GPU sin depender de modelos propietarios. El adaptador ocupa 0,2 GB en el repositorio y se distribuye bajo licencia Apache-2.0, aunque los pesos base mantienen la licencia de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del base Qwen3-4B-Instruct-2507); adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no reporta recuento de parametros propio (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); la licencia de los pesos base de Qwen aplica al modelo base |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parametros. El entrenamiento emplea GRPO con 120 pasos, 4 generaciones por prompt y tamano de batch 4, con semilla 731. La variante corresponde a `alpha=0`, es decir, GRPO plano sin control variate de verificador a nivel de secuencia (el control variate restaria `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out).

Los datos de entrenamiento se generan proceduralmente con `competition/kernelgen2.py` (semilla 731) y no se utiliza ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad. La evaluacion se realiza sobre familias reservadas (holdout) con pass@1 sobre 8 casos, servido con SGLang. El commit del repositorio es `fc124e5a6915e301f41b5b46ea5bd234780e62cb` y el job de HF Jobs es `6b12e3a1dccc34da944e2232`. La innovacion tecnica destacable es el uso de un verificador secuencial (VCV) en el bucle de RL para tareas de kernel con recompensa binaria, aunque en esta variante concreta `alpha=0` no se aplica.

## Capacidades

- Generacion de codigo de kernels de GPU para familias de cargas de trabajo: softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento de codigo orientado a tareas verificables con esquema `task.yml` de gpu-mode.
- Especializacion por RL (GRPO) sobre recompensas de verificador, orientada a pass@1 en problemas no vistos.
- Capacidades heredadas del base Qwen3-4B-Instruct-2507: generacion de texto, razonamiento, codigo y matematicas.
- Soporte multilingue limitado al ingles segun la model card (`language: en`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Generacion de kernels CUDA/Triton para operaciones de deep learning: el adaptador produce implementaciones de softmax, layernorm, gelu, matmul, attention y reduce que pueden validarse con el verificador de gpu-mode, lo que permite iterar sobre kernels candidatos sin escribir cada variante a mano.
- Benchmarking de modelos de codigo GPU: sirve como punto de comparacion frente al base Qwen3-4B-Instruct-2507 en pass@1 sobre familias holdout, usando el comando de evaluacion con proveedor compatible con OpenAI.
- Investigacion en RL verificable: el adaptador y su configuracion (GRPO, 120 pasos, 4 generaciones por prompt, semilla 731) documentan una receta reproducible para estudiar el efecto de control variates en tareas de kernel.
- Prototipado rapido de optimizaciones de kernels: al ser un adaptador de 0,2 GB sobre un base de 4B, se puede cargar en entornos de desarrollo con una sola GPU consumer para experimentar con variantes de kernels antes de llevarlas a produccion.
- Educacion y formacion en programacion GPU: el modelo puede generar ejemplos de kernels para familias de operaciones concretas, utiles como material de partida en cursos o talleres de computacion paralela.
- Evaluacion de generalizacion: las familias reservadas permiten medir si el adaptador generaliza a problemas de kernel no vistos, un caso de uso directo para equipos que evaluan tecnicas de post-entrenamiento.
- Integracion en pipelines de CI para kernels: el comando de evaluacion `competition.eval_kernel_api` es ejecutable por un juez sin GPU, lo que permite incorporar la validacion de kernels generados a un flujo automatizado.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con pass@1 sobre 8 casos holdout, servidos con SGLang, pero los valores aparecen como "see run logs" tanto para el base Qwen/Qwen3-4B-Instruct-2507 como para este adaptador. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Modelo | pass@1 (holdout, 8 casos) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | see run logs |
| Este adaptador (seed 731, alpha 0) | see run logs |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un base de 4B, el requisito dominante es el del base Qwen3-4B-Instruct-2507 (tipicamente entre 8 y 10 GB en fp16/bf16, menos con cuantizacion de 4 bits, aunque estos valores no se documentan en la ficha).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no se documenta; el base de 4B es compatible con GPUs consumer de gama alta, pero no hay confirmacion en la model card.
- Opciones de despliegue: SGLang (usado en la evaluacion del autor); el comando de evaluacion usa un proveedor compatible con OpenAI (por ejemplo OpenRouter) y no requiere job de GPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-ziburu-large-bit-s731-a0 | 4B (base) + LoRA | no disponible | pass@1 holdout: see run logs | apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | pass@1 holdout: see run logs | licencia de Qwen | Hugging Face |
| Otros adaptadores de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el base Qwen3, puede presentar los sesgos del modelo original.
- Riesgo de alucinacion: no se cuantifica; en generacion de codigo de kernels, las implementaciones pueden ser sintacticamente validas pero semanticamente incorrectas, de ahi la necesidad de verificador.
- Limitaciones de contexto o idioma: solo ingles (`language: en`); la longitud de contexto no se documenta y depende del base.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los pesos base de Qwen mantienen sus propios terminos, que aplican al uso combinado.
- Caveat para produccion: el adaptador fue producido para la White Circle Halo Competition (fecha limite 10 de diciembre de 2026); los resultados de evaluacion aun no estan publicados numericamente ("see run logs") y el estado de la competicion aparece como "training/eval in progress".
- El adaptador no es un modelo autonomo: requiere cargar el base Qwen/Qwen3-4B-Instruct-2507 junto con el LoRA.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse en integraciones que las requieran.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-s731-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la competicion (referenciado en la model card): `MagellaX/halo-private`, rama `ft-hf-kernel-rl` (no se proporciona URL directa)
- Demo de resultados en vivo (referenciado): `Tonic/halo-demo-v1` (no se proporciona URL directa)
