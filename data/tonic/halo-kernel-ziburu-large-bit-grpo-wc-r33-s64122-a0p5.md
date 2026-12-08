# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0p5

## Resumen

Halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0p5 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic para la competición White Circle Halo Competition (pista `ft-hf`, fecha de cierre el 10 de diciembre de 2026). El adaptador está especializado en la generación de kernels de GPU: recibe la descripción de una tarea de cómputo (softmax, layernorm, gelu, matmul, attention o reduce) en el esquema `task.yml` de gpu-mode y produce código de kernel ejecutable.

El problema que aborda es el ajuste fino con refuerzo (RL) de un modelo de lenguaje de 4 mil millones de parámetros para una tarea de programación de bajo nivel. El entrenamiento emplea GRPO (Group Relative Policy Optimization) con un control variate a nivel de secuencia denominado VCV, con alpha 0.5, y utiliza tareas generadas de forma procedural mediante `competition/kernelgen2.py` con la semilla 64122. Las familias de workloads completas se reservan fuera del entrenamiento, de modo que la métrica pass@1 sobre el conjunto de retención mide la generalización a problemas de kernel no vistos, no la memorización.

El modelo es relevante como ejemplo de adaptación eficiente de un LLM pequeño (4B) a un dominio muy técnico mediante RL con verificación automática, y por su carácter abierto: el adaptador se distribuye bajo licencia Apache-2.0 y puede evaluarse y compararse libremente. El contexto del modelo base es de 262 144 tokens (Qwen3-4B-Instruct-2507), aunque la model card no detalla el contexto efectivo usado durante el entrenamiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens en el modelo base; no disponible el contexto efectivo del adaptador |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | PEFT (adaptador LoRA sobre safetensors del modelo base) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros con soporte de contexto largo (262 144 tokens). El ajuste se realiza mediante LoRA, por lo que solo se entrenan las matrices de bajo rango del adaptador, mientras que los pesos del modelo base permanecen congelados. El algoritmo de RL es GRPO: para cada prompt se generan 2 respuestas (generations per prompt = 2) con batch de 2 y se entrena durante 30 pasos.

La innovación técnica declarada es el control variate VCV a nivel de secuencia, con alpha 0.5. Según la model card, alpha = 0 corresponde a GRPO puro; con alpha = 0.5 se resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, donde `proxy_q` es una señal proxy de calidad de la secuencia. Los datos de entrenamiento son tareas de kernel generadas de forma procedural por `competition/kernelgen2.py` con semilla 64122, sin uso de datasets de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad. El commit del repositorio es `446fd58a09609c6891786f80dd7f2be333bdf24c` y el job de HF Jobs es `6b173a0bd4e4160c761d78b6`.

## Capacidades

- Generación de kernels de GPU en el esquema `task.yml` de gpu-mode para familias de workloads como softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento de programación de bajo nivel orientado a la implementación correcta y eficiente de operaciones numéricas.
- Generación de código condicionada a la especificación de una tarea aleatorizada (instancias frescas de una familia de workloads).
- Evaluación mediante verificación automática (veredictos completo y proxy) sobre casos de retención.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507: generación de texto, instrucciones y código general, aunque el adaptador está especializado en kernels.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no dispone de modo thinking, visión ni audio según la información disponible.

## Casos de uso

- Generación automática de kernels CUDA/Triton para operaciones habituales: el adaptador recibe una especificación `task.yml` de softmax, layernorm, gelu, matmul, attention o reduce y produce una implementación candidata que puede verificarse automáticamente contra el caso de referencia.
- Ajuste fino de modelos pequeños para dominios técnicos: sirve como referencia de cómo un LLM de 4B puede especializarse con GRPO y un control variate de secuencia en una tarea de programación verificable, útil para equipos que investigan RLHF/RLVR con presupuesto reducido.
- Evaluación de generalización en kernels: al reservar familias completas de workloads, el adaptador permite medir pass@1 sobre problemas no vistos, lo que lo hace adecuado para estudiar memorización frente a generalización en modelos de código.
- Investigación en control variates para RL: el brazo con alpha 0.5 y semilla 64122 puede compararse con el brazo alpha 0 (GRPO puro) para analizar el efecto del VCV en la ventaja leave-one-out.
- Prototipado en pipelines de compilación: los kernels generados pueden integrarse en flujos de compilación y pruebas con verificación automática, usando el comando de evaluación con proveedor compatible con OpenAI.
- Reproducibilidad de experimentos: el adaptador, junto con los logs de ejecución y las trazas por episodio en `completions/`, permite reproducir el entrenamiento y la evaluación con la semilla y el commit documentados.
- Formación y docencia: como ejemplo didáctico de adaptador LoRA especializado en generación de kernels, con métricas de retención y verificación automática.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index no incluyen valores numéricos: las métricas de pass@1 sobre el conjunto de retención aparecen como "see run logs" y con `verified: false`. La model card indica que la evaluación se realiza sobre 8 casos de familias no entrenadas, servida con SGLang, y que las trazas por episodio están en `completions/` y en los logs del job.

| Modelo | Metrica | Valor |
|---|---|---|
| Base Qwen/Qwen3-4B-Instruct-2507 | pass@1 (holdout) | see run logs (no verificado) |
| Este adaptador (seed 64122, alpha 0.5) | pass@1 (holdout) | see run logs (no verificado) |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general del modelo base de 4B parámetros, la inferencia en fp16 requiere aproximadamente 8 GB de VRAM solo para pesos, más overhead de contexto y activaciones; las cifras exactas para este adaptador no están documentadas.
- GPU recomendadas: no disponible en la información proporcionada. El modelo base de 4B es compatible con GPUs de consumo, pero el adaptador no declara requisitos propios.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; por el tamaño del modelo base (4B), es plausible en GPUs consumer con suficiente VRAM, pero no está confirmado en la información.
- Opciones de despliegue: la model card menciona servicio con SGLang y evaluación mediante un proveedor compatible con OpenAI (por ejemplo, OpenRouter) con el adaptador cargado. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico de la competición White Circle Halo y no se han publicado comparativas con otras alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | 4B (base) + LoRA | 262 144 (base) | no disponible (see run logs) | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un adaptador especializado en kernels, los sesgos relevantes serían los heredados del modelo base Qwen3-4B-Instruct-2507, no documentados aquí.
- Riesgo de alucinación: el adaptador puede generar kernels sintácticamente plausibles pero incorrectos o ineficientes; la model card enfatiza la verificación automática (veredictos completo y proxy) precisamente por este motivo.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica el contexto efectivo usado en el entrenamiento del adaptador, aunque el modelo base soporta 262 144 tokens.
- Restricciones de licencia: el adaptador es Apache-2.0, pero se aplican los términos del modelo base Qwen3-4B-Instruct-2507; conviene revisar la licencia del modelo base para uso comercial en producción.
- Resultados no verificados: las métricas de pass@1 del model-index aparecen como "see run logs" y con `verified: false`, por lo que no deben citarse como cifras confirmadas.
- Entrenamiento muy corto (30 pasos, 2 generaciones por prompt, batch 2): el alcance de la especialización es limitado y puede no generalizar fuera de las familias de workloads contempladas.
- Uso previsto acotado: el adaptador está pensado para la competición White Circle Halo y tareas de generación de kernels; no se documenta su comportamiento en otras tareas.
- Datos de entrenamiento generados proceduralmente: la ausencia de datasets de terceros evita problemas de licencias de reciprocidad, pero también limita la diversidad de los ejemplos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0p5
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento Tonic/halo-kernel-mt-data: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de la competición (referenciado en la model card): `Josephrp/halo-1`, rama `submission` (no se proporciona URL directa)
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a entidades no relacionadas (Tonic App, agua tónica, ToNIC) y se descartan.
