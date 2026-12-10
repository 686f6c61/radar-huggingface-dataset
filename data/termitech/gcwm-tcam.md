# TermiTech/GCWM-TCAM

## Resumen

GCWM-TCAM es un checkpoint de inferencia publicado por el equipo TermiTech X-Lab para LIBERO-Pro 2.0, un benchmark de manipulación robótica. El repositorio contiene exclusivamente los pesos necesarios para ejecutar el modelo (`params/`), los activos asociados (`assets/`) y un fichero de metadatos del checkpoint (`_CHECKPOINT_METADATA`); no incluye estado del optimizador, por lo que no está pensado para reanudar entrenamiento sino solo para evaluación o despliegue. La variante publicada emplea control relativo OSC (Operational Space Control), un esquema habitual en políticas de manipulación que predice deltas de pose del efector final en lugar de posiciones absolutas.

El modelo se etiqueta con el pipeline `robotics` de Hugging Face y la etiqueta `libero-pro`, lo que lo sitúa en la familia de políticas visomotoras evaluadas sobre tareas de manipulación con brazo robótico. El tamaño del repositorio es de 12,4 GB, un orden de magnitud compatible con una política basada en un backbone visual grande (del orden de miles de millones de parámetros o de un ViT de alta resolución con cabezas de acción), aunque el autor no desglosa la arquitectura ni el número exacto de parámetros.

La relevancia del checkpoint es acotada: se publicó el 10 de diciembre de 2026 sin descargas ni likes y con una model card mínima, por lo que debe tratarse como un artefacto de investigación reproducible más que como un modelo listo para producción. No hay información pública sobre datos de entrenamiento, benchmarks alcanzados ni condiciones de licencia más allá de "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política visomotora para robótica; se desconoce el backbone concreto) |
| Parametros totales | no disponible (tamaño de repo de 12,4 GB, sin desglose) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en `params/`, formato no especificado) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje declarada) |
| Licencia | other (términos no detallados en la model card) |
| Formato de pesos | no disponible (checkpoint propietario en `params/` con `assets/` y `_CHECKPOINT_METADATA`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Por las etiquetas (`robotics`, `libero-pro`) y por el esquema de control relativo OSC, se trata de una política que mapea observaciones (previsiblemente imágenes de cámara y estado propioceptivo del robot) a acciones expresadas como deltas en el espacio operacional del efector final. El repositorio incluye `assets/`, lo que sugiere dependencias de normalización, estadísticas de observación o configuración del entorno necesarias para la inferencia.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF, DPO o aprendizaje por imitación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El único dato técnico explícito es que se trata de un checkpoint de inferencia sin estado del optimizador, y que corresponde a LIBERO-Pro 2.0 con control relativo OSC.

## Capacidades

- Ejecución de políticas de manipulación robótica sobre el benchmark LIBERO-Pro 2.0.
- Control relativo en espacio operacional (OSC): genera deltas de pose del efector final en lugar de comandos absolutos.
- Inferencia a partir de un checkpoint congelado (sin optimizador), apto para evaluación y despliegue.
- Integración con el pipeline `robotics` de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se declara soporte de modo thinking, audio ni otras modalidades.

## Casos de uso

- Evaluación reproducible en LIBERO-Pro 2.0: cargar `params/` junto con `assets/` y `_CHECKPOINT_METADATA` para reproducir los resultados del equipo en las tareas del benchmark, comparando variantes de control relativo OSC frente a alternativas absolutas.
- Baseline para investigación en manipulación: usar el checkpoint como referencia congelada contra la que medir nuevas políticas entrenadas con el mismo protocolo y el mismo conjunto de tareas.
- Despliegue en simulación con control operacional: ejecutar la política en un simulador compatible con OSC para validar trayectorias antes de transferir a hardware.
- Estudio de transferencia sim-a-real: emplear el checkpoint como punto de partida en experimentos de adaptación de dominio, dado que el control relativo suele ser más robusto a discrepancias de calibración.
- Análisis de robustez: someter la política a perturbaciones de cámara, iluminación o ruido propioceptivo para caracterizar su degradación, aprovechando que el checkpoint es de solo inferencia y no requiere estado de entrenamiento.
- Comparación de esquemas de acción: contrastar el rendimiento del control relativo OSC con políticas que predicen acciones absolutas sobre las mismas tareas de LIBERO-Pro 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 12,4 GB, por lo que en FP16 se necesitarían al menos ~12-13 GB solo para pesos, más overhead de activaciones y del entorno de simulación.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con 24 GB o más (RTX 3090/4090, A100, H100) es un punto de partida razonable, sin confirmación oficial.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) si el checkpoint cabe en FP16, aunque no está verificado.
- Opciones de despliegue: no documentadas; al usar `library_name: other`, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni variantes previas de GCWM, y no se dispone de datos de rendimiento para establecer una comparación rigurosa con otras políticas de LIBERO-Pro.

## Limitaciones y advertencias

- Model card mínima: sin arquitectura, parámetros, datos de entrenamiento ni resultados, lo que impide evaluar su calidad de forma independiente.
- Licencia "other" sin texto asociado: no se puede confirmar si el uso comercial está permitido; conviene contactar con TermiTech X-Lab antes de cualquier despliegue productivo.
- Checkpoint de solo inferencia: no incluye estado del optimizador, por lo que no sirve para reanudar entrenamiento.
- Especialización estrecha: es una política robótica para LIBERO-Pro 2.0 con OSC relativo; no es un modelo de lenguaje ni un modelo multimodal de propósito general.
- Riesgo de sobreajuste al benchmark: al no publicarse métricas ni protocolo de evaluación, no se puede descartar que el checkpoint esté ajustado específicamente a las tareas de LIBERO-Pro 2.0.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas aplicables, dado que no es un modelo generativo de texto.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia externa de que el checkpoint funcione correctamente fuera del entorno del autor.

## Enlaces

- Hugging Face: https://huggingface.co/TermiTech/GCWM-TCAM
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
