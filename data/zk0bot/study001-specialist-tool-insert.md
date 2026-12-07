# zk0bot/study001-specialist-tool-insert

## Resumen

`zk0bot/study001-specialist-tool-insert` es un checkpoint de investigación publicado por el usuario zk0bot, no un modelo de lenguaje. Se trata de un ajuste fino completo (full fine-tune) de tarea única sobre la base `lerobot/smolvla_base`, un modelo de visión-lenguaje-acción (VLA) de la familia SmolVLA orientado a robótica manipulativa. El modelo resuelve una única tarea de manipulación robótica denominada `tool_insert` dentro del conjunto de evaluación ArmnetBench, entrenado con 50 demostraciones durante 3.000 pasos.

El propio autor advierte en la model card que este repositorio es una copia de seguridad de un artefacto de estudio y que **no** es el modelo zk0 publicado oficialmente, que reside en `ivelin/zk0-smolvla-fl` y no se ve afectado por este repositorio. Por tanto, su interés es fundamentalmente reproducibilidad e investigación: sirve como referencia de techo de rendimiento (reference ceiling) para una tarea concreta, no como componente listo para producción.

El checkpoint tiene 450.046.176 parámetros (unos 450 millones) en formato safetensors y un tamaño de repositorio de aproximadamente 0,9 GB, coherente con pesos en precisión de 32 bits. La librería declarada es LeRobot y la licencia Apache 2.0. No se declaran idiomas, pipeline ni datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |
| Libreria | LeRobot |
| Tarea | `tool_insert` (ArmnetBench) |
| Entrenamiento | full fine-tune, 3.000 pasos, 50 demos |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un modelo de la familia SmolVLA integrado en el ecosistema LeRobot para control robótico a partir de entradas visuales y de lenguaje. La información disponible no detalla la composición interna de la arquitectura (codificador visual, backbone de lenguaje, cabecera de acciones), por lo que no se puede confirmar el número de capas, la dimensionalidad de las representaciones ni el mecanismo de generación de acciones.

El entrenamiento consistió en un ajuste fino completo de todos los parámetros sobre una única tarea, `tool_insert`, con 50 demostraciones y 3.000 pasos de optimización. No se indica en la información proporcionada si hubo RLHF, DPO, aumento de datos ni ninguna innovación técnica adicional. El checkpoint se conserva como copia de seguridad remota bajo la política del autor de evitar puntos únicos de fallo, con hash SHA-256 documentado (`3a148d80f488a31701e632b4abf88e1d739564f198eeaa89d02b0d727a171cb0`) para verificación de integridad.

## Capacidades

- Ejecución de una tarea robótica concreta de inserción de herramienta (`tool_insert`) en el entorno ArmnetBench.
- Control visuomotor a partir de observaciones visuales y, presumiblemente, instrucciones en lenguaje, dado el carácter VLA de la base SmolVLA.
- Ajuste fino especializado de tarea única: el modelo está optimizado exclusivamente para el escenario de entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generación de texto libre, matemáticas ni visión general.
- Capacidades multilingües: no disponibles.
- No se declara modo de razonamiento (thinking), audio ni otras capacidades especiales.

## Casos de uso

- Referencia de techo para investigación: sirve como cota superior de rendimiento en la tarea `tool_insert` frente a variantes con menos datos o menos pasos, permitiendo medir la brecha de especialización.
- Reproducción de experimentos: el hash SHA-256 y el tamaño exacto del checkpoint permiten verificar que los resultados de un estudio se reproducen sobre pesos idénticos.
- Evaluación comparativa de políticas VLA: al ser un full fine-tune de tarea única, se puede comparar contra el modelo base `lerobot/smolvla_base` o contra el modelo oficial `ivelin/zk0-smolvla-fl` para cuantificar la ganancia de especialización.
- Estudio de sobreajuste y transferencia: con solo 50 demos y 3.000 pasos, es un caso útil para analizar cuánto generaliza un especialista frente a un modelo multi-tarea.
- Integración en pipelines de LeRobot: al usar la librería LeRobot, puede cargarse en los mismos flujos de entrenamiento y evaluación que el resto de políticas del ecosistema.
- Docencia y divulgación: ejemplo didáctico de cómo se estructura un checkpoint de política robótica y qué metadatos de trazabilidad conviene conservar.
- No se recomienda su uso como política desplegada en un robot real fuera del entorno de estudio, dado que el autor lo declara explícitamente como artefacto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones numéricas con otras políticas en ArmnetBench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 millones de parámetros en fp32, los pesos ocupan aproximadamente 1,8 GB; en fp16 unos 0,9 GB, lo que sugiere que cabría en GPUs de consumo con suficiente memoria para el codificador visual y los buffers de inferencia.
- GPU recomendadas: no disponibles. Por tamaño, una RTX 4090 o RTX 3090 deberían ser suficientes para inferencia en fp16; para entrenamiento o evaluación por lotes se recomendarían A100 o H100, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, en función de la resolución de imagen y del tamaño de lote, aunque no se aportan cifras oficiales.
- Opciones de despliegue: la librería declarada es LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-tool-insert` | 450 M | no disponible | `tool_insert` (especialista) | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | no disponible | no disponible | VLA base multi-tarea | no disponible en esta ficha | Hugging Face |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | Modelo zk0 oficial | no disponible en esta ficha | Hugging Face |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal documentada es que este checkpoint es un especialista de tarea única entrenado con 50 demos, mientras que `smolvla_base` es la base generalista y `ivelin/zk0-smolvla-fl` es el modelo oficial del proyecto.

## Limitaciones y advertencias

- El autor declara explícitamente que este repositorio es un artefacto de estudio y una copia de seguridad, no el modelo zk0 publicado; no debe confundirse con él.
- Especialista de tarea única: no se espera que generalice a otras tareas de manipulación distintas de `tool_insert`.
- Entrenado con solo 50 demostraciones y 3.000 pasos, lo que aumenta el riesgo de sobreajuste al entorno y a las condiciones de recogida de datos.
- No hay información sobre sesgos, robustez ante cambios de iluminación, texturas u objetos, ni sobre alucinación en el sentido de generar acciones inválidas.
- No se documentan limitaciones de contexto ni de idioma porque no se declaran idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación de seguridad y de rendimiento fuera del entorno de estudio desaconseja su despliegue en producción.
- La ruta local de origen en la model card incluye un nombre de usuario ofuscado (`<spark-user>`), lo que refleja que es un artefacto interno de un flujo de trabajo personal.
- No se proporcionan datos de benchmarks, latencia ni requisitos de hardware verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zk0bot/study001-specialist-tool-insert
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo oficial del proyecto: https://huggingface.co/ivelin/zk0-smolvla-fl
