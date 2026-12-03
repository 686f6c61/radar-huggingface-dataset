# Unidroid/pi05-franka-tabletop-v1-1-5cablocz

## Resumen

Este repositorio contiene un checkpoint de robótica etiquetado como `pi0.5`, publicado por el usuario Unidroid bajo el identificador `pi05-franka-tabletop-v1-1-5cablocz`. El nombre sugiere un modelo derivado de la familia pi0.5 (política visión-lenguaje-acción de Physical Intelligence) ajustado para tareas de manipulación sobre mesa ("tabletop") con un brazo robótico Franka. El pipeline declarado en Hugging Face es `robotics`, lo que lo sitúa en la categoría de modelos de control motor entrenados sobre observaciones visuales y comandos en lenguaje natural.

La información pública disponible es mínima: cero descargas, cero likes, sin model card descriptiva, sin idiomas declarados y con licencia marcada como `other` sin detallar términos. No se especifican parámetros, arquitectura concreta, longitud de contexto ni datos de entrenamiento. Por tanto, cualquier dato técnico que se ofrezca a continuación debe interpretarse como inferencia a partir del nombre y la convención de la familia pi0.5, no como información confirmada por el autor.

La relevancia de este checkpoint es limitada a efectos prácticos: al no haber documentación ni métricas, su utilidad para terceros es incierta. Encaja en el patrón de checkpoints de investigación subidos a Hugging Face sin model card, típicos de flujos de trabajo internos de robótica donde el autor conserva la configuración fuera del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `pi0.5`, presumiblemente política visión-lenguaje-acción) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` (términos no especificados) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros). La etiqueta `pi0.5` remite a la familia de políticas de Physical Intelligence, que combina un modelo visión-lenguaje preentrenado con un cabezal de acciones para control robótico, pero el repositorio no confirma qué variante concreta se ha usado ni cómo se ha adaptado al entorno Franka tabletop.

Tampoco se documenta el procedimiento de ajuste fino, el número de demostraciones teleoperadas, la frecuencia de control ni el espacio de acciones (cartesiano, articular o delta). Sin model card ni paper asociado, no es posible verificar ninguna innovación técnica ni reproducir el entrenamiento.

## Capacidades

- Control robótico de manipulación: el nombre del repositorio indica una política entrenada para tareas de mesa con un brazo Franka, presumiblemente a partir de observaciones visuales y comandos en lenguaje natural.
- Posible seguimiento de instrucciones en lenguaje: por herencia de la familia pi0.5, aunque no está confirmado en este checkpoint.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Reproducción de experimentos de manipulación tabletop: serviría para replicar una política entrenada sobre un Franka en tareas de mesa, siempre que el autor hubiera publicado la configuración, que no es el caso.
- Punto de partida para ajuste fino adicional: un investigador podría cargar los pesos y continuar el entrenamiento con sus propias demostraciones, asumiendo que el formato de pesos sea compatible con el stack pi0.5.
- Evaluación comparativa de políticas robóticas: útil como referencia en un banco de pruebas interno, aunque la ausencia de métricas públicas limita la comparación.
- Docencia y divulgación: ejemplo de checkpoint de robótica subido a Hugging Face para ilustrar el ciclo de vida de un modelo VLA.
- Integración en un pipeline de simulación a real: solo si el autor documenta el entorno de entrenamiento, actualmente no disponible.
- Archivado de experimentos: conservar el estado de un entrenamiento concreto para trazabilidad interna del equipo Unidroid.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del modelo, que no se especifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; en la familia pi0.5 suele requerir stacks específicos de robótica (por ejemplo, entornos con ROS o controladores del brazo), pero este repositorio no lo confirma.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Unidroid/pi05-franka-tabletop-v1-1-5cablocz | no disponible | no disponible | `other` | Hugging Face, sin documentación |
| Physical Intelligence pi0 | no disponible en esta ficha | no disponible | no disponible | Repositorio de Physical Intelligence |
| OpenVLA | ~7B (referencia pública) | no disponible en esta ficha | no disponible | Hugging Face y GitHub |
| RT-2 (Google DeepMind) | no disponible | no disponible | no disponible | No público |

La comparación es orientativa: no se dispone de datos verificables de este checkpoint para contrastar parámetros, contexto ni rendimiento con las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, métricas ni condiciones de uso.
- Licencia `other` sin texto: no se puede determinar si el uso comercial está permitido; hay que contactar con el autor antes de cualquier despliegue.
- Riesgo de sobreajuste al entorno concreto de entrenamiento (Franka tabletop), lo que limita la generalización a otras configuraciones.
- Sin datos de robustez ante cambios de iluminación, oclusiones o variaciones de la mesa.
- Sin información sobre alucinaciones en el componente de lenguaje, si lo hubiera.
- Sin garantías de reproducibilidad: no se publican semillas, hiperparámetros ni versiones de dependencias.
- Checkpoint con cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-1-5cablocz
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
