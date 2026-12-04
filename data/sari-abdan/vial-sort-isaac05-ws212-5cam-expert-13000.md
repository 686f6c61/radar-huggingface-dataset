# sari-abdan/vial-sort-isaac05-ws212-5cam-expert-13000

## Resumen

`vial-sort-isaac05-ws212-5cam-expert-13000` es un checkpoint de investigación para robótica de manipulación, publicado por el usuario sari-abdan en Hugging Face. Consiste en un fine-tune del modelo base `PerceptronAI/Isaac-0.5-SO100_101` (Perceptron AI) sobre un conjunto de 212 demostraciones de una tarea concreta de clasificación de viales con un brazo robótico SO-101. El autor lo describe explícitamente como "una copia de seguridad solo de pesos" y "un checkpoint de investigación, no un producto".

El modelo no es un modelo de lenguaje: es una política de control robótico (pipeline `robotics`, librería `lerobot`) que mapea observaciones multimodales (cinco cámaras) a acciones del brazo. El artefacto principal es un "action expert" de 579.186.496 parámetros en float32, entrenado sobre el resto de tensores del modelo base, que se mantienen en bfloat16 sin modificar. El repositorio pesa 2,3 GB porque solo incluye el experto entrenado y los ficheros pequeños del checkpoint; los shards de pesos del base (143 GB) se descargan aparte.

Su relevancia es acotada: es un punto intermedio (paso 13.000 de 26.000) de un entrenamiento realizado entre el 27 y el 29 de noviembre de 2026, y el propio autor indica que no se ha evaluado ni offline ni sobre el brazo físico a fecha de 3 de diciembre de 2026. Sirve como referencia de receta de entrenamiento y como respaldo reproducible, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política robótica `perceptron_isaac` (action expert sobre el modelo base Isaac 0.5); detalles internos de la arquitectura no disponibles |
| Parametros totales | 579.186.496 en el action expert (float32); el resto de tensores provienen del base sin cambios |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de modelos de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos del experto en float32, base en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`expert.safetensors`), más `pretrained_model/` con configs, procesadores, estadísticas e índice de shards |

## Arquitectura y entrenamiento

El modelo es un fine-tune "expert-only" del checkpoint Isaac 0.5 de Perceptron AI adaptado al brazo SO-101 con cinco cámaras. El entrenamiento partió de `~/isaac/ckpt/Isaac-0.5-SO100_101_5cam/recorded_policy` y solo se actualizó el action expert; todos los demás tensores son el base público convertido a bfloat16 y sin modificar. El autor verificó, antes de subir, que base más exportación coincide con el checkpoint bit a bit en los 1.616 tensores.

Los datos de entrenamiento son 212 de las 220 demostraciones del conjunto `vial-sort-ws212_isaac_5cam` (quedaron fuera los episodios 7, 34, 61, 88, 115, 142, 169 y 196). Se usó batch de 12 durante 26.000 pasos, con este checkpoint guardado en el paso 13.000 el 28 de noviembre de 2026 a las 09:02. La receta es idéntica a la del checkpoint `sari-abdan/vial-sort-isaac05-ws212-expert-21000` (2 cámaras) salvo por el conjunto de cámaras. No se documentan detalles sobre RLHF, DPO ni innovaciones de decodificación; no aplican en el contexto de una política de control.

## Capacidades

- Control robótico de manipulación para la tarea de clasificación de viales con brazo SO-101.
- Percepción multimodal con cinco cámaras como entrada de observación.
- Generación de acciones del brazo a partir del estado visual y del estado del robot (política visuomotora).
- Fine-tune específico de tarea: no es un modelo generalista, sino una política entrenada para un entorno y una tarea concretos.
- Reproducibilidad: incluye `expert_export.py` para reconstruir el checkpoint completo y `make_cam_package.py` para regenerar el paquete de cámaras.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento.

## Casos de uso

- Reproducción de experimentos: sirve para reconstruir el checkpoint completo a partir del base público y verificar la receta de entrenamiento con cinco cámaras, útil para investigadores que quieran auditar el proceso.
- Punto de partida para nuevos fine-tunes: al conservar `base_package/` y los ficheros de configuración, permite iniciar un nuevo entrenamiento (aunque no reanudar el original, al faltar `training_state/`).
- Estudio de políticas expert-only: permite analizar cómo se comporta un action expert entrenado sobre un base congelado en una tarea de manipulación concreta.
- Comparación de configuraciones de cámara: junto con el checkpoint de 2 cámaras del mismo autor, permite estudiar el efecto del número de cámaras en la política.
- Docencia y divulgación: ejemplo real de flujo de trabajo con LeRobot y SO-101, incluida la verificación bit a bit de la exportación.
- Referencia de respaldo de pesos: como backup reproducible de un checkpoint intermedio, útil para conservar el estado exacto de un entrenamiento en curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint no se ha evaluado ni offline ni sobre el brazo físico a fecha de 3 de diciembre de 2026.

## Requisitos de hardware

- El repositorio descargable ocupa 2,3 GB (action expert en float32 más ficheros pequeños).
- La reconstrucción completa del checkpoint escribe aproximadamente 68 GB según las instrucciones del autor.
- El modelo base `PerceptronAI/Isaac-0.5-SO100_101` ocupa 143 GB y debe descargarse aparte (revisión `4626bb822c5803dbb35d10de9ed37a0881dcbb5b`).
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del base (143 GB) sugiere que la inferencia completa no cabe en una GPU de consumo sin cuantización, pero no se aportan datos.
- Opciones de despliegue: LeRobot (librería declarada), con scripts propios `expert_export.py` (requiere `torch` y `safetensors`) y `make_cam_package.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vial-sort-isaac05-ws212-5cam-expert-13000 | 579.186.496 (action expert) | no aplica | Clasificación de viales, SO-101, 5 cámaras | apache-2.0 | Hugging Face |
| sari-abdan/vial-sort-isaac05-ws212-expert-21000 | no disponible | no aplica | Clasificación de viales, SO-101, 2 cámaras | no disponible | Hugging Face |
| PerceptronAI/Isaac-0.5-SO100_101 | no disponible (base de 143 GB) | no aplica | Política base para SO-100/101 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo declara explícitamente y no lo ha evaluado ni offline ni en el brazo físico.
- Es un punto intermedio (paso 13.000 de 26.000), no el checkpoint final del entrenamiento.
- No se puede reanudar el entrenamiento: falta `training_state/` (optimizador, scheduler, RNG); solo permite iniciar un fine-tune nuevo.
- Específico de tarea y entorno: entrenado para clasificación de viales con SO-101 y cinco cámaras; no es generalizable sin nuevo entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede producir acciones erróneas fuera de la distribución de las demostraciones.
- Limitaciones de contexto o idioma: no aplica; no se documentan.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `PerceptronAI/Isaac-0.5-SO100_101`, no indicada en la información disponible.
- Caveat de producción: la reconstrucción requiere descargar 143 GB del base y ejecutar scripts propios; no hay garantía de que el resultado coincida con el checkpoint original salvo la verificación bit a bit que hizo el autor antes de subir.

## Enlaces

- Hugging Face: https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-5cam-expert-13000
- Modelo base: https://huggingface.co/PerceptronAI/Isaac-0.5-SO100_101
- Checkpoint hermano (2 cámaras): https://huggingface.co/sari-abdan/vial-sort-isaac05-ws212-expert-21000
