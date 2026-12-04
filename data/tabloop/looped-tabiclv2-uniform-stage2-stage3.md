# Tabloop/looped-tabiclv2-uniform-stage2-stage3

## Resumen

Looped TabICLv2 (TabLoop) en sus etapas 2 y 3 es un clasificador tabular basado en aprendizaje en contexto (in-context learning, ICL) que modifica la arquitectura original TabICLv2 sustituyendo su etapa ICL por cuatro bloques con pesos compartidos aplicados k veces, con inyección de la entrada antes de cada aplicación a partir de la primera. El resultado es una profundidad efectiva de 4k con solo 10,4 millones de parámetros, frente a los 27,6 millones del TabICLv2 de 12 bloques sin compartir pesos. Lo desarrolla el autor Tabloop (repositorio asociado a tejasvaidhya) y se publica bajo licencia BSD-3-Clause.

El modelo se entrena con un calendario de profundidad uniforme: en cada micro-lote se muestrea k de una distribución uniforme entre 2 y 8 (media 5), de modo que la profundidad k queda como un parámetro libre en tiempo de inferencia. El checkpoint por defecto usa k = 8, que según la model card es la mejor profundidad de este modelo tras la etapa 3 en el benchmark completo TabArena.

La relevancia reside en que demuestra que un transformer con pesos atados y bucle iterativo puede igualar e incluso superar ligeramente a un baseline sin atar de mayor tamaño en clasificación tabular, manteniendo un coste paramétrico mucho menor y permitiendo ajustar la profundidad de cómputo en inferencia sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos atados en bucle (looped transformer); etapa ICL de TabICLv2 con 4 bloques weight-tied aplicados k veces; etapas de columna y fila sin cambios |
| Parametros totales | 10,4 M (frente a 27,6 M del TabICLv2 de 12 bloques sin atar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` (state_dict, config, curr_step) |

## Arquitectura y entrenamiento

La arquitectura parte de TabICLv2 y reemplaza su etapa de aprendizaje en contexto por cuatro bloques con pesos compartidos que se aplican k veces, con inyección de la entrada antes de cada aplicación posterior a la primera. Las etapas de columna y de fila se mantienen sin cambios respecto al modelo original. La profundidad efectiva es 4k y el modelo final tiene 10,4 M de parámetros.

El entrenamiento se inicializa desde el checkpoint de etapa 1 en bucle (tejasvaidhya/looped-tabiclv2-stage1-500k, 500K pasos con k ~ U{2,3,4}) y sigue las recetas y priors de las etapas 2 y 3 de TabICLv2. La etapa 2 consta de 40.000 pasos con LR 1e-4 (Muon + AdamW), warmup de 800 y schedule coseno, gradient clip 10 y 64 tablas por paso; la etapa 3 consta de 10.000 pasos con LR 2e-5, warmup de 200, schedule coseno y gradient clip 1. En cada paso se muestrea k por micro-lote del calendario uniforme, se aplica entropía cruzada a profundidad k y retropropagación truncada a través de los últimos 8 bucles (los anteriores sin gradiente), con peso de consistencia latente lambda = 0 y weight decay 0,1 en autocast bf16. Todos los modelos del estudio ven las mismas tablas de entrenamiento de etapas 2 y 3 (semilla de generador 42). El hardware empleado fue: etapa 2, pasos 0-5K en Mila (2 GPU) y 5K-40K en una H100; etapa 3, una H100.

## Capacidades

- Clasificación tabular mediante aprendizaje en contexto: se ajusta sobre un conjunto de entrenamiento y predice probabilidades sobre el de test sin reentrenar pesos.
- Profundidad de cómputo ajustable en inferencia mediante el parámetro k (bucle), con valores evaluados de 2 a 32.
- Capacidad de generalización a distintos conjuntos de datos tabulares (evaluado en TabArena y TALENT).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico ni código, no soporta tool calling ni agentes.
- No dispone de capacidades multilingües, de visión ni de audio.
- No se documenta modo thinking ni decodificación especulativa.

## Casos de uso

- Clasificación tabular en producción con recursos limitados: el modelo tiene 10,4 M de parámetros, por lo que puede desplegarse en CPU o en GPU de gama baja para tareas de scoring de tablas sin reentrenamiento.
- Evaluación rápida de datasets tabulares: al funcionar por ICL, permite obtener probabilidades sobre un conjunto de test pasando directamente X_train y y_train, útil para prototipado y comparación de modelos.
- Ajuste del coste de inferencia según latencia: el parámetro k permite reducir la profundidad efectiva (por ejemplo k = 2) en escenarios con restricciones de tiempo, o aumentarla (k = 8 o 12) cuando prima la precisión.
- Investigación en arquitecturas con pesos compartidos: sirve como referencia reproducible para estudiar el efecto del bucle y de los calendarios de profundidad en transformers tabulares.
- Clasificación en dominios con datos tabulares pequeños o medianos: la evaluación en TALENT (200 datasets) muestra precisión media en test de 0,8467 con k = 8 en etapa 3, adecuada para tareas de clasificación estándar.
- Reproducción de experimentos: los checkpoints intermedios (cada 1K pasos en etapa 2 y cada 250 en etapa 3) permiten analizar la evolución del entrenamiento y comparar con las variantes truncated-poisson y spread-out.

## Benchmarks y rendimiento

Resultados en TabArena completo (38 datasets de clasificación, 594 splits, Elo con IC del 95 % sobre un tablero de 121 métodos donde TabICLv2 oficial es 1602; baseline sin atar de 12 bloques: 1512 tras etapa 2 y 1533 tras etapa 3):

| Etapa | k = 2 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|
| 2 | 1479 (+39/-39) | 1593 (+56/-44) | 1589 (+49/-40) | 1576 (+42/-36) | 1503 (+44/-41) |
| 3 | 1493 (+36/-41) | 1602 (+59/-53) | 1597 (+56/-46) | 1585 (+56/-42) | 1511 (+50/-50) |

Resultados en TALENT (200 datasets de clasificación, precisión media en test; baseline sin atar: 0,8439 tras etapa 2 y 0,8446 tras etapa 3):

| Etapa | k = 2 | k = 5 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|---|
| 2 | 0,8408 | 0,8460 | 0,8463 | 0,8462 | 0,8460 | 0,8450 |
| 3 | 0,8412 | 0,8459 | 0,8467 | 0,8466 | 0,8463 | 0,8444 |

Demo en breast cancer (tabicl 2.1.1 público, stage3-10k.ckpt con k = 8): accuracy 0,9591 y ROC AUC 0,9949.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 10,4 M de parámetros el peso en bf16 ronda los 21 MB, por lo que la huella es mínima.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en H100 y en 2 GPU en Mila, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se documenta oficialmente.
- Opciones de despliegue: la librería `tabicl` (versión 2.1.1) con `inference.py` y `load_classifier`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (TabArena, etapa 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped TabICLv2 (este, k = 8) | 10,4 M | no disponible | 1602 Elo | BSD-3-Clause | Hugging Face |
| TabICLv2 oficial | no disponible | no disponible | 1602 Elo (referencia del tablero) | no disponible | Hugging Face |
| TabICLv2 sin atar, 12 bloques | 27,6 M | no disponible | 1533 Elo | no disponible | Hugging Face |
| Looped TabICLv2 truncated-poisson | no disponible | no disponible | no disponible | BSD-3-Clause | Hugging Face |
| Looped TabICLv2 spread-out | no disponible | no disponible | no disponible | BSD-3-Clause | Hugging Face |

## Limitaciones y advertencias

- Modelo específico de clasificación tabular: no sirve para generación de texto, código, visión ni tareas de lenguaje.
- El rendimiento depende de la profundidad k elegida; con k = 2 el Elo cae a 1493 en etapa 3, y con k = 32 a 1511, por lo que la configuración por defecto (k = 8) debe respetarse salvo validación propia.
- El modelo se inicializa desde un checkpoint de etapa 1 de otro autor (tejasvaidhya), lo que conviene verificar para trazabilidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma; al ser un modelo tabular, estos conceptos no aplican del mismo modo, pero la calidad depende de la distribución de los datos de entrada.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones exactas del texto de la licencia.
- El repositorio no registra descargas ni likes y fue creado en noviembre de 2026, por lo que la validación externa es aún escasa.
- Los resultados de benchmarks provienen de la propia model card; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-uniform-stage2-stage3
- Checkpoint de etapa 1: https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Baseline sin atar (etapas 2 y 3): https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage2-stage3
- Variante truncated-poisson: https://huggingface.co/tejasvaidhya/looped-tabiclv2-truncated-poisson-stage2-stage3
- Variante spread-out: https://huggingface.co/tejasvaidhya/looped-tabiclv2-spread-out-stage2-stage3
- Colección Tabloop (Classification): Stage-2/3: https://huggingface.co/collections/tejasvaidhya/tabloop-classification-stage-2-3-6adc3afb82865d0567538ee5
