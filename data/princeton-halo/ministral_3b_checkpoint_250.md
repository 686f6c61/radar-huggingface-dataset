# princeton-halo/ministral_3b_checkpoint_250

## Resumen

Ministral 3B Neso-18K checkpoint 250 es un ajuste fino supervisado (SFT) de Ministral 3 3B Instruct, el modelo de lenguaje de 3.000 millones de parametros publicado por Mistral AI en su familia Ministral 3. Lo desarrolla el equipo Princeton Halo como parte de su participacion en la competicion White Circle Halo, y esta especializado en tareas de robotica: el entrenamiento cubre razonamiento del asistente y llamadas a herramientas derivadas de trayectorias de robots con observaciones de imagen.

El modelo parte del checkpoint BF16 de Ministral 3 3B Instruct (revision `ef287ce8b4b5f858eaf679e9d6402265beb8624f`) y se entrena sobre el dataset Neso-18K durante 250 actualizaciones del optimizador. El resultado es un checkpoint de inferencia orientado a control de robots y planificacion de acciones, con el tokenizador, el procesador y la plantilla de chat alineados con la evaluacion en LIBERO-Goal, donde resuelve 4 de 10 tareas con una unica rollout por tarea.

Es relevante ahora porque demuestra como un modelo pequeno de 3B, con contexto de vision-lenguaje, puede adaptarse mediante SFT a dominios de robotica con relativamente poco entrenamiento (250 pasos), manteniendo la licencia Apache 2.0 del modelo base y publicandose como artefacto abierto para la comunidad de investigacion en agentes embodied.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Mistral 3 |
| Parametros totales | 3.849.090.048 (aprox. 3,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral 3 3B Instruct, un transformer multimodal de tipo image-text-to-text de la familia Mistral 3, con capacidad de procesar imagenes junto a texto. El checkpoint publicado esta en BF16 y conserva el tokenizador, el processor y la plantilla de chat del modelo base, lo que facilita su uso en pipelines de transformers sin reconfiguracion.

El entrenamiento consiste en un ajuste fino supervisado completo (full SFT) sobre el dataset Neso-18K (revision `68c367810eb45a50b61722440dd9f293f9b1e8f2`), con 250 actualizaciones del optimizador. La funcion de perdida cubre el razonamiento del asistente y las llamadas a herramientas extraidas de trayectorias de robots con observaciones de imagen. No se indica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa adicionales.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento orientado a agentes: entrenado para producir cadenas de razonamiento y llamadas a herramientas a partir de trayectorias de robot.
- Tool calling / function calling: el entrenamiento incluye llamadas a herramientas derivadas de trayectorias roboticas.
- Control de robots y planificacion de acciones: genera secuencias de acciones para entornos tipo LIBERO.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base usa etiquetas think, pero no se confirma para este checkpoint).
- Vision: si, al ser un modelo image-text-to-text.

## Casos de uso

- Investigacion en robotica embodied: usar el checkpoint para evaluar politicas de control en entornos simulados como LIBERO-Goal, donde el modelo genera secuencias de acciones a partir de observaciones visuales.
- Reproduccion de experimentos de la competicion White Circle Halo: sirve como referencia para comparar estrategias de SFT sobre Ministral 3 3B en tareas de manipulacion.
- Generacion de trayectorias sinteticas: el modelo puede producir razonamientos y llamadas a herramientas a partir de trayectorias de robot para ampliar datasets de entrenamiento.
- Prototipado de agentes con vision: integrar el modelo en un bucle de percepcion-accion donde la entrada sea una imagen del entorno y la salida, acciones o llamadas a herramientas.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en formato transformers, sirve como punto de partida para adaptaciones a otros dominios roboticos o de agentes.
- Evaluacion de modelos pequenos en tareas de planificacion: comparar el rendimiento de un 3B ajustado frente a modelos mayores en tareas de control con observaciones visuales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LIBERO-Goal | 4 de 10 tareas resueltas | Una rollout por tarea, seed 42, estado inicial 0, limite de 200 acciones por episodio |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos (3,85B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB.
- Cuantizacion a 8 bits: aproximadamente 4 GB de pesos; a 4 bits, aproximadamente 2 GB, aunque no se confirman cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving, llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ministral 3B Neso-18K checkpoint 250 | 3,85B | no disponible | Apache 2.0 | SFT sobre Neso-18K para robotica; 4/10 en LIBERO-Goal |
| Ministral 3 3B Instruct (base) | 3,85B | no disponible | Apache 2.0 | Modelo generalista multimodal de Mistral AI |
| Qwen2.5-VL 3B | 3,75B | 32K (segun version) | Apache 2.0 | Alternativa multimodal de tamano similar, sin ajuste a robotica |
| Llama 3.2 3B Instruct | 3,21B | 128K | Llama 3.2 Community License | Solo texto, no comparable en vision |

Los datos de contexto, rendimiento y disponibilidad de los modelos alternativos no se detallan en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Modelo de investigacion: orientado a la competicion White Circle Halo, con solo 2 descargas y 0 likes; no hay evidencia de validacion fuera del entorno LIBERO-Goal.
- Rendimiento limitado: resuelve 4 de 10 tareas en LIBERO-Goal con una unica rollout, lo que indica fiabilidad parcial en control roboticos.
- Sesgos: no disponibles en la informacion proporcionada; al derivar de Ministral 3 3B Instruct, hereda los sesgos del modelo base y del dataset Neso-18K.
- Riesgo de alucinacion: presente como en cualquier LLM; en tareas de robotica puede generar acciones no validas o planes inconsistentes con la observacion.
- Limitaciones de contexto e idioma: no se especifican; la plantilla de chat y el tokenizador estan alineados con la evaluacion, no necesariamente con otros usos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del dataset Neso-18K para usos derivados.
- Caveat de produccion: el checkpoint esta pensado para inferencia en el pipeline de evaluacion; no se han publicado cuantizaciones ni optimizaciones de serving.

## Enlaces

- Hugging Face: https://huggingface.co/princeton-halo/ministral_3b_checkpoint_250
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/molinx-ai/Neso-18K
