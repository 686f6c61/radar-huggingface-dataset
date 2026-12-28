# Nezpic/Minim-1-experimental

## Resumen
Minim-1-experimental es un modelo de lenguaje experimental de 409.007.040 parametros construido a partir de HuggingFaceTB/SmolLM2-360M-Instruct. Lo desarrolla el usuario Nezpic y su proposito declarado es servir como objeto de estudio para investigar como se combinan actualizaciones entrenadas de forma independiente dentro de un modelo pequeno, mediante destilacion de conocimiento desde Qwen3-0.6B y fusion estadistica de pesos.

El modelo se enmarca en la familia de modelos tipo Llama de ~360M de parametros (arquitectura SmolLM2), con una proyeccion de salida independiente que anade parametros hasta alcanzar los 409 millones. Su tarea de evaluacion principal es un ejercicios sintetico de busqueda en un mapa: consultar una clave en un diccionario corto y devolver el digito asociado o "X" si la clave no existe.

Su relevancia es limitada y estrictamente investigadora: no compite en capacidades generales, sino que documenta un metodo de mezcla de pesos y destilacion con resultados acotados (82/96 aciertos en formato exacto sobre 96 prompts sinteticos). Se publica en Transformers sin codigo de modelo personalizado, lo que facilita su reproduccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama/SmolLM2 (base SmolLM2-360M-Instruct), con proyeccion de salida independiente |
| Parametros totales | 409.007.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (metadatos indican safetensors; pesos almacenados en FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 1,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de SmolLM2-360M-Instruct y aplica dos modificaciones descritas por el autor. Primero, desacopla la proyeccion de salida ("untied output projection") y ajusta las filas de las matrices A y B usando etiquetas y puntuaciones centradas obtenidas de Qwen3-0.6B sobre 32 ejemplos cortos de resenas y soporte; la matriz de salida independiente eleva el total de parametros a 409.007.040. Segundo, en la "study 11" (checkpoint balanceado) se sustituye un grupo de atencion en la capa final: se suman estadisticas separadas para color, animal y ejemplos negativos y se resuelve una regresion ridge compartida sobre caracteristicas congeladas, con 24 grupos de entrenamiento cruzados por familia, una puntuacion de atencion X de 18 y una ganancia de salida de 80.

No contiene capas de Qwen3; es un checkpoint de SmolLM2 modificado bajo supervision de Qwen3-0.6B. Todos los pesos se almacenan en FP32. El resultado es un modelo que ejecuta en Transformers estandar sin router externo, modelo maestro, codigo personalizado ni adaptador separado. El proceso incluye destilacion de conocimiento (etiquetas de Qwen3-0.6B), fusion de pesos (model merging) y un ajuste de atencion en la ultima capa. No se documentan datos de RLHF o DPO, ni el volumen total de tokens de entrenamiento.

## Capacidades
- Generacion de texto condicionada a un formato de prompt muy especifico: busqueda de una clave en un mapa corto de digitos y respuesta "X" cuando la clave esta ausente.
- Seguimiento de instrucciones en un formato de chat concreto (system/user via plantilla de chat de SmolLM2), con la advertencia de que cambios pequenos en el enunciado provocan fallos.
- Produccion de respuestas cortas con parada inmediata (EOS) tras el digito o la X.
- Capacidad multilingue: no disponible; solo declarado ingles.
- Tool calling / function calling: no disponible como capacidad general documentada; la "busqueda en mapa" es una tarea sintetica cerrada, no un mecanismo de function calling.
- Agentes y razonamiento multi-paso: no disponible; el autor advierte explicitamente que los resultados no demuestran razonamiento general ni abstencion fiable.
- Modo "thinking", vision, audio: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso
- Reproduccion de experimentos de fusion de modelos: sirve como checkpoint de referencia para validar metodos de merging de actualizaciones entrenadas por separado, cargandolo con Transformers 4.53.3 y comparando sus salidas frente a los 96 prompts sinteticos del autor.
- Estudio de destilacion en modelos pequenos: permite analizar hasta que punto las etiquetas de un modelo docente (Qwen3-0.6B) sobre 32 ejemplos pueden orientar matrices de un modelo de ~360M.
- Auditoria de regresion de comportamiento en tareas sinteticas: el seguimiento de puntuaciones (82/96 exactas, 38/48 presentes, 44/48 ausentes, 45/96 en la auditoria de clasificacion) ofrece un conjunto verificable para detectar deterioros tras modificar el checkpoint.
- Docencia y divulgacion sobre arquitectura de transformers: al ser un modelo pequeno (409M) con pesos en FP32 y sin codigo personalizado, se puede inspeccionar la atencion y la proyeccion de salida en aula o laboratorio.
- Evaluacion de sensibilidad a plantillas de prompt: el autor documenta fuertes caidas al cambiar el enunciado (6/40 con formulacion no familiar), lo que constituye un caso de test de robustez de plantillas en research.
- Banco de pruebas de infraestructura de inferencia: modelo ligero para validar pipelines de transformers, text-generation-inference y endpoints compatibles en entornos de doctrina investigadora.
- Linea base negativa: como caso de referencia de lo que puede un modelo altamente especializado en mapas cortos frente a modelos generalistas, util para disenar comparativas de investigacion.

## Benchmarks y rendimiento
El autor publica evaluaciones internas, no benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles se recogen a continuacion:

| Prueba | Resultado | Notas |
|---|---|---|
| Respuesta exacta en prompt sintetico de mapa | 82/96 prompts | Sobre 12 asignaciones sinteticas nuevas con dos familias de vocabulario familiares; la respuesta es digito o X seguida de EOS |
| Casos con clave presente | 38/48 | Correctos |
| Casos con clave ausente | 44/48 | Correctos |
| Resolucion completa de grupo (4 preguntas relacionadas) | 14/24 grupos | Preguntas correlacionadas |
| Transferencia con enunciado no familiar | 6/40 | Test de transferencia reutilizado |
| Transferencia con nombres de objeto | 16/40 | Test de transferencia reutilizado; sin grupos completos |
| Auditoria de clasificacion | 45/96 | Baja respecto al piloto (49/96) |

No se proporcionan resultados frente a SmolLM2-360M-Instruct base, Qwen3-0.6B ni otros modelos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 409.007.040 parametros en FP32, los pesos ocupan aproximadamente 1,6 GB. En BF16/FP16 serian del orden de 0,8 GB, y en cuantizacion de 8 bits o 4 bits, sensiblemente menos (estimacion segun tamano de parametros, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para ejecucion en precision completa en FP32, y tarjetas como RTX 4090, RTX 3090, A100 o H100 lo despliegan con holgura sobrada.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de gama media o alta (p. ej. RTX 3060, RTX 4070, RTX 4090) y en CPU por su bajo numero de parametros.
- Opciones de despliegue: Transformers 4.53.3 con PyTorch (metodo documentado); text-generation-inference y endpoints compatibles, segun los tags del repositorio. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles de forma publicada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minim-1-experimental | 409.007.040 | no disponible | 82/96 en tarea sintetica de mapa | Apache 2.0 | Hugging Face (Transformers) |
| SmolLM2-360M-Instruct | ~360M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face (base del modelo) |
| Qwen3-0.6B | ~0,6B | no disponible | no disponible en esta ficha (modelo docente) | no disponible en esta ficha | Hugging Face |

Los datos de contexto y rendimiento de los modelos comparables no se han proporcionado en la informacion disponible; minim-1-experimental no esta evaluado frente a ellos en benchmarks publicos.

## Limitaciones y advertencias
- Orientado a investigacion y reproducibilidad; el autor recomienda evitar usos de alto riesgo.
- Puede inventar respuestas, manejar mal claves ausentes y generar texto sesgado o inseguro.
- La evaluacion (82/96) corresponde a prompts muy acotados y altamente correlacionados; no demuestra razonamiento general, abstencion fiable ni calidad de conversacion.
- Alta sensibilidad a la formulacion: cambios pequenos en el enunciado pueden causar fallos (6/40 con formulacion no familiar).
- El idioma declarado es solo ingles; no se ha validado comportamiento en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de SmolLM2-360M-Instruct (Apache 2.0) y contiene cambios descritos por el autor; se recomienda revisar la licencia y atribucion al redistribuir.
- No hay benchmarks estandar publicados ni evaluaciones de seguridad fuera de los formatos probados.
- El modelo no incluye capas de Qwen3; las referencias a Qwen3-0.6B son unicamente de docencia/supervision.
- Longitud de contexto no documentada; no asumir ventanas largas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Nezpic/Minim-1-experimental
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/a10cc1512eabd3dde888204e902eca88bddb4951
- Modelo docente Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo (referenciada en el repositorio): LICENSE en https://huggingface.co/Nezpic/Minim-1-experimental
