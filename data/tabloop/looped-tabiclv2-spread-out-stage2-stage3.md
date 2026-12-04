# Tabloop/looped-tabiclv2-spread-out-stage2-stage3

## Resumen

Looped TabICLv2 (TabLoop), stages 2 y 3, es un clasificador tabular basado en el modelo TabICLv2 en el que la etapa de aprendizaje en contexto (ICL) se sustituye por 4 bloques con pesos compartidos aplicados k veces, con una profundidad efectiva de 4k y una inyección de entrada antes de cada aplicación a partir de la segunda. El resultado es un modelo de 10,4M de parámetros frente a los 27,6M del TabICLv2 de 12 bloques sin compartir, lo que reduce el coste paramétrico aproximadamente un 62% manteniendo las etapas de columnas y filas intactas.

Lo desarrolla el autor Tabloop (publicado bajo el identificador tejasvaidhya en Hugging Face) y resuelve clasificación tabular mediante ICL: el modelo recibe un conjunto de entrenamiento y otro de test en el propio contexto y predice sin ajuste de parámetros. La innovación central es el esquema de profundidad "spread-out" (Poisson), con k = min(2 + Poisson(10), 32) muestreado por micro-lote durante el entrenamiento, lo que convierte la profundidad k en un hiperparámetro libre en inferencia.

Es relevante porque demuestra que un transformer con pesos ligados y profundidad variable puede igualar o superar a un baseline sin compartir pesos en TabArena y TALENT, con Elo de 1563 en TabArena tras la etapa 3 frente a 1533 del baseline sin ligar. El checkpoint publicado corresponde a las etapas 2 y 3, con el estado final en `stage3-10k.ckpt` y profundidad por defecto k = 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ligados (looped transformer) sobre la etapa ICL de TabICLv2; 4 bloques aplicados k veces, inyeccion de entrada antes de cada aplicacion; etapas de columna y fila sin cambios |
| Parametros totales | 10,4M (el TabICLv2 de 12 bloques sin ligar tiene 27,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del tamano de la tabla de entrenamiento en el contexto ICL) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` (state_dict, config, curr_step); pesos en bf16 durante entrenamiento |

## Arquitectura y entrenamiento

La arquitectura parte de TabICLv2 y sustituye su etapa ICL por 4 bloques con pesos compartidos aplicados k veces, con profundidad efectiva 4k. La entrada se inyecta antes de cada aplicación a partir de la primera, mientras que las etapas de columna y fila se mantienen sin cambios respecto al modelo original. El modelo se inicializa desde el checkpoint de la etapa 1 en bucle (`tejasvaidhya/looped-tabiclv2-stage1-500k`, 500K pasos con k ~ U{2, 3, 4}) y sigue las recetas y priors de las etapas 2 y 3 de TabICLv2.

El entrenamiento usa el esquema de profundidad spread-out (Poisson): k = min(2 + Poisson(10), 32), con media aproximada de 12 y el 95% central entre k = 6 y k = 19, muestreado por micro-lote. La etapa 2 se entrena 40.000 pasos con LR 1e-4 (Muon + AdamW), warmup de 800 pasos, schedule coseno, gradient clip 10 y 64 tablas por paso. La etapa 3 se entrena 10.000 pasos con LR 2e-5, warmup de 200, gradient clip 1 y 64 tablas por paso. Cada paso aplica entropía cruzada a profundidad k y retropropagación truncada por los últimos 8 bucles (los anteriores sin gradiente), con un peso de consistencia latente lambda = 1 sobre una pasada extra por micro-lote (||s_(k+1) - sg(s_k)||^2 / ||sg(s_k)||^2 en las filas de test). Weight decay 0,1 y autocast bf16. La etapa 2 se entrenó en una H100; la etapa 3, entre los pasos 0 y 3.200 en una A100 (Mila) y de 3.200 a 10.000 en una H100. Todos los modelos del estudio vieron las mismas tablas de entrenamiento (semilla del generador 42).

## Capacidades

- Clasificación tabular mediante aprendizaje en contexto: recibe X_train, y_train y X_test en el contexto y predice `predict_proba` sin ajuste de parámetros.
- Profundidad de inferencia ajustable: k es un hiperparámetro libre (por ejemplo, k = 2, 8, 12, 16 o 32) que permite intercambiar precisión por coste computacional.
- Manejo de tablas con etapas de columna y fila separadas, heredadas de TabICLv2.
- Consistencia latente entre profundidades, entrenada explícitamente para que el estado a k+1 se aproxime al estado a k.
- Soporte de clasificación multiclase (pipeline `tabular-classification`).
- Carga mediante la librería `tabicl==2.1.1` y el script `inference.py` incluido en el repositorio.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo puramente tabular.

## Casos de uso

- Clasificación tabular en producción con datos sensibles a la latencia: con 10,4M de parámetros, el modelo cabe en memoria de una sola GPU y permite inferencia por lotes sin reentrenamiento, usando el conjunto de entrenamiento como contexto ICL.
- Evaluación rápida de datasets tabulares pequeños y medianos: al no requerir ajuste de parámetros, se puede usar para obtener una línea base sólida en minutos sobre nuevas tablas, ajustando k para equilibrar precisión y coste.
- Selección de profundidad según presupuesto computacional: en entornos con GPUs modestas se puede fijar k = 8 (Elo 1507 en etapa 3), y en servidores con H100 usar k = 32 (Elo 1563) para maximizar precisión.
- Clasificación médica o financiera con validación cruzada: el demo sobre breast cancer alcanza accuracy 0,9591 y ROC AUC 0,9939 con k = 32, lo que lo hace adecuado para prototipos de diagnóstico asistido con datos tabulares estructurados.
- Investigación sobre transformers con pesos ligados: el repositorio incluye los schedules de profundidad (`loop_schedule_stage2.json`, `loop_schedule_stage3.json`), el parche de bucle (`looped_patch.py`) y 80 checkpoints intermedios para estudiar el efecto de la profundidad en el rendimiento.
- Integración en pipelines de scikit-learn: la API `fit`/`predict_proba` del loader permite sustituir clasificadores clásicos en flujos existentes sin cambiar el código de orquestación.
- Benchmarking reproducible en TabArena y TALENT: los resultados publicados sobre 38 datasets (594 splits) y 200 datasets permiten comparar directamente contra TabICLv2 oficial y el baseline sin ligar.

## Benchmarks y rendimiento

TabArena completo (38 datasets de clasificación, 594 splits; Elo con IC del 95% sobre un tablero de 121 métodos donde TabICLv2 oficial es 1602; el baseline de 12 bloques sin ligar es 1512 tras la etapa 2 y 1533 tras la etapa 3):

| Etapa | k = 2 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|
| 2 | 1237 (+46/-66) | 1488 (+41/-42) | 1519 (+47/-49) | 1533 (+52/-50) | **1548 (+54/-52)** |
| 3 | 1229 (+42/-62) | 1507 (+45/-41) | — | 1549 (+55/-48) | **1563 (+58/-49)** |

TALENT (200 datasets de clasificación, accuracy media en test; baseline sin ligar 0,8439 tras etapa 2 y 0,8446 tras etapa 3):

| Etapa | k = 2 | k = 5 | k = 8 | k = 12 | k = 16 | k = 32 |
|---|---|---|---|---|---|---|
| 2 | 0,8214 | 0,8366 | 0,8417 | 0,8435 | 0,8442 | 0,8449 |
| 3 | 0,8225 | 0,8376 | 0,8417 | 0,8439 | 0,8445 | 0,8449 |

Demo sobre breast cancer (dataset público, `tabicl==2.1.1`, `stage3-10k.ckpt` a k = 32): accuracy 0,9591 y ROC AUC 0,9939.

## Requisitos de hardware

- VRAM estimada para inferencia: con 10,4M de parámetros en bf16, los pesos ocupan aproximadamente 21 MB; el consumo real depende del tamaño de las tablas en contexto y de la profundidad k, no disponible con precisión.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en H100 y A100, pero la inferencia es viable en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 8 GB o más, dado el reducido tamaño del modelo.
- Opciones de despliegue: librería `tabicl==2.1.1` con el script `inference.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje, no aplicables).
- Latencia y throughput estimados: no disponibles. El coste escala con k (profundidad efectiva 4k) y con el número de filas de entrenamiento y test en el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (TabArena Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped TabICLv2 spread-out, etapa 3 (este modelo) | 10,4M | no disponible | 1563 (k = 32) | BSD-3-Clause | Hugging Face |
| TabICLv2 sin ligar, 12 bloques (baseline) | 27,6M | no disponible | 1533 (etapa 3) | no disponible en la informacion | Hugging Face (`tejasvaidhya/tabiclv2-replication-stage2-stage3`) |
| TabICLv2 oficial | no disponible | no disponible | 1602 | no disponible en la informacion | tablero TabArena |
| Looped TabICLv2 uniform, etapas 2-3 | no disponible | no disponible | no disponible | BSD-3-Clause (segun repositorio) | Hugging Face (`tejasvaidhya/looped-tabiclv2-uniform-stage2-stage3`) |
| Looped TabICLv2 truncated-poisson, etapas 2-3 | no disponible | no disponible | no disponible | BSD-3-Clause (segun repositorio) | Hugging Face (`tejasvaidhya/looped-tabiclv2-truncated-poisson-stage2-stage3`) |

## Limitaciones y advertencias

- Solo clasificación tabular: no genera texto, código, visión ni audio; no admite tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- El rendimiento depende fuertemente de k: con k = 2 el Elo cae a 1229 en etapa 3, muy por debajo del baseline sin ligar; es imprescindible fijar una profundidad adecuada en producción.
- El modelo no alcanza al TabICLv2 oficial (1563 frente a 1602 en TabArena), por lo que no es la mejor opción si se busca el máximo rendimiento absoluto.
- El coste de inferencia crece con el tamaño de la tabla en contexto; tablas muy grandes pueden exceder la memoria disponible, aunque el límite exacto de contexto no está documentado.
- Riesgo de sobreajuste a las distribuciones de las tablas de entrenamiento (priors de TabICLv2, semilla 42); el comportamiento en dominios muy distintos no está evaluado en la información disponible.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos sintéticos generados por priors, puede heredar los sesgos de dichos priors.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones de los checkpoints derivados de TabICLv2 y de la etapa 1.
- Los checkpoints son `.ckpt` de PyTorch con `state_dict`, no safetensors ni GGUF; requieren el parche `looped_patch.py` instalado antes de construir el modelo.
- Fecha de creación del repositorio en Hugging Face: 2026-11-30, con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/looped-tabiclv2-spread-out-stage2-stage3
- Checkpoint de etapa 1: https://huggingface.co/tejasvaidhya/looped-tabiclv2-stage1-500k
- Baseline sin ligar (etapas 2 y 3): https://huggingface.co/tejasvaidhya/tabiclv2-replication-stage2-stage3
- Variante con schedule uniforme: https://huggingface.co/tejasvaidhya/looped-tabiclv2-uniform-stage2-stage3
- Variante con schedule truncated-poisson: https://huggingface.co/tejasvaidhya/looped-tabiclv2-truncated-poisson-stage2-stage3
- Coleccion Tabloop (Classification): Stage-2/3: https://huggingface.co/collections/tejasvaidhya/tabloop-classification-stage-2-3-6adc3afb82865d0567538ee5
