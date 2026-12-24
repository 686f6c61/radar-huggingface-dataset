# WUrbane/vartrace-optimizer-arms-130m

## Resumen

`WUrbane/vartrace-optimizer-arms-130m` es un repositorio de investigacion publicado por el usuario WUrbane que agrupa 42 modelos Llama de 130M de parametros afinados sobre la tarea sintetica VarTrace, un conjunto de problemas de razonamiento generados por reglas para evaluar el *variable rebinding*. El objetivo es estudiar el benchmark RebindEval: comprobar si un modelo entrenado con una regla ejecuta realmente el computo aprendido o depende de la memorizacion, evaluandolo con numeros nuevos (Seen) y con nombres entrenados trasladados a roles que nunca ocuparon (Rebind).

El interes tecnico reside en que cada submodelo parte de un checkpoint preentrenado con AdamW o con Muon (10B tokens) y se afina durante una epoca variando que matrices ocultas actualiza cada optimizador. En los brazos de componente, Muon actualiza un subconjunto de matrices de atencion y MLP (de ninguna a todas) y AdamW el resto; en los brazos espectrales, todas las matrices ocultas se actualizan con U Sigma^p V^T segun la descomposicion en valores singulares del momento. Esto permite aislar el efecto del optimizador sobre la capacidad de reasignar variables, un fenomeno relevante para entender por que Muon y AdamW divergen en tareas de razonamiento.

El modelo no es un asistente generalista: es un artefacto experimental de 265,6M de parametros totales (134,3M no de embedding) pensado para reproducir y auditar resultados de investigacion sobre optimizadores, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 512, MLP 2.048, 8 cabezas) |
| Parametros totales | 265,6M (134,3M no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | Ingles (segun la model card; el campo de idiomas del repo figura como no disponible) |
| Licencia | other / base-model-terms (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso tipo Llama de 32 capas con tamano oculto de 512, MLP de 2.048 y 8 cabezas de atencion. Cada uno de los 42 modelos parte de uno de dos checkpoints de 130M preentrenados durante 10B tokens: `OptimizerStudy/adamw_130m_4` (fuente AdamW, commit `e904726c24e1`) o `OptimizerStudy/muon_130m_4` (fuente Muon, commit `f28cd92dd492`). El ajuste fino se realiza durante una epoca sobre el dataset sintetico `WUrbane/vartrace-v1`.

La innovacion tecnica esta en el diseno experimental del ajuste fino. En los brazos de componente, Muon actualiza un subconjunto creciente de matrices ocultas (W_Q, W_K, W_V, W_O, gate, up, down) con ratios de parametros ocultos que van de 0 a 1, mientras AdamW actualiza el complemento; los learning rates se escalan por brazo (1e-4 a 1e-3 para fuente AdamW y 3e-5 a 3e-4 para fuente Muon). En los brazos espectrales, todas las matrices ocultas se actualizan con U Sigma^p V^T, donde p = 0 corresponde a Muon con ortogonalizacion exacta y p = 1 conserva los valores singulares del momento. No se reporta uso de RLHF ni DPO; el dataset es sintetico y generado por reglas.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el dominio estrecho de problemas de razonamiento sinteticos de tipo VarTrace (vinculacion y reasignacion de variables).
- Ejecucion de calculo inducido por reglas sobre entradas nuevas (condicion Seen), usada para medir si el modelo generaliza mas alla de los numeros vistos en entrenamiento.
- Evaluacion de variable rebinding: el modelo es expuesto a nombres entrenados en roles no vistos (condicion Rebind) para detectar memorizacion frente a ejecucion del algoritmo.
- Servido como `text-generation` mediante transformers y compatible con endpoints (`endpoints_compatible`).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito documentados.
- Multilingue: no disponible; la model card declara unicamente ingles.

## Casos de uso

- Reproduccion de experimentos sobre optimizadores: cargar los 42 submodelos y comparar las metricas Seen y Rebind para verificar la afirmacion del paper de que la brecha entre Muon y AdamW sigue la proporcion de parametros actualizada por Muon.
- Investigacion sobre generalizacion frente a memorizacion: usar el par Seen/Rebind como sonda controlada para estudiar si un modelo pequeno ejecuta un algoritmo o lo memoriza.
- Estudio de actualizaciones espectrales: analizar los brazos p = 0 y p = 1 para medir el efecto de conservar los valores singulares del momento en la capacidad de rebinding.
- Auditar la interaccion entre preentrenamiento y ajuste fino: comparar los brazos con fuente AdamW frente a fuente Muon bajo el mismo regimen de ajuste.
- Formacion y docencia: ejemplo reproducible y de bajo coste (130M) para explicar por que dos optimizadores convergen a soluciones distintas en la misma tarea.
- Base para extensiones: partir de un brazo concreto (por ejemplo `pretrain-adamw_arm-all`) como checkpoint afinado para nuevas pruebas de reasignacion de variables o de curricula sinteticos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El repositorio referencia el dataset de registros de evaluacion `WUrbane/rebindeval-results` y las secciones del paper sobre la brecha entre optimizadores, pero las cifras concretas de Seen y Rebind no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,53 GB solo por pesos (265,6M parametros x 2 bytes), mas overhead de activaciones y contexto.
- En cuantizacion de 8 bits: alrededor de 0,27 GB de pesos; en 4 bits, alrededor de 0,14 GB. No se publican pesos GGUF, pero el modelo puede convertirse a partir de safetensors.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) ejecuta el modelo con holgura; tambien A100 o H100 si se evalua en lote.
- Cabe con facilidad en GPU consumer e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (libreria declarada), servidor de endpoints compatibles; vLLM, llama.cpp, Ollama o TGI mediante conversion no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio ocupa 44,6 GB porque contiene 42 submodelos; cargar un brazo concreto solo requiere su subcarpeta (`pretrain-<source>_arm-<arm>`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WUrbane/vartrace-optimizer-arms-130m` (este) | 265,6M totales (134,3M no embedding) | no disponible | Razonamiento sintetico VarTrace (RebindEval) | other / base-model-terms | Hugging Face, 42 submodelos |
| `OptimizerStudy/adamw_130m_4` | 130M | no disponible | Preentrenamiento general (10B tokens) | no disponible | Hugging Face |
| `OptimizerStudy/muon_130m_4` | 130M | no disponible | Preentrenamiento general (10B tokens) | no disponible | Hugging Face |
| Otros modelos Llama de ~130M (p. ej. TinyLlama-like) | rango 100-150M | no disponible | Generacion de texto general | no disponible | no disponible en la informacion proporcionada |

La comparativa relevante es interna al propio estudio: los dos checkpoints base y los 42 brazos se diferencian unicamente por el optimizador y por el conjunto de matrices actualizadas, lo que permite una comparacion controlada. Frente a modelos generalistas de tamano similar, este repositorio no esta pensado para tareas abiertas de generacion.

## Limitaciones y advertencias

- Modelo de investigacion de dominio estrecho: no debe usarse como asistente generalista; su entrenamiento se limita a problemas sinteticos de VarTrace en ingles.
- Riesgo de memorizacion: el proposito del benchmark es precisamente detectar si el modelo memoriza; parte de los brazos pueden resolver el conjunto Seen sin ejecutar realmente la regla.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Licencia `other` con nombre `base-model-terms`: las condiciones exactas dependen de los terminos de los modelos base `OptimizerStudy/adamw_130m_4` y `OptimizerStudy/muon_130m_4`, que no se detallan en la informacion disponible; comprobar antes de cualquier uso comercial.
- El repositorio pesa 44,6 GB por incluir 42 submodelos; descargar el repo completo es innecesario para usar un brazo concreto.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni benchmarks numericos en la informacion disponible.
- Sin informacion sobre sesgos; al ser un modelo entrenado sobre datos sinteticos en ingles, no se espera cobertura multilingue ni robustez fuera del dominio.
- Los tags incluyen `endpoints_compatible`, pero no hay informacion sobre latencia, throughput ni estabilidad en despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-optimizer-arms-130m
- Dataset de entrenamiento: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Coleccion de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Pagina del proyecto: https://wenbinwang12.github.io/RebindEval/
- Codigo en GitHub: https://github.com/WenbinWang12/RebindEval
- Modelo base (fuente AdamW): https://huggingface.co/OptimizerStudy/adamw_130m_4
- Modelo base (fuente Muon): https://huggingface.co/OptimizerStudy/muon_130m_4
- Subcarpetas de brazos, por ejemplo: https://huggingface.co/WUrbane/vartrace-optimizer-arms-130m/tree/main/pretrain-adamw_arm-none y https://huggingface.co/WUrbane/vartrace-optimizer-arms-130m/tree/main/pretrain-adamw_arm-all
