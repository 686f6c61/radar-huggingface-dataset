# Vail-Holos/pathology-runs

## Resumen

`Vail-Holos/pathology-runs` es un repositorio de artefactos de entrenamiento (no un modelo único) publicado por el usuario Vail-Holos. Contiene decenas de runs experimentales de clasificación de patología oncológica a partir de imágenes histológicas, construidos en su mayoría mediante ajuste fino del modelo de visión H-optimus-0 y, en menor medida, mediante redes entrenadas desde cero ("scratch").

Los runs cubren tareas concretas sobre órganos y biomarcadores: grado de cáncer de riñón, recaída renal, grado de glioma (2 o 3), estado IDH de glioma (con y sin restricción a bajo grado), co-deleción 1p/19q, tipo de cáncer de mama (ductal o lobular), tipo de cáncer de pulmón, EGFR en pulmón y tipo de cáncer de riñón. Cada tarea se repite en validación cruzada de 5 folds y, en el caso del grado renal, también con el conjunto TCGA añadido.

Es relevante porque documenta con detalle un protocolo reproducible de validación cruzada y comparación entre ajuste fino de un foundation model de patología y entrenamiento desde cero, aunque el propio autor advierte de que solo se reportan puntuaciones de validación, sin test externo. El tamaño del repositorio es de 21,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los runs "tuned" parten de H-optimus-0; los runs "scratch" son una red "ordinary network" no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 21,9 GB de artefactos de entrenamiento) |

## Arquitectura y entrenamiento

El repositorio agrupa runs de ajuste fino de H-optimus-0 (un modelo foundation de visión para patología) y runs "scratch" entrenados desde una inicialización aleatoria con una red no especificada. Las tareas se organizan en validación cruzada de 5 folds, lo que permite evaluar estabilidad entre particiones. Para el grado de cáncer de riñón existen tres variantes: solo SORCE, SORCE más TCGA, y la versión desde cero sobre ambos conjuntos.

No se detallan en la información disponible el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Los resultados se almacenan en `scores.txt` y `compare.csv`, y corresponden únicamente a validación.

## Capacidades

- Clasificación de grado de cáncer de riñón (SORCE y SORCE+TCGA) con H-optimus-0 ajustado y desde cero.
- Predicción de recaída en cáncer de riñón.
- Clasificación de grado de glioma (2 o 3).
- Predicción de estado IDH en glioma, tanto en general como restringido a glioma de bajo grado.
- Predicción de co-deleción 1p/19q en glioma.
- Clasificación de tipo de cáncer de mama (ductal o lobular).
- Clasificación de tipo de cáncer de pulmón.
- Predicción de EGFR en cáncer de pulmón.
- Clasificación de tipo de cáncer de riñón.
- Evaluación mediante validación cruzada de 5 folds por tarea.

## Casos de uso

- Investigación en patología computacional: usar los runs convalidados en 5 folds para reproducir experimentos de clasificación histológica y comparar ajuste fino frente a entrenamiento desde cero.
- Desarrollo de modelos de clasificación tumoral: partir de los pesos ajustados de H-optimus-0 para tareas específicas (grado renal, glioma, mama, pulmón) y evaluar su transferencia a nuevos conjuntos.
- Validación de metodología: emplear `scores.txt` y `compare.csv` para estudiar la varianza entre folds y la estabilidad de las métricas.
- Selección de biomarcadores: analizar los runs de IDH, 1p/19q y EGFR como base para pipelines de clasificación molecular a partir de imagen.
- Benchmark interno: usar los runs "scratch" como línea base para medir la ganancia del ajuste fino de un foundation model.
- Reproducibilidad académica: compartir los artefactos para que otros grupos verifiquen los resultados de validación en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que `scores.txt` y `compare.csv` contienen puntuaciones de validación, pero no se incluyen sus valores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 21,9 GB, pero no se detalla el tamaño de cada run individual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vail-Holos/pathology-runs | No disponible | No disponible | Solo validación (sin test externo) | No disponible | Hugging Face |
| H-optimus-0 (modelo base) | No disponible | No disponible | No disponible | No disponible | No disponible en esta información |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que solo se reportan puntuaciones de validación, sin test externo, por lo que no hay evidencia de generalización fuera de los conjuntos SORCE y TCGA.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas, arquitectura exacta ni formato de pesos, lo que dificulta su integración en pipelines estándar.
- Los runs "scratch" usan una "ordinary network" no descrita, por lo que su reproducibilidad es limitada.
- Al tratarse de un repositorio de artefactos y no de un modelo único, no hay una API ni pipeline de inferencia declarados.
- Riesgo de sesgo y de alucinación no evaluado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vail-Holos/pathology-runs
