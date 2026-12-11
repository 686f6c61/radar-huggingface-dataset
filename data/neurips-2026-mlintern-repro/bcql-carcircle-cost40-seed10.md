# Neurips-2026-MLIntern-Repro/bcql-carcircle-cost40-seed10

## Resumen

BCQ-Lag (BCQL) es un checkpoint de política entrenado con el algoritmo BCQ-Lag para el entorno OfflineCarCircle-v0, publicado por el usuario Neurips-2026-MLIntern-Repro como parte de una reproducción minimalista del artículo "Offline Constrained RL under Partial Data Coverage" (arXiv:2505.17506, NeurIPS 2026). No se trata de un modelo de lenguaje ni de una red neuronal generativa: es un artefacto de aprendizaje por refuerzo offline con restricciones de seguridad (offline safe RL), empaquetado como `model.pt` y cargable mediante la librería `osrl`.

El objetivo del artefacto es servir de baseline reproducible frente a los métodos propuestos en el artículo (PDOCRL). El checkpoint corresponde a la semilla 10, con un límite de coste de 40, y se ha entrenado con los hiperparámetros del paper: 100.000 pasos de gradiente, tamaño de lote 512 y evaluación cada 2.500 pasos. El resultado de la evaluación final es especialmente relevante porque documenta un fallo del propio baseline: la política viola la restricción de coste (coste normalizado 1,065, crudo 42,60 frente al límite de 40), lo que coincide con el modo de fallo que el artículo atribuye a BCQ-Lag.

El repositorio tiene un tamaño de 0,0 GB (solo pesos y metadatos), no registra descargas ni likes, y está publicado bajo licencia MIT. No dispone de pipeline declarado ni de idiomas asociados, ya que no procesa texto. Su interés es fundamentalmente metodológico: permite verificar la reproducibilidad de un baseline de RL offline seguro y comparar su comportamiento en satisfacción de restricciones con las variantes PDOCRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BCQ-Lag (BCQL), algoritmo de RL offline con restricciones; implementación en `osrl.algorithms.BCQL` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control OfflineCarCircle-v0) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (diccionario con `model_state` y `config`) |

## Arquitectura y entrenamiento

El artefacto implementa BCQ-Lag, un algoritmo de RL offline con restricciones derivado de Batch-Constrained deep Q-learning (BCQ) y aumentado con un multiplicador de Lagrange para penalizar violaciones de coste. La política se entrena exclusivamente sobre un dataset offline del entorno OfflineCarCircle-v0, sin interacción adicional con el entorno durante el aprendizaje, lo que lo encuadra en el paradigma offline safe RL. El entrenamiento sigue los hiperparámetros del artículo de referencia: 100.000 pasos de gradiente, tamaño de lote 512 y evaluación cada 2.500 pasos, con semilla 10 y límite de coste 40.

La evaluación se realiza sobre el checkpoint final con 10 episodios, usando el protocolo de `examples/eval/eval_pdocrl.py` y la puntuación normalizada de DSRL mediante `env.get_normalized_score`. Los resultados registrados son recompensa normalizada 0,761 (cruda 407,33) y coste normalizado 1,065 (crudo 42,60 frente al límite de 40), lo que supone una violación de la restricción. El autor señala que este comportamiento es coherente con el modo de fallo reportado en el paper para BCQ-Lag, cuyo coste medio en el benchmark fue 3,11 y cuya entrada en CarCircle fue aproximadamente 1,89.

## Capacidades

- Aprendizaje por refuerzo offline con restricciones de coste sobre el entorno OfflineCarCircle-v0.
- Control de políticas en entornos continuos de conducción simulada (CarCircle).
- Evaluación reproducible mediante semilla fija (seed 10) y protocolo estandarizado del repositorio PDOCRL.
- Carga directa con la librería `osrl` a través de `osrl.algorithms.BCQL`.
- Registro completo de evaluación en `result.json` y configuración de entrenamiento en `config.json`.
- Servir como baseline para comparar satisfacción de restricciones frente a métodos PDOCRL.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados académicos: cargar `model.pt` con `osrl.algorithms.BCQL` y replicar la evaluación de 10 episodios para verificar la recompensa normalizada 0,761 y el coste 42,60 reportados.
- Baseline en experimentos de offline safe RL: usar este checkpoint como referencia de BCQ-Lag frente a las variantes PDOCRL del mismo artículo, comparando la violación de restricción (coste normalizado 1,065).
- Estudio del modo de fallo de BCQ-Lag: analizar por qué la política excede el límite de coste 40 pese a obtener recompensa razonable, útil para diseñar mecanismos de Lagrange más estables.
- Validación de pipelines de evaluación: emplear `examples/eval/eval_pdocrl.py` y `env.get_normalized_score` como test de integración para verificar que una instalación de `osrl` y DSRL funciona correctamente.
- Docencia en RL con restricciones: ilustrar con un caso real y reproducible la diferencia entre maximizar recompensa y satisfacer restricciones de seguridad.
- Comparación entre semillas: junto con otros checkpoints de la misma familia (distintas seeds y límites de coste), estudiar la varianza del algoritmo en la satisfacción de restricciones.
- Auditoría de reproducibilidad: comprobar que los hiperparámetros de `config.json` (100k pasos, batch 512, eval cada 2.500) coinciden con los del paper.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recompensa normalizada (10 episodios, checkpoint final) | 0,761 |
| Recompensa cruda | 407,33 |
| Coste normalizado | 1,065 |
| Coste crudo | 42,60 (límite 40) |
| Cumple la restricción | No |
| Coste medio de BCQ-Lag en el benchmark del paper | 3,11 |
| Coste de BCQ-Lag en CarCircle según el paper | ~1,89 |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, por lo que el checkpoint es ligero y probablemente quepa en cualquier GPU consumer.
- GPU recomendadas: no especificadas; al tratarse de una política de RL de pequeña escala, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para evaluación.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del artefacto.
- Opciones de despliegue: carga mediante `osrl.algorithms.BCQL` sobre PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Restriccion de coste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BCQ-Lag (este checkpoint, seed 10) | RL offline con Lagrange | OfflineCarCircle-v0 | Límite 40, violado (42,60) | MIT | Hugging Face |
| PDOCRL (métodos del paper) | RL offline con cobertura parcial | OfflineCarCircle-v0 y benchmark | Diseñado para satisfacer restricciones | no disponible | GitHub komin0407/PDOCRL |
| BCQ-Lag (otras seeds / límites) | RL offline con Lagrange | OfflineCarCircle-v0 | Variable según seed | MIT | Hugging Face (familia Neurips-2026-MLIntern-Repro) |

No se dispone de datos numéricos de PDOCRL en la información proporcionada para una comparación cuantitativa directa.

## Limitaciones y advertencias

- La política evaluada viola la restricción de coste impuesta (42,60 frente a 40), por lo que no es apta para despliegue en escenarios donde la seguridad sea un requisito estricto.
- El artefacto está entrenado exclusivamente para OfflineCarCircle-v0; no generaliza a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades conversacionales ni multilingües.
- El resultado corresponde a una única semilla (10) y a 10 episodios de evaluación, por lo que la varianza estadística puede ser alta.
- No se han publicado métricas de robustez fuera de distribución ni análisis de sensibilidad a hiperparámetros.
- Aunque la licencia es MIT y permite uso comercial, el artefacto es un baseline de investigación y no un componente listo para producción.
- El repositorio no registra descargas ni validación comunitaria; la reproducibilidad depende de la instalación correcta de `osrl` y DSRL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/bcql-carcircle-cost40-seed10
- Paper de referencia (arXiv:2505.17506): https://arxiv.org/abs/2505.17506
- Implementación oficial PDOCRL: https://github.com/komin0407/PDOCRL
- Script de evaluación `examples/eval/eval_pdocrl.py`: https://github.com/komin0407/PDOCRL/blob/main/examples/eval/eval_pdocrl.py
- ML Intern (Hugging Face Chat): https://hf.co/chat?mode=ml-intern
