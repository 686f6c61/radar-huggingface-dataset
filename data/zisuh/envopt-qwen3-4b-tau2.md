# zisuh/EnvOpt-Qwen3-4B-Tau2

## Resumen

EnvOpt-Qwen3-4B-Tau2 es un checkpoint de Qwen3-4B-Instruct-2507 afinado mediante EnvOpt, un método de aprendizaje por refuerzo que mejora un agente evolucionando sus entornos de entrenamiento. El modelo está especializado en τ²-bench, un benchmark de agentes conversacionales con uso de herramientas en los dominios de aerolíneas, retail y telecomunicaciones. Lo publica el usuario zisuh en Hugging Face con licencia Apache 2.0.

El método EnvOpt analiza en cada iteración las trayectorias del modelo sobre un conjunto de desarrollo, planifica qué capacidades atacar, construye entornos y tareas ejecutables y entrena con RL sobre ellas. En esta ejecución se generaron 67 versiones de entorno y 765 tareas de entrenamiento a lo largo de diez iteraciones, con un aumento de la puntuación de desarrollo del 38,37 % en la iteración 0 al 56,35 % en la iteración 10.

El modelo tiene 4.022.468.096 parámetros en pesos safetensors (unos 8,1 GB en el repositorio) y se distribuye para la librería transformers. Su relevancia radica en mostrar un agente pequeño (4B) entrenado específicamente para tareas de diálogo con herramientas, con registro completo de experimentos publicado junto al checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (según el modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros de la familia Qwen3. Sobre esa base se aplica EnvOpt, un procedimiento iterativo de RL en el que el propio proceso de entrenamiento construye y evoluciona entornos ejecutables: analiza las trayectorias del modelo sobre un conjunto de desarrollo, planifica las capacidades a mejorar, crea entornos y tareas, entrena con refuerzo y evalúa el nuevo checkpoint. En esta ejecución se acumularon 67 versiones de entorno y 765 tareas de entrenamiento en diez iteraciones.

La evaluación se realiza sobre el split base de τ²-bench dividido en Dev y test con semilla 1234, con temperatura del agente 0, un máximo de 200 pasos por tarea y un simulador de usuario identificado como gpt-6.1-terra a temperatura 0. Cada checkpoint se evalúa tres veces sobre el conjunto de desarrollo. El repositorio incluye los registros completos de la ejecución (análisis de Dev, planes, código fuente de los entornos, tareas de entrenamiento, auditorías y resultados de evaluación por iteración) en la carpeta experiment_logs. No se detallan en la información disponible los datos de preentrenamiento del modelo base ni detalles sobre RLHF/DPO posteriores a EnvOpt.

## Capacidades

- Generación de texto conversacional orientada a agentes con uso de herramientas.
- Uso de herramientas y llamadas a funciones en entornos ejecutables de los dominios de aerolíneas, retail y telecomunicaciones.
- Razonamiento multi-paso en diálogos de hasta 200 pasos por tarea (según el ajuste de evaluación).
- Planificación y ejecución de flujos de atención al cliente con un simulador de usuario.
- Capacidad multilingüe no declarada en el repositorio; depende del modelo base Qwen3-4B-Instruct-2507.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Automatización de atención al cliente en aerolíneas: el modelo está entrenado en el dominio Airline de τ²-bench, por lo que puede gestionar consultas de reservas, cambios y reembolsos con llamadas a herramientas en conversaciones de varios turnos.
- Soporte postventa en retail: los mayores resultados del modelo se dan en Retail (73,68 % de media), lo que lo hace adecuado para gestionar devoluciones, pedidos y reclamaciones con acceso a APIs del comercio.
- Gestión de incidencias en telecomunicaciones: con un 53,80 % de media en Telecom, sirve para diagnosticar y resolver problemas de línea, facturación o planes mediante consultas a sistemas internos.
- Investigación en aprendizaje por refuerzo para agentes: el repositorio incluye los entornos y tareas generados, útiles para reproducir y extender el método EnvOpt en otros dominios.
- Evaluación comparativa de agentes pequeños: al ser un checkpoint de 4B con resultados documentados sobre τ²-bench, sirve como línea base para medir mejoras en tool calling frente a Qwen3-4B-Instruct-2507.
- Prototipado de pipelines de agentes con transformers y TGI: el modelo es compatible con text-generation-inference y con endpoints compatibles, lo que permite desplegarlo como servidor de referencia en pruebas de integración.
- Generación de datos sintéticos de diálogos con herramientas: el propio modelo puede utilizarse para simular interacciones sobre las que estudiar el comportamiento de agentes.

## Benchmarks y rendimiento

Resultados de test en τ²-bench (139 tareas, tres repeticiones; media de las tres):

| Dominio | Tareas | Media | Repetición 1 | Repetición 2 | Repetición 3 |
|---|---|---|---|---|---|
| Total | 139 | 59,47 | 58,27 | 56,83 | 63,31 |
| Airline | 25 | 40,00 | 40,00 | 36,00 | 44,00 |
| Retail | 57 | 73,68 | 70,18 | 71,93 | 78,95 |
| Telecom | 57 | 53,80 | 54,39 | 50,88 | 56,14 |

Curva de desarrollo (porcentaje sobre 139 tareas, evaluadas tres veces por checkpoint):

| Iteración | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dev (%) | 38,37 | 39,81 | 45,32 | 43,65 | 42,69 | 37,41 | 44,36 | 53,48 | 52,28 | 53,48 | 56,35 |

Ajuste de evaluación: split base de τ²-bench dividido en Dev y test con semilla 1234, temperatura del agente 0, máximo de 200 pasos por tarea, un intento por repetición y simulador de usuario gpt-6.1-terra a temperatura 0. No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 8-9 GB por los parámetros más overhead de activaciones y caché KV.
- Con cuantización de 8 bits: aproximadamente 4-5 GB; con 4 bits: aproximadamente 2,5-3,5 GB (estimaciones orientativas, no publicadas por el autor).
- Cabe en GPU de consumo como RTX 4090 (24 GB) y RTX 3090 en cualquier precisión; en tarjetas de 8 GB solo con cuantización de 8 o 4 bits.
- Para despliegue en producción con mayor concurrencia se recomienda A100/H100 o L40S; no hay datos de throughput del autor.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (etiqueta declarada), endpoints compatibles; vLLM, llama.cpp u Ollama no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en τ²-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnvOpt-Qwen3-4B-Tau2 | 4B | No disponible | 59,47 % de media en test (139 tareas) | Apache 2.0 | Hugging Face (zisuh) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 38,37 % en Dev en la iteración 0 (referencia del propio experimento) | Apache 2.0 | Hugging Face (Qwen) |
| Otros agentes de τ²-bench de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos en la información disponible es con el modelo base: el checkpoint pasa de 38,37 % en Dev (iteración 0) a 56,35 % (iteración 10), y de 38,37 % a 59,47 % de media en test. No hay datos publicados de otros modelos comparables en esta ficha.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en el repositorio; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base.
- Riesgo de alucinación: el modelo está entrenado para uso de herramientas, pero no se declaran tasas de error en llamadas ni verificaciones de fidelidad factual.
- Desempeño desigual por dominio: el rendimiento en Airline (40,00 %) es considerablemente inferior al de Retail (73,68 %), por lo que no es homogéneo en todos los dominios.
- Variabilidad entre repeticiones: las tres repeticiones del test oscilan entre 56,83 y 63,31, lo que indica una dispersión no despreciable.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están declarados en el repositorio; dependen del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B-Instruct-2507 al redistribuir.
- Advertencia de producción: el checkpoint corresponde a la décima iteración con 0 descargas y 0 likes en el momento de la consulta, sin validación externa publicada; los registros de experimentos están incluidos y deberían revisarse antes de usarlo en producción.
- El evaluador utiliza un simulador de usuario identificado como gpt-6.1-terra; los resultados pueden no reproducirse con otros simuladores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zisuh/EnvOpt-Qwen3-4B-Tau2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Registros de experimentos: carpeta `experiment_logs` del repositorio, con descripción en `experiment_logs/readme.md`
- No se han encontrado en la información disponible enlaces a papers, blogs o demos adicionales.
