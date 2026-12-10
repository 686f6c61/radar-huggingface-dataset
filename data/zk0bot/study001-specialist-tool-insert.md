# zk0bot/study001-specialist-tool-insert

## Resumen

SmolVLA specialist tool_insert es una política robótica de tarea única derivada de SmolVLA, el modelo visión-lenguaje-acción compacto de Hugging Face. El autor, zk0bot, lo ha obtenido mediante un ajuste fino completo de `lerobot/smolvla_base` sobre una sola tarea —la inserción de una herramienta— usando 50 demostraciones humanas del conjunto ArmnetBench durante 3.000 pasos. El resultado es un checkpoint de 450.046.176 parámetros (unos 0,45 mil millones) empaquetado en formato safetensors con la librería LeRobot.

El modelo no es un producto final sino un artefacto de investigación del Study 001 (noviembre de 2026) de zk0. Dentro de ese estudio cumple el papel de "techo de referencia": representa el mejor rendimiento alcanzable cuando el modelo solo tiene que aprender una tarea, y sirve como vara de medir frente a las variantes multitarea y federadas del mismo estudio (`study001-centralized-cexp` y `study001-fl-round30`). El modelo realmente distribuido por zk0 es `ivelin/zk0-smolvla-fl`, que este repositorio no modifica.

Su relevancia es metodológica: permite aislar cuánto se pierde al pasar de un especialista de una tarea a un modelo compartido o entrenado de forma federada. Está publicado como copia de seguridad de checkpoint bajo licencia Apache 2.0, con el objetivo explícito de que ningún checkpoint significativo viva en un único lugar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción sobre `lerobot/smolvla_base`) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, la implementación de SmolVLA integrada en la librería LeRobot, y se ha ajustado con un fine-tune completo (no LoRA ni adaptadores) durante 3.000 pasos. El entrenamiento utiliza exclusivamente la tarea `tool_insert` de ArmnetBench con 50 demostraciones humanas, lo que convierte al modelo en un especialista puro de una sola habilidad. El repositorio incluye `config.json` y `train_config.json` con la configuración exacta de modelo y entrenamiento, además del tokenizador y los ficheros de procesador propios del empaquetado de políticas de LeRobot.

No se detalla en la información disponible la composición del dataset más allá de las 50 demostraciones, ni si hubo etapas de RLHF, DPO u otro ajuste posterior al entrenamiento supervisado. El checkpoint se generó en una DGX Spark y se respaldó en Hugging Face el 22 de noviembre de 2026; el hash SHA-256 del fichero de pesos previo a la subida es `3a148d80f488a31701e632b4abf88e1d739564f198eeaa89d02b0d727a171cb0`.

## Capacidades

- Control robótico de tarea única: ejecuta la inserción de una herramienta a partir de observaciones visuales y del estado del robot.
- Política visión-lenguaje-acción: procesa entrada visual y consignas en lenguaje para producir acciones motoras, heredando la interfaz de SmolVLA.
- Aprendizaje por imitación: entrenado sobre demostraciones humanas, no sobre recompensas explícitas.
- Uso como referencia de especialista: sirve para medir la brecha de rendimiento frente a modelos multitarea y federados del mismo estudio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto libre ni procesamiento multilingüe; es un modelo de política robótica, no un LLM conversacional.

## Casos de uso

- Benchmark de especialista: usar este checkpoint como techo de referencia al evaluar variantes multitarea o federadas en la tarea `tool_insert`, comparando tasas de éxito en el mismo entorno de evaluación.
- Reproducción de experimentos: cargar el checkpoint con LeRobot y el `train_config.json` incluido para replicar el resultado del Study 001 en una DGX Spark o hardware equivalente.
- Estudio de la brecha especialista-generalista: cuantificar cuánta capacidad de la tarea se pierde al entrenar un modelo compartido frente a este fine-tune dedicado de 3.000 pasos.
- Validación de pipelines de entrenamiento: servir como caso de prueba de la cadena de fine-tune completo de SmolVLA con 50 demostraciones, útil para depurar recetas de entrenamiento propias.
- Demostración de inserción de herramientas en laboratorio: emplear la política como base para experimentos de manipulación precisa en entornos controlados con el mismo tipo de robot y utillaje.
- Auditoría de artefactos de investigación: verificar la integridad del checkpoint mediante el hash SHA-256 publicado y estudiar el empaquetado de políticas de LeRobot (`tokenizer/`, procesadores, configuraciones).
- Punto de partida para ajustes posteriores: iniciar un nuevo fine-tune desde este especialista en lugar de desde `smolvla_base` cuando la tarea objetivo sea cercana a la inserción de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones numéricas con otras variantes del Study 001.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 906.712.552 bytes (aproximadamente 0,9 GB), por lo que la inferencia en precisión original requiere del orden de 1-2 GB de memoria, más el coste del codificador visual y del procesador.
- GPU recomendadas: no se especifican en la información disponible; el entrenamiento se realizó en una DGX Spark.
- GPU de consumo: por tamaño, el modelo debería caber en GPUs de consumo con 8 GB o más de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: la librería declarada es LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zk0bot/study001-specialist-tool-insert | 450.046.176 | no disponible | Especialista en `tool_insert` (ArmnetBench) | Apache 2.0 | Hugging Face (66 descargas) |
| zk0bot/study001-centralized-cexp | no disponible | no disponible | Multitarea centralizada del Study 001 | no disponible | Hugging Face |
| zk0bot/study001-fl-round30 | no disponible | no disponible | Entrenamiento federado, ronda 30 | no disponible | Hugging Face |
| ivelin/zk0-smolvla-fl | no disponible | no disponible | Modelo distribuido de zk0 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de estudio y una copia de seguridad de checkpoint, no el modelo distribuido de zk0; no debe presentarse como producto final.
- Especialista de una sola tarea: no generaliza a otras habilidades robóticas fuera de `tool_insert`.
- Entrenado con solo 50 demostraciones y 3.000 pasos, lo que limita la diversidad de condiciones cubiertas y aumenta el riesgo de sobreajuste al entorno de recogida de datos.
- No hay información publicada sobre sesgos, tasas de fallo ni robustez ante cambios de iluminación, posición de la herramienta u objetos.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No se especifican requisitos de seguridad física para su despliegue en robots reales; cualquier uso en un entorno físico requiere protocolos de parada de emergencia y supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-specialist-tool-insert
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Variante centralizada del estudio: https://huggingface.co/zk0bot/study001-centralized-cexp
- Variante federada del estudio: https://huggingface.co/zk0bot/study001-fl-round30
- Modelo distribuido de zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
