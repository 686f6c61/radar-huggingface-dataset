# zk0bot/study001-specialist-eye-drops

## Resumen

`zk0bot/study001-specialist-eye-drops` es una política robótica especialista de una sola tarea, construida mediante ajuste fino completo (full fine-tune) del modelo base `lerobot/smolvla_base` (SmolVLA). La tarea concreta es `eye_drops_to_basket`, es decir, mover un frasco de colirio hasta su objetivo, entrenada con 50 demostraciones humanas del conjunto ArmnetBench durante 3.000 pasos. El modelo lo publica el usuario zk0bot como artefacto del denominado Study 001 (noviembre de 2026).

El modelo no es un modelo de lenguaje ni un asistente conversacional: es una política visuomotora que recibe observaciones (imágenes y estado del robot) y emite acciones de control. Su relevancia es metodológica más que de producto: dentro del estudio actúa como "techo de referencia" (reference ceiling) de los especialistas de una sola tarea, contra el que se miden las variantes multitarea y federadas del mismo estudio (`study001-centralized-cexp` y `study001-fl-round30`).

Se trata de un checkpoint de respaldo (checkpoint backup) publicado para garantizar que ningún checkpoint significativo exista en un único lugar. El modelo enviado a producción del proyecto es otro (`ivelin/zk0-smolvla-fl`), que este repositorio no modifica. El repositorio ocupa 0,9 GB y contiene 450.046.176 parámetros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visuomotora VLA, vision-language-action) sobre `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las instrucciones de tarea son de una sola tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, la implementación SmolVLA de la librería LeRobot: una política vision-language-action que combina un codificador visual, un componente lingüístico para la instrucción de tarea y un cabezal de acciones, empaquetada con tokenizador y procesadores propios de LeRobot. El repositorio incluye `model.safetensors`, `config.json`, `train_config.json`, el directorio `tokenizer/` y los ficheros de procesador de la política.

El entrenamiento consistió en un ajuste fino completo durante 3.000 pasos sobre las 50 demostraciones humanas de la tarea `eye_drops_to_basket` del conjunto ArmnetBench. No se documentan en la información disponible el número de tokens, la composición del dataset más allá de esas 50 demostraciones, ni si hubo etapas de RLHF o DPO (no aplicables de forma estándar a políticas de control). El checkpoint se generó en una DGX Spark y se respaldó el 2026-11-22; el hash sha256 del fichero de pesos previo a la subida es `9bce0d3f55bc54747c9ce9992b27c418ccdbccc02bee3cca31600cd0622cbfff`. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Ejecución de una única tarea robótica: llevar un frasco de colirio a su objetivo (`eye_drops_to_basket`).
- Política visuomotora: consume observaciones visuales y estado del robot y produce acciones de control.
- Ajuste fino completo sobre un modelo base VLA, no un adaptador ni un modelo congelado.
- Integración con el ecosistema LeRobot (tokenizador y procesadores incluidos en el repositorio).
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta razonamiento multi-paso ni comportamiento de agente más allá del bucle de control de la tarea.
- Capacidades multilingües: no disponibles; la política está especializada en una sola tarea.
- Sin modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá de la percepción visual inherente a la política.

## Casos de uso

- Referencia de techo para evaluación: sirve para medir cuánto se degrada el rendimiento al pasar de un especialista de una tarea a variantes multitarea o federadas del mismo estudio (comparación directa con `study001-centralized-cexp` y `study001-fl-round30`).
- Reproducibilidad de experimentos: al incluir `config.json`, `train_config.json`, tokenizador y procesadores, permite reproducir el ajuste fino de 3.000 pasos sobre las 50 demostraciones de ArmnetBench.
- Punto de partida para ajuste fino en tareas de manipulación similares: un investigador puede reutilizar los pesos como inicialización para otra tarea de una sola etapa con pocas demostraciones.
- Validación de pipelines de LeRobot: útil para comprobar que un entorno de entrenamiento o de inferencia LeRobot carga correctamente una política SmolVLA completa y ejecuta el bucle de control.
- Estudio de recetas de ajuste fino: permite analizar el efecto de 3.000 pasos de full fine-tune sobre un modelo base de 450 millones de parámetros con solo 50 demostraciones.
- Archivo y auditoría de checkpoints: al ser un respaldo con hash sha256 documentado, sirve para verificar la integridad de los pesos y auditar la procedencia de los artefactos del Study 001.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 0,9 GB (906.712.552 bytes), por lo que la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, más el coste del codificador visual y de las activaciones (no cuantificado en la información disponible).
- GPU recomendadas: no se especifican en la información disponible; el checkpoint se entrenó en una DGX Spark.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más de VRAM, dado el tamaño de los pesos; no se dispone de una cifra oficial de requisitos.
- Opciones de despliegue: LeRobot (librería declarada del modelo); no se documentan soportes de vLLM, llama.cpp, Ollama o TGI, que no aplican a una política de control de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-eye-drops` | 450.046.176 | no aplica | Especialista en `eye_drops_to_basket` (50 demos, 3.000 pasos) | apache-2.0 | Hugging Face (45 descargas) |
| `lerobot/smolvla_base` | no disponible | no aplica | Modelo base VLA de LeRobot, sin especializar | no disponible | Hugging Face |
| `zk0bot/study001-centralized-cexp` | no disponible | no aplica | Variante centralizada multitarea del Study 001 | no disponible | Hugging Face |
| `zk0bot/study001-fl-round30` | no disponible | no aplica | Variante federada (ronda 30) del Study 001 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especialista de una sola tarea: no generaliza a otras tareas de manipulación sin un nuevo ajuste fino.
- No es el modelo enviado a producción del proyecto; el modelo enviado es `ivelin/zk0-smolvla-fl`. Usar este repositorio como sustituto sería un error.
- Artefacto de estudio y respaldo de checkpoint: no está pensado ni validado para despliegue en producción.
- Entrenado con solo 50 demostraciones y 3.000 pasos: riesgo elevado de sobreajuste a las condiciones concretas de recogida de datos (posiciones, iluminación, configuración del robot).
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgo hacia las condiciones de las demostraciones de ArmnetBench.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplicables como ventana de texto; la instrucción de tarea es fija.
- Licencia apache-2.0: permite uso comercial y modificación con atribución, pero la licencia del modelo base `lerobot/smolvla_base` debe verificarse por separado antes de un uso comercial.
- En producción conviene validar el comportamiento en el robot real y monitorizar fallos, dado que no se publican métricas de éxito de la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-specialist-eye-drops
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Variante centralizada del estudio: https://huggingface.co/zk0bot/study001-centralized-cexp
- Variante federada del estudio: https://huggingface.co/zk0bot/study001-fl-round30
- Modelo enviado a producción del proyecto: https://huggingface.co/ivelin/zk0-smolvla-fl
