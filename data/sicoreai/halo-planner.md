# SicoreAI/halo-planner

## Resumen

HALO planner (v8) es un modelo de planificación motora para robótica de manipulación desarrollado por SicoreAI. Se trata de un diffusion-transformer (DiT) de 66,7 millones de parámetros que genera planes de 60 fotogramas de objetivos articulares absolutos a partir de un objetivo de tarea, la propiocepción del robot, un prefijo de plan ya comprometido y los tokens de un codificador visión-lenguaje congelado (Qwen3.5-2B). Forma parte de una pila de dos modelos: este planificador genera el plan y el modelo `SicoreAI/halo-tracker` lo ejecuta tick a tick.

El modelo está entrenado exclusivamente en simulación (Isaac Sim 5.1) sobre un brazo de 7 grados de libertad con pinza paralela de 1 grado de libertad, operando a 30 Hz. No es un modelo de propósito general: su espacio de acciones, contratos de observación y temporización están diseñados a medida para ese montaje concreto, y no ha sido validado en hardware real.

Su relevancia radica en su enfoque de flow matching con 15 pasos de integración de Euler dentro del grafo exportado a ONNX, lo que permite generar un plan de 2 segundos de duración con una sola inferencia determinista (misma semilla de ruido produce el mismo plan). La licencia MIT y el formato ONNX facilitan su inspección y despliegue, aunque la dependencia de un codificador externo no incluido limita su uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-transformer (DiT) con flow matching |
| Parametros totales | 66.730.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 fotogramas de plan (2 s a 30 Hz); prefijo de hasta 15 fotogramas comprometidos; tokens de encoder con dimensión dinámica (ejemplo: 80 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje directamente; consume tokens de un encoder VLM externo) |
| Licencia | MIT |
| Formato de pesos | ONNX (`halo_gen.onnx`), PyTorch checkpoint (`halo_gen_best.pt`) |

## Arquitectura y entrenamiento

El planificador es un diffusion-transformer de 8 bloques, anchura 512 y 8 cabezas de atención, con un total de 66.730.504 parámetros. Utiliza flow matching con 15 pasos de integración de Euler embebidos en el grafo ONNX exportado. El horizonte de planificación es de 60 fotogramas (2 segundos a 30 Hz) y admite condicionamiento por prefijo de hasta 15 fotogramas ya comprometidos, que se introducen como tokens limpios que el tracker está ejecutando. La atención cruzada se aplica sobre la secuencia de tokens de un codificador Qwen3.5-2B congelado (2048 dimensiones): los tokens de texto del prompt (longitud variable, con padding por lote) seguidos de 64 tokens de imagen de muñeca a 224 píxeles. La dimensión de tokens en ONNX es dinámica; el ejemplo exportado usa 80 (16 de texto y 64 de imagen). El codificador no está incluido en el repositorio.

El entrenamiento se basa en imitación de un corpus experto simulado denominado `c5_v8_all`, con 1.188 episodios repartidos en seis habilidades de manipulación (796 de entrenamiento y 392 de validación, separados por escena), lo que suma 223.341 muestras de entrenamiento. Se entrenó durante 40 épocas con batch de 64, optimizador Adam con tasa de aprendizaje 3e-4 y EMA. El mejor checkpoint (`halo_gen_best.pt`) corresponde a la época 28, con un error L1 medio del plan generado de 0,0512 en unidades crudas de articulación sobre validación. La normalización del objetivo y del prefijo, así como la desnormalización de acciones, están integradas dentro del grafo, por lo que las entradas y salidas se expresan en unidades físicas crudas y no deben prenormalizarse.

## Capacidades

- Generación de planes de movimiento de 60 fotogramas (2 s a 30 Hz) de objetivos articulares absolutos para un brazo de 7 grados de libertad más pinza paralela de 1 grado de libertad.
- Condicionamiento por objetivo de tarea codificado en 16 dimensiones: one-hot de habilidad (6 habilidades: `put_in_container`, `take_out_container`, `stack_on`, `unstack_from`, `put_on_mat`, `take_off_mat`), desplazamiento relativo `rel_xy` del centro de soporte respecto al inicio del objeto en el marco de aparición del objeto, delta de yaw normalizado, dimensiones del objeto, masa del objeto y dimensiones de la base o soporte.
- Condicionamiento por propiocepción (posiciones articulares del brazo y comando de pinza).
- Condicionamiento por prefijo de plan comprometido de hasta 15 fotogramas mediante máscara.
- Atención cruzada a tokens de texto e imagen de muñeca (64 tokens a 224 píxeles) procedentes de un codificador Qwen3.5-2B congelado.
- Generación determinista: la misma semilla de ruido produce el mismo plan.
- Integración con el tracker `SicoreAI/halo-tracker` para ejecución tick a tick del plan.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido habitual; su función es exclusivamente de planificación motora.

## Casos de uso

- Planificación de aproximación en manipulación simulada: el planificador genera la trayectoria de aproximación al objeto a partir del objetivo de tarea y la propiocepción, y el tracker la ejecuta. En la pila híbrida de despliegue se combina con una primitiva scriptada de agarre, transporte y liberación en el contacto, alcanzando 118/120 (98,3 %) en un benchmark mixto de 120 episodios.
- Generación de demostraciones sintéticas para entrenamiento: al ser un modelo de imitación entrenado sobre un corpus simulado, puede emplearse para generar planes adicionales en escenarios de simulación y aumentar el conjunto de datos de entrenamiento de otros controladores.
- Evaluación de políticas en Isaac Sim: el modelo se integra en bucles cerrados a 30 Hz en simulación, lo que permite comparar estrategias de planificación antes de transferir a hardware.
- Investigación en flow matching para robótica: la arquitectura DiT con flow matching y 15 pasos de Euler embebidos en ONNX sirve como referencia reproducible para estudiar la generación de planes con modelos de difusión en manipulación.
- Prototipado de pilas de planificación y ejecución: la separación entre planificador (`halo-planner`) y tracker (`halo-tracker`) permite sustituir o comparar componentes de forma aislada en un pipeline de control.
- Validación de interfaces ONNX en robótica: el grafo exportado con normalización y desnormalización integradas y entradas de forma fija (excepto la dimensión de tokens) facilita pruebas de integración en runtimes ONNX Runtime sin dependencias de PyTorch.
- Docencia y experimentación con contratos de observación y acción: la especificación explícita del layout de objetivo de 16 dimensiones y de las entradas del grafo permite reproducir el contrato completo en entornos simulados propios.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Pila aprendida pura, benchmark mixto de 120 episodios (simulación, 30 Hz, bucle cerrado) | 89/120 (74,2 %) |
| Pila aprendida pura, conjunto retenido de 40 episodios de tipo "take" | 5/40 |
| Pila híbrida de despliegue (planificador + primitiva scriptada de agarre/transporte/liberación), mismo benchmark mixto | 118/120 (98,3 %) |
| Pila híbrida de despliegue, conjunto retenido de 40 episodios de tipo "take" | 39/40 |
| Error L1 medio del plan en validación (unidades crudas de articulación, época 28) | 0,0512 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 66,7 millones de parámetros, el grafo ONNX en float32 ocupa aproximadamente 267 MB solo en pesos, más las activaciones del plan de 60×8 y los tokens de entrada (80×2048 en el ejemplo). El repositorio completo ocupa 0,5 GB.
- GPU recomendadas: no disponible. El modelo puede ejecutarse en CPU con ONNX Runtime (`CPUExecutionProvider`), como muestra el ejemplo de la model card; para despliegue en bucle cerrado a 30 Hz se requeriría una GPU, pero no se especifica cuál.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (proveedores CPU y GPU); el checkpoint PyTorch (`halo_gen_best.pt`) permite cargar el modelo en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. La model card no incluye presupuesto de latencia ni cifras de throughput; advierte explícitamente de que no hay validación de latencia en hardware.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de políticas de manipulación robótica entrenadas por imitación con arquitecturas de difusión o flow matching, pero no se han facilitado datos de parámetros, contexto, rendimiento ni licencia de alternativas como Diffusion Policy, ACT, π0 u otros, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HALO planner (v8) | 66,7 M | Plan de 60 fotogramas (2 s a 30 Hz) | 74,2 % pila pura; 98,3 % pila híbrida (simulación) | MIT | ONNX y PyTorch en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: no hay validación en hardware real, ni presupuesto de latencia, ni declaración de seguridad. No debe usarse en robots físicos sin una evaluación exhaustiva previa.
- Específico del robot: el espacio de acciones, el orden de articulaciones y la temporización a 30 Hz están diseñados a medida para un brazo de 7 grados de libertad con pinza paralela de 1 grado de libertad en Isaac Sim 5.1.
- Dependencia del codificador: los pesos del codificador Qwen3.5-2B congelado y el constructor de caché de tokens no están incluidos en el repositorio. Sin el codificador de referencia y el mismo formato de prompt de 16 tokens de texto, los planes generados carecen de sentido; solo puede validarse la interfaz con tokens arbitrarios.
- El planificador por sí solo tiene un rendimiento limitado en la pila pura (74,2 % en el benchmark mixto y 5/40 en el conjunto retenido de tipo "take"), atribuido a una temporización de agarre débil. Su valor está en la aproximación y la forma del plan, por lo que en despliegue se combina con una primitiva scriptada.
- No es un modelo de propósito general: no procesa lenguaje de forma autónoma, no soporta tool calling ni agentes, y su contrato de objetivo es fijo (16 dimensiones con un layout concreto).
- La variante de objetivo que nombra el destino (`rel_xy` = destino de colocación menos inicio del objeto) existe en el código de entrenamiento pero no es el checkpoint subido; el checkpoint usa el objetivo de centro de soporte de la v8.
- Riesgo de alucinación en el sentido de planes no válidos físicamente: al ser un modelo generativo entrenado por imitación, puede producir planes que no correspondan a trayectorias ejecutables, especialmente fuera de la distribución de las seis habilidades y escenas de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; el corpus de entrenamiento se limita a seis habilidades y a escenas simuladas concretas, lo que restringe la generalización.
- Licencia MIT: permite uso comercial y modificación, pero el codificador externo puede tener su propia licencia, que no se detalla en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicoreAI/halo-planner
- Tracker asociado: https://huggingface.co/SicoreAI/halo-tracker
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
