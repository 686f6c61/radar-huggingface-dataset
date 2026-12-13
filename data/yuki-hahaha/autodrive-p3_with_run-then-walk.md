# yuki-hahaha/AutoDrive-P3_with_Run-then-walk

## Resumen

AutoDrive-P3 with Run-then-Walk es un modelo de visión-lenguaje-acción (VLA) para conducción autónoma, desarrollado por el autor yuki-hahaha y publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante ajuste fino del modelo base Qwen2.5-VL-3B-Instruct, un transformer multimodal de 3 mil millones de parámetros, y añade un formato unificado de cadena de pensamiento percepción-predicción-planificación junto con un esquema de aprendizaje por refuerzo en dos etapas.

El modelo resuelve el problema de generar trayectorias de conducción seguras y con progreso adecuado a partir de observaciones de cámara y contexto de mapa. La innovación principal es la estrategia Run-then-Walk: primero una etapa de RL (Run) que descubre trayectorias con mayor progreso mediante una recompensa PDMS de planificación, seguida de una etapa (Walk) que refina la seguridad con retroalimentación de punto final y métricas DAC/TTC, preservando el progreso conseguido.

Es relevante porque reporta 91.8 PDMS en NAVSIM v1 en modo rápido, una métrica de referencia en planificación para conducción autónoma, y porque libera checkpoints intermedios (SFT, Run y Walk) junto con anotaciones de entrenamiento y prueba, lo que facilita la reproducibilidad y el estudio de las dinámicas de RL en modelos VLA pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje-acción (VLA) basado en Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded), con config.json, weight index, tokenizer, processor, chat-template y generation files |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imágenes y texto. Sobre esta base se aplica un ajuste supervisado (SFT) que introduce un formato de respuesta unificado con secciones estructuradas de percepción, predicción y planificación (etiquetas perception, prediction y planning). La planificación se expresa como ocho puntos futuros en coordenadas ego-locales [x, y, heading_radians] a intervalos de 0.5 segundos, construidos a partir de vídeos de historial de cuatro fotogramas a 2 FPS.

Tras el SFT, se aplica un esquema de RL en dos etapas (Run-then-Walk). La etapa Run usa una recompensa PDMS de planificación para descubrir trayectorias con mayor progreso; la etapa Walk emplea retroalimentación de seguridad de punto final y DAC/TTC para mejorar la seguridad preservando el progreso. El estudio reporta tres épocas de Run seguidas de dos épocas de Walk. Los datos de entrenamiento provienen de NAVSIM, con anotaciones de train/test liberadas en dos resoluciones (672×168 y 2048×512). No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las anotaciones NAVSIM.

## Capacidades

- Percepción visual multimodal de escenas de conducción a partir de secuencias de cámara.
- Razonamiento estructurado en cadena percepción-predicción-planificación.
- Generación de trayectorias de conducción: ocho puntos futuros con posición y orientación.
- Planificación con progreso y seguridad optimizados mediante RL (recompensas PDMS y DAC/TTC).
- Procesamiento de vídeo de historial de cuatro fotogramas a 2 FPS.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: limitado al formato de cadena de pensamiento estructurado descrito.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades especiales: modo de pensamiento estructurado con secciones perception, prediction y planning.

## Casos de uso

- Planificación de trayectorias en simulación NAVSIM: el modelo genera ocho puntos futuros en coordenadas ego-locales que pueden evaluarse directamente con la métrica PDMS, lo que lo hace adecuado para experimentación en entornos simulados de conducción.
- Investigación en RL para conducción autónoma: los checkpoints SFT, Run y Walk permiten estudiar el efecto de cada etapa de entrenamiento por refuerzo sobre progreso y seguridad de forma aislada.
- Evaluación de modelos VLA pequeños: con 3B parámetros, sirve como referencia para comparar el rendimiento de modelos compactos frente a alternativas mayores en tareas de planificación.
- Generación de datos sintéticos de conducción: el formato estructurado de percepción-predicción-planificación puede emplearse para anotar o aumentar datasets de conducción con razonamiento explícito.
- Análisis de seguridad en planificación: la etapa Walk, con retroalimentación DAC/TTC, permite estudiar cómo el RL mejora métricas de seguridad sin sacrificar progreso.
- Reproducción de pipelines de investigación: junto con las anotaciones NAVSIM liberadas y el código fuente, el modelo permite reproducir el pipeline completo de procesamiento de datos, entrenamiento e inferencia.
- Prototipado de asistentes de conducción en entornos controlados: el modelo puede integrarse en bucles de simulación para generar y evaluar trayectorias candidatas antes de validar en sistemas reales.

## Benchmarks y rendimiento

| Checkpoint | Etapa de entrenamiento | NAVSIM v1 PDMS |
|---|---|---|
| SFT | Ajuste supervisado; política inicial | 87.8 |
| RL_stage1_run | Primera etapa RL (Run, recompensa PDMS) | 85.7 |
| RL_stage2_walk | Segunda etapa RL (Walk, seguridad DAC/TTC) | 91.8 |

El paper original de AutoDrive-P3 reporta 90.2 PDMS con su esquema Walk-then-Run. Los checkpoints de RL de este repositorio corresponden a la variante Run-then-Walk del estudio de seguimiento. No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 3B parámetros en precisión completa (fp16) requiere aproximadamente 6-7 GB de VRAM solo para pesos, más memoria para activaciones y procesamiento visual.
- GPU recomendadas: no especificadas en la información; por tamaño, una GPU con al menos 16 GB de VRAM sería suficiente para fp16, y GPUs de 24 GB (RTX 3090/4090) o superiores (A100, H100) para mayor margen y throughput.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de 16 GB o más en fp16, y en GPUs de 8-12 GB con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PDMS NAVSIM v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoDrive-P3 with Run-then-Walk | 3B | no disponible | 91.8 (modo rápido) | apache-2.0 | Hugging Face |
| AutoDrive-P3 (Walk-then-Run original) | 3B | no disponible | 90.2 | no disponible en la información | Paper ICLR 2026 |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de otros modelos VLA comparables con métricas PDMS en NAVSIM para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo está especializado en conducción autónoma y no es un modelo de propósito general; su uso fuera de ese dominio no está validado.
- Solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en otros idiomas.
- Los resultados de PDMS se reportan en modo rápido de NAVSIM v1 y en simulación; no hay evidencia de validez en conducción real.
- El checkpoint RL_stage1_run presenta métricas de seguridad más débiles que el SFT; debe usarse RL_stage2_walk para la política final.
- Riesgo de alucinación en la generación de trayectorias y razonamiento; no se documentan mecanismos de verificación en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La evaluación oficial de PDMS requiere cachés de métricas NAVSIM y datos crudos de logs, sensores y mapas que deben prepararse por separado.
- Aunque la licencia es Apache 2.0, el uso comercial en sistemas de conducción real exigiría validación regulatoria y de seguridad adicional no cubierta por el modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yuki-hahaha/AutoDrive-P3_with_Run-then-walk
- Paper AutoDrive-P3: https://arxiv.org/abs/2603.28116
- Versión de conferencia (OpenReview): https://openreview.net/forum?id=CMU8GxwpUL
- Paper Run-then-Walk: https://arxiv.org/abs/2609.25831
- Código fuente: https://github.com/haha-yuki-haha/AutoDrive-P3_with_Run-then-walk
- Checkpoints y datos: https://huggingface.co/yuki-hahaha/AutoDrive-P3_with_Run-then-walk/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
