# Neurips-2026-MLIntern-Repro/bcql-carcircle-cost40-seed0

## Resumen

BCQ-Lag (BCQL) es una política de referencia entrenada en el entorno OfflineCarCircle-v0 con un límite de coste de 40, publicada como parte de una reproducción minimalista del artículo "Offline Constrained RL under Partial Data Coverage" (arXiv:2505.17506, NeurIPS 2026). El artefacto lo publica la organización Neurips-2026-MLIntern-Repro y contiene un checkpoint final de un algoritmo de aprendizaje por refuerzo offline con restricciones (offline safe RL), no un modelo de lenguaje. Su propósito es servir como baseline reproducible para comparar métodos de RL offline con restricciones de coste en el benchmark DSRL.

El repositorio es de tamaño prácticamente nulo (0.0 GB según Hugging Face) e incluye tres ficheros: `model.pt` con el estado del modelo y la configuración, `result.json` con el registro completo de evaluación y `config.json` con la configuración de entrenamiento. Se carga mediante la librería `osrl` (`osrl.algorithms.BCQL`). No hay pipeline declarado, no se especifican idiomas y no hay descargas ni likes en el momento de la consulta.

La relevancia es metodológica: reproduce el baseline BCQ-Lag del artículo bajo hiperparámetros declarados (100k pasos de gradiente, batch 512, evaluación cada 2500 pasos) y reporta una evaluación de 10 episodios sobre el checkpoint final con recompensa normalizada 0.706 y coste normalizado 0.940, lo que sitúa la política justo en el límite de factibilidad de la restricción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BCQ-Lag (BCQL), algoritmo de RL offline con restricciones sobre política actor-crítico; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible (no se declara el recuento; depende de las dimensiones de observación y acción del entorno y de la red configurada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante nativo de PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (diccionario PyTorch con `model_state` y `config`), más `result.json` y `config.json` |

## Arquitectura y entrenamiento

El checkpoint corresponde a BCQ-Lag, una variante de BCQ (Batch-Constrained Q-learning) con multiplicador de Lagrange para imponer una restricción de coste acumulado. El entrenamiento es offline: se aprende a partir de un dataset fijo de transiciones del entorno OfflineCarCircle-v0 sin interacción adicional con el entorno. Los hiperparámetros declarados son los del artículo: 100.000 pasos de gradiente, tamaño de batch 512 y evaluación cada 2.500 pasos. La semilla es 0 y el límite de coste es 40.

No se detalla en la información disponible la composición del dataset offline, el número de transiciones, la arquitectura exacta de las redes (capas y anchuras) ni si se emplearon técnicas auxiliares como ensembles de Q o decodificación de acciones restringida. La evaluación sigue el protocolo de `examples/eval/eval_pdocrl.py`: checkpoint final, puntuación normalizada DSRL mediante `env.get_normalized_score`, 10 episodios.

## Capacidades

- Aprendizaje por refuerzo offline con restricciones de coste: selecciona acciones para maximizar recompensa sujeto a un límite de coste acumulado.
- Control de política en el entorno OfflineCarCircle-v0 (DSRL), con observaciones y acciones continuas propias de ese entorno.
- Reproducibilidad: incluye configuración y registro de evaluación para replicar el resultado.
- Evaluación estandarizada: integración con el protocolo de puntuación normalizada DSRL.
- Carga directa mediante la librería `osrl` (`osrl.algorithms.BCQL`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Baseline de comparación en investigación de RL offline con restricciones: usar este checkpoint como referencia BCQ-Lag para medir la mejora de métodos nuevos en OfflineCarCircle-v0 con límite de coste 40.
- Reproducción de resultados del artículo arXiv:2505.17506: cargar `model.pt` y `config.json` para verificar la recompensa y el coste reportados bajo el protocolo DSRL.
- Estudio de factibilidad en el límite de restricción: el coste normalizado de 0.940 (37.60 frente a límite 40) permite analizar el comportamiento de políticas casi factibles y su sensibilidad al umbral.
- Análisis de violaciones de restricción: comparar este resultado con la entrada del artículo (~0.63 recompensa / 1.89 coste, media de 3 semillas) para estudiar la varianza entre semillas y configuraciones.
- Punto de partida para ajuste fino offline: inicializar un entrenamiento BCQ-Lag con otra semilla o umbral de coste partiendo de este estado.
- Docencia y experimentación con `osrl`: ejemplo mínimo de carga, evaluación y registro de resultados en un pipeline de RL offline seguro.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre el checkpoint final, 10 episodios, en OfflineCarCircle-v0 con límite de coste 40:

| Metrica | Valor normalizado | Valor bruto |
|---|---|---|
| Recompensa | 0.706 | 378.12 |
| Coste | 0.940 | 37.60 (límite 40) |
| Factibilidad | Borderline (justo en el límite) | — |

Referencia del artículo para BCQ-Lag en CarCircle: ~0.63 de recompensa y 1.89 de coste (media de 3 semillas sobre umbrales); su media en todas las tareas fue 3.11, el peor infractor del benchmark. No se han publicado en la información disponible resultados adicionales de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, que no aplican a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de RL de tamaño reducido, cabe holgadamente en cualquier GPU consumer, aunque no se declara el tamaño exacto de las redes.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente para cargar y evaluar el checkpoint.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna, dado el tamaño del artefacto (0.0 GB en el repo).
- Opciones de despliegue: carga mediante `osrl.algorithms.BCQL` en Python con PyTorch; evaluación con `examples/eval/eval_pdocrl.py`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del simulador del entorno DSRL y del hardware de evaluación.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa normalizada | Coste normalizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BCQ-Lag (este checkpoint) | RL offline con restricciones | OfflineCarCircle-v0, coste 40 | 0.706 | 0.940 | MIT | Hugging Face |
| BCQ-Lag (entrada del artículo) | RL offline con restricciones | CarCircle, media 3 semillas | ~0.63 | 1.89 | no disponible | Repo komin0407/PDOCRL |
| Otros métodos PDOCRL | RL offline con restricciones | DSRL | no disponible | no disponible | no disponible | Repo komin0407/PDOCRL |

No se dispone de datos comparativos de otros algoritmos del benchmark en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier uso en ese sentido es inadecuado.
- Resultado borderline: el coste normalizado de 0.940 deja la política al borde de la violación de la restricción; pequeñas variaciones pueden hacerla infactible.
- Una sola semilla (seed 0) y 10 episodios de evaluación: alta incertidumbre estadística; no debe interpretarse como rendimiento robusto.
- El artículo reporta que BCQ-Lag es el peor infractor del benchmark en media (3.11 de coste), lo que limita su valor como política de producción.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, que no aplican; el riesgo principal es el sobreajuste al dataset offline y la cobertura parcial de datos.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; verificar los términos del entorno DSRL y del artículo original para usos derivados.
- El repositorio no declara pipeline, idiomas ni parámetros; la integración requiere la librería `osrl` y el entorno DSRL correctamente configurados.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/bcql-carcircle-cost40-seed0
- Artículo: https://arxiv.org/abs/2505.17506
- Implementación oficial: https://github.com/komin0407/PDOCRL
