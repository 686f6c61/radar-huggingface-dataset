# oPalestrinha/microduck-hannes-sprint-1147

## Resumen

microduck-hannes-sprint-1147 es una política de simulación para la prueba de 2 metros de sprint en el entorno Microduck Arena, publicada por el usuario oPalestrinha como fine-tune del modelo base HannesVonEssen/microduck-running. No es un modelo de lenguaje: es una red neuronal de control robótico entrenada mediante aprendizaje por refuerzo (PPO) que recibe 61 observaciones y emite 14 acciones, exportada en formato ONNX con la normalización de observaciones embebida.

El checkpoint exportado corresponde a la actualización 20 de una continuación local de PPO de 200 actualizaciones con 3.096 entornos, partiendo de una política previamente ajustada basada en Hannes. Según la model card, el evaluador local de Arena midió 1,147 s con 5/5 finalizaciones, resultado reproducido localmente y no validado en el leaderboard público ni en un robot físico.

Su relevancia es acotada: se trata de un artefacto experimental de bajo perfil (0 descargas, 0 likes, repositorio de 0,0 GB) orientado a evaluación en simulación dentro de la comunidad Microduck, con licencia Apache-2.0 heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se entrenó con PPO (Proximal Policy Optimization) en un proceso de continuación local de 200 actualizaciones con 3.096 entornos paralelos, partiendo de una política previamente ajustada derivada de HannesVonEssen/microduck-running (revisión upstream `9f45af1f4b04252f3aa1f4c056fa7fa0d4b35e4c`). El checkpoint publicado es el de la actualización 20, no el final del entrenamiento.

La red exportada consume un vector de 61 observaciones y produce 14 acciones; la normalización de observaciones está integrada en el propio grafo ONNX, lo que simplifica el despliegue en el evaluador. Los pesos entrenados difieren de los de la política upstream. No se dispone de información sobre el número de capas, dimensiones ocultas, función de activación ni composición de los datos de entrenamiento más allá de la simulación en Microduck Arena.

## Capacidades

- Control de política para la prueba de 2 m Sprint en Microduck Arena (simulación).
- Inferencia en formato ONNX con normalización de observaciones embebida.
- Evaluación reproducible con el evaluador de Arena sin cambios.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento simbólico.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento.
- No hay validación declarada en robot físico.

## Casos de uso

- Evaluación comparativa en Microduck Arena: cargar el ONNX en el evaluador estándar para medir tiempo de sprint y tasa de finalización frente a otras políticas de la misma arena.
- Línea base para experimentos de PPO: usar el checkpoint de la actualización 20 como punto de partida para continuar entrenamiento con distintos hiperparámetros o número de entornos.
- Estudio de sensibilidad al número de actualizaciones: comparar esta política (update 20 de 200) con el checkpoint final para analizar la evolución del rendimiento durante el fine-tune.
- Integración en pipelines de simulación masiva: al ser un ONNX ligero con normalización embebida, se puede ejecutar en lotes sobre muchos entornos sin preprocesado adicional.
- Docencia y demostración de RL aplicado a locomoción: ejemplo compacto de política PPO para robótica simulada con métricas claras (tiempo y finalizaciones).
- Reproducción de resultados: verificar localmente la métrica declarada (1,147 s, 5/5 finalizaciones) con el evaluador de Arena para auditar la model card.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Tiempo en 2 m Sprint | 1,147 s | Evaluador local de Arena, reproducido |
| Tasa de finalizacion | 5/5 | Evaluador local de Arena |

No se han publicado resultados de benchmarks adicionales ni comparaciones con el leaderboard público en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es de tamaño reducido (61 entradas, 14 salidas), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, e incluso CPU es viable para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo (RTX 3060 o inferior incluida), aunque no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (formato publicado); no hay mención a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el tiempo de sprint reportado (1,147 s) es una métrica de la tarea, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| oPalestrinha/microduck-hannes-sprint-1147 | Política RL (ONNX) | 61 obs / 14 acciones | Apache-2.0 | Hugging Face |
| HannesVonEssen/microduck-running | Política RL (modelo base) | no disponible | Apache-2.0 (según upstream) | Hugging Face |
| Otras políticas de Microduck Arena | Políticas RL | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El resultado (1,147 s, 5/5) es local y no constituye una afirmación sobre el leaderboard público.
- No hay validación en robot físico; el uso está restringido a evaluación en simulación.
- El checkpoint corresponde a la actualización 20 de 200, por lo que no representa el estado final del entrenamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia Apache-2.0 se hereda del upstream; se recomienda conservar la atribución a Hannes von Essen y el archivo LICENSE incluido.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por terceros.
- No se especifican detalles de arquitectura ni de datos de entrenamiento, lo que dificulta la auditoría técnica.

## Enlaces

- Hugging Face: https://huggingface.co/oPalestrinha/microduck-hannes-sprint-1147
- Modelo base: https://huggingface.co/HannesVonEssen/microduck-running/tree/9f45af1f4b04252f3aa1f4c056fa7fa0d4b35e4c
- Model card upstream (preservada en el repo): UPSTREAM_MODEL_CARD.md
- Licencia: LICENSE (Apache-2.0)
