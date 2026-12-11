# yuesun06/ZoeInside-MemVLA

## Resumen

ZoeInside-MemVLA es un checkpoint de política robótica de tipo vision-language-action (VLA) desarrollado por el usuario yuesun06, construido sobre SimpleMemVLA de OpenBMB y afinado sobre el benchmark RoboMME. No es un modelo conversacional: es una política de control que procesa historial de observaciones de vista frontal, la imagen actual de la muñeca del robot y una instrucción de tarea para generar secuencias de acciones motoras. El modelo resuelve el problema de manipulación robótica multi-tarea con memoria visual, manteniendo un único checkpoint compartido para 16 tareas distintas.

La arquitectura combina un VLM (encoder visión-lenguaje) con una cabeza de acción DiT de 16 capas que genera chunks de 30 pasos mediante Flow Matching. Durante el ajuste fino se añadió una rama de atención visual con compuertas (gated Cross-Attention) en los bloques 3, 7, 11 y 15, que permite a la cabeza de acción consultar directamente las características de la imagen de muñeca ya calculadas por el VLM. El repositorio contiene la exportación de despliegue, en la que esa rama de percepción adicional ha sido eliminada físicamente, conservando el VLM afinado y los parámetros originales de la cabeza de acción.

El modelo reporta una tasa de éxito media del 89,167% en el test estándar de RoboMME (2140/2400 episodios exitosos sobre 16 tareas y 50 episodios por tarea). Es relevante porque demuestra que la atención visual en tiempo de entrenamiento puede transferirse a un despliegue sin esa rama, manteniendo el rendimiento. El checkpoint ocupa 12,7 GB y contiene aproximadamente 6.344 millones de parámetros totales en safetensors, de los cuales 5.708.513.800 son parámetros de inferencia únicos contando pesos atados una sola vez.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (encoder visión-lenguaje) + cabeza de acción DiT de 16 capas con Flow Matching |
| Parámetros totales | 6.344.213.000 (safetensors); 5.708.513.800 parámetros únicos de inferencia |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo safetensors en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (cuatro shards indexados) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de SimpleMemVLA: un VLM procesa el historial de observaciones de vista frontal, la imagen actual de la muñeca y la instrucción de la tarea. Sobre esas representaciones, una cabeza de acción DiT de 16 capas genera chunks de acción de 30 pasos condicionados por características de sub-tarea y el estado del robot. La generación de acciones emplea Flow Matching con diez actualizaciones por chunk. Durante el ajuste fino completo se introdujo una rama de atención visual con compuertas (gated Cross-Attention) tras los bloques 3, 7, 11 y 15 (indexación desde cero), de modo que la cabeza de acción consulta directamente las características de la imagen de muñeca ya computadas por el VLM. Se conservaron los objetivos originales de Flow Matching y visión-lenguaje.

El entrenamiento incorpora un remuestreo estático sensible a dificultad y etapa, que aumenta la exposición a ejemplos difíciles y a etapas de manipulación importantes manteniendo las 16 tareas. La exportación de despliegue elimina físicamente la rama de percepción adicional, por lo que en inferencia no hay percepción extra: se conservan el VLM afinado, los parámetros originales de la cabeza de acción y las rutas de entrada de historial, muñeca actual y sub-tarea. El checkpoint incluye configuración, tokenizer, processor, plantilla de chat y estadísticas de normalización de acciones, con `use_perception_attention=false` y `variable_history=false`. No se incluye estado del optimizador. El manifiesto `export_manifest.json` registra la identidad de origen, los tensores eliminados y los hashes de los shards.

## Capacidades

- Generación de acciones robóticas de manipulación en chunks de 30 pasos mediante Flow Matching.
- Procesamiento multimodal: historial de imágenes de vista frontal, imagen actual de muñeca e instrucción textual en inglés.
- Memoria visual a lo largo del episodio gracias a la ruta de historial de observaciones.
- Ejecución multi-tarea con un único checkpoint compartido para 16 tareas de RoboMME.
- Condicionamiento por sub-tarea y estado del robot para modular la generación de acciones.
- No soporta tool calling ni function calling: es una política de control, no un modelo de lenguaje conversacional.
- No soporta agentes de razonamiento multi-paso en el sentido de LLM; su "razonamiento" es la planificación motora implícita en la cabeza de acción.
- Capacidades multilingües limitadas al inglés en las instrucciones de tarea.

## Casos de uso

- Manipulación robótica multi-tarea en simulación: el modelo sirve como política única para 16 tareas de RoboMME (BinFill, PickXtimes, InsertPeg, PatternLock, etc.), lo que simplifica el despliegue al no requerir un checkpoint por tarea.
- Recogida y colocación con memoria visual: tareas como VideoRepick o VideoPlaceOrder se benefician de la ruta de historial de observaciones, que permite recordar la posición de objetos vistos previamente en la escena.
- Inserción de precisión: InsertPeg, con un 53,333% de éxito medio, es la tarea más difícil; el modelo es adecuado para estudiar estrategias de mejora en tareas de alta precisión mediante ajuste fino adicional o currículos.
- Investigación en atención visual para VLA: al comparar la exportación sin rama de percepción con el modelo base, se puede analizar cuánto del rendimiento depende de la atención visual en tiempo de entrenamiento.
- Evaluación comparativa de políticas robóticas: sirve como referencia con tasa de éxito documentada por tarea y por semilla para comparar nuevas políticas sobre RoboMME.
- Enmascarado y desenmascarado de vídeo/botones: tareas como VideoUnmask, ButtonUnmask y sus variantes Swap alcanzan entre el 91,333% y el 100%, lo que lo hace útil para prototipos de interacción con objetos en escena.
- Seguimiento de rutas y trazados: RouteStick (98%) y PatternLock (99,333%) demuestran utilidad en tareas de trazado continuo que requieren secuencias de acción coordinadas.

## Benchmarks y rendimiento

Evaluación sobre el test estándar de RoboMME: 16 tareas, 50 episodios por tarea, un checkpoint compartido. Las semillas del modelo alteran la aleatoriedad de la política; las semillas de episodio del benchmark permanecen fijas.

| Semilla del modelo | Episodios exitosos | Tasa de éxito |
|---|---:|---:|
| 104 | 714/800 | 89,250% |
| 0 | 713/800 | 89,125% |
| 1 | 713/800 | 89,125% |
| Media | 2140/2400 | 89,167% |

| Tarea | Semilla 104 | Semilla 0 | Semilla 1 | Éxito medio |
|---|---:|---:|---:|---:|
| BinFill | 39/50 | 37/50 | 40/50 | 77,333% |
| PickXtimes | 50/50 | 50/50 | 50/50 | 100,000% |
| SwingXtimes | 50/50 | 48/50 | 49/50 | 98,000% |
| StopCube | 45/50 | 45/50 | 46/50 | 90,667% |
| VideoUnmask | 50/50 | 50/50 | 50/50 | 100,000% |
| ButtonUnmask | 48/50 | 49/50 | 48/50 | 96,667% |
| VideoUnmaskSwap | 45/50 | 46/50 | 46/50 | 91,333% |
| ButtonUnmaskSwap | 45/50 | 46/50 | 46/50 | 91,333% |
| PickHighlight | 46/50 | 47/50 | 45/50 | 92,000% |
| VideoRepick | 35/50 | 36/50 | 33/50 | 69,333% |
| VideoPlaceButton | 42/50 | 42/50 | 42/50 | 84,000% |
| VideoPlaceOrder | 45/50 | 45/50 | 44/50 | 89,333% |
| MoveCube | 48/50 | 47/50 | 49/50 | 96,000% |
| InsertPeg | 27/50 | 26/50 | 27/50 | 53,333% |
| PatternLock | 50/50 | 50/50 | 49/50 | 99,333% |
| RouteStick | 49/50 | 49/50 | 49/50 | 98,000% |
| Total | 714/800 | 713/800 | 713/800 | 89,167% |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- El repositorio ocupa 12,7 GB en safetensors; en FP16 la inferencia requiere al menos unos 13 GB de VRAM solo para pesos, más memoria para activaciones y el simulador.
- El comando de evaluación documentado usa 4 GPUs (`GPUS=4,5,6,7 NUM_GPUS=4`), lo que sugiere que el despliegue de referencia se ejecuta en multi-GPU.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría en una RTX 4090 (24 GB) para pesos en FP16, aunque el simulador RoboMME y el procesamiento de imágenes añaden consumo.
- Cabe en GPU de consumo como RTX 4090 o RTX 3090 en FP16 si se dispone de memoria suficiente para el simulador; no se documentan requisitos exactos.
- Opciones de despliegue: el modelo no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que es una política robótica personalizada. Requiere el código de política de SimpleMemVLA (commit `9fce41c1da0ac36b940509e3c9c84e5a4b8cd16e`) y las dependencias del simulador RoboMME.
- Latencia y throughput: no disponibles. Cada chunk de acción requiere diez actualizaciones de Flow Matching para generar 30 pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. El modelo base directo es `yinchenghust/simplememvla_robomme`, sobre el que se construye esta variante, pero no se han publicado sus resultados en la información disponible para establecer una comparación numérica.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZoeInside-MemVLA | 6.344 M (5.708 M únicos) | no disponible | MIT | Hugging Face |
| simplememvla_robomme (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat ni de propósito general: es un checkpoint de política robótica que requiere código y simulador específicos para funcionar.
- El rendimiento está evaluado únicamente en simulación (RoboMME); no hay evidencia de transferencia a robots físicos.
- Alta variabilidad por tarea: InsertPeg (53,333%) y VideoRepick (69,333%) están muy por debajo de la media, lo que indica fragilidad en tareas de precisión y memoria.
- Las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- La rama de percepción adicional se eliminó en la exportación; los resultados históricos se obtuvieron con un runner de evaluación archivado y el comando documentado no reproduce exactamente todas las semillas históricas.
- Riesgo de sobreajuste al benchmark RoboMME: el remuestreo estático se diseñó sobre las 16 tareas del benchmark, lo que puede limitar la generalización a escenas no vistas.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en simulación, puede heredar sesgos de las distribuciones de las tareas de RoboMME.
- Licencia MIT: permite uso comercial, pero se deben conservar los avisos de atribución y las licencias de terceros recogidas en `THIRD_PARTY_NOTICES.md`.
- No se incluye estado del optimizador, por lo que no es reanudable para entrenamiento sin partir de los pesos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuesun06/ZoeInside-MemVLA
- Modelo base: https://huggingface.co/yinchenghust/simplememvla_robomme
- Repositorio SimpleMemVLA: https://github.com/OpenBMB/SimpleMemVLA
- Commit de inferencia compatible: `9fce41c1da0ac36b940509e3c9c84e5a4b8cd16e` en el repositorio SimpleMemVLA
- Benchmark RoboMME: no disponible en la información proporcionada
- Simulador ManiSkill: no disponible en la información proporcionada
