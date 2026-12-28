# simheo/can-piling-cotrain_act_chunk15

## Resumen

`simheo/can-piling-cotrain_act_chunk15` es una política de robótica basada en la arquitectura ACT (Action Chunking Transformer) publicada en Hugging Face dentro del ecosistema LeRobot. La desarrolla el usuario `simheo` y está entrenada para una tarea concreta de manipulación: "Put the blue can on the yellow tube", con cámara de muñeca (`cam0`) y pinza flotante Grabette. El modelo se presenta como un experimento de co-entrenamiento sim-to-real: parte de datos reales y simulados mezclados en una proporción cercana al 20 % real.

Técnicamente se trata de un transformer de condicionamiento por imitación que recibe una imagen de 648x486 y un vector de estado de 2 dimensiones, y produce un chunk de 15 acciones relativas al primer pose del chunk (`chunk_size` = 15, `n_action_steps` = 15). El checkpoint ocupa aproximadamente 0,2 GB y suma 51.579.528 parámetros totales según los metadatos del Hub. Se entrenó 80.000 pasos con batch 16 y semilla 1000 usando LeRobot 0.6.1, y la pérdida final de entrenamiento fue 0.133.

La relevancia ahora mismo es metodológica más que práctica: el autor advierte explícitamente de que el modelo no se ha evaluado ni en el robot ni en simulación, por lo que solo se conoce la pérdida de entrenamiento. Su interés radica en ser un ejemplo reproducible de co-entrenamiento real + sim con acciones expresadas en desplazamientos por chunk, lo que exige un pipeline de inferencia específico (`grabette-chunkrel` de `grabette-policy`) y no el flujo estándar de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot |
| Parametros totales | 51.579.528 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica como texto; entrada visual 648x486 (`observation.images.cam0`) + estado de 2 dimensiones; salida de chunk de 15 acciones |
| Tipos de cuantizacion | no disponible (peso en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice bloques de acciones futuras en lugar de una acción por paso, lo que reduce el error de composición en tareas de manipulación. En este caso, el modelo recibe la observación visual de la cámara de muñeca (`observation.images.cam0`, 648x486) y un estado de 2 dimensiones, y emite un vector de acción de 8 componentes. El detalle importante es que las acciones se expresan como desplazamientos relativos al primer pose de cada chunk (acciones *chunk-relative*), con `chunk_size` y `n_action_steps` fijados ambos a 15.

El entrenamiento combinó 49 episodios reales del dataset `simheo/can-piling-extended` con 1.000 episodios simulados de `simheo/can-piling-sim-rest-closed`, de modo que aproximadamente el 20 % de las muestras de entrenamiento son reales. Se ejecutaron 80.000 pasos con batch 16, semilla 1000 y LeRobot 0.6.1, alcanzando una pérdida final de 0.133. Ambos datasets se convirtieron con `grasp_projection_convert --rest_is_closed`, una convención en la que la pinza parte cerrada y se abre antes del agarre. Existe una variante hermana con `chunk_size` 50: `simheo/can-piling-cotrain_act_chunk50`.

## Capacidades

- Generación de acciones de manipulación para la tarea "Put the blue can on the yellow tube" a partir de una imagen de muñeca y un estado de 2 dimensiones.
- Predicción por chunks de acciones (15 pasos por observación) con acciones relativas al primer pose del chunk.
- Condicionamiento visual puro de cámara de muñeca, con pinza flotante Grabette.
- Integración con el ecosistema LeRobot (`lerobot` 0.6.1) y con el paquete de inferencia `grabette-chunkrel` de `grabette-policy`.
- No dispone de capacidades de lenguaje, razonamiento textual, tool calling, diálogo multi-turno ni visión generalista.

## Casos de uso

- **Co-entrenamiento sim-to-real de manipulación:** el modelo sirve como línea base reproducible para evaluar hasta qué punto 1.000 episodios simulados pueden reforzar 49 episodios reales en una tarea concreta. Se usaría cargando el checkpoint con `grabette-policy` y comparando la pérdida y el éxito frente a un modelo entrenado solo con datos reales.
- **Referencia de implementación de acciones chunk-relativas:** útil para equipos que quieran reproducir un pipeline donde la política devuelve desplazamientos en lugar de poses absolutas. El código de `grabette-policy` (`evaluate.py --chunk_relative auto`, modo síncrono) sirve de plantilla para integrarlo en otro robot.
- **Validación de convenciones de pinza (`rest_is_closed`):** permite probar si la convención de pinza cerrada en reposo y apertura previa al agarre mejora la estabilidad del agarre en una tarea de stacking con tubo.
- **Barrido de hiperparámetros de chunking:** al existir las variantes `chunk15` y `chunk50`, el modelo se puede usar para comparar dos horizontes de predicción con el mismo esquema de datos y de entrenamiento.
- **Prototipado académico de políticas de imitación:** como checkpoint ligero de 0,2 GB, es adecuado para experimentos rápidos en laboratorio antes de escalar a modelos mayores o a más episodios reales.
- **Test de infraestructura de evaluación robótica:** dado que no está evaluado, sirve para validar el arnés de evaluación en simulación (entornos, métricas de éxito, sincronización de cámaras) antes de desplegar políticas entrenadas en serio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo no se ha evaluado ni en el robot ni en simulación y que solo se conoce la pérdida de entrenamiento (0.133).

| Metrica | Valor |
|---|---|
| Pérdida final de entrenamiento | 0.133 |
| Tasa de éxito en robot | no evaluado |
| Tasa de éxito en simulación | no evaluado |
| Pasos de entrenamiento | 80.000 (batch 16, semilla 1000) |

## Requisitos de hardware

- El checkpoint pesa aproximadamente 0,2 GB y tiene 51,58 M de parámetros, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- VRAM estimada para inferencia: del orden de 1 a 2 GB incluyendo overhead de la imagen de entrada (648x486) y el runtime; no hay cifras publicadas.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para inferencia en tiempo real; para entrenamiento con batch 16 se recomienda una GPU de 16 GB o superior (no especificado por el autor).
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna tipo RTX 3060 o superior.
- Opciones de despliegue: LeRobot 0.6.1 junto con el paquete `grabette-chunkrel` de `grabette-policy`; evaluación con `evaluate.py --chunk_relative auto` en modo síncrono. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `simheo/can-piling-cotrain_act_chunk15` | 51,58 M | Manipulación (can piling) | Imagen 648x486 + estado (2), chunk 15 | No evaluado (pérdida 0.133) | no disponible |
| `simheo/can-piling-cotrain_act_chunk50` | no disponible | Manipulación (can piling) | Imagen 648x486 + estado (2), chunk 50 | No evaluado | no disponible |
| Políticas ACT estándar de LeRobot | no disponible en esta búsqueda | Manipulación genérica | Imagen + estado, chunk configurable | no disponibles | según distribución de LeRobot |

No se dispone de datos públicos de otros modelos comparables en la información proporcionada, por lo que la comparación se limita a la variante hermana del mismo autor y a la referencia genérica del ecosistema LeRobot.

## Limitaciones y advertencias

- **Sin evaluación:** el propio autor señala que el modelo no se ha probado ni en el robot físico ni en simulación; solo se conoce la pérdida de entrenamiento.
- **Licencia no especificada:** no se indica licencia, por lo que el uso comercial queda sin marco claro hasta que el autor la publique.
- **Datos reales muy escasos:** solo 49 episodios reales frente a 1.000 simulados, con un 20 % de muestras reales; el riesgo de brecha de dominio sim-to-real es alto.
- **Inferencia no estándar:** las acciones son relativas al primer pose del chunk, de modo que la inferencia estándar de LeRobot no funciona sin `grabette-chunkrel` y el modo síncrono.
- **Alcance muy estrecho:** una sola tarea, una sola cámara de muñeca y una pinza concreta (Grabette flotante); no es transferible sin reentrenar.
- **Riesgos de alucinación de acciones:** como política de imitación, puede producir trayectorias incoherentes fuera de la distribución de estados vistos en entrenamiento.
- **Idiomas no aplicables:** el modelo no procesa texto, por lo que no hay soporte multilingüe que evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/simheo/can-piling-cotrain_act_chunk15
- Variante chunk 50: https://huggingface.co/simheo/can-piling-cotrain_act_chunk50
- Dataset real ampliado: https://huggingface.co/datasets/simheo/can-piling-extended
- Dataset simulado: https://huggingface.co/datasets/simheo/can-piling-sim-rest-closed
- Repositorio de inferencia `grabette-policy`: https://github.com/pollen-robotics/grabette-policy
