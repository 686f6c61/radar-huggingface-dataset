# yyuanuw/PEAR-LIBERO-RL-objrel-step50

## Resumen

PEAR-LIBERO-RL-objrel-step50 es un punto de control (checkpoint) de un modelo de robótica de tipo vision-language-action (VLA) obtenido mediante aprendizaje por refuerzo online sobre el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. Lo publica el usuario yyuanuw en Hugging Face y corresponde a la etapa 2, paso 50, de un entrenamiento con RL online que incorpora una cabeza de observación de relaciones entre objetos ("object-relation observation head") en la capa 48. El checkpoint se guarda en precisión bf16 y se presenta como pareja de comparación de alcance de RL frente a PEAR-LIBERO-RL-plain-step50.

El modelo resuelve tareas de manipulación robótica en el entorno de simulación LIBERO, donde un agente debe interpretar instrucciones en lenguaje natural y producir acciones motoras a partir de observaciones visuales. Su relevancia es experimental: sirve para evaluar si una cabeza auxiliar que modela relaciones entre objetos mejora el rendimiento de la política durante el ajuste con refuerzo, en comparación con una variante sin dicha cabeza.

Los metadatos del Hub indican 27.356.728.560 parámetros totales (aproximadamente 27,36 mil millones) y un tamaño de repositorio de 55,7 GB, coherente con pesos en bf16. No se dispone de información sobre licencia, idiomas, contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de arquitectura en el Hub: qwen3_5; modelo base de tipo VLA sobre Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de 27,36 mil millones de parámetros etiquetado con la arquitectura qwen3_5 y orientado a robótica (pipeline "robotics"). El checkpoint incorpora una cabeza de observación de relaciones entre objetos situada en la capa 48, que se emplea durante el entrenamiento con RL online. No se detalla la arquitectura interna del modelo base (tipo de atención, configuración de capas, mecanismo de fusión visión-lenguaje-acción) ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de SFT, RLHF o DPO previas.

El proceso de entrenamiento documentado se limita a una fase de RL online en la que este checkpoint corresponde a la etapa 2, paso 50. Se trata de un experimento controlado de alcance de RL: la variante con cabeza de relaciones entre objetos (objrel) se compara con una variante sin ella (plain). No se especifica el algoritmo de RL, la función de recompensa ni el entorno exacto de LIBERO utilizado.

## Capacidades

- Control robótico en el entorno de simulación LIBERO: interpretación de instrucciones en lenguaje natural y generación de acciones para tareas de manipulación.
- Observación estructurada de relaciones entre objetos mediante la cabeza auxiliar de la capa 48, orientada a mejorar la comprensión de la escena.
- Ajuste mediante RL online, lo que sugiere capacidad de mejora de la política a partir de recompensas del entorno.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, tool calling, agentes multi-paso, multilingüismo ni modalidades de audio.
- No se documenta ningún modo de razonamiento especial (etiquetas think) ni capacidades de visión fuera del uso propio de un modelo VLA.

## Casos de uso

- Evaluación comparativa de algoritmos de RL en robótica: el checkpoint sirve como punto de medida en la etapa 2, paso 50, para comparar el efecto de la cabeza de relaciones entre objetos frente a la variante plain en tareas de LIBERO.
- Investigación en representaciones de escena: permite analizar si la supervisión explícita de relaciones entre objetos en la capa 48 mejora la generalización de la política a configuraciones de objetos no vistas.
- Reproducción de experimentos de RL online: al publicarse el checkpoint intermedio, otros grupos pueden reanudar o auditar el entrenamiento en el mismo paso.
- Desarrollo de políticas de manipulación para tareas de pick-and-place en simulación: el modelo puede emplearse como política inicial en entornos LIBERO con objetos múltiples.
- Análisis de ablaciones en arquitecturas VLA: comparar el rendimiento de las dos variantes (objrel y plain) en el mismo paso de entrenamiento para aislar el efecto de la cabeza auxiliar.
- Punto de partida para ajuste posterior: al ser un checkpoint intermedio en bf16, puede servir como inicialización para continuar el RL o para fine-tuning en tareas robóticas relacionadas.
- Estudio de la estabilidad del entrenamiento con RL: el paso 50 de la etapa 2 permite inspeccionar la evolución de la política y detectar colapso o deriva antes de etapas más largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros a 2 bytes), más memoria para activaciones y el entorno de simulación; en la práctica se requiere una GPU con 80 GB o repartir el modelo entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16 sin cuantización.
- Cuantización: no se documentan tipos de cuantización soportados; una cuantización a 8 bits reduciría los pesos a unos 27 GB y a 4 bits a unos 14 GB, pero no hay confirmación de que el pipeline robótico funcione con pesos cuantizados.
- Opciones de despliegue: no disponibles en la información proporcionada; al tratarse de un modelo VLA con pipeline "robotics", el despliegue típico requeriría el código de inferencia del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only en lugar de servidores de texto genéricos como vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-RL-objrel-step50 | 27,36 mil millones | No disponible | No disponible | No disponible | Hugging Face (yyuanuw) |
| PEAR-LIBERO-RL-plain-step50 | No disponible | No disponible | No disponible | No disponible | No disponible (citado en la model card como pareja de comparación) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (etapa 2, paso 50) de un entrenamiento en curso; no representa necesariamente el mejor rendimiento alcanzado por la política.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- Los idiomas soportados no están documentados; se desconoce si el modelo comprende instrucciones en castellano u otros idiomas distintos del inglés.
- El modelo está especializado en el entorno LIBERO; no se ha validado su transferencia a robots físicos ni a otros simuladores.
- No hay benchmarks publicados, por lo que no es posible verificar su rendimiento frente a otras políticas VLA.
- El tamaño de 27,36 mil millones de parámetros implica requisitos de hardware elevados y dificulta la inferencia en tiempo real en configuraciones de consumo.
- Riesgo de alucinación en la interpretación de instrucciones y de errores de percepción en escenas con muchos objetos, aunque no hay datos publicados que lo cuantifiquen.
- Al ser un experimento de investigación con 0 descargas y 0 likes, no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RL-objrel-step50
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
