# Tabloop/looped-tabiclv2-stage2-uniform-archive

## Resumen

Looped TabICLv2 stage 2 (uniform depth schedule) es un archivo de checkpoints de un modelo de clasificación tabular basado en un transformer con bloques de pesos atados (weight-tied) aplicados de forma iterativa. Lo desarrolla Tabloop y se apoya en la librería `tabicl` (versión 2.1.1) para el aprendizaje en contexto (in-context learning, ICL) sobre tablas. El modelo resuelve clasificación tabular sin entrenamiento específico por tarea: recibe las filas de entrenamiento y de test en el propio contexto y predice etiquetas directamente.

La relevancia de este repositorio es documental, no de producción. Se trata de un archivo de ejecuciones detenidas el 2026-10-08 porque el esquema de profundidad uniforme con consistencia latente (lambda = 1) rindió claramente peor que el esquema Poisson y que la línea base de 12 bloques no atados en el mismo paso de entrenamiento. El autor conserva los checkpoints para reproducibilidad y referencia, y continúa el estudio con lambda = 0.

El modelo tiene 10,4 millones de parámetros, emplea 4 bloques ICL atados aplicados k veces (k muestreado entre 2 y 8 durante el entrenamiento) y parte de un checkpoint de stage 1 entrenado 500.000 pasos. El repositorio ocupa 5,2 GB e incluye múltiples ejecuciones con distintos schedules y valores de lambda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 4 bloques ICL de pesos atados aplicados k veces (looped transformer) |
| Parametros totales | 10,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las tablas de entrenamiento tienen 400-10.240 filas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` con `state_dict`, `config` y `curr_step` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer con 4 bloques de in-context learning cuyos pesos están atados y se aplican repetidamente k veces, con retropropagación truncada a través de los últimos 8 bucles. El entrenamiento de stage 2 parte del checkpoint de stage 1 (500.000 pasos) y sigue la receta de TabICLv2: tablas previas de 400 a 10.240 filas, 64 tablas por paso, learning rate 1e-4 con warmup de 800 pasos, schedule coseno y clipping de gradiente de 10. La profundidad k se muestrea por micro-lote como k ~ U{2, ..., 8}, con un bucle adicional para el término de consistencia latente ponderado por lambda.

Este archivo concreto agrupa ejecuciones con schedule de profundidad uniforme. La ejecución principal usa un schedule coseno de 40.000 pasos (completa, con checkpoints cada 1.000 pasos) y lambda = 1. Hay además una ejecución con schedule de 100.000 pasos detenida en el paso 59.000 (LR aún al 37% del pico), y un barrido de lambda con valores 0, 0.03, 0.3 y 0.1 pausado o detenido entre 2.000 y 5.000 pasos. Todas las ejecuciones ven las mismas tablas y, con el schedule de 40K, las mismas profundidades en cada paso, de modo que las ramas de lambda solo difieren en ese hiperparámetro. El estado del optimizador se elimina de los checkpoints (42 MB por checkpoint).

## Capacidades

- Clasificación tabular mediante in-context learning: recibe filas de entrenamiento y de test en contexto y devuelve probabilidades por clase con `predict_proba`.
- Ajuste sin entrenamiento por tarea: el método `fit` del clasificador solo almacena las filas de entrenamiento; no actualiza pesos.
- Profundidad de cómputo configurable en inferencia: el número de bucles k se elige en test time (el mejor k para este archivo es 10).
- Salida probabilística multiclase, apta para umbrales y métricas tipo ROC AUC.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo estrictamente tabular.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Clasificación de riesgo en datos clínicos tabulares: el modelo puede usarse con un `fit` sobre el conjunto de entrenamiento y `predict_proba` sobre test, como demuestra el propio autor en el dataset breast cancer con accuracy 0,9591 y ROC AUC 0,9937.
- Prototipado rápido de modelos tabulares: al no requerir entrenamiento por tarea, permite evaluar un pipeline de clasificación en minutos sobre tablas de cientos a miles de filas.
- Reproducción de experimentos de investigación: los checkpoints y los ficheros `looped_config.json`, `loop_schedule.json` y `looped_patch.py` permiten reproducir las curvas de Elo y de entropía cruzada del estudio.
- Evaluación comparativa de arquitecturas looped frente a no atadas: sirve como referencia negativa para medir el coste del schedule uniforme y del término de consistencia latente.
- Docencia y análisis de in-context learning tabular: el modelo ilustra cómo un transformer pequeño (10,4 M) puede clasificar tablas sin ajuste de pesos.
- Selección de profundidad en inferencia: útil para estudiar el compromiso entre número de bucles k y precisión en un tablero de evaluación tipo TabArena-Lite.

## Benchmarks y rendimiento

Resultados en TabArena-Lite (38 datasets de clasificación), Elo relativo a ese tablero, en el paso 40K de stage 2 y con la mejor profundidad k en test:

| Modelo | Mejor k | Lite Elo | Ratio de error frente a baseline 12 bloques (40K), IC 95% |
|---|---|---|---|
| Looped, schedule Poisson (no en este archivo) | 28 | 1557 | 0,983 [0,943, 1,024] |
| Baseline 12 bloques no atados, stage 2 (40K) | — | 1516 | — |
| Este archivo: uniforme, schedule 40K (final) | 10 | 1360 | 1,078 [1,024, 1,135] |
| Este archivo: uniforme, schedule 100K, en 40K / en 53K | 10 / 10 | 1290 / 1292 | 1,115 / 1,095 |

Los modelos uniformes alcanzan su máximo en torno a k = 10 y empeoran por encima, quedando por debajo del checkpoint de stage 1 del que partieron (aproximadamente 1406 en k = 5 en el mismo tablero). La entropía cruzada de entrenamiento sobre la previa (pasos 4-5K) apunta a que el término de consistencia latente es la causa principal: frente a lambda = 1, los valores lambda = 0, 0.03 y 0.3 la reducen en 0,0117, 0,0104 y 0,0080 respectivamente, y lambda = 0 iguala a la ejecución Poisson en las mismas tablas (diferencia -0,0001 ± 0,0033).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 10,4 M de parámetros el modelo es muy pequeño, pero el repositorio completo ocupa 5,2 GB por acumular checkpoints.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con memoria suficiente para cargar un checkpoint de 42 MB debería bastar.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta una cifra concreta de VRAM.
- Opciones de despliegue: la librería `tabicl==2.1.1` junto con pandas, scikit-learn y huggingface_hub; el script `inference.py` incluye el cargador y una demo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo (TabArena-Lite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (looped uniforme 40K) | 10,4 M | no disponible | 1360 (k = 10) | BSD-3-Clause | Hugging Face |
| Looped TabICLv2 stage 2, schedule Poisson | no disponible | no disponible | 1557 (k = 28) | no disponible en la información | Hugging Face (referenciado, no incluido) |
| TabICLv2 baseline 12 bloques no atados, stage 2 (40K) | no disponible | no disponible | 1516 | no disponible en la información | Hugging Face |
| Looped TabICLv2 stage 1 (500K) | no disponible | no disponible | ~1406 (k = 5) | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Archivo de ejecuciones detenidas: no es un modelo recomendado para producción; el propio autor lo conserva solo para referencia y reproducibilidad.
- Rendimiento inferior al esquema Poisson y al baseline no atado: ratio de error 1,078 frente al baseline de 12 bloques, con el intervalo de confianza por encima de 1.
- Degradación con la profundidad: el rendimiento empeora a partir de k = 10 y queda por debajo del checkpoint de stage 1 del que partió.
- El término de consistencia latente con lambda = 1 parece ser la causa del bajo rendimiento; el estudio continúa con lambda = 0.
- Sin datos publicados sobre sesgos, alucinación o robustez fuera de los tableros evaluados; al ser un modelo tabular, el riesgo de alucinación textual no aplica, pero sí el de calibración deficiente en distribuciones distintas a la previa de entrenamiento.
- Idiomas no aplicables; no hay soporte multilingüe ni de texto libre.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones de la librería `tabicl` y de los checkpoints de stage 1 referenciados.
- Formato de pesos en `.ckpt` (no safetensors ni GGUF), lo que complica la integración con herramientas estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-stage2-uniform-archive
- Looped stage 1 (500K): https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Baseline 12 bloques no atados: https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage1-500k
- Repositorio alternativo citado en el código de ejemplo: `tejasvaidhya/looped-tabiclv2-stage2-uniform-archive`
