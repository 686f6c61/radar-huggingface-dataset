# Walkowicz/kairos-phronesis-2.0-maxi-mlx

## Resumen

Kairos Phronesis 2.0 Maxi es un ajuste fino (fine-tuning) del modelo base IFM/K2-Horizon-7B, orientado a toma de decisiones ("decision model") y publicado por el usuario Walkowicz en formato MLX para Apple Silicon. El modelo tiene 9.000 millones de parámetros y una ventana de contexto de 512K tokens, y se distribuye en tres variantes de cuantización (5 bits, 8 bits y bf16). Su propuesta principal es un ajuste con SFT de tipo CoT-to-Logit, RLVR con GRPO y calibración por buckets, orientado a mejorar el rendimiento en tareas de decisión y calibración de confianza.

El modelo es bilingüe inglés y portugués de Brasil (50 % EN / 50 % PT-BR según la model card), con etiquetas que mencionan capacidades multimodales. La licencia es Apache 2.0. El repositorio ocupa 52,1 GB, lo que refleja que incluye varias cuantizaciones del mismo modelo. Es relevante para desarrolladores en Apple Silicon que necesiten un modelo de razonamiento y decisión de contexto muy largo ejecutable localmente con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de IFM/K2-Horizon-7B; no se detalla la arquitectura interna) |
| Parametros totales | 9,00B |
| Parametros activos | no disponible |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | 5 bits, 8 bits y bf16 (formato MLX) |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base IFM/K2-Horizon-7B (transformer denso, MoE, etc.). Lo que sí se documenta es el proceso de ajuste: el modelo se entrenó con SFT de tipo "CoT-to-Logit" (supervisión de cadena de razonamiento hacia logits), RLVR con GRPO (refuerzo con recompensa verificable) y calibración por buckets sobre datos held-out. La model card menciona además una verificación de coseno tras la dequantización: 0,9985 para la variante de 5 bits y 0,9996 para la de 8 bits.

El dataset de ajuste se describe como equilibrado 50 % inglés / 50 % portugués de Brasil con "zero-leakage" (sin filtración entre particiones), aunque no se indica el número de tokens ni la composición detallada. El modelo base figura como IFM/K2-Horizon-7B con relación de fine-tuning, mientras que el nombre del checkpoint indica 9,00B de parámetros totales.

## Capacidades

- Generación de texto y razonamiento orientado a decisiones, con entrenamiento específico en calibración de confianza (ECE 0,0663 en la tarea macro de 43 tareas).
- Razonamiento multi-paso mediante cadena de pensamiento (la model card menciona etiquetas think en el proceso de SFT).
- Capacidades multimodales declaradas en las etiquetas del repositorio, aunque la model card no detalla qué modalidades (imagen, audio) ni su implementación.
- Bilingüe inglés y portugués de Brasil, con proporción equilibrada en el entrenamiento.
- Cumplimiento de esquemas estructurados (97,50 % en la prueba de esquema de Gauntlet 2.0).
- No se documenta explícitamente soporte de tool calling ni de function calling.
- No se documenta explícitamente soporte de agentes autónomos.

## Casos de uso

- Sistemas de decisión con calibración de confianza: el modelo está entrenado para producir decisiones con puntuaciones calibradas (ECE 0,0663), lo que permite usarlo en pipelines donde la confianza de la respuesta condiciona la acción posterior (por ejemplo, escalado a revisión humana).
- Análisis de documentos largos en inglés o portugués: la ventana de 512K tokens permite procesar contratos, informes o expedientes completos sin trocear el contexto.
- Asistencia en atención al cliente bilingüe (EN/PT-BR): el equilibrio 50/50 en el entrenamiento reduce el cambio de idioma no deseado entre turnos.
- Generación estructurada de salidas: el 97,50 % de cumplimiento de esquema en Gauntlet 2.0 lo hace adecuado para extracción de datos con formato JSON o similares en producción.
- Despliegue local en Apple Silicon: las variantes MLX de 5 y 8 bits permiten ejecutar el modelo en Mac con memoria unificada, útil para prototipado y entornos sin GPU dedicada.
- Evaluación de razonamiento con cadenas de pensamiento: el entrenamiento CoT-to-Logit permite usar el modelo en tareas donde se requiere trazar el razonamiento intermedio, por ejemplo en auditoría de decisiones.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / nota |
|---|---|---|
| 14-Task DI Public Probe | 73,27 | Base: 44,46 |
| 5-Task DI Public Probe | 68,47 | — |
| Unseen DI Probe | 68,00 | — |
| Hanno DecisionBench (23.900) | 77,06 % | — |
| 43-Task Macro | 71,86 % | ECE 0,0663 |
| Gauntlet 2.0 (80 casos) | 88,75 % (71/80) | — |
| Gauntlet 2.0 Schema | 97,50 % | — |
| Gauntlet 2.0 Twins | 6/7 | — |
| Holdout | 82,83 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 52,1 GB en total por incluir tres cuantizaciones. Para la variante de 5 bits de un modelo de 9B se estima en torno a 6-7 GB de pesos; la de 8 bits en torno a 9-10 GB; bf16 en torno a 18 GB. Son estimaciones a partir del tamaño de parámetros, no datos publicados.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (chips M-series con memoria unificada). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en la información disponible.
- En consumer GPU: no aplica directamente, ya que el formato es MLX; sería necesario convertir los pesos para usarlos en CUDA.
- Opciones de despliegue: MLX (librería nativa de Apple). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base IFM/K2-Horizon-7B sería la referencia natural, pero no se han facilitado sus especificaciones ni resultados de benchmarks. Tampoco se documentan alternativas de la misma categoría (modelos de decisión calibrados o modelos MLX de 9B con contexto de 512K).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual.
- Idiomas: solo inglés y portugués de Brasil; no hay soporte documentado para castellano ni otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución.
- El modelo es un fine-tuning de terceros (IFM/K2-Horizon-7B) y no se detalla la arquitectura interna ni la procedencia de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni validación independiente.
- Las capacidades multimodales aparecen en las etiquetas pero no se describen en la model card; su alcance real es incierto.
- El formato MLX limita el despliegue fuera de Apple Silicon sin conversión previa.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de estas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi-mlx
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B

Los resultados de búsqueda web no contienen enlaces relevantes al modelo (solo referencias a personas homónimas sin relación con el proyecto).
