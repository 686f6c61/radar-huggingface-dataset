# sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure

## Resumen

RUA-Compiler-Qwen3.5-9B-V8-Pure es un checkpoint de ajuste fino supervisado (SFT) de Qwen3.5-9B orientado a robótica y vision-lenguaje, publicado por el usuario sniper-qian en Hugging Face. Su propósito es adaptar un modelo de lenguaje multimodal ya entrenado para emitir llamadas a herramientas de robot (tool calls), es decir, traducir instrucciones y observaciones visuales en decisiones accionables para un agente robótico.

El ajuste se realizó sobre el dataset FlyCole/RoboTwin-Fast-RUA-SFT-45-V8-Pure, compuesto por 3.876 decisiones extraídas de 450 trayectorias internas, con un conjunto de validación de 174 decisiones y 22.377 tokens supervisados. Durante el entrenamiento se actualizó el modelo de lenguaje y se mantuvo congelado el codificador de visión, lo que preserva las capacidades visuales del modelo base mientras se especializa la parte textual para la tarea de compilación de acciones robóticas.

El modelo es relevante como ejemplo de especialización vertical de un LLM multimodal de ~9.000 millones de parámetros para control robótico mediante tool calling, con licencia Apache 2.0. No obstante, la model card advierte de que el checkpoint final presenta una pérdida de validación de 0,943986, muy superior al mínimo registrado (0,446265 en el paso 122), y de que el éxito en bucle cerrado requiere una evaluación separada que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) derivado de Qwen3.5-9B; codificador de visión congelado durante el SFT |
| Parametros totales | ~9.000 millones (heredados del modelo base Qwen3.5-9B; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería transformers; el repositorio aparece con tamaño 0.0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de aproximadamente 9.000 millones de parámetros con codificador de visión. El ajuste fino supervisado actualizó únicamente los pesos del modelo de lenguaje y mantuvo congelado el codificador de visión, de modo que la adaptación se concentra en la generación de llamadas a herramientas robóticas a partir de las representaciones visuales y textuales del modelo base.

El entrenamiento se realizó sobre 3.876 decisiones procedentes de 450 trayectorias internas, con 174 decisiones de validación que suman 22.377 tokens supervisados. Se completaron 610 pasos de optimizador distribuidos en diez épocas. La validación final se reanudó desde el checkpoint guardado en el paso 610 tras un error de CUDA. La pérdida de tokens de validación del checkpoint final es 0,943986, mientras que el mínimo registrado fue 0,446265 en el paso 122; ese checkpoint intermedio solo aparece en las métricas y no se distribuye. El conjunto de validación incluye una demostración completa y 29 prefijos auditados de tareas vistas. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de llamadas a herramientas (tool calling) para control robótico, orientada a compilar instrucciones en decisiones accionables.
- Procesamiento vision-lenguaje: el modelo base incluye codificador de visión congelado, por lo que conserva la capacidad de interpretar observaciones visuales.
- Razonamiento multimodal para planificación de acciones a partir de instrucciones y contexto visual.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Generación de texto general y código: heredadas del modelo base, aunque no se documentan específicamente para este checkpoint.

## Casos de uso

- Control de brazos robóticos en tareas de manipulación: el modelo traduce una instrucción en lenguaje natural y la observación visual en una secuencia de llamadas a herramientas (tool calls) que el controlador del robot ejecuta. Es adecuado porque el SFT se realizó específicamente sobre decisiones de trayectorias robóticas del dataset RoboTwin.
- Compilación de instrucciones en acciones de bajo nivel: en un pipeline de robótica, el modelo actúa como capa intermedia entre el planificador de alto nivel y el controlador de bajo nivel, emitiendo llamadas estructuradas en lugar de texto libre.
- Evaluación de políticas de imitación: el checkpoint puede servir como política de referencia en experimentos de aprendizaje por imitación, comparando sus decisiones con las de un experto en el mismo entorno.
- Investigación en SFT de modelos multimodales para robótica: el repositorio incluye métricas completas por paso (pérdida de entrenamiento, validación, tasa de aprendizaje, norma del gradiente y tiempos), lo que lo convierte en un caso de estudio reproducible para analizar el sobreajuste en SFT de vision-lenguaje.
- Prototipado de agentes robóticos con tool calling: al estar etiquetado como endpoints_compatible y usar la librería transformers, puede desplegarse tras un endpoint de inferencia compatible para pruebas de integración con frameworks de agentes.
- Análisis de degradación por sobreajuste: la curva de validación (mínimo en el paso 122, degradación hasta el paso 610) permite estudiar estrategias de early stopping y selección de checkpoints en tareas de robótica.
- Generación de datos sintéticos de decisiones robóticas: en entornos simulados, el modelo puede proponer llamadas a herramientas que luego se filtran y auditan antes de incorporarse a un dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de pérdida de tokens en validación durante el entrenamiento:

| Paso | Época | Pérdida de tokens (validación) |
|---:|---:|---:|
| 61 | 1 | 0,475160 |
| 122 | 2 | 0,446265 |
| 183 | 3 | 0,450588 |
| 244 | 4 | 0,511632 |
| 305 | 5 | 0,606658 |
| 366 | 6 | 0,750486 |
| 427 | 7 | 0,829108 |
| 488 | 8 | 0,896452 |
| 549 | 9 | 0,938099 |
| 610 | 10 | 0,943986 |

La propia model card advierte de que la pérdida offline mide la predicción sobre demostraciones retenidas y que el éxito del robot en bucle cerrado requiere una evaluación separada, que no se proporciona.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de ~9.000 millones de parámetros en precisión completa (FP16/BF16) se requerirían aproximadamente 18 GB de VRAM solo para pesos; en cuantización de 8 bits, alrededor de 9-10 GB, y en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones generales basadas en el tamaño del modelo base, no datos publicados para este checkpoint.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo, cabría esperar ejecución en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A10G, L4) en cuantización, y en A100/H100 para precisión completa, pero no se documenta.
- Cabe en GPU de consumo: no confirmado; en cuantización de 4-8 bits sería viable en GPUs de consumo con 16-24 GB, sujeto a verificación.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (etiqueta endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El repositorio incluye registros de tiempos del entrenamiento (metrics/timing.jsonl), pero no de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el único punto de comparación documentado es el propio modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RUA-Compiler-Qwen3.5-9B-V8-Pure | ~9.000 M | no disponible | Apache 2.0 | Hugging Face (repo de 0.0 GB en la consulta) |
| Qwen3.5-9B (base) | ~9.000 M | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de robótica vision-lenguaje | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sobreajuste evidente: la pérdida de validación del checkpoint final (0,943986) es más del doble del mínimo registrado (0,446265 en el paso 122), lo que sugiere degradación de la generalización en las épocas finales. El checkpoint con mejor validación no se distribuye.
- Validación limitada: el conjunto de validación consta de una demostración completa y 29 prefijos auditados de tareas vistas, por lo que la capacidad de generalización a tareas no vistas no está demostrada.
- Sin evaluación en bucle cerrado: la model card indica explícitamente que el éxito del robot en bucle cerrado requiere una evaluación separada que no se ha publicado. La pérdida offline no es un indicador fiable de éxito robótico.
- Repositorio incompleto en el momento de la consulta: el tamaño del repositorio es 0.0 GB y la model card indica que los pesos de inferencia finales se estaban subiendo, por lo que el checkpoint podría no ser descargable o estar incompleto.
- Idiomas no especificados: no se documentan los idiomas soportados.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado específicamente; en tareas de tool calling robótico, una llamada a herramienta incorrecta puede traducirse en una acción física errónea, por lo que se recomienda validación y límites de seguridad en el controlador.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; los pesos han sido modificados respecto al modelo base.
- Uso en producción: no se recomienda sin una evaluación propia en el entorno robótico objetivo, dado el sobreajuste observado y la ausencia de métricas de éxito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sniper-qian/RUA-Compiler-Qwen3.5-9B-V8-Pure
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/FlyCole/RoboTwin-Fast-RUA-SFT-45-V8-Pure
- Métricas completas: metrics/metrics.zip (en el repositorio del modelo)
- Métricas por paso: metrics/metrics.csv (en el repositorio del modelo)
- Registros de tiempos: metrics/timing.jsonl (en el repositorio del modelo)
- Métricas SwanLab: metrics/swanlab.jsonl (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
