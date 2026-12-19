# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0p5

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0p5` es un adaptador LoRA de tipo PEFT desarrollado por el usuario Tonic, obtenido mediante ajuste fino con GRPO del modelo base `Qwen/Qwen3-4B-Instruct-2507`. El adaptador está especializado en la generación de kernels de GPU para tareas de cómputo, entrenado sobre instancias procedurales de familias de workloads reales (softmax, layernorm, gelu, matmul, attention y reduce) en el esquema `task.yml` de gpu-mode. Fue producido para la competición White Circle Halo (pista `ft-hf`, fecha límite 10 de diciembre de 2026).

El entrenamiento emplea un brazo con semilla 64122 y un control variate de verificador a nivel de secuencia con alpha 0.5 (VCV), que resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out. Se realizaron 30 pasos con 2 generaciones por prompt y batch de 2. La evaluación se plantea sobre familias de workloads no vistas durante el entrenamiento (holdout), de modo que el pass@1 mide generalización a problemas de kernel nuevos y no memorización.

La relevancia del modelo radica en su enfoque: no es un modelo de propósito general, sino un adaptador de investigación para evaluar si el ajuste con RL sobre tareas generadas proceduralmente mejora la escritura de kernels de GPU, un dominio técnico donde los datos de entrenamiento de calidad son escasos y donde la generalización a workloads no vistos es la métrica crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3-4B; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 para el adaptador; los terminos del modelo base Qwen/Qwen3-4B-Instruct-2507 aplican a los pesos base |
| Formato de pesos | Adaptador PEFT/LoRA (libreria peft) sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.000 millones de parámetros. El ajuste se realiza con GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels de GPU generadas proceduralmente por `competition/kernelgen2.py` con semilla 64122. Cada tarea es una instancia aleatoria fresca de una familia de workload real en el esquema `task.yml` de gpu-mode. No se usó ningún dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flujo de licencias de reciprocidad.

La innovación técnica destacable es el control variate de verificador a nivel de secuencia (VCV) con alpha 0.5: se resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, donde `alpha=0` corresponde a GRPO plano. El entrenamiento consta de 30 pasos, 2 generaciones por prompt y batch de 2. Las familias de workloads se mantienen completas fuera del conjunto de entrenamiento para que la evaluación mida generalización a problemas no vistos. El repo commit es `446fd58a09609c6891786f80dd7f2be333bdf24c` y el job de HF Jobs es `6b173a0bd4e4160c761d78b6`.

## Capacidades

- Generación de código especializado en kernels de GPU (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode.
- Razonamiento de tipo multi-step para resolver tareas de programación de kernels con verificación automática.
- Capacidad de generalización a familias de workloads no vistas durante el entrenamiento (medida con pass@1 en holdout).
- Generación de texto en inglés como capacidad heredada del modelo base Qwen3-4B-Instruct-2507.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Evaluación de investigación en RL para generación de código: el adaptador sirve para medir si el ajuste con GRPO y VCV mejora el pass@1 en kernels de GPU sobre familias de workloads no vistas, comparando el brazo con el modelo base.
- Generación de kernels de GPU para prototipado: dado un workload en el esquema `task.yml`, el modelo produce una implementación candidata que puede verificarse automáticamente con el verificador de la competición.
- Benchmark de generalización en dominios técnicos: al mantener familias completas fuera del entrenamiento, el adaptador permite estudiar la transferencia de RL a problemas de kernel nuevos.
- Reproducción de experimentos de RL: la model card documenta semilla, alpha, pasos, batch y job id, lo que permite reproducir el entrenamiento y la evaluación con los logs de ejecución.
- Evaluación con proveedores compatibles con OpenAI: el comando `eval_kernel_api` permite re-evaluar el adaptador sin necesidad de GPU propia, usando un proveedor externo.
- Estudio de control variates en RL: el brazo con alpha 0.5 sirve como punto de comparación frente a GRPO plano (alpha 0) para analizar el efecto del VCV sobre la ventaja.

## Benchmarks y rendimiento

Los únicos datos declarados por el autor en el model-index son los siguientes. Los valores numéricos no se han publicado; la model card remite a los logs de ejecución.

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | Held-out kernel pass@1 (unseen workload families, SGLang-served) | kernelgen2 holdout (familias no vistas en entrenamiento) | pass@1 | see run logs (no verificado) |
| este brazo (seed 64122, alpha 0.5) | Held-out kernel pass@1 (unseen workload families, SGLang-served) | kernelgen2 holdout (familias no vistas en entrenamiento) | pass@1 | see run logs (no verificado) |

La evaluación se realiza sobre 8 casos de holdout servidos con SGLang. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre Qwen3-4B, el requisito de VRAM corresponde al modelo base más el adaptador; el tamaño exacto del adaptador no se documenta.
- GPU recomendadas: no disponible. La evaluación se sirvió con SGLang, pero no se especifica el hardware empleado.
- Encaje en GPU de consumo: no disponible; depende de la cuantización del modelo base Qwen3-4B, que no se documenta.
- Opciones de despliegue: SGLang (usado en la evaluación); el adaptador es PEFT, por lo que requiere cargar el modelo base Qwen3-4B-Instruct-2507 junto con el adaptador. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numéricos para comparar con alternativas. Como referencia estructural, este adaptador se apoya en el modelo base Qwen3-4B-Instruct-2507 y se compara directamente con él en la evaluación de holdout.

| Modelo | Parametros | Contexto | Rendimiento (pass@1 holdout) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (LoRA sobre Qwen3-4B) | 4B (base) + adaptador | no disponible | see run logs | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | see run logs | terminos del modelo base | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un adaptador LoRA especializado en kernels de GPU; no es un modelo de propósito general y su utilidad fuera de ese dominio no está documentada.
- Los resultados de benchmarks no están publicados numéricamente (aparecen como "see run logs"), por lo que no se puede verificar el rendimiento real frente al modelo base.
- La evaluación se limita a 8 casos de holdout, una muestra pequeña que puede no reflejar el comportamiento en producción.
- El idioma documentado es únicamente inglés.
- Los términos de licencia del modelo base Qwen/Qwen3-4B-Instruct-2507 aplican a los pesos base; el adaptador se distribuye bajo Apache-2.0, pero el uso comercial está sujeto a ambas condiciones.
- El modelo fue producido para una competición con fecha límite de 10 de diciembre de 2026; su mantenimiento y actualización posterior no están garantizados.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto específicas.
- La model card indica que el entrenamiento/evaluación estaba en curso en el momento de la última actualización (2026-12-12), por lo que los resultados pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de la competición: `Josephrp/halo-1` (rama `submission`), con `competition/FULL_RUN_PLAN.md`
- Demo de resultados: `Tonic/halo-demo-v1`
- Contacto: @Josephrp
