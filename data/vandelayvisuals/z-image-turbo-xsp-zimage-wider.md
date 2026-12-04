# VandelayVisuals/z-image-turbo-xsp-zimage-wider

## Resumen

z-image-turbo-xsp-zimage-wider es una compresión combinada del modelo de difusión Tongyi-MAI/Z-Image-Turbo, publicada por el usuario VandelayVisuals en Hugging Face. Se trata de un checkpoint en formato diffusers/safetensors de 4.163.646.528 parámetros (aproximadamente 4,16 mil millones) y 8,3 GB de tamaño de repositorio, que aplica una técnica de reconstrucción por mínimos cuadrados de estilo XSP sobre el modelo original, manteniendo 22 cabezas de atención por bloque principal y 6144 canales SwiGLU alineados.

La modificación consiste en un reajuste de las capas `attention.to_out` y `feed_forward.w2` mediante un pase de calibración P02, junto con una factorización a rango 32 de la proyección lineal adaLN de cada bloque. Los módulos de refinamiento de contexto y de ruido se mantienen sin cambios. Según la model card, esta variante es más ancha que la versión "half-cut" (15/3840), lo que sugiere que conserva más capacidad que dicha poda.

El modelo es relevante para quienes experimentan con compresión de modelos de difusión y buscan checkpoints reducidos que preserven la estructura del transformer original. No obstante, la información pública es muy escasa: no se declara licencia, idiomas, pipeline ni resultados de evaluación, y el autor advierte de que la clase estándar `ZImageTransformerBlock` no reconstruye el adaLN factorizado, lo que implica pasos manuales para cargarlo correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (ZImageTransformerBlock) con atención y SwiGLU, adaLN factorizado a rango 32 |
| Parametros totales | 4.163.646.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El checkpoint deriva de Tongyi-MAI/Z-Image-Turbo, un modelo de difusión basado en bloques ZImageTransformerBlock. La intervención del autor no entrena el modelo desde cero ni aplica destilación ("No distillation" en la model card): se trata de una compresión post-hoc. Cada bloque principal conserva 22 cabezas de atención y 6144 canales SwiGLU alineados, y las capas de salida de atención (`attention.to_out`) y la segunda proyección del feed-forward (`feed_forward.w2`) se reajustan mediante mínimos cuadrados sobre un pase de calibración denominado P02. Adicionalmente, la proyección lineal adaLN de cada bloque se factoriza a rango 32.

Los refinadores de contexto y de ruido permanecen intactos respecto al modelo base. La model card señala explícitamente que la clase estándar `ZImageTransformerBlock` no reconstruye el adaLN factorizado, por lo que la carga requiere código personalizado que recomponga esa factorización. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; al ser una compresión, estos datos corresponderían al modelo original y no se documentan aquí.

## Capacidades

- Generación de imágenes mediante difusión, heredada de la arquitectura Z-Image-Turbo (no se detallan capacidades específicas en la información disponible).
- Los módulos de refinamiento de contexto y de ruido se conservan sin cambios, por lo que se espera un comportamiento de muestreo similar al base, aunque no verificado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No se declaran modos especiales (thinking, visión, audio) en la información proporcionada.

## Casos de uso

- Experimentación en compresión de modelos de difusión: sirve como referencia para estudiar cómo afecta la factorización adaLN a rango 32 y el reajuste por mínimos cuadrados a la calidad de generación, comparándolo con el checkpoint original.
- Investigación sobre poda estructurada: al conservar 22 cabezas y 6144 canales frente a la variante half-cut (15/3840), permite analizar el compromiso entre tamaño y fidelidad en pipelines de investigación.
- Pruebas de carga personalizada en diffusers: útil para desarrolladores que necesiten implementar la reconstrucción del adaLN factorizado, ya que la clase estándar no lo hace.
- Generación de imágenes en entornos con restricciones de memoria: sus ~4,16 mil millones de parámetros y 8,3 GB lo hacen manejable en GPUs de consumo alto, aunque la calidad no está validada.
- Reproducción de experimentos de calibración P02: el checkpoint documenta el pase de calibración usado, lo que permite replicar o extender la metodología.
- Evaluación comparativa de checkpoints comunitarios: como punto de partida para medir el impacto de las intervenciones del autor frente al modelo base en tareas de síntesis de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,3 GB en safetensors; en fp16/bf16 se necesitan al menos ~9-10 GB de VRAM para cargar los pesos, más memoria para activaciones y el pipeline de difusión.
- GPU recomendadas: no disponibles de forma específica; por tamaño, una RTX 4090 (24 GB) o A100/H100 serían suficientes para inferencia en precisión completa.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantización, aunque no se documentan cuantizaciones.
- Opciones de despliegue: diffusers (librería declarada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z-image-turbo-xsp-zimage-wider | 4,16 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Tongyi-MAI/Z-Image-Turbo | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Variante "half-cut" (15/3840) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia para establecer una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- La model card advierte de que la clase estándar `ZImageTransformerBlock` no reconstruye el adaLN factorizado; la carga requiere código personalizado.
- El autor indica que "the Replicate safeguard was not run", por lo que no hay validación del comportamiento en producción.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido.
- No hay resultados de benchmarks ni evaluaciones de calidad; el impacto de la compresión sobre la fidelidad de generación es desconocido.
- Riesgo de sesgos y alucinaciones inherente al modelo base, no documentado en esta ficha.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por la comunidad.
- No se especifican idiomas soportados ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/VandelayVisuals/z-image-turbo-xsp-zimage-wider
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
