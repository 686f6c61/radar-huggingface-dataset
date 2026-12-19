# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario Tonic para la competición White Circle Halo (track `ft-hf`, fecha límite 10 de diciembre de 2026). El adaptador ha sido post-entrenado con GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels de GPU generadas de forma procedural, con el objetivo de mejorar la capacidad del modelo base para resolver problemas de programación de kernels (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode.

El entrenamiento emplea un control variate a nivel de secuencia (VCV) con alpha 0.5, que resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, y se ejecutó durante 30 pasos con 2 generaciones por prompt y batch de 2. La evaluación se realiza sobre familias de workloads completamente excluidas del conjunto de entrenamiento (holdout), de modo que el pass@1 mide generalización a problemas de kernel no vistos y no memorización.

El adaptador se distribuye bajo licencia Apache-2.0 y ocupa aproximadamente 0,1 GB en el repositorio. Su relevancia radica en que ejemplifica una aplicación concreta de RL con verificación programática (kernel correctness) sobre un modelo de 4B parámetros, un patrón cada vez más común para especializar modelos pequeños en dominios técnicos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA (PEFT) sobre el modelo base |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B-Instruct-2507 tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (el adaptador); aplican los terminos del modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.000 millones de parámetros. El post-entrenamiento se realizó con GRPO, un algoritmo de RL sin crítico que estima ventajas mediante comparaciones dentro de un grupo de generaciones por prompt. En esta variante concreta (VCV, alpha 0.5), se aplica un control variate a nivel de secuencia que resta `alpha * (proxy_q - mean(proxy_q))` a la ventaja leave-one-out, con el fin de reducir la varianza del estimador de ventaja usando una señal proxy.

Los datos de entrenamiento se generaron proceduralmente con `competition/kernelgen2.py` a una semilla fija (64122), sin usar datasets de terceros como gpu-mode/reference-kernels, KernelBench o KernelBook, por lo que no hay obligaciones de licencia recíproca derivadas de esos conjuntos. Cada tarea es una instancia aleatorizada de una familia de workloads real (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode. El entrenamiento constó de 30 pasos, 2 generaciones por prompt y batch de 2. Las familias de workloads se dividen de forma que familias enteras quedan fuera del entrenamiento, permitiendo medir generalización en holdout.

## Capacidades

- Generación de código de kernels de GPU en el esquema `task.yml` de gpu-mode para familias de workloads como softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento técnico y resolución de problemas de programación verificables mediante ejecución (verificación de corrección del kernel).
- Generación de texto en inglés (idioma declarado: en).
- Herencia de las capacidades del modelo base Qwen3-4B-Instruct-2507 (instrucciones, razonamiento general), aunque el adaptador está especializado en tareas de kernel.
- No se declara soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Generación de kernels de GPU para familias de workloads concretas: el adaptador produce implementaciones en el esquema `task.yml` para softmax, layernorm, gelu, matmul, attention y reduce, verificables ejecutándolas contra casos de prueba.
- Evaluación de generalización en RL verificado: sirve como banco de pruebas para estudiar cómo GRPO con control variate (VCV) generaliza a familias de workloads no vistas, usando el conjunto holdout de 8 casos.
- Investigación en post-entrenamiento con recompensas programáticas: el adaptador y sus trazas por episodio (prompt, kernel generado, caso, semilla, veredictos full y proxy, tiempos de pared) permiten reproducir y analizar el efecto de alpha en VCV.
- Integración en pipelines de evaluación con proveedores compatibles con OpenAI: la evaluación puede lanzarse contra un proveedor externo (por ejemplo OpenRouter) con el adaptador montado, sin necesidad de GPU local.
- Prototipado de asistentes de programación de kernels: el modelo base Qwen3-4B-Instruct-2507 más el adaptador puede usarse para sugerir kernels iniciales que luego se validan y optimizan manualmente.
- Benchmarking comparativo de adaptadores LoRA en competiciones: el formato PEFT y el tamaño reducido (0,1 GB) facilitan intercambiar adaptadores sobre el mismo modelo base para comparar configuraciones de entrenamiento.

## Benchmarks y rendimiento

Los resultados declarados en el model-index del autor no incluyen valores numéricos: ambos campos remiten a "see run logs".

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| halo-kernel-vcv-grpo-wc-r35-s64122-a0p5 | Held-out kernel pass@1 (SGLang-served) | kernelgen2 holdout (familias no vistas) | pass@1 (arm) | see run logs |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Held-out kernel pass@1 (SGLang-served) | kernelgen2 holdout (familias no vistas) | pass@1 (base) | see run logs |

No se han publicado valores numéricos de benchmarks en la información disponible; la evaluación se describe como pass@1 sobre 8 casos holdout, servida con SGLang, con trazas por episodio en `completions/` y en los logs del job.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al montar sobre Qwen3-4B-Instruct-2507, el requisito depende de la precisión del modelo base (un modelo de 4B en fp16 ronda los 8 GB de pesos, más overhead de contexto y KV cache; en cuantización de 4 bits, del orden de 2-3 GB). El adaptador en sí ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo base, cabría en GPUs consumer de gama alta (por ejemplo RTX 4090) en fp16 o en cuantización, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente sí, según el tamaño del modelo base y la cuantización elegida; no se confirma con datos del autor.
- Opciones de despliegue: la evaluación del autor usa SGLang; el adaptador es PEFT/LoRA, por lo que puede servirse con frameworks compatibles con adaptadores sobre el modelo base (no se enumeran otras opciones en la información disponible).
- Latencia y throughput estimados: no disponible. La evaluación se puede ejecutar contra un proveedor compatible con OpenAI sin job de GPU local.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numéricos del adaptador ni de alternativas comparables en la información proporcionada. La comparación estructural con el modelo base es la siguiente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5 | Adaptador LoRA sobre Qwen3-4B-Instruct-2507 (4B base) | No disponible | Apache-2.0 (adaptador) | Hugging Face, PEFT |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Terminos del modelo base | Hugging Face |

Otras alternativas de la misma categoría (adaptadores LoRA para generación de kernels o modelos de 4B especializados en código) no están documentadas en la información disponible.

## Limitaciones y advertencias

- Los resultados de evaluación no están publicados con valores numéricos ("see run logs"), por lo que no es posible verificar la mejora frente al modelo base sin ejecutar la evaluación.
- El adaptador está entrenado solo en inglés y especializado en tareas de kernel en el esquema `task.yml` de gpu-mode; su rendimiento fuera de ese dominio no está documentado.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 y aplicar los términos de licencia de ese modelo base además de la licencia Apache-2.0 del adaptador.
- El entrenamiento es corto (30 pasos, 2 generaciones por prompt, batch 2), lo que limita la magnitud esperable de la especialización y aumenta el riesgo de sobreajuste a las familias de entrenamiento; el holdout de 8 casos es pequeño para conclusiones estadísticas firmes.
- Riesgo de alucinación en la generación de kernels: el modelo puede producir código sintácticamente plausible pero incorrecto; la verificación por ejecución es necesaria antes de usar cualquier kernel en producción.
- No se declaran capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la competición sigue en curso ("training/eval in progress"), por lo que los resultados pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio del proyecto (referenciado en la model card): `Josephrp/halo-1`, rama `submission`
- Demo de resultados de la competición (referenciado en la model card): `Tonic/halo-demo-v1`
