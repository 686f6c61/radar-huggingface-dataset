# tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview

## Resumen

Moon-Beam-2-8B-A1B-NVFP4-Research-Preview es una compilación cuantizada en formato NVFP4 del modelo de investigación Moon-Beam 2, desarrollado por tablinum. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 7.893.392.800 parámetros totales, derivado del modelo base tablinum/Moon-Beam-2-8B-A1B-Research y, en última instancia, de inclusionAI/Ling-3.0-tiny. El objetivo de esta versión es ofrecer una huella de memoria reducida (5,5 GB) manteniendo una fidelidad alta respecto al modelo en precisión completa, mediante una mezcla de precisión que combina NVFP4 en los expertos enrutados de las capas 1 a 19 y Q8_0 en los expertos de las capas 20 a 23 y en la columna de atención.

El modelo se presenta como un "Research Preview" (vista previa de investigación) del ciclo de desarrollo de Moon-beam 2, un proyecto que explora arquitecturas con bucles de dos pasadas (looped transformers). Esta compilación concreta ejecuta el tronco del modelo en modo de una sola pasada sobre llama.cpp estándar, lo que la hace accesible para pruebas sin necesidad de un runtime específico. La versión completa con bucles nativos y ventana de contexto de 3 millones de tokens está en desarrollo.

La relevancia de esta ficha radica en que documenta una compilación cuantizada en NVFP4 (formato de 4 bits con escalado por bloques) de un MoE de ~8B parámetros, con licencia MIT y métricas de fidelidad medidas (KLD y Top-1) frente al modelo de referencia. Es un caso útil para evaluar el impacto de la cuantización mixta en modelos MoE pequeños y para quienes necesitan desplegar modelos de razonamiento en hardware con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de inclusionAI/Ling-3.0-tiny; el modelo base soporta bucles de dos pasadas (looped) |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | ~1B (denominacion A1B del nombre; no se detalla el reparto exacto por token en la informacion disponible) |
| Longitud de contexto | 131.072 tokens en esta compilacion (el modelo base apunta a 3M en la version Preview) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados L1-19) + Q8_0 (expertos L20-23 y columna de atencion); formato GGUF mixto |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo Moon-Beam-2-8B-A1B-RP-NVFP4.gguf, 5,48 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts derivada de inclusionAI/Ling-3.0-tiny, con aproximadamente 7,9B parámetros totales y ~1B activos por token (de ahí la denominación A1B). La innovación central del proyecto Moon-beam 2 es el uso de bucles de dos pasadas (looped transformers), una técnica en la que el modelo reutiliza capas o bloques en una segunda pasada para aumentar la profundidad efectiva sin incrementar el número de parámetros. Esta compilación concreta es un "retrofit" de la Ronda 2 sobre Moon-Beam 1: un adaptador LoRA de pequeño tamaño entrenado sobre 14M tokens con contexto de 131K, fusionado en el tronco del modelo, junto con routers de banda adaptados. Los archivos resultantes ejecutan el tronco en modo de una sola pasada en llama.cpp y mlx-lm estándar; el bucle de dos pasadas requiere el script loopmb.py del repositorio de investigación.

El entrenamiento completo de todos los 8B parámetros con bucles (etapa 1 completada) y la ventana de contexto de 3M tokens corresponden a la versión Preview, aún en entrenamiento y no incluida en esta compilación. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO. La cuantización NVFP4 emplea escalado por bloques en los expertos enrutados de las primeras 19 capas, mientras que las capas 20-23 y la columna de atención se mantienen en Q8_0 para preservar la fidelidad en las partes más sensibles.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo de pensamiento (thinking) activado por defecto según la configuración recomendada.
- Razonamiento multi-paso: el modelo está diseñado para cadenas de razonamiento largas, aunque la configuración recomienda temperaturas altas (1.0) para evitar bucles de repetición.
- Capacidades de código y matemáticas: no se documentan explícitamente en la información disponible, pero son plausibles dado el origen Ling-3.0-tiny; no confirmado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del modelo.
- Modo thinking: sí, con etiquetas think gestionadas por el runtime; se recomienda no usar decodificación greedy.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento con contexto largo en inglés: el modelo soporta hasta 131.072 tokens de contexto en esta compilación, lo que permite procesar documentos extensos, informes o bases de código completas en una sola pasada para tareas de resumen, extracción o análisis.
- Despliegue en hardware con VRAM limitada: gracias a sus 5,48 GB en NVFP4, puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM mediante llama.cpp, lo que lo hace adecuado para prototipos locales y entornos de investigación con presupuesto ajustado.
- Investigación sobre cuantización de MoE: las métricas de fidelidad publicadas (KLD 0.0100 en mix, 0.0249 en wiki; Top-1 97,02% y 92,85%) permiten estudiar el impacto de la cuantización mixta NVFP4/Q8_0 en modelos MoE pequeños, comparando con el modelo base en BF16.
- Evaluación de arquitecturas con bucles: sirve como punto de partida para experimentar con el runtime loopmb.py y comparar el rendimiento de una sola pasada frente al bucle de dos pasadas del modelo de investigación completo.
- Generación de texto conversacional en inglés: con temperatura 1.0, top-p 0.95 y top-k 20, el modelo produce respuestas conversacionales multi-turno, útil para asistentes de investigación o pruebas de diálogo.
- Integración en pipelines de CI/CD para pruebas de modelos: al ser un GGUF compatible con llama-server, puede levantarse como endpoint HTTP (endpoints_compatible) y usarse en pruebas automatizadas de calidad o regresión de modelos cuantizados.
- Base para fine-tuning o destilación: al tener licencia MIT y pesos abiertos, puede servir como modelo base para adaptaciones posteriores en inglés, aunque su naturaleza de research preview desaconseja su uso en producción crítica.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la cuantización frente al modelo de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KLD (mix) | 0,0100 |
| Top-1 (mix) | 97,02% |
| KLD (wiki) | 0,0249 |
| Top-1 (wiki) | 92,85% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,5 GB para los pesos en NVFP4; con overhead de contexto (131K tokens) y caché KV, se recomienda al menos 8-10 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100 (80 GB) para mayor throughput; también válidas GPUs de 12 GB como RTX 3060 12 GB o RTX 4070.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM, especialmente con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 -fa on), mlx-lm (aunque esta compilación es GGUF), y cualquier runtime compatible con GGUF. El bucle de dos pasadas requiere loopmb.py del repositorio de investigación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-NVFP4-Research-Preview | ~7,9B (MoE, ~1B activos) | 131K | MIT | GGUF NVFP4/Q8_0 | Research preview, una sola pasada |
| Moon-Beam-2-8B-A1B-GGUF-Research | ~7,9B (MoE) | 131K | MIT | GGUF | Misma familia, cuantización estándar |
| Moon-Beam-8B-A1B (Moon-Beam 1) | ~8B (MoE) | no disponible | MIT | BF16, GGUF, FP8, MLX, NPU | Versión anterior liberada |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | MIT | no disponible | Modelo base del que deriva la familia |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es una compilación de investigación (Research Preview): no está pensada para producción crítica y su comportamiento puede cambiar en versiones posteriores.
- Solo soporta inglés según la etiqueta de idioma; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de bucles de repetición: la model card advierte explícitamente de que la decodificación greedy (temperatura 0) o temperaturas bajas provocan repeticiones en razonamientos largos; se debe usar temperatura 1.0, top-p 0.95 y top-k 20.
- La cuantización NVFP4 introduce pérdida de fidelidad respecto al modelo en precisión completa (Top-1 del 92,85% en wiki), lo que puede afectar a tareas sensibles a la precisión.
- El bucle de dos pasadas no funciona en llama.cpp estándar; requiere el script loopmb.py, lo que limita su uso a entornos que puedan ejecutarlo.
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad; como todo modelo generativo, puede producir contenido incorrecto con apariencia de veracidad.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero al ser un research preview conviene validar el comportamiento antes de integrarlo en productos.
- La ventana de contexto de 3M tokens anunciada corresponde a la versión Preview en entrenamiento, no a esta compilación de 131K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Modelo base de investigación: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- GGUF de la familia: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- GGUF Research: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 4-bit mix: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- NPU Q4_0: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Checkpoint 1 GGUF (Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Dataset Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
