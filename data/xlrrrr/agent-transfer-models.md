# xlrrrr/agent-transfer-models

## Resumen

`xlrrrr/agent-transfer-models` es un repositorio de investigación publicado por el usuario `xlrrrr` que contiene dos instantáneas de entrenamiento de un modelo derivado de `Qwen/Qwen3.5-9B`. El objetivo declarado de los experimentos es comparar la supervisión general frente a un esquema en el que la mitad de los tokens supervisados provienen de código, junto con estados de optimizador de ejecuciones de "math proposer". No se distribuye un modelo nuevo completo: el repositorio almacena deltas sin pérdida contra una revisión concreta del modelo base (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`).

Cada instantánea cubre 64 pasos de optimización con 32.768 tokens supervisados por paso, y se divide en cuatro shards por instantánea (8 shards en total, 7,8 GB de repositorio). Los deltas usan un formato propietario denominado "RSIBF16 v1" que debe reconstruirse con un script `decode.py` basado en Python, NumPy y PyArrow antes de poder generar un archivo safetensors utilizable.

Su relevancia es acotada: se trata de artefactos experimentales con 0 descargas y 0 likes en el momento de la ficha, sin licencia especificada, pensados para reproducir una comparativa interna de datos de supervisión y no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B (detalles especificos no disponibles) |
| Parametros totales | ~9B (heredados del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los deltas son RSIBF16 v1 sin perdida; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Deltas RSIBF16 v1 (4 shards por instantanea); safetensors tras reconstruccion con `decode.py` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y se entrena mediante ajuste fino supervisado sobre el que se aplican esquemas de refuerzo (etiqueta `reinforcement-learning` en el repositorio). Los experimentos documentados son dos instantaneas comparativas: una con supervisión general y otra en la que el 50 % de los tokens supervisados provienen de código. Ambas se ejecutan durante 64 pasos de optimización, con 32.768 tokens supervisados en cada paso, lo que equivale a unos 2,1 millones de tokens supervisados por instantánea.

La innovación técnica no reside en la arquitectura, sino en el método de distribución: los pesos se publican como diferencias sin pérdida (RSIBF16 v1) respecto a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del modelo base, lo que reduce el tamaño del repositorio pero obliga a un paso de reconstrucción con `python decode.py BASE_DIRECTORY DELTA_FILE OUTPUT_SAFETENSORS` para cada shard. Además, se incluyen directorios separados con los estados del optimizador de las ejecuciones de "math proposer". No se documentan detalles sobre composición del dataset, etapas de RLHF/DPO ni hiperparámetros adicionales.

## Capacidades

- Generacion de texto en el dominio del modelo base (Qwen/Qwen3.5-9B); no se documentan capacidades adicionales verificadas.
- Se experimenta con distribucion de tokens de codigo en la supervision, pero no se reporta una evaluacion especifica de generacion de codigo.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado), pese al nombre del repositorio.
- Capacidades multilingues: no disponibles (no documentadas).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de mezcla de datos de supervision: el repositorio permite reconstruir las dos instantaneas y comparar el efecto de sustituir el 50 % de los tokens supervisados por codigo frente a supervision general, durante 64 pasos con 32.768 tokens por paso.
- Investigacion sobre estados de optimizador en "math proposer": los directorios con estados permiten inspeccionar o reanudar ejecuciones de propuesta matematica, aunque no se documentan resultados.
- Estudio de formatos de distribucion de deltas: el esquema RSIBF16 v1 sirve como caso practico para evaluar tecnicas de diffs sin perdida frente a una revision fija del modelo base.
- Analisis de trazabilidad de revisiones: cada instantanea queda ligada a la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen3.5-9B, lo que facilita auditorias de reproducibilidad.
- Evaluacion interna de pipelines de decodificacion (Python + NumPy + PyArrow): el script `decode.py` permite validar flujos de reconstruccion antes de cargar checkpoints PyTorch.
- Base de partida para experimentos propios de ajuste fino: una vez reconstruido el safetensors, puede usarse como punto de partida en investigacion sobre datos de codigo, siempre que se aclare la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (~9B) y siguiendo practicas habituales, la inferencia en fp16 requeriria del orden de 18-20 GB de VRAM, y en cuantizacion de 4 bits del orden de 6-8 GB; estas cifras son estimaciones orientativas, no datos publicados.
- GPU recomendadas: no disponibles. Para reconstruccion y carga de checkpoints de ~9B se suelen usar A100 40/80 GB, H100 80 GB o RTX 4090 24 GB en fp16; no confirmado por el autor.
- Cabe en GPU de consumo: probable en GPUs de 24 GB (RTX 3090/4090) en fp16 tras reconstruccion; en 4 bits cabria en GPUs de 8-12 GB; no confirmado.
- Opciones de despliegue: no disponibles. El repositorio solo documenta la reconstruccion de pesos con Python (`decode.py`) y la carga de checkpoints PyTorch con herramientas de confianza en modo restringido; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlrrrr/agent-transfer-models | ~9B (base Qwen3.5-9B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas, deltas RSIBF16 |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros deltas o checkpoints de investigacion de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks, evaluaciones o metricas de rendimiento publicadas.
- Sin licencia declarada: no puede asumirse uso comercial; ademas, la licencia final depende de la del modelo base Qwen/Qwen3.5-9B.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma o contexto.
- Los pesos no se distribuyen directamente: requieren reconstruccion con `decode.py` (Python, NumPy, PyArrow) y un formato propietario (RSIBF16 v1) que puede dificultar la portabilidad.
- La carga de checkpoints PyTorch se indica como restringida a herramientas de confianza en modo restringido, lo que implica riesgos de seguridad si se usan scripts no auditados.
- El repositorio esta vinculado a una revision concreta del modelo base; si esa revision no esta disponible, la reconstruccion puede fallar.
- 0 descargas y 0 likes en el momento de la ficha: proyecto en fase muy temprana, sin validacion comunitaria.
- El nombre del repositorio sugiere capacidades de agente, pero no hay evidencia documentada que las respalde.

## Enlaces

- Hugging Face: https://huggingface.co/xlrrrr/agent-transfer-models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision base citada: `c202236235762e1c871ad0ccb60c8ee5ba337b9a` (https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a)
- No se encontraron papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
