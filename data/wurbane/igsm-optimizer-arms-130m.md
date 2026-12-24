# WUrbane/igsm-optimizer-arms-130m

## Resumen
`WUrbane/igsm-optimizer-arms-130m` es una familia de 14 modelos de 130M de parametros publicados por el usuario WUrbane como parte de RebindEval, un benchmark de investigacion sobre el desajuste (*misbinding*) entre variables en modelos de razonamiento entrenados con reglas. El objetivo es determinar si un modelo ajustado en problemas de razonamiento generados por reglas ejecuta realmente el computo aprendido o si depende de la memorizacion, evaluando su comportamiento ante numeros nuevos (Seen) y ante nombres entrenados desplazados a roles que nunca ocuparon (Rebind).

Cada uno de los 14 modelos parte de un checkpoint de 130M preentrenado con AdamW o con Muon y se ajusta durante una epoca sobre la tarea iGSM. Las variantes "component arm" asignan Muon a un subconjunto de matrices ocultas de atencion y MLP mientras AdamW actualiza el resto; las variantes "spectral arm" actualizan todas las matrices ocultas mediante U Σ^p V^T, donde p controla la conservacion de los valores singulares del momento (p = 0 equivale a Muon con ortogonalizacion exacta y p = 1 conserva los valores singulares).

Su relevancia es metodologica: permite comparar optimizadores (Muon frente a AdamW) a nivel de actualizacion y no solo de resultado final, en un modelo pequeno y con arquitectura Llama (32 capas, hidden size 512, MLP 2.048, 8 cabezas, 134,3M parametros no de embedding y 265,6M totales). No es un modelo orientado a produccion generalista, sino un artefacto experimental de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas, hidden size 512, MLP 2.048, 8 cabezas |
| Parametros totales | 265,6M (134,3M no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | other / base-model-terms (licencia "other" etiquetada como base-model-terms) |
| Formato de pesos | safetensors (libreria transformers; subcarpetas completas con config, tokenizer y EXPORT.json) |

## Arquitectura y entrenamiento
La arquitectura es Llama estandar de 130M: 32 capas, dimension oculta 512, MLP de 2.048 y 8 cabezas de atencion, con 134,3M de parametros no de embedding y 265,6M totales. El preentrenamiento de los modelos fuente (`OptimizerStudy/adamw_130m_4` y `OptimizerStudy/muon_130m_4`) se realizo sobre 10B de tokens, empleando AdamW en un caso y Muon en el otro.

El ajuste fino de los 14 modelos se hizo durante una epoca sobre la tarea iGSM, con problemas de razonamiento generados por reglas. En los brazos de componente, Muon actualiza un subconjunto de matrices ocultas y AdamW el resto, con proporciones documentadas: `muon_qk` (W_Q, W_K; 12,5 % de los parametros ocultos), `muon_vo` (W_V, W_O; 12,5 %), `muon_ffn` (todas las matrices MLP; 75 %) y `muon_vo_ffn` (87,5 %). En los brazos espectrales, todas las matrices ocultas se actualizan con U Σ^p V^T reescalado a la misma norma de Frobenius, con p = 0 (U V^T, ortogonalizacion exacta), p = 0,5 y p = 1 (valores singulares del momento). Los learning rates varian segun brazo y fuente (por ejemplo, 1e-3 para AdamW source en los brazos de componente y 3e-4 para Muon source). No se documenta el uso de RLHF, DPO ni tecnicas de post-entrenamiento adicionales.

## Capacidades
- Generacion de texto autorregresiva con modelos transformers compatibles con `AutoModelForCausalLM`.
- Razonamiento sobre problemas generados por reglas (tarea iGSM), orientado a evaluar vinculacion de variables y generalizacion ante numeros nuevos.
- Capacidad evaluativa de "rebinding": manejar nombres entrenados en roles distintos de los vistos durante el entrenamiento.
- Soporte multiligue: solo ingles documentado.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Investigacion sobre optimizadores: comparar Muon frente a AdamW en un mismo modelo y tarea, usando los 14 checkpoints como material reproducible para estudiar como se distribuye el efecto del optimizador segun el subconjunto de matrices actualizado.
- Estudio de fiabilidad de modelos de razonamiento: evaluar si un modelo pequeno resuelve problemas por ejecucion del algoritmo aprendido o por memorizacion, comparando los conjuntos Seen y Rebind.
- Analisis de actualizaciones espectrales: usar los brazos `spectral_p0`, `spectral_p05_tuned` y `spectral_p1_tuned` para estudiar el efecto de conservar o eliminar los valores singulares del momento en tareas de razonamiento.
- Reproducibilidad de resultados: cargar cualquiera de los 14 checkpoints con su subcarpeta y `EXPORT.json` para replicar las mediciones del benchmark a bajo coste computacional, dado el tamano de 130M.
- Pruebas de infraestructura de entrenamiento: utilizar estos modelos y el dataset sintetico `WUrbane/rebindeval-igsm-v1` como banco de pruebas para pipelines de fine-tuning y evaluacion.
- Docencia y experimentacion en optimizacion: explicar de forma practica diferencias entre ortogonalizacion de momentos y AdamW en un modelo lo bastante pequeno para ejecutarse en una GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (fp32, aproximadamente 1,06 GB por 265,6M de parametros) alrededor de 1,1 GB mas overhead; en fp16/bf16 aproximadamente 0,53 GB; en cuantizacion de 4 bits seria inferior a 0,2 GB, aunque no se documentan cuantizaciones oficiales.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso GPUs de portatil) y en CPU para inferencia con llama.cpp u Ollama si se convierte el modelo, conversión no oficialmente documentada.
- Despliegue compatible con transformers; opciones como vLLM o TGI son tecnicamente posibles por tratarse de arquitectura Llama, aunque no se mencionan en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WUrbane/igsm-optimizer-arms-130m` | 265,6M (134,3M no embedding) | no disponible | sin benchmarks publicados | other (base-model-terms) | Hugging Face, 14 subcarpetas |
| `OptimizerStudy/adamw_130m_4` | 130M (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| `OptimizerStudy/muon_130m_4` | 130M (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

Se indica "no disponible" en el resto de alternativas comparativas por no existir datos en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion de 130M entrenado sobre una tarea sintetica (iGSM); no es apto para generacion generalista ni para uso en produccion fuera del contexto evaluativo.
- Solo ingles documentado.
- Riesgo de alucinacion inherente a modelos pequenos sin post-entrenamiento documentado; no hay evaluaciones de seguridad publicadas.
- Licencia "other" con condiciones base-model-terms; es necesario revisar los terminos del autor y de los modelos base antes de cualquier uso comercial.
- La longitud de contexto no se documenta; no debe asumirse una ventana amplia.
- La puntuacion y el rendimiento en tareas externas no estan publicados; no deben extrapolarse resultados a partir del tamano.
- No se documentan versiones cuantizadas ni formatos GGUF oficiales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WUrbane/igsm-optimizer-arms-130m
- Project page RebindEval: https://wenbinwang12.github.io/RebindEval/
- Repositorio de codigo: https://github.com/WenbinWang12/RebindEval
- Coleccion de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_130m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_130m_4
