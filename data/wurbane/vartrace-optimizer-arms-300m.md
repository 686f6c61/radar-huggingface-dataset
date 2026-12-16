# WUrbane/vartrace-optimizer-arms-300m

## Resumen

RebindEval · VarTrace · 300M · Component and spectral arms es un conjunto de 42 modelos de 300 millones de parametros publicados por WUrbane como parte del proyecto de investigacion RebindEval. Su proposito no es el despliegue en produccion, sino el estudio empirico de como distintos optimizadores (AdamW y Muon) afectan a la capacidad de un modelo de ejecutar computacion aprendida frente a depender de la memorizacion. Cada modelo parte de un checkpoint de 300M preentrenado con AdamW o con Muon sobre 24.000 millones de tokens y se ajusta durante una epoca en el dataset sintetico VarTrace.

La tarea VarTrace plantea problemas de razonamiento generados por reglas y evalua dos condiciones: Seen (nuevos numeros) y Rebind (nombres entrenados trasladados a roles que nunca ocuparon). Los 42 modelos se organizan en brazos de componentes, donde Muon actualiza un subconjunto de matrices ocultas (W_Q, W_K, W_V, W_O, gate, up, down) y AdamW el resto, y brazos espectrales, donde cada matriz oculta se actualiza con U Sigma^p V^T a partir de la SVD del momento, con p = 0 (Muon ortogonalizado exacto) y p = 1 (conservando los valores singulares).

Su relevancia es metodologica: permite aislar que parte de la ganancia o perdida de un optimizador se debe a la proporcion de parametros actualizados con Muon y al tratamiento del espectro de la actualizacion. No es un modelo de proposito general ni esta pensado para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, hidden size 768, MLP size 3.072, 12 cabezas |
| Parametros totales | 499,0M (302,0M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other / base-model-terms |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de estilo Llama con 32 capas, dimension oculta de 768, MLP de 3.072 y 12 cabezas de atencion, lo que suma 302,0M de parametros sin embeddings y 499,0M en total. Los modelos base son `OptimizerStudy/adamw_300m_4` (fuente AdamW) y `OptimizerStudy/muon_300m_4` (fuente Muon), ambos preentrenados sobre 24.000 millones de tokens. El ajuste se realiza durante una epoca sobre el dataset sintetico `WUrbane/vartrace-v1`.

La innovacion tecnica reside en el diseno experimental. En los brazos de componentes, Muon actualiza un subconjunto de matrices ocultas (desde ninguna, que equivale a AdamW puro, hasta todas, que equivale a Muon puro) y AdamW el resto; la cuota de parametros ocultos bajo Muon varia entre 0, 0,0625, 0,125, 0,25 y 1,0. En los brazos espectrales, todas las matrices ocultas se actualizan con U Sigma^p V^T, donde U Sigma V^T es la SVD del momento: p = 0 corresponde a Muon con ortogonalizacion exacta y p = 1 conserva los valores singulares del momento. Cada brazo se entrena con su propia tasa de aprendizaje (por ejemplo, 1e-4 para AdamW puro, 1e-3 para las variantes con Muon en fuente AdamW y 3e-4 en fuente Muon).

## Capacidades

- Generacion de texto en ingles sobre problemas de razonamiento sinteticos de la tarea VarTrace.
- Ejecucion de computacion aprendida sobre numeros nuevos (condicion Seen).
- Evaluacion de generalizacion de enlaces de variables (condicion Rebind), donde nombres entrenados se reasignan a roles no vistos.
- Razonamiento multi-paso restringido al dominio de las reglas generadas por VarTrace.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multimodales (vision, audio) ni de modo de pensamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion sobre optimizadores: comparar sistematicamente AdamW, Muon y actualizaciones espectrales intermedias sobre una misma arquitectura y presupuesto de datos, usando los 42 brazos como condiciones controladas.
- Estudio de generalizacion frente a memorizacion: evaluar en Seen y Rebind si un modelo ejecuta la regla aprendida o recupera patrones memorizados, gracias al diseno de VarTrace con nombres reasignados.
- Analisis de asignacion de parametros por modulo: determinar si la ganancia de Muon se concentra en las matrices de atencion (W_Q, W_K, W_V, W_O) o en las del MLP (gate, up, down) mediante los brazos de componentes.
- Experimentos de ablacion espectral: usar los brazos con p = 0 y p = 1 para medir el efecto de conservar los valores singulares del momento en la capacidad de rebinding.
- Reproduccion de resultados academicos: el repositorio incluye registros de evaluacion en `WUrbane/rebindeval-results`, lo que permite verificar las conclusiones del paper sobre la brecha ligada a la cuota de parametros bajo Muon.
- Docencia y formacion: servir como ejemplo practico de diseno experimental con modelos pequenos (300M) donde el coste de entrenamiento es asequible y las variables estan aisladas.
- Referencia para ajuste fino controlado: los checkpoints preentrenados de 300M con AdamW y Muon pueden reutilizarse como punto de partida en estudios propios de optimizacion con una unica epoca de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion "Why the Deficit Arises" y al apendice "Update-Level Interventions" del paper de RebindEval para los resultados, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para los 499,0M de parametros, mas la memoria de activaciones y cache KV segun la longitud de contexto.
- En cuantizacion de 8 bits: alrededor de 0,5 GB; en 4 bits: alrededor de 0,25 GB, sin contar activaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien cabe en CPU.
- Opciones de despliegue: transformers (libreria declarada), con conversion potencial a GGUF para llama.cpp u Ollama dado que la arquitectura es tipo Llama; no se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 83,9 GB porque contiene los 42 subdirectorios de modelos; para inferencia solo es necesario descargar el subdirectorio correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/vartrace-optimizer-arms-300m | 499,0M totales (302,0M sin embeddings) | No disponible | Estudio de optimizadores y rebinding de variables | other / base-model-terms | Hugging Face (42 subdirectorios) |
| OptimizerStudy/adamw_300m_4 | 300M (checkpoint base) | No disponible | Checkpoint preentrenado con AdamW | No disponible | Hugging Face |
| OptimizerStudy/muon_300m_4 | 300M (checkpoint base) | No disponible | Checkpoint preentrenado con Muon | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado sobre un dataset sintetico de dominio estrecho (VarTrace); no es adecuado para generacion de texto general ni para tareas fuera de ese dominio.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 300M ajustado una epoca, la fiabilidad fuera de distribucion es baja.
- Sesgos conocidos: no disponibles; el entrenamiento con datos sinteticos en ingles limita su comportamiento a ese idioma y a las reglas del generador.
- Longitud de contexto: no especificada, lo que impide planificar usos con prompts largos.
- Restricciones de licencia: licencia "other" con nombre "base-model-terms"; las condiciones concretas dependen de los terminos de los modelos base y no se detallan en la informacion disponible. Verificar antes de cualquier uso comercial.
- Caveat de produccion: el repositorio agrupa 42 variantes en subdirectorios; es necesario seleccionar el brazo concreto y no cargar el repositorio completo.
- Los modelos estan etiquetados como fine-tune de dos checkpoints base distintos (adamw_300m_4 y muon_300m_4), por lo que hay que identificar la fuente de cada subdirectorio (`pretrain-adamw_...` o `pretrain-muon_...`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-optimizer-arms-300m
- Pagina del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Codigo en GitHub: https://github.com/WenbinWang12/RebindEval
- Coleccion de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset VarTrace v1: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluacion: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_300m_4
