# Tonic/halo-kernel-vcv-s731-a0

## Resumen

`halo-kernel-vcv-s731-a0` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo desarrolla el usuario Tonic para la competicion White Circle Halo Competition (track `ft-hf`, fecha de corte 10 de diciembre de 2026). El adaptador se ha entrenado con GRPO sobre tareas de generacion de kernels de GPU generadas de forma procedural, con el objetivo de mejorar la capacidad del modelo base para escribir codigo CUDA/Triton eficiente a partir de especificaciones de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce).

El problema que aborda es la generacion automatica de kernels de GPU correctos y funcionales: el adaptador se evalua en familias de workloads que no se han visto durante el entrenamiento, de modo que la metrica de pass@1 mide generalizacion a problemas nuevos y no memorizacion. Es relevante porque muestra un caso de post-entrenamiento con RL verificable (GRPO) aplicado a un dominio tecnico muy especifico, con un modelo base pequeno (4B parametros) y un adaptador de baja huella (0,2 GB en el repositorio).

El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3-4B-Instruct-2507 y aplicar el LoRA encima. La arquitectura subyacente es la del transformer denso de Qwen3-4B, con un contexto y unas capacidades determinadas por el modelo base, no por el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre Qwen/Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels de GPU generadas proceduralmente mediante el script `competition/kernelgen2.py` con semilla fija 731. Cada tarea es una instancia aleatoria de una familia de workloads real (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode. Las familias completas se mantienen fuera del conjunto de entrenamiento, de modo que la evaluacion en holdout mide generalizacion.

La configuracion de entrenamiento indicada en la model card es: 120 pasos, 4 generaciones por prompt y batch de 4. La variante corresponde a la semilla 731 con VCV alpha 0, es decir, GRPO plano sin control variate a nivel de secuencia (el termino `alpha * (proxy_q - mean(proxy_q))` se resta del advantage leave-one-out cuando alpha es distinto de cero; aqui alpha es 0). No se ha usado ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay obligaciones de licencias de reciprocidad derivadas. El adaptador no declara `builds_on`.

## Capacidades

- Generacion de codigo de kernels de GPU (CUDA/Triton) para workloads como softmax, layernorm, gelu, matmul, attention y reduce, en el esquema `task.yml` de gpu-mode.
- Razonamiento tecnico orientado a la resolucion de problemas de programacion de bajo nivel, heredado del modelo base Qwen3-4B-Instruct-2507.
- Generacion de texto general e instrucciones en ingles, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues: el adaptador declara solo ingles (`en`).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de kernels para workloads de deep learning: el adaptador recibe una especificacion `task.yml` de gpu-mode y produce una implementacion de kernel; es adecuado porque se ha entrenado especificamente con tareas de ese esquema y se evalua en familias no vistas.
- Evaluacion de generalizacion en competiciones de kernel RL: el adaptador sirve como brazo de comparacion (semilla 731, alpha 0) frente a otras variantes del mismo modelo base, con un comando de evaluacion reproducible (`competition.eval_kernel_api`).
- Prototipado rapido de operaciones de bajo nivel: para desarrolladores que necesitan una primera implementacion de softmax, layernorm o reduce antes de optimizarla manualmente, el adaptador puede generar un punto de partida funcional sobre un modelo de 4B que cabe en GPU consumer.
- Investigacion en post-entrenamiento con RL verificable: el adaptador documenta un pipeline completo (generacion procedural, GRPO, evaluacion en holdout con pass@1) que puede replicarse con otras semillas o variantes de VCV.
- Integracion en pipelines de evaluacion automatizada: el adaptador se sirve con SGLang y se evalua mediante un proveedor compatible con OpenAI, lo que permite incluirlo en suites de CI para medir regresiones en generacion de kernels.
- Educacion y formacion en programacion de GPU: el adaptador puede usarse para generar ejemplos de kernels comentados y comparar soluciones generadas frente a implementaciones de referencia en un entorno controlado.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion en holdout (familias no entrenadas, pass@1 sobre 8 casos, servido con SGLang), pero los valores de ambas filas remiten a los logs de ejecucion ("see run logs") y no se han publicado en la informacion disponible.

| Modelo | pass@1 (holdout) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | No disponible (ver run logs) |
| Este adaptador (seed 731, alpha 0) | No disponible (ver run logs) |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 0,2 GB y se suma al modelo base Qwen3-4B-Instruct-2507; la VRAM total depende de la cuantizacion del base, que no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada (depende del modelo base y de la cuantizacion).
- Opciones de despliegue: SGLang (mencionado en la model card para la evaluacion); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia directa es el modelo base sobre el que se aplica el adaptador:

| Modelo | Parametros | Contexto | pass@1 holdout | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-vcv-s731-a0 (adaptador) | No disponible (base 4B) | No disponible | No disponible (ver run logs) | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | No disponible (ver run logs) | Terminos del modelo base | Hugging Face |

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 y aplicar el LoRA; sin el base no funciona.
- El adaptador declara solo ingles (`en`); no hay evidencia de soporte multilingue en la informacion disponible.
- El dominio de entrenamiento es muy especifico (kernels de GPU en el esquema `task.yml` de gpu-mode); fuera de ese dominio el adaptador puede degradar el comportamiento del modelo base.
- Los resultados de evaluacion en holdout no estan publicados numericamente en la informacion disponible (remiten a run logs), por lo que no se puede verificar el rendimiento real del adaptador.
- La licencia Apache-2.0 cubre el adaptador, pero los terminos del modelo base Qwen3-4B-Instruct-2507 se aplican a los pesos base; es necesario revisarlos antes de uso comercial.
- El adaptador se ha producido para la White Circle Halo Competition; la model card indica que puede usarse, evaluarse y compararse libremente, pero no se detallan restricciones adicionales.
- Riesgo de alucinacion en codigo generado: como cualquier modelo de generacion de codigo, puede producir kernels sintacticamente validos pero incorrectos o ineficientes; se recomienda validacion con el verificador de la competicion o tests propios.
- No hay informacion sobre sesgos conocidos, latencia, throughput ni requisitos de hardware especificos del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-vcv-s731-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de resultados de la competicion (mencionado en la model card): `Tonic/halo-demo-v1`
- Repositorio de entrenamiento (mencionado en la model card): `MagellaX/halo-private`, rama `ft-hf-kernel-rl` (acceso no verificado)
- Contacto del equipo: @Josephrp (mencionado en la model card)
