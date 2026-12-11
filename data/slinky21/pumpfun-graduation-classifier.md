# Slinky21/pumpfun-graduation-classifier

## Resumen

pumpfun-graduation-classifier es un clasificador binario tabular desarrollado por el usuario Slinky21 que predice si un token lanzado en pump.fun (plataforma de memecoins sobre Solana) acabará graduándose, es decir, migrando a un pool de liquidez. El modelo no procesa texto ni imágenes: trabaja sobre características derivadas de las primeras 10 operaciones on-chain de cada token tras su mint, no sobre una ventana temporal fija.

La implementación se basa en LightGBM, un algoritmo de gradient boosting sobre árboles de decisión, y se entrena con el dataset `Slinky21/Pumpfun_v2_dataset` (particiones de agosto a octubre de 2026). El conjunto de entrenamiento contiene 1.041.188 tokens y el de test 260.297, con una división cronológica en lugar de aleatoria para estimar el rendimiento sobre tokens genuinamente futuros.

Su relevancia es acotada y muy específica: sirve como referencia metodológica para experimentos de clasificación tabular sobre datos on-chain de Solana, con un ROC-AUC de 0,7869 y un PR-AUC de 0,1524 frente a una tasa base del 2,57 %. El autor declara explícitamente un uso educativo y de investigación, no financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosting sobre árboles de decisión) |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB; no se publica el número de árboles ni de hojas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de 10 operaciones por token) |
| Tipos de cuantizacion | no aplica (modelo de árboles; no requiere cuantización de pesos) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | no disponible en la información proporcionada (el repositorio incluye scripts de entrenamiento y el modelo serializado, pero no se detalla el formato) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario LightGBM entrenado sobre un vector de características construido a partir de las primeras 10 operaciones on-chain de cada token tras su mint. Las características incluyen agregados de número de operaciones y volumen, dinámicas de tiempo entre operaciones (media, desviación típica, mínimo y tendencia de los huecos), velocidad y aceleración de reservas (pendientes lineales sobre las 10 operaciones), tendencia del tamaño de operación y ratios de momentum entre la primera y la segunda mitad de la secuencia (volumen, número de compras y traders únicos).

El pipeline de construcción de características es explícitamente «leakage-safe»: se excluyeron los tokens que se graduaron antes de su décima operación, porque no existe un vector de características previo al desenlace para ellos. La división train/test es cronológica por fecha de creación del token (el test empieza el 2026-09-29 01:01:36 +04:00), lo que evita la fuga de información temporal que produciría una división aleatoria. El repositorio incluye los scripts `build.py`, `train_n_push.py` y un `requirements.txt` con versiones fijadas para reproducir el entrenamiento.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de graduación de un token de pump.fun a partir de sus primeras 10 operaciones.
- Ingeniería de características sobre datos on-chain: agregados de volumen, conteo de operaciones, traders únicos, tiempos entre operaciones, pendientes de reservas y ratios de momentum.
- Evaluación con partición temporal: el diseño permite estimar rendimiento sobre tokens futuros.
- Reproducibilidad completa: scripts de construcción de características y entrenamiento incluidos en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto, imágenes ni audio.

## Casos de uso

- Investigación sobre dinámica de memecoins en Solana: usar el modelo como línea base para estudiar qué patrones de actividad temprana correlacionan con la graduación en pump.fun, comparando con clasificadores alternativos sobre el mismo dataset.
- Análisis retrospectivo de cohorts de tokens: aplicar el clasificador a un conjunto histórico de tokens para caracterizar la distribución de probabilidades predichas y detectar segmentos con mayor tasa de graduación observada.
- Docencia en machine learning tabular: el repositorio sirve como ejemplo completo de pipeline con partición temporal, control de leakage y métricas adecuadas para clases desbalanceadas (PR-AUC frente a ROC-AUC).
- Reproducción y auditoría metodológica: los scripts incluidos permiten replicar el entrenamiento y verificar la solidez de la división cronológica y de la construcción de características.
- Filtrado exploratorio en investigación de mercado: usar la probabilidad predicha como señal de priorización para estudiar manualmente un subconjunto de tokens, nunca como criterio de inversión.
- Benchmark de ingeniería de características: comparar el rendimiento de distintas familias de features (temporales, de reservas, de momentum) sobre el mismo problema de clasificación desbalanceada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROC-AUC (test) | 0,7869 |
| PR-AUC (average precision) | 0,1524 |
| Tasa base de graduación (test) | 0,0257 |
| Tamano de train | 1.041.188 tokens |
| Tamano de test | 260.297 tokens |
| Inicio del split de test | 2026-09-29 01:01:36 +04:00 |

No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: un modelo LightGBM de este tipo se ejecuta en CPU sin GPU; el requisito principal es memoria RAM proporcional al número de árboles y hojas, no disponible en la información proporcionada.
- VRAM estimada: no aplica; no requiere GPU para inferencia.
- GPU recomendadas: no aplica para inferencia; para reentrenamiento, cualquier GPU con soporte CUDA acelera LightGBM, aunque el entrenamiento también es viable en CPU.
- Cabe en GPU de consumo: sí, en el sentido de que no necesita GPU; el cuello de botella es la RAM y el almacenamiento de los datos parquet de origen.
- Opciones de despliegue: carga directa del modelo LightGBM en Python (lightgbm), servicio HTTP propio o integración en pipelines de datos; no aplica vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros clasificadores tabulares comparables sobre el mismo problema ni métricas de referencia de terceros.

## Limitaciones y advertencias

- El PR-AUC de 0,1524 frente a una tasa base de 0,0257 implica que la mayoría de las predicciones positivas no se graduarán; el propio autor lo advierte.
- El modelo captura patrones correlacionales en la actividad temprana, no relaciones causales ni garantías de desenlace.
- Los tokens que se graduaron antes de su décima operación fueron excluidos del entrenamiento, lo que introduce un sesgo de selección sobre el universo de tokens.
- No es asesoramiento financiero; los tokens de pump.fun son altamente especulativos.
- El rendimiento puede degradarse si cambian las condiciones de mercado o el comportamiento de los participantes respecto al periodo agosto-octubre de 2026.
- El modelo no procesa lenguaje natural, por lo que no tiene capacidades multilingües ni de generación de texto.
- Licencia MIT: permite uso comercial y modificación, pero el autor restringe el uso previsto a investigación y educación; conviene revisar las implicaciones legales de usar señales predictivas sobre activos especulativos.
- No se publican detalles sobre el formato de pesos, el número de árboles ni la calibración de probabilidades, lo que limita la auditoría fina del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Slinky21/pumpfun-graduation-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/Slinky21/Pumpfun_v2_dataset
