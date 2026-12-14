# WUrbane/vartrace-multipass-130m

## Resumen

VarTrace multipass 130m es una coleccion de 16 modelos de lenguaje de 130 millones de parametros publicada por el usuario WUrbane en Hugging Face. No se trata de un unico modelo, sino de un repositorio experimental que agrupa los resultados del "experimento VarTrace multi-pass": un mismo esquema de entrenamiento (VarTrace v1 E1) ejecutado con 1, 2, 4 y 8 pasadas sobre modelos base preentrenados con AdamW o Muon, y afinados posteriormente con AdamW o Muon. Cada combinacion de preentrenamiento, optimizador de ajuste fino y numero de pasadas genera un subdirectorio independiente con su propio modelo y su propio `EXPORT.json`.

El objetivo del experimento es comparar el efecto del optimizador (AdamW frente a Muon) tanto en la fase de preentrenamiento como en la de ajuste fino, y medir como escala el rendimiento al repetir el mismo curriculum de entrenamiento varias pasadas. Es, por tanto, un artefacto de investigacion sobre optimizadores y schedules de entrenamiento, no un modelo orientado a produccion. La relevancia actual es metodologica: permite reproducir y auditar comparativas controladas de optimizadores sobre una arquitectura pequena y un presupuesto de calculo acotado (ejecutado en GPUs H200).

El tamano de 130 millones de parametros situa estos modelos en la gama pequena, adecuada para experimentacion con recursos limitados. La model card no documenta la longitud de contexto, los idiomas, la licencia ni el dataset de entrenamiento, por lo que la informacion disponible es fundamentalmente de configuracion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer causal (AutoModelForCausalLM); detalles internos no disponibles |
| Parametros totales | 130 millones (segun nombre del repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El repositorio contiene 16 subdirectorios, cada uno con un modelo completo. Todos comparten la misma arquitectura base (un modelo causal de 130M parametros cargable con `AutoModelForCausalLM`) y el mismo bloque de datos de entrenamiento: orden con semilla 20261023 y rotacion k0. La variable experimental es triple: el optimizador usado en el preentrenamiento (AdamW o Muon), el optimizador usado en el ajuste fino (AdamW o Muon) y el numero de pasadas del schedule de ajuste fino (1, 2, 4 u 8).

Los pasos de ajuste fino escalan linealmente con las pasadas: 682 pasos para 1 pasada, 1364 para 2, 2728 para 4 y 5456 para 8. Las tasas de aprendizaje principales varian segun la combinacion: 1e-4 cuando el ajuste fino usa AdamW sobre base AdamW, 3e-5 cuando AdamW se aplica sobre base Muon, 1e-3 cuando Muon se aplica sobre base AdamW y 3e-4 cuando Muon se aplica sobre base Muon. El entrenamiento se ejecuto con precision de matmul fp32 en GPUs H200. No se documentan el numero de tokens de preentrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva basica, propia de un modelo causal de 130M parametros.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking ni ninguna capacidad especial.

## Casos de uso

- Investigacion sobre optimizadores: comparar AdamW y Muon en preentrenamiento y ajuste fino usando los 16 checkpoints como base controlada para reproducir el experimento VarTrace.
- Estudio de schedules de entrenamiento: analizar como afecta repetir el mismo curriculum 1, 2, 4 u 8 pasadas al comportamiento del modelo, manteniendo fijos semilla y rotacion.
- Reproducibilidad de experimentos: cada subdirectorio incluye su `EXPORT.json`, lo que facilita auditar hiperparametros y configuracion exacta de cada ejecucion.
- Prototipado rapido de pipelines de transformers: al ser un modelo de 130M, sirve para validar codigo de carga, tokenizacion e inferencia antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo practico de como estructurar un repositorio con multiples variantes experimentales de un mismo modelo base.
- Pruebas de infraestructura de despliegue: validar integraciones con vLLM, TGI o llama.cpp en un modelo pequeno antes de migrar a produccion con modelos mayores. No se recomienda su uso en tareas de produccion reales por la ausencia de documentacion sobre calidad, idiomas y licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 130M parametros en fp16 ocupa aproximadamente 0,26 GB de pesos; en fp32, unos 0,52 GB. El repositorio completo ocupa 17 GB porque incluye los 16 checkpoints.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para un unico checkpoint; el entrenamiento experimental se realizo en H200.
- Cabe en GPU consumer: si, con amplio margen para un solo subdirectorio.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VarTrace multipass 130m | 130M | no disponible | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| Pythia-160m | 160M | 2048 tokens | Apache 2.0 | Hugging Face |
| OPT-125m | 125M | 2048 tokens | OPT-175B license | Hugging Face |

La comparativa se limita a tamano y licencia, ya que no hay datos de rendimiento publicados para VarTrace. Los tres modelos alternativos cuentan con documentacion completa de entrenamiento, idiomas y benchmarks, a diferencia de este repositorio.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos, toxicidad o calidad del modelo.
- Riesgo elevado de alucinacion y respuestas incoherentes: es un modelo de 130M parametros sin ajuste documentado para instrucciones.
- No se especifican los idiomas soportados; no se puede asumir un buen rendimiento en castellano.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones con contexto largo.
- Es un artefacto de investigacion, no un modelo de produccion; su uso en sistemas reales no esta respaldado por evaluaciones publicadas.
- El repositorio de 17 GB contiene 16 checkpoints; descargar el repo completo puede ser costoso si solo se necesita una variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-130m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
