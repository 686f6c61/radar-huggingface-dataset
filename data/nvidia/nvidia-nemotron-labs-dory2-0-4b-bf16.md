# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un modelo de lenguaje de 4.116.202.816 parámetros desarrollado por NVIDIA dentro de su línea Nemotron Labs. Su rasgo diferencial es que se trata de un modelo "looped": en lugar de apilar más capas o parámetros, aplica repetidamente un bloque compartido de capas (de 24 capas, ejecutado entre 1 y 4 veces según la petición) sobre un bloque de entrada de 14 capas y un bloque de salida de 14 capas. Esto permite escalar el cómputo de inferencia por token sin cambiar los pesos, ajustando el número de bucles (K) por solicitud.

La arquitectura es un híbrido de Gated DeltaProduct (GDP) y atención, entrenado con Elastic Latent Recurrence, con una longitud de contexto de hasta 256K tokens y soporte únicamente para inglés. Está publicado en BF16 (con versiones adicionales en NVFP4 y GGUF), bajo licencia OpenMDW 1.1, y está pensado para razonamiento general con una huella de memoria pequeña. Su relevancia actual radica en que ofrece un mecanismo novedoso de escalado en tiempo de inferencia (más bucles = más razonamiento) con un único checkpoint, además de decodificación especulativa propia y caché KV de un solo bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atención, con bloque recurrente compartido de 24 capas ejecutado K veces (K de 1 a 4) |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (esta versión), NVFP4 y GGUF (versiones adicionales anunciadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | safetensors (repo de 8,3 GB), con variantes NVFP4 y GGUF |

## Arquitectura y entrenamiento

Dory2.0 se construye sobre una arquitectura híbrida de Gated DeltaProduct (GDP) y atención, con un diseño "looped": un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta K veces (K entre 1 y 4, configurable por petición) y un bloque de salida de 14 capas. En cada bucle se reinyecta la salida del bloque de entrada (h_in) y se añade una condición de bucle (c_i) que codifica la posición del bucle y el presupuesto de bucles. El entrenamiento emplea Elastic Latent Recurrence, que permite que un mismo checkpoint funcione con distintos presupuestos de cómputo sin reentrenar.

Los datos de entrenamiento provienen de los datasets de NVIDIA `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. La model card no detalla el número de tokens, la composición del dataset ni si se usó RLHF o DPO (marcados como "TODO" en el texto original). Entre las innovaciones técnicas destacan: decodificación especulativa propia (el mismo checkpoint redacta tokens con un bucle y los verifica con más bucles), caché KV de "último bucle" que mantiene la memoria de atención en el tamaño de un solo bucle independientemente de K, y razonamiento más eficiente en tokens porque el cómputo extra se invierte en espacio latente en lugar de en salidas más largas.

## Capacidades

- Generación de texto y razonamiento general en inglés con presupuesto de cómputo ajustable (K de 1 a 4 bucles).
- Razonamiento matemático y de competición (evaluado en AIME25, AIME26, IMO-AnswerBench).
- Razonamiento de ingeniería de software (SWE-bench Verified).
- Tareas agénticas y de conocimiento profesional (GDPval, τ³-Banking, AA-LCR).
- Escalado de cómputo en inferencia sin cambiar de modelo: más bucles mejoran la precisión y reducen el número de tokens generados.
- Decodificación especulativa integrada (autodrafting a 1 bucle, verificación a mayor K).
- Caché KV eficiente en memoria para el modo con bucles.
- Soporte de conversación (tag `conversational`) y pipeline `text-generation` en `transformers`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se indica soporte de tool calling, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Razonamiento matemático de competición: con K=4 el modelo alcanza 94,6 en AIME25, por lo que puede usarse para resolver problemas de nivel olimpiada donde un modelo de 4B convencional fallaría; el presupuesto de bucles se ajusta según la dificultad del problema.
- Reparación y generación de código en pipelines de CI/CD: SWE-bench Verified sube de 47,1 (K=1) a 65,5 (K=4), lo que permite integrarlo como agente de parcheo de repositorios con un coste de cómputo controlable por petición.
- Atención al cliente y conversación multi-turno: la ventana de 256K tokens permite mantener historiales largos y documentación de referencia sin truncar, con la caché KV de un solo bucle reduciendo el consumo de memoria.
- Agentes de banca y conocimiento profesional: en τ³-Banking y GDPval (Elo 943 a K=4) el modelo compite con modelos bastante mayores, adecuado para flujos agénticos con presupuesto de latencia variable.
- Despliegue en el borde o en GPU de consumo: al ser un modelo de 4B en BF16 (8,3 GB de repo), cabe en GPUs de consumo con cuantización (NVFP4/GGUF) y sirve para asistentes locales de razonamiento.
- Servicio con SLA variable: un mismo checkpoint puede atender peticiones rápidas con K=1 y peticiones complejas con K=4, evitando mantener dos modelos en producción.
- Aceleración de decodificación en producción: la decodificación especulativa integrada (borrador a 1 bucle, verificación a K mayor) reduce la latencia sin necesitar un modelo draft separado.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks (parcialmente truncada en la información disponible). Los datos confirmados son:

| Categoría | Benchmark | Dory2.0-4B K=1 | K=2 | K=3 | K=4 | Qwen3.5 4B | Qwen3.5 9B | Gemma4 12B | Gemma4 26B-A4B | Qwen3.6 35B-A3B |
|---|---|---|---|---|---|---|---|---|---|---|
| Agentic | GDPval (knowledge work, Elo) | 651 | 878 | 941 | 943 | 424 | 546 | no disponible | no disponible | no disponible |
| Razonamiento | AIME25 | 74,8 | no disponible | no disponible | 94,6 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Código | SWE-bench Verified | 47,1 | no disponible | no disponible | 65,5 | no disponible | no disponible | no disponible | no disponible | no disponible |

Según la model card, con K=4 el modelo obtiene la mejor puntuación entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con muchos más parámetros. El resto de cifras de la tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: ~8,2 GB solo para pesos (4.116.202.816 parámetros × 2 bytes), más caché KV y activaciones; el repo ocupa 8,3 GB.
- VRAM estimada en NVFP4: aproximadamente la mitad que en BF16 (no se da cifra exacta en la información disponible).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría en GPUs de consumo de 12-16 GB en BF16 y en GPUs de 8 GB con cuantización GGUF/NVFP4.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en BF16 con holgura, y en GPUs de 8-12 GB con cuantización; no se confirman modelos concretos.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles; hay versiones GGUF (compatible con llama.cpp/Ollama) y NVFP4 anunciadas. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que K=2 reduce el coste por tarea resuelta frente a K=1 en la mayoría de benchmarks, y que la decodificación especulativa acelera la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dory2.0-4B | 4B (looped, K=1-4) | 256K | OpenMDW 1.1 | Mejor puntuación a K=4 en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR según la model card |
| Qwen3.5 4B | 4B | no disponible | no disponible | GDPval Elo 424 frente a 943 de Dory2.0 a K=4 |
| Qwen3.5 9B | 9B | no disponible | no disponible | GDPval Elo 546 frente a 943 de Dory2.0 a K=4 |
| Gemma4 12B | 12B | no disponible | no disponible | Incluido en la comparativa de la model card; cifras no disponibles |
| Gemma4 26B-A4B | 26B (MoE, 4B activos) | no disponible | no disponible | Incluido en la comparativa; cifras no disponibles |
| Qwen3.6 35B-A3B | 35B (MoE, 3B activos) | no disponible | no disponible | Incluido en la comparativa; cifras no disponibles |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El razonamiento con K alto aumenta el cómputo por token; el coste total depende de la relación entre precisión y longitud de salida.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de 4B, conviene validar salidas en dominios críticos.
- La model card marca como "TODO" las fechas de corte de los datos de preentrenamiento y postentrenamiento, por lo que se desconoce la frescura de los datos.
- Licencia OpenMDW 1.1: la model card indica que el modelo está listo para uso comercial o no comercial, pero conviene revisar los términos completos del acuerdo antes de desplegarlo.
- No se documentan sesgos conocidos en la información disponible.
- El soporte de tool calling, agentes multi-paso y modo thinking no está confirmado explícitamente en la información disponible.
- El número de descargas y likes en el Hub es muy bajo (2 descargas, 1 like), lo que indica un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
