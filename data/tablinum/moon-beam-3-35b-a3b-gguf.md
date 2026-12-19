# tablinum/Moon-Beam-3-35B-A3B-GGUF

## Resumen

Moon-Beam 3 · 35B-A3B · GGUF es una cuantización en formato GGUF del modelo expedient-ai/CTRL-35B-A3B, un mixture of experts (MoE) vision-language de 35B parámetros con aproximadamente 3B parámetros activos por token. El autor de la cuantización es tablinum, que distribuye los pesos en múltiples niveles de cuantización (IQ1_S, IQ2_M, Q4_K_XL, Q8_0) junto con una herramienta de servicio llamada terrabeam y un mecanismo de caché KV denominado TurboTerraKV.

La propuesta principal del proyecto es extender la ventana de contexto nativa de 1M tokens hasta 10.485.760 tokens mediante YaRN ×10, manteniendo la caché KV en RAM del sistema en 2 o 4 bits. Según la model card, es posible cargar un contexto de 10M tokens en una GPU de 12 GB (RTX A2000) usando el archivo IQ1_S con caché de 2 bits, con un consumo de 10.994 MiB de VRAM y unos 46 GB de RAM del sistema.

El modelo base es un checkpoint post-entrenado de Qwen4-35B-A3B, y los archivos GGUF son byte-idénticos (mismo SHA-256) a los GGUFs de CTRL-35B-A3B del mismo nivel de cuantización, únicamente renombrados. No hubo entrenamiento adicional para la extensión de contexto: el valor añadido reside en la metodología de servicio, el harness de memoria (session ledger) y las mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), vision-language (image-text-to-text) |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B nominales según el nombre del modelo |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M nativa; hasta 10.485.760 tokens con YaRN ×10 |
| Tipos de cuantizacion | IQ1_S, IQ2_M, Q4_K_XL, Q8_0 (GGUF); caché KV en 2 o 4 bits (TurboTerraKV) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo mixture of experts con capacidades de visión (pipeline image-text-to-text), derivada de Qwen4-35B-A3B y post-entrenada por expedient-ai como CTRL-35B-A3B. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de expertos ni la dimensión de las capas.

Las innovaciones destacadas pertenecen a la capa de servicio más que al entrenamiento: la extensión de contexto mediante YaRN ×10, la cuantización de caché KV en RAM (TurboTerraKV) y un mecanismo de session ledger que recupera pasajes relevantes de turnos anteriores. La model card afirma que el ledger aumenta la precisión en LongMemEval-S de 93 a 272 respuestas correctas sobre 500, manteniendo los mismos pesos y una ventana de 32K. También reporta mejoras en Staircase (45,0% a 86,7%) y WorkBench (73,1% a 87,0%) al activar el ledger.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas de dominio largo (PLE, GPQA, AA-LCR).
- Memoria de sesión mediante ledger para recuperar información de turnos previos.
- Contexto extenso: hasta 10M tokens con YaRN y TurboTerraKV.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de conversaciones largas con cambios de información: el modelo puede rastrear modificaciones (por ejemplo, fechas límite actualizadas) en hilos extensos gracias al ledger y a la ventana de hasta 10M tokens, respondiendo con la cita exacta del mensaje que introdujo el cambio.
- Revisión de documentación técnica extensa: con contexto de 1M a 10M tokens es posible cargar repositorios, manuales o expedientes completos y formular preguntas sobre secciones dispersas sin truncar el material.
- Asistencia sobre imágenes y texto combinados: al ser un modelo vision-language, puede describir capturas, diagramas o gráficos acompañados de instrucciones textuales en un mismo flujo.
- Evaluación de razonamiento en dominios científicos: los resultados reportados en GPQA Diamond y PLE lo hacen adecuado para preguntas técnicas de nivel experto, siempre que se valide con datos propios.
- Despliegue en hardware modesto con contexto muy largo: la combinación IQ1_S + caché de 2 bits en RAM permite servir ventanas de millones de tokens en GPUs de 12 GB, útil para prototipos de memoria a largo plazo.
- Investigación sobre mecanismos de memoria en LLM: el proyecto publica un paper y comparativas con y sin ledger, lo que lo convierte en una base para experimentos reproducibles sobre recuperación de contexto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condición |
|---|---|---|
| LongMemEval-S | 272/500 | Con ledger, ventana 32K |
| LongMemEval-S | 93/500 | Sin ledger, ventana 32K |
| Staircase | 86,7% | Con ledger |
| Staircase | 45,0% | Sin ledger |
| WorkBench | 87,0% | Con ledger |
| WorkBench | 73,1% | Sin ledger |
| PLE (dev) | 29/29 tareas completadas | Ledger on y off, una prueba por tarea |

La model card menciona comparativas adicionales en LoCoMo, AA-LCR v1.1, GPQA Diamond y frente a Qwen4, pero los valores numéricos de esas secciones no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 10.994 MiB para el archivo IQ1_S con contexto de 10M tokens y caché de 2 bits en RAM (medido en RTX A2000 12 GB).
- RAM del sistema: aproximadamente 46 GB para la caché de 10M tokens, más la tabla de n-gramas.
- GPU recomendadas según la model card: 12–16 GB (IQ1_S, 1M por defecto y 10M con `--ctx 10M --no-vision`), 24 GB (IQ2_M, 1M), 32 GB (Q4_K_XL, 1M) y 48 GB o más (Q8_0).
- Cabe en GPU de consumo: sí, en el rango de 12 GB con la cuantización IQ1_S.
- Opciones de despliegue: herramienta terrabeam del propio autor; el formato GGUF es compatible con llama.cpp y Ollama, aunque la model card solo documenta terrabeam.
- Latencia y throughput: no disponibles. La carga de un contexto de 10M tokens en IQ1_S con caché de 2 bits se reporta en 48 segundos en RTX A2000 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-Beam 3 · 35B-A3B GGUF | 35B (3B activos) | 1M nativa, 10M con YaRN | Apache 2.0 | Cuantización GGUF de CTRL-35B-A3B |
| CTRL-35B-A3B | 35B (3B activos) | No disponible | Apache 2.0 | Modelo base, mismos pesos |
| Qwen4-35B-A3B | 35B (3B activos) | No disponible | No disponible | Modelo upstream sobre el que se post-entrenó CTRL |

Los tres comparten pesos o linaje directo; las diferencias están en el formato de distribución, el harness de servicio y las mediciones publicadas. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Los resultados con ledger dependen del harness terrabeam; sin él, las métricas de memoria caen drásticamente (por ejemplo, LongMemEval-S de 272 a 93 sobre 500).
- El contexto de 10M tokens requiere grandes cantidades de RAM del sistema (≈46 GB) además de la VRAM, lo que puede ser un cuello de botella en máquinas de consumo.
- Las cuantizaciones IQ1_S e IQ2_M implican pérdida de fidelidad frente a Q8_0; la model card incluye una sección de fidelidad medida que conviene revisar antes de producción.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- No hay información sobre tool calling, agentes o razonamiento multi-paso; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUFs del modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- PDF del paper: https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness/resolve/main/paper/memory-belongs-to-the-harness.pdf
- Archivos GGUF: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF/tree/main
- arXiv referenciado en tags: arxiv:2504.19874
