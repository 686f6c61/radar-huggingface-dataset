# xlrrrr/alfworld-policy-training-states

## Resumen

`xlrrrr/alfworld-policy-training-states` es un repositorio de estados de entrenamiento (checkpoints) en PyTorch FSDP generados a partir de experimentos de ablación sobre ALFWorld, un entorno de tareas textuales de mundo abierto para agentes. El autor es `xlrrrr` y el repositorio se publicó en Hugging Face el 31 de diciembre de 2026. No es un modelo listo para inferencia, sino un artefacto de investigación: contiene estados de entrenamiento particionados por rango (sharded) correspondientes a distintas condiciones experimentales (conjunta, solo parámetros, solo habilidades, solo código y control), lo que permite analizar la dinámica de entrenamiento con refuerzo por aprendizaje.

La relevancia del artefacto es metodológica: sirve para reproducir y examinar por qué y cómo aprende una política en ALFWorld según qué componente se entrena (parámetros, habilidades o código). Los checkpoints principales están en el paso 64; los directorios `diagnostics` y `restored_state` contienen instantáneas intermedias que pueden estar incompletas, y los ficheros EMA guardan el estado de media móvil. El repositorio no declara licencia, idiomas ni especificaciones de modelo, por lo que todos esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (estados de entrenamiento de una política para ALFWorld; no se documenta la arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | estados de entrenamiento originales de PyTorch FSDP (sharded); no se indica exportación a safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio almacena estados de entrenamiento en formato nativo de PyTorch FSDP (Fully Sharded Data Parallel), por lo que cada checkpoint está particionado entre rangos y requiere el mismo *world size* para su carga. Los experimentos cubren cinco condiciones de ablación: entrenamiento conjunto, solo parámetros, solo habilidades (*skill-only*), solo código (*code-only*) y una condición de control. Los checkpoints principales corresponden al paso 64; además existen instantáneas intermedias en `diagnostics` y `restored_state`, marcadas como posiblemente incompletas, y versiones EMA con la media móvil de los pesos.

No se documenta en la información disponible el algoritmo de optimización, el volumen de datos, la composición del conjunto de entrenamiento, ni si se aplicaron técnicas como RLHF o DPO. Tampoco se especifica la arquitectura del modelo al que pertenecen estos estados. El autor menciona compatibilidad con versiones concretas de PyTorch y de `verl` (framework de aprendizaje por refuerzo), lo que sugiere que los experimentos se ejecutaron con `verl` sobre ALFWorld, pero no se detallan hiperparámetros ni recompensas.

## Capacidades

- Almacenamiento de estados de entrenamiento para ablaciones sobre ALFWorld (conjunta, solo parámetros, solo habilidades, solo código y control).
- Checkpoints principales en el paso 64, con instantáneas intermedias en `diagnostics` y `restored_state`.
- Estados EMA con media móvil de los pesos.
- Posibilidad de reanudar o inspeccionar entrenamientos con FSDP si se dispone del mismo *world size* y versiones compatibles de PyTorch y `verl`.
- Listado de duplicados exactos en `aliases.json`, si el fichero está presente.
- No es un modelo de inferencia: no se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documentan capacidades multilingües.

## Casos de uso

- Análisis de dinámica de entrenamiento: cargar los checkpoints FSDP del paso 64 y de las instantáneas intermedias para trazar cómo evolucionan los pesos y las métricas en cada condición de ablación (conjunta frente a solo parámetros, habilidades o código).
- Reproducción de experimentos de RL sobre ALFWorld: reconstruir el entorno con `verl` y continuar el entrenamiento desde los estados guardados, siempre que se replique el *world size* original.
- Estudio comparativo de estrategias de adaptación: comparar los estados de `skill-only` y `code-only` frente a `parameter-only` para evaluar qué estrategia induce mejor política en tareas de mundo abierto.
- Validación de metodología de checkpoints distribuidos: usar los estados EMA y las instantáneas de `diagnostics` para auditar cómo afecta la media móvil a la estabilidad del entrenamiento.
- Depuración de pipelines FSDP: emplear los estados como entrada controlada para probar scripts de carga, restauración y verificación de rangos en entornos PyTorch.
- Auditoría de artefactos de investigación: inspeccionar `aliases.json` y las rutas (que codifican checkpoint y rango) para deduplicar y verificar la integridad de un conjunto de estados distribuidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene un modelo destinado a inferencia.
- GPU recomendadas: no disponibles; al tratarse de estados FSDP, el requisito depende del tamaño del modelo subyacente y del *world size* original, que no se documentan.
- Compatibilidad con consumer GPU: no disponible; no se especifica el número de parámetros ni el tamaño por rango.
- Opciones de despliegue: carga mediante PyTorch con FSDP y versiones compatibles de PyTorch y `verl`; no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos cuantizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada: este repositorio es un conjunto de estados de entrenamiento sobre ALFWorld y no un modelo publicable. En la categoría de entornos de agentes textuales existe ALFWorld como entorno de referencia, pero aquí no se aportan datos de la política ni de sus métricas, por lo que no es posible establecer una comparativa cuantitativa.

| Repositorio | Tipo | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|
| xlrrrr/alfworld-policy-training-states | Estados FSDP de entrenamiento ALFWorld | no disponible | no disponibles | 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta el dataset ni el proceso de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual, pero los estados intermedios de `diagnostics` y `restored_state` pueden estar incompletos, según advierte el autor.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: el repositorio no declara licencia, por lo que no se puede asumir uso comercial ni redistribución sin contacto con el autor.
- Requisito estricto de compatibilidad: hay que usar el mismo *world size* y versiones compatibles de PyTorch y `verl`; de lo contrario, la carga de los estados FSDP fallará o producirá reconstrucciones incorrectas.
- Riesgo de seguridad en la carga: el autor recomienda inspeccionar solo ficheros de confianza y emplear carga restringida, ya que los checkpoints de PyTorch pueden ejecutar código al deserializarse.
- Ausencia de metadatos: no se indica arquitectura, número de parámetros, contexto ni tokens de entrenamiento, lo que impide estimar costes de cómputo o memoria.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/xlrrrr/alfworld-policy-training-states
