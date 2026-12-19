# Tonic/halo-kernel-ziburu-large-bit-s731-a0p5

## Resumen

`Tonic/halo-kernel-ziburu-large-bit-s731-a0p5` es un adaptador LoRA (formato PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` mediante GRPO para la generacion de kernels de GPU. Lo desarrolla el usuario Tonic (equipo `MagellaX`) como participacion en la White Circle Halo Competition (track `ft-hf`, fecha limite 10 de diciembre de 2026).

El adaptador se ha post-entrenado sobre tareas de escritura de kernels generadas de forma procedural por `competition/kernelgen2.py` con semilla fija 731, cubriendo familias de cargas de trabajo reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode. La variante usa un control variate de verificador a nivel de secuencia con alpha 0,5 (`VCV`), que resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out.

Es relevante porque propone un metodo de RL para generalizacion a problemas de kernels no vistos: familias enteras de workloads se mantienen fuera del entrenamiento para medir generalizacion real y no memorizacion. El repositorio ocupa 0,2 GB y solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507) + adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); aplicar terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parametros con modo instruct. El post-entrenamiento se realiza con GRPO (Group Relative Policy Optimization) sobre tareas de generacion de kernels de GPU generadas proceduralmente: cada tarea es una instancia aleatoria nueva de una familia de workloads (softmax, layernorm, gelu, matmul, attention, reduce) expresada en el esquema `task.yml` de gpu-mode.

La innovacion tecnica destacable es el control variate de verificador a nivel de secuencia (VCV) con alpha 0,5: se resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out para reducir la varianza del estimador de ventaja. Los hiperparametros del brazo son: semilla 731, 120 pasos, 4 generaciones por prompt, batch 4. No se empleo ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad. Familias enteras de workloads se mantienen fuera del entrenamiento para evaluar generalizacion a problemas no vistos.

## Capacidades

- Generacion de codigo de kernels de GPU en el esquema `task.yml` de gpu-mode (softmax, layernorm, gelu, matmul, attention, reduce).
- Razonamiento de tipo kernel-writing orientado a tareas verificables con un juez automatico.
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (generacion de texto, codigo, matematicas), aunque el adaptador esta especializado en kernels.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del base).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo de pensamiento (etiquetas think): no documentado en la informacion proporcionada.

## Casos de uso

- Generacion automatica de kernels CUDA/Triton para familias de workloads: el adaptador produce implementaciones de softmax, layernorm, gelu, matmul, attention o reduce a partir de una tarea `task.yml`, y el juez automatico valida la correccion. Es adecuado porque el entrenamiento cubre exactamente esas familias y el esquema de tarea.
- Evaluacion de generalizacion en RL para kernels: sirve como brazo experimental (seed 731, alpha 0,5) para comparar VCV frente a GRPO plano en familias held-out, con `pass@1` sobre 8 casos mediante SGLang.
- Pipeline de investigacion en competiciones de kernel-writing: el adaptador se carga sobre el base en un servidor compatible con OpenAI (por ejemplo via OpenRouter) y se evalua con `competition.eval_kernel_api` sin necesidad de GPU local.
- Ajuste fino iterativo de kernels en entornos de desarrollo: el modelo propone una primera implementacion que un ingeniero revisa y corrige, acelerando la escritura de kernels para operaciones comunes.
- Benchmarking reproducible de tecnicas de RL: el repositorio incluye trazas por episodio (prompt, kernel generado, caso, semilla, veredictos completo y proxy, tiempos de pared, commit y job id) en `completions/`, lo que permite auditar y reproducir experimentos.
- Estudio de control variates en RL para codigo: el brazo con alpha 0,5 permite analizar el efecto del VCV sobre la varianza de la ventaja y la tasa de exito en tareas de kernel.

## Benchmarks y rendimiento

La model card indica que los resultados de evaluacion se publican en los run logs y en la tabla de resultados en vivo de la competicion, pero no incluye cifras numericas en la informacion proporcionada. La evaluacion se realiza sobre familias held-out (no entrenadas), con `pass@1` sobre 8 casos, servido con SGLang.

| Modelo | pass@1 (holdout) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | ver run logs |
| Este brazo (seed 731, alpha 0,5) | ver run logs |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base Qwen3-4B-Instruct-2507 en precision completa requiere aproximadamente 8 GB, y en cuantizacion de 4 bits del orden de 3-4 GB (estimacion orientativa, no confirmada en la ficha).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; por tamano del base (4B) es plausible en GPUs consumer de 8-16 GB con cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: la evaluacion oficial usa SGLang; el adaptador es PEFT y puede cargarse sobre el base en frameworks compatibles con LoRA (no se enumeran otros en la informacion).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numerico de este adaptador ni de alternativas comparables en la informacion proporcionada. La unica referencia directa es el modelo base sobre el que se monta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-ziburu-large-bit-s731-a0p5 | Adaptador LoRA sobre base 4B | No disponible | Ver run logs (sin cifras) | Apache-2.0 (adaptador) | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Ver run logs (sin cifras) | Terminos del base | Hugging Face |
| Alternativas de kernel-writing | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en generacion de kernels de GPU en el esquema `task.yml` de gpu-mode; su utilidad fuera de ese dominio no esta documentada.
- Idioma limitado al ingles segun la etiqueta `language: en`; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion en codigo de kernels: el modelo puede generar implementaciones sintacticamente validas pero incorrectas; se requiere verificacion con el juez automatico o revision humana.
- Los resultados de evaluacion no estan publicados en cifras en la informacion disponible (remiten a run logs), por lo que no se puede confirmar la mejora frente al base.
- La licencia Apache-2.0 aplica al adaptador, pero los terminos del modelo base Qwen3-4B-Instruct-2507 se aplican a los pesos base; es necesario cumplir ambos para uso comercial.
- El adaptador no es un modelo autonomo: requiere cargar el base `Qwen/Qwen3-4B-Instruct-2507` para inferencia.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- La model card indica que el entrenamiento y la evaluacion seguian en progreso en el momento de la ultima actualizacion (2026-12-12), por lo que los resultados pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-s731-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la competicion (referenciado en la model card): `MagellaX/halo-private`, rama `ft-hf-kernel-rl` (no se proporciona URL directa)
- Demo de resultados en vivo (referenciado): `Tonic/halo-demo-v1` (no se proporciona URL directa)
