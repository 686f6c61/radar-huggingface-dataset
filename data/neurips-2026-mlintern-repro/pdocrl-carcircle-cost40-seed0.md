# Neurips-2026-MLIntern-Repro/pdocrl-carcircle-cost40-seed0

## Resumen

`pdocrl-carcircle-cost40-seed0` es un checkpoint de política entrenada con PDOCRL (Partial Data Coverage Offline Constrained RL), un algoritmo de aprendizaje por refuerzo offline con restricciones de coste que opera bajo cobertura parcial de datos. Lo publica la organización Neurips-2026-MLIntern-Repro como reproducción mínima del artículo "Offline Constrained RL under Partial Data Coverage" (arXiv:2505.17506, NeurIPS 2026), cuya implementación oficial es el repositorio komin0407/PDOCRL.

No se trata de un modelo de lenguaje: es un artefacto de RL que contiene los pesos de una política (MLP de dos capas de 256 unidades) entrenada sobre el entorno `OfflineCarCircle-v0` con un límite de coste de 40 y semilla 0. El repositorio no incluye pesos en formato de red neuronal convencional para inferencia de texto, sino un `model.pt` que empaqueta el estado del modelo y su configuración para cargarse con `osrl.algorithms.PDOCRL`.

Su relevancia es metodológica: sirve como referencia reproducible para investigadores que trabajan en RL offline con restricciones de seguridad (safe RL) y quieren verificar los hiperparámetros y el protocolo de evaluación del artículo original. El tamaño del repositorio es de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de dos capas [256, 256] sobre política de RL offline (PDOCRL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (dict con `model_state` y `config`) para `osrl.algorithms.PDOCRL` |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo perceptrón multicapa con dos capas ocultas de 256 unidades, entrenada mediante PDOCRL, un algoritmo de RL offline con restricciones de coste diseñado para escenarios de cobertura parcial de datos. El entrenamiento siguió los hiperparámetros del artículo: 100.000 pasos de gradiente, tamaño de batch 512, factor de descuento γ=0.99 y evaluación cada 2.500 pasos.

El entorno es `OfflineCarCircle-v0`, un problema de control con restricción de coste (límite 40). No se especifica en la información disponible el número de tokens ni la composición del dataset de entrenamiento (no aplica, al no ser un modelo de lenguaje), ni si se emplearon técnicas de RLHF o DPO. La innovación técnica del método subyacente es el tratamiento de la cobertura parcial de datos en RL offline con restricciones, que el artículo formaliza y que esta reproducción valida empíricamente.

## Capacidades

- Control de política en el entorno `OfflineCarCircle-v0` bajo un límite de coste de 40.
- Generación de acciones compatibles con el espacio de acciones del entorno citado.
- Evaluación reproducible mediante `examples/eval/eval_pdocrl.py` con normalización DSRL (`env.get_normalized_score`).
- Carga programática a través de `osrl.algorithms.PDOCRL`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido, al no ser un modelo de lenguaje.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Reproducción de resultados del artículo: cargar el checkpoint con `osrl.algorithms.PDOCRL` y ejecutar el script de evaluación para verificar la recompensa normalizada (0.186) y el coste normalizado (0.060) reportados.
- Investigación en safe RL offline: usar la política como línea base para comparar variantes de PDOCRL u otros algoritmos con restricciones de coste en el mismo entorno.
- Validación de infraestructura de evaluación: el `result.json` y el protocolo de evaluación sirven para comprobar que un pipeline propio de evaluación DSRL produce cifras coherentes.
- Estudio de cobertura parcial de datos: analizar cómo se comporta la política cuando el dataset de entrenamiento no cubre todo el espacio de estados, que es el supuesto central del artículo.
- Docencia y formación: ejemplo mínimo y autocontenido de RL offline con restricciones para cursos o tutoriales, dado el reducido tamaño del repositorio y la licencia MIT.
- Comparación entre semillas: al estar etiquetado como `seed0`, permite contrastar con otras semillas del mismo experimento para estudiar varianza del entrenamiento.

## Benchmarks y rendimiento

Evaluación del checkpoint final sobre 10 episodios, según la model card:

| Metrica | Valor normalizado | Valor bruto |
|---|---|---|
| Recompensa | 0.186 | 102.17 |
| Coste | 0.060 | 2.40 (límite 40) |
| Factibilidad | — | factible |

Referencia del artículo para la entrada CarCircle de PDOCRL: 0.63 de recompensa y 0.11 de coste (media de 3 semillas sobre varios umbrales). No se han publicado en la información disponible resultados adicionales de benchmarks ni comparaciones con otros algoritmos.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la política es un MLP de [256, 256], por lo que la inferencia cabe holgadamente en cualquier GPU consumer, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles; por el tamaño de la red, cualquier GPU con suficiente memoria para el framework de RL es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo actual, dado el tamaño del artefacto.
- Opciones de despliegue: carga mediante la librería `osrl` (`osrl.algorithms.PDOCRL`) y evaluación con `examples/eval/eval_pdocrl.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables de PDOCRL ni resultados de algoritmos alternativos sobre `OfflineCarCircle-v0`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; cualquier uso en ese sentido es inadecuado.
- El rendimiento reportado (0.186 de recompensa normalizada) está muy por debajo de la referencia del artículo (0.63), lo que sugiere que la reproducción no alcanza el nivel del trabajo original.
- La evaluación se limita a 10 episodios y a una única semilla, por lo que la varianza de las métricas no está caracterizada.
- Solo es válido para el entorno `OfflineCarCircle-v0` con límite de coste 40; no se documenta generalización a otros entornos o umbrales.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de lenguaje.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el artículo y el repositorio original.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/pdocrl-carcircle-cost40-seed0
- Artículo: https://arxiv.org/abs/2505.17506
- Implementación oficial: https://github.com/komin0407/PDOCRL
- Demo de ML Intern: https://hf.co/chat?mode=ml-intern
