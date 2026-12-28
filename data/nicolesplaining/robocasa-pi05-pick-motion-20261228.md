# nicolesplaining/robocasa-pi05-pick-motion-20261228

## Resumen

`nicolesplaining/robocasa-pi05-pick-motion-20261228` es un checkpoint de robótica de tipo *policy* (política de control visuomotor) publicado por el usuario `nicolesplaining` el 28 de diciembre de 2026. Se trata de un ajuste fino del checkpoint base `robocasa/robocasa365_checkpoints`, orientado a la simulación de tareas de manipulación en el entorno RoboCasa365, concretamente a una tarea de «pick-motion» (recogida y movimiento de objetos) dentro del pipeline `openpi` (Open Physical Intelligence).

El modelo usa la librería `openpi` y el formato de pesos asociado a los modelos pi0/pi0.5 de Physical Intelligence, que en su versión pi0.5 combinan un modelo de lenguaje-visión (VLM) con un experto de flujo (*flow-matching action expert*) para generar trayectorias de acción continuas en robots. El identificador del repositorio sugiere una arquitectura pi0.5 con 3.000 millones de parámetros totales, aunque la model card no detalla especificaciones técnicas.

Su relevancia en la fecha de publicación es acotada: el repositorio registra 0 descargas y 0 *likes*, el acceso está restringido (gated) y la información pública es mínima. Resulta útil como referencia de cómo se estructuran los ajustes finos de políticas robóticas sobre RoboCasa365 en el ecosistema openpi, pero no hay evidencia publicada de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de librería: `openpi`; presumiblemente VLM + experto de flujo de acciones, no confirmado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no se declaran idiomas) |
| Licencia | gemma (tag `license:other`, licencia indicada como Gemma) |
| Formato de pesos | no disponible (repositorio de 12,4 GB; formato concreto no especificado) |

Otros metadatos del repositorio: pipeline `robotics`, modelo base `robocasa/robocasa365_checkpoints` (tipo `finetune`), acceso restringido (gated), tamaño del repo 12,4 GB, creado el 2026-12-28T06:42:20Z y actualizado el 2026-12-28T06:46:28Z.

## Arquitectura y entrenamiento

No hay información pública en la model card sobre la arquitectura interna del modelo. Por las etiquetas del repositorio (`openpi`, `robotics`, `simulation`) y el modelo base (`robocasa/robocasa365_checkpoints`), se infiere que se trata de un ajuste fino de una política visuomotora entrenada para robótica en simulación, consistente con el ecosistema OpenPI. La arquitectura concreta (transformer, VLM con experto de flujo, etc.) no está confirmada.

Tampoco se documentan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni uso de RLHF/DPO (conceptos que en políticas de acción robótica no aplican del mismo modo que en modelos de lenguaje). No se describe ninguna innovación técnica (decodificación especulativa, atención lineal, etc.). El nombre del repositorio sugiere que el ajuste se ha realizado sobre la tarea «pick-motion» del benchmark RoboCasa365, pero este extremo no se detalla en la información disponible.

## Capacidades

- Generación de acciones de control robótico en simulación (tarea de manipulación «pick-motion» según el nombre del repositorio).
- Compatibilidad con el pipeline `openpi` de Physical Intelligence.
- Ajuste fino sobre `robocasa/robocasa365_checkpoints` para el entorno RoboCasa365.
- No se documenta soporte de tool calling, function calling ni capacidad de agentes.
- No se documentan capacidades multilingües ni de visión/audio más allá de la percepción visuomotora implícita en políticas robóticas.

## Casos de uso

- **Evaluación de políticas en RoboCasa365**: el checkpoint puede cargarse con la librería `openpi` y evaluarse en el benchmark RoboCasa365 para medir la tasa de éxito en la tarea «pick-motion». La disponibilidad del modelo base y la compatibilidad de librería lo hacen adecuado para reproducir experimentos dentro de esa suite.
- **Investigación en manipulación robótica simulada**: sirve como punto de partida para comparar estrategias de ajuste fino sobre políticas base en tareas de recogida y movimiento de objetos.
- **Ajuste fino posterior (*fine-tuning*)**: al ser un `finetune` sobre `robocasa365_checkpoints`, puede servir de inicialización para variantes de la misma tarea o tareas relacionadas en RoboCasa.
- **Reproducción de experimentos de la comunidad openpi**: el formato de librería `openpi` facilita integrarlo en pipelines existentes de evaluación de políticas visuomotoras.
- **Generación de datos sintéticos de trayectorias**: en simulación, las políticas ajustadas pueden generar demostraciones para tareas de manipulación.
- **Pruebas de transferencia sim-a-real (Sim2Real)**: como base para estudios de transferencia, aunque no hay evidencia publicada de que el modelo funcione en robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que sugiere pesos en precisión alta (posiblemente BF16/FP32), pero no se especifica cuánta VRAM requiere en ejecución.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `openpi`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (y probablemente no son aplicables a modelos de política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nicolesplaining/robocasa-pi05-pick-motion-20261228` (este) | no disponible | no disponible | no publicado | gemma | gated |
| `robocasa/robocasa365_checkpoints` (base) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |
| Otros checkpoints pi0/pi0.5 (familia OpenPI) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para una comparativa cuantitativa; la tabla recoge únicamente los metadatos disponibles.

## Limitaciones y advertencias

- **Acceso restringido (gated)**: requiere aceptar las condiciones en Hugging Face antes de poder descargar el modelo.
- **Licencia Gemma**: la licencia del modelo base es Gemma (`license:other` / `gemma`), lo que implica condiciones de uso específicas (política de uso prohibido, atribución, etc.). No se ha detallado el texto de la licencia en la model card, por lo que debe revisarse antes de uso comercial.
- **Información escasa**: no hay documentación de arquitectura, entrenamiento, datos de entrenamiento ni benchmarks; cualquier uso en producción debería ir precedido de la propia evaluación.
- **Ausencia de evidencia de rendimiento**: 0 descargas y 0 likes en el momento de la consulta; sin resultados de benchmarks publicados.
- **Ámbito acotado**: orientado a una tarea concreta («pick-motion») en simulación; no se ha validado en entornos reales.
- **Sesgos y alucinaciones**: no aplican en el sentido de modelos de lenguaje, pero no hay información sobre sesgos o fallos de la política.
- **Idiomas**: no se declaran idiomas soportados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/nicolesplaining/robocasa-pi05-pick-motion-20261228
- Modelo base: https://huggingface.co/robocasa/robocasa365_checkpoints
- Librería openpi (referencia de Physical Intelligence): no se ha proporcionado URL en la búsqueda web.
