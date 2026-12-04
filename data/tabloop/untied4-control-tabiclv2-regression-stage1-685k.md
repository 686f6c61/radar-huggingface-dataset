# Tabloop/untied4-control-tabiclv2-regression-stage1-685k

## Resumen

Untied4-control-tabiclv2-regression-stage1-685k es un checkpoint de investigacion publicado por Tabloop: se trata del control de computo equiparable (compute-matched) del regresor TabICLv2 con arquitectura en bucle (looped). El modelo reproduce la etapa de in-context learning (ICL) del regresor TabICLv2 oficial, pero sustituye los 4 bloques transformer atados en bucle por 4 bloques independientes (untied) aplicados una sola vez, sin inyeccion de entrada. Con 11,40M de parametros iguala el presupuesto del regresor looped y sirve como referencia experimental para aislar el efecto del weight tying y del bucle.

El modelo se entrena desde cero con el trainer TabLoop sobre la receta oficial de regresion de TabICLv2, con 685.000 pasos para igualar el computo (15,6 EFLOP) del modelo looped y de la replicacion de 12 bloques, que entrenan 500.000 pasos. Es un regresor tabular de tipo in-context learning: recibe un conjunto de tablas de contexto y predice la distribucion de la variable objetivo mediante 999 cuantiles, sin reentrenamiento por tarea.

Su relevancia es metodologica mas que practica: el autor advierte explicitamente que la etapa 1 por si sola no es un buen regresor sobre tablas reales, porque solo se entrena con tablas de 1.024 filas. Es un artefacto para estudiar el efecto del bucle y del atado de pesos en el prior de TabICLv2, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer TabICLv2 (etapa ICL con 4 bloques untied aplicados una vez, k = 1, sin inyeccion de entrada) |
| Parametros totales | 11,40M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con tablas de 1.024 filas y 1-100 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoint `.ckpt` en formato oficial del regresor TabICLv2 (`config` con `icl_num_blocks: 4`, `state_dict`, `curr_step`; estado del optimizador eliminado) |

## Arquitectura y entrenamiento

El modelo es un regresor tabular basado en el prior graph-SCM oficial de TabICLv2, con las dos etapas de filtrado de aprendibilidad. La etapa ICL consta de 4 bloques transformer independientes aplicados una sola vez, frente a los 4 bloques atados en bucle del modelo looped y los 12 bloques de la replicacion oficial (28,5M de parametros). Las etapas de columnas y filas se mantienen sin cambios respecto a la receta oficial. Al usar `icl_num_blocks: 4` con nombres de parametros oficiales, carga con el paquete `tabicl` estandar sin parches.

El entrenamiento usa 685.000 pasos (cosine hasta 1e-7, con 6.850 pasos de warmup, el 1 %), 64 tablas por paso de 1.024 filas y entre 1 y 100 caracteristicas. El optimizador es Muon sobre todos los parametros, con LR pico 8e-4, weight decay 0,01, momentum 0,9 y recorte de gradiente 10. Se entrena en fp32 con matmuls TF32, con perdida pinball sobre 999 cuantiles, y se ejecuta en 4x A100 en bloques de 3 horas reanudando desde el ultimo checkpoint. El flujo de datos es el mismo que el de los modelos comparados (semilla 43, tablas indexadas por paso). La perdida final de entrenamiento suavizada es 0,059.

## Capacidades

- Regresion tabular in-context: predice 999 cuantiles de la variable objetivo a partir de tablas de contexto, sin ajuste por tarea.
- Aprendizaje en contexto sobre tablas de 1.024 filas y 1-100 caracteristicas, el regimen exacto del prior de entrenamiento.
- Salida distribucional (cuantiles), adecuada para estimar incertidumbre mediante pinball loss.
- Carga directa con el paquete `tabicl` 2.2.0 sin modificaciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: no procesa texto.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre weight tying: comparar este control untied con el regresor looped de 4 bloques atados para aislar el efecto del atado de pesos en el prior de TabICLv2, usando la misma semilla y flujo de datos.
- Estudios de escalado de profundidad: contrastar con la replicacion de 12 bloques (28,5M) para medir cuanto aporta la profundidad frente al bucle con el mismo computo (15,6 EFLOP).
- Reproducibilidad de experimentos: los 137 checkpoints cada 5K pasos permiten trazar curvas de perdida y analizar la dinamica de entrenamiento paso a paso.
- Desarrollo de recetas de entrenamiento: el `train_config_stage1.yaml` sirve como base para reproducir la receta oficial de TabICLv2 con variantes de arquitectura.
- Validacion de pipelines de inferencia: el `inference.py` incluido permite verificar la integracion con `tabicl` 2.2.0 y scikit-learn antes de escalar a modelos mayores.
- Punto de partida para etapas posteriores: al ser un checkpoint de etapa 1, puede usarse como inicializacion en experimentos que anadan etapas de ajuste sobre tablas reales, aunque el autor no documenta ese flujo.

## Benchmarks y rendimiento

Perdida pinball held-out sobre 999 cuantiles en 1.024 tablas frescas del prior de regresion de etapa 1 (semilla 4242; entrenamiento con semilla 43), las mismas tablas para todos los checkpoints:

| Modelo | Parametros | Paso | Pinball held-out |
|---|---|---|---|
| Untied 12 bloques (replicacion) | 28,5M | 500K | 0,05627 |
| Looped, 4 bloques atados, k = 3 | 11,4M | 500K | 0,05619 |
| Looped, 4 bloques atados, k = 4 | 11,4M | 500K | 0,05595 |
| Untied 4 bloques (este control) | 11,4M | 500K (mismo dato) | 0,05875 |
| Untied 4 bloques (este control) | 11,4M | 685K (mismo computo) | 0,05765 |

El autor indica que los numeros de benchmark sobre tablas reales se anadiran tras la evaluacion. No hay resultados de MMLU, HumanEval, GSM8K ni equivalentes, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 11,40M de parametros en fp32 el peso ronda los 46 MB, por lo que la VRAM dominante sera la del contexto tabular y los estados intermedios.
- GPU recomendadas: el entrenamiento uso 4x A100; para inferencia basta una GPU consumer, aunque no se documenta el hardware minimo.
- Cabe en GPU consumer: si, por tamano de pesos, en cualquier GPU con suficiente memoria para el lote de tablas (no cuantificado por el autor).
- Opciones de despliegue: paquete `tabicl` 2.2.0 con scikit-learn y huggingface_hub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Bloques ICL | Paso | Pinball held-out | Licencia |
|---|---|---|---|---|---|
| Untied 4 bloques (este control) | 11,4M | 4 untied, k = 1 | 685K | 0,05765 | BSD-3-Clause |
| Looped regressor (4 bloques atados) | 11,4M | 4 atados, k = 3 | 500K | 0,05619 | no disponible |
| Replicacion 12 bloques | 28,5M | 12 untied | 500K | 0,05627 | no disponible |
| Regresor TabICLv2 oficial | 28,5M | 12 | no disponible | no disponible | no disponible |

Las licencias de los modelos relacionados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte que la etapa 1 por si sola no es un buen regresor sobre tablas reales: solo se entrena con tablas de 1.024 filas.
- Rendimiento inferior al modelo looped y a la replicacion en el prior de etapa 1 (0,05765 frente a 0,05619 y 0,05627 con computo equiparable).
- No hay benchmarks sobre datos reales publicados; los numeros se anadiran tras la evaluacion.
- Sesgos conocidos: no documentados; al entrenarse sobre un prior sintetico graph-SCM, heredara los sesgos de ese generador.
- Riesgo de alucinacion en sentido estadistico: las predicciones fuera del regimen del prior (tablas con mas de 1.024 filas u otras distribuciones) pueden ser poco fiables.
- Limitaciones de contexto e idioma: sin soporte linguistico; el regimen tabular esta acotado a 1-100 caracteristicas y 1.024 filas en entrenamiento.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endorsement; conviene revisar los terminos de los modelos y datos derivados.
- No es un checkpoint final: es un artefacto de investigacion de etapa 1, sin estado del optimizador y pensado para analisis comparativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabloop/untied4-control-tabiclv2-regression-stage1-685k
- Regresor looped (4 bloques atados): https://huggingface.co/tejasvaidhya/looped-tabiclv2-regression-stage1-500k
- Replicacion de 12 bloques: https://huggingface.co/tejasvaidhya/tabiclv2-regression-replication-stage1-500k
