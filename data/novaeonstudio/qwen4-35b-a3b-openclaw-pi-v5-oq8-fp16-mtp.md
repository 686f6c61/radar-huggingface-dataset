# NovaeonStudio/Qwen4-35B-A3B-OpenClaw-Pi-v5-oQ8-fp16-mtp

## Resumen

Qwen4-35B-A3B-OpenClaw-Pi-v5-oQ8-fp16-mtp es un checkpoint cuantizado y ajustado de forma comunitaria sobre Qwen/Qwen4-35B-A3B, publicado por NovaeonStudio para ejecución local en Apple Silicon mediante la librería MLX. El modelo parte de una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (según la nomenclatura A3B del modelo base), y ha sido adaptado con un LoRA de agente (jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA) orientado a selección y ejecución de herramientas en flujos de trabajo con agentes.

La build combina cuantización de 8 bits (oQ8) con capas en FP16 y soporte nativo de MTP (multi-token prediction), lo que la hace adecuada para despliegues en equipos con memoria unificada grande (el autor reporta pruebas en un Apple M5 Max con 128 GB). Su relevancia actual es acotada: es un experimento de la comunidad que mide si un ajuste fino orientado a agentes mejora la tasa de finalización de tareas reales frente al modelo base cuantizado, no un lanzamiento oficial de Qwen ni de OpenClaw.

El propio autor documenta con honestidad que la mejora sobre el modelo base es marginal (una tarea adicional resuelta de 762 intentos, intervalo de confianza que incluye cero) y que su modelo de producción privado (RL1 Seat) supera ampliamente a esta versión pública. El checkpoint se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, según tag `qwen4_moe`; soporte nativo de MTP (multi-token prediction) |
| Parametros totales | 35B según la nomenclatura del modelo base (recuento no verificado por Hugging Face) |
| Parametros activos | ~3B por token según la nomenclatura A3B del modelo base (no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8 (8 bits) con capas en FP16; layout de cuantización propio de oMLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX; repo de 63,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con mezcla de expertos en el que solo se activa una fracción de los parámetros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Sobre esa base se aplica un LoRA de agente (Qwen4-35B-A3B-Pi-Agent-LoRA) y después se cuantiza a 8 bits con capas residuales en FP16, manteniendo el soporte nativo de MTP para decodificación multi-token. El formato está optimizado para oMLX 0.8.7 en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si el ajuste LoRA empleó RLHF, DPO u otro método de alineamiento. El autor describe el proceso de fusión y reconstrucción en archivos auxiliares del repo (`merge.json`, `build.py`, `SHA256SUMS`), pero no detalla hiperparámetros del ajuste. La evaluación se realizó con temperatura 1.0, esfuerzo de razonamiento bajo, hasta 16 pasos de agente y un presupuesto de generación de 4.096 tokens.

## Capacidades

- Generación de texto y razonamiento en el contexto de tareas de agente (el modelo base es multimodal image-text-to-text, según el pipeline declarado).
- Tool calling y function calling: la adaptación Pi v5 está orientada específicamente a selección de herramientas, ejecución de llamadas y recuperación de errores; el autor reporta 2 llamadas inválidas frente a 4 del modelo base en 762 intentos.
- Ejecución de agentes multi-paso: hasta 16 pasos por intento en la evaluación, con tareas de edición de archivos, scripts CLI, consultas SQL, comparación de configuraciones y análisis de logs.
- Capacidad de abstención: el modelo puede decidir no actuar cuando no existe herramienta adecuada, aunque el autor señala que en esta versión empeora respecto al base (50/60 frente a 56/60).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible; la evaluación usa "reasoning effort low" sin más detalle.
- Decodificación multi-token (MTP) nativa para reducir latencia de generación.

## Casos de uso

- Agentes de edición de código en local: el modelo puede leer un archivo, localizar una línea única, aplicar un cambio y verificar el resultado, integrándose en flujos de trabajo sobre repositorios en una máquina Apple Silicon con memoria unificada suficiente.
- Automatización de tareas CLI y scripting: la evaluación muestra mejoras en familias como `config diff` (60/60 frente a 45/60) y `sql join` (56/60 frente a 52/60), lo que lo hace útil para agentes que comparan archivos de configuración o construyen consultas.
- Asistentes de desarrollo con tool calling: al soportar function calling y mantener un formato de llamadas estable (0 llamadas malformadas en la evaluación), puede integrarse como backend de agentes que invocan herramientas de sistema de forma estructurada.
- Análisis de logs y extracción de datos: familias como `log count`, `log forensics` y `regex extract` obtienen 15/15 en la evaluación, por lo que es adecuado para pipelines de inspección de logs y extracción con expresiones regulares.
- Prototipado de agentes en Apple Silicon: al estar empaquetado en MLX con oQ8 y MTP, permite probar agentes localmente en Mac sin GPU dedicada, con un consumo de memoria contenido respecto a un modelo denso equivalente.
- Evaluación comparativa de ajustes LoRA: el repo incluye scripts de reconstrucción y auditoría de fusión, útil para equipos que quieran reproducir el pipeline de cuantización y evaluar variantes de adaptadores sobre el mismo base.
- Agentes con presupuesto de salida reducido: el modelo genera un 14,3% menos de tokens por intento (529,1 frente a 617,6), lo que puede interesar en escenarios donde el coste por token o el límite de contexto de salida sea restrictivo, aunque el autor advierte que menos tokens no implica mejor calidad.

## Benchmarks y rendimiento

Los datos provienen de la suite privada del autor: 254 tareas en 30 familias, tres muestras por tarea y modelo (2.286 intentos totales), ejecutada en Apple M5 Max de 128 GB con oMLX 0.8.7. La comparación se hace contra el checkpoint de control Qwen4-35B-A3B-oQ8-fp16-mtp (mismo layout de cuantización) y contra un modelo privado RL1 Seat que no se distribuye.

| Metrica | Qwen4 oQ8 (control) | OpenClaw Pi v5 | RL1 Seat (privado) |
|---|---|---|---|
| Intentos completados | 87,66% | 87,80% | 95,14% |
| Siete familias mas duras (420 intentos) | 78,6% | 79,0% | 91,7% |
| Intentos que alcanzan el limite de pasos | 3 | 3 | 1 |
| Exito sin alcanzar el limite | 667/762 | 667/762 | 724/762 |
| Llamadas de herramienta invalidas | 4 | 2 | 0 |
| Llamadas malformadas | 0 | 0 | 0 |
| Media de llamadas por intento | 3,23 | 3,2 | 2,87 |
| Media de tokens de salida por intento | 617,6 | 529,1 | 521,8 |
| Desvios a shell | 211 | 157 | 143 |
| Comprobaciones de regresion separadas | 40/43 | 40/43 | 40/43 |

La diferencia agregada entre Pi v5 y el control es de un intento adicional (669 frente a 668 de 762), con intervalo bootstrap pareado del 95% de -2,76 a +3,15 puntos porcentuales; el autor indica explícitamente que el intervalo incluye cero y que no se establece un cambio fiable en la tasa de resolución. Por familia, las mayores ganancias están en `config diff` (+15), `sql join` (+4) y `cli script` (+2), y los mayores retrocesos en `topo order` (-10), `abstain` (-6) y `spec impl` (-2). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repo ocupa 63,0 GB en safetensors; el peso en memoria al cargar en MLX será del orden de esa cifra, aunque no se especifica el pico exacto de VRAM/memoria unificada.
- Entorno de referencia del autor: Apple M5 Max con 128 GB de memoria unificada y oMLX 0.8.7. No se reportan pruebas en GPU NVIDIA ni AMD.
- No cabe en GPU de consumo con 24 GB (RTX 4090) ni en configuraciones de 32-48 GB sin cuantización adicional; el formato oQ8 con capas FP16 está pensado para memoria unificada de gama alta en Apple Silicon.
- Opciones de despliegue: MLX y oMLX son las únicas soportadas de forma nativa según los tags y la librería declarada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta reducción de tokens de salida por intento (14,3%), y advierte que esto mide longitud de salida, no latencia ni consumo energético.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenClaw-Pi-v5 (este) | 35B totales / ~3B activos (no verificado) | No disponible | 87,80% (669/762) | Apache 2.0 | Hugging Face, público |
| Qwen4-35B-A3B-oQ8-fp16-mtp (control) | 35B totales / ~3B activos (no verificado) | No disponible | 87,66% (668/762) | Apache 2.0 (según base) | Hugging Face, público |
| RL1 Seat (privado) | No disponible | No disponible | 95,14% (725/762) | No disponible | Privado, no distribuido |

La comparación con modelos de otras familias (Llama, Mistral, DeepSeek) no está disponible en la información proporcionada. El autor advierte que sus resultados describen su propia carga de trabajo y no constituyen un ranking general.

## Limitaciones y advertencias

- La mejora sobre el modelo base cuantizado no es estadísticamente significativa según el propio intervalo de confianza del autor (incluye cero); no debe asumirse una ganancia de fiabilidad.
- Retrocesos claros en familias concretas: `topo order` (36/60 frente a 46/60), `abstain` (50/60 frente a 56/60) y `spec impl` (13/15 frente a 15/15). El autor recomienda mantener comprobaciones de permisos separadas para acciones con consecuencias.
- El modelo genera menos tokens por intento, pero el autor advierte que menos llamadas o tokens no implican mejor calidad: un modelo puede detenerse antes de tiempo.
- La evaluación se limita a 30 familias de tareas de agente en un entorno Apple Silicon con oMLX; no hay datos de MMLU, HumanEval, GSM8K ni de rendimiento multilingüe.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión ni evaluaciones multimodales; no asumir visión sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA tienen sus propias condiciones que conviene revisar antes de producción.
- Es una build comunitaria, no oficial de Qwen, OpenClaw ni Apple; el autor lo indica explícitamente.
- El checkpoint distribuido es Pi v5, no RL1 Seat; no confundir los resultados.
- El recuento de parámetros de Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-OpenClaw-Pi-v5-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de agente: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Checkpoint de control: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Sitio del autor: https://novaeon.studio/
- Archivos auxiliares citados en la model card: `results.json`, `merge.json`, `build.py`, `SHA256SUMS` (en el repositorio del modelo)
