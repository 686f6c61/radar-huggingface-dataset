# trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF

## Resumen

`trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF` es un ajuste fino con LoRA de Qwen2.5-3B-Instruct, publicado en formato GGUF por un instructor de redes y ciberseguridad de un community college. Su objetivo es servir como asistente docente local para asignaturas de hacking etico y seguridad defensiva: explica conceptos, sintaxis de comandos, analisis de trafico y remediacion paso a paso, en lugar de entregar respuestas genericas o "flags" cerradas.

La ficha corresponde a la version V2, que reentrena el conjunto de datos para eliminar artefactos de referencia a extractos, selecciona el checkpoint de la epoca 2 (eval_loss 0,8746) y reduce la repeticion en conversaciones multi-turno mediante un system prompt revisado y unos valores de inferencia recomendados (temperature 0,5, max_history_turns 2). El modelo base tiene 3.085.938.688 parametros y se distribuye en tres cuantizaciones (f16, Q8_0 y Q4_K_M) junto a un script de chat (`classroom_chat.py`).

Su relevancia practica reside en la combinacion de tamano reducido (3B), ejecucion offline en equipos de aula o portatiles de estudiante y un enfoque tematico muy acotado, lo que permite desplegarlo en entornos de laboratorio aislados sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct; no se detalla en la model card) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento LoRA uso max_len=512 y max_len=1024 en la variante Qwen3-4B |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta multiples idiomas, pero la model card no lo declara) |
| Licencia | No disponible en los metadatos del Hub |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repositorio | 21,8 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| Descargas | 5927 |
| Likes | 0 |
| Fecha de creacion | 2026-12-09 |
| Fecha de actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09B de parametros, y se ajusta mediante LoRA sobre un conjunto de datos propio de redes y ciberseguridad orientado a docencia. El entrenamiento V2 se realizo durante 3 epocas con `lr=1e-4` y `max_len=512`, con seguimiento automatico de validacion; se selecciono el checkpoint de la epoca 2 (`eval_loss = 0,8746`) porque la epoca 3 mostraba sobreajuste (`eval_loss = 0,8967`).

Las mejoras respecto a V1 se centran en la calidad de los datos y del comportamiento conversacional: se reconstruyeron `v2_train.jsonl` y `v2_eval.jsonl` para eliminar artefactos como referencias a extractos ("according to the excerpt") y ruido de formato, y se ajusto el system prompt y los valores de inferencia por defecto para reducir la repeticion entre turnos. No se documenta en la model card el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El adaptador LoRA se publica por separado en el repositorio `trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora`, bajo la carpeta `v2/`.

## Capacidades

- Generacion de texto conversacional en el dominio de redes, ciberseguridad, hacking etico y seguridad defensiva.
- Explicacion paso a paso de conceptos, sintaxis de comandos, analisis de trafico de red y remediacion defensiva.
- Soporte de conversaciones multi-turno con control de historial (`max_history_turns = 2` en el script de chat).
- System prompt recomendado incluido en la model card para mantener un tono docente y evitar frases repetidas.
- Ejecucion local y offline en entornos de laboratorio aislados o equipos de aula.
- Distribucion en tres cuantizaciones GGUF (f16, Q8_0, Q4_K_M) con script auxiliar `classroom_chat.py`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Practicas de laboratorio en el aula: el modelo actua como asistente local que guia a los estudiantes en ejercicios de reconocimiento, enumeracion y explotacion autorizada, explicando cada paso y las medidas defensivas asociadas. Su tamano de 3B permite ejecutarlo en portatiles de estudiante o equipos de escritorio de aula.
- Entornos de laboratorio aislados sin conexion: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, puede desplegarse en redes aisladas donde no esta permitido el acceso a chatbots en la nube, manteniendo el material de practicas dentro del perimetro del centro.
- Refuerzo de conceptos de seguridad defensiva: el modelo explica configuraciones de firewall, segmentacion de red, analisis de logs y remediacion de vulnerabilidades, sirviendo como tutor de repaso fuera del horario de clase.
- Analisis de trafico de red en laboratorio: los estudiantes pueden describir capturas o sintaxis de herramientas (por ejemplo, filtros de captura) y solicitar interpretacion o comandos de diagnostico, con el modelo explicando el razonamiento detras de cada opcion.
- Preparacion de guiones de clase y material docente: el instructor puede generar explicaciones estructuradas, preguntas de repaso o escenarios de laboratorio a partir del system prompt docente, ahorrando tiempo en la preparacion de sesiones.
- Soporte en asignaturas de redes y ciberseguridad de nivel community college: el ajuste tematico y el control de repeticion multi-turno lo hacen adecuado para sesiones de preguntas y respuestas en clase con respuestas breves y directas.
- Despliegue en pipelines de demostracion: al ser compatible con endpoints y con llama.cpp, puede integrarse en demos educativas o cuadernos interactivos dentro de un laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de evaluacion documentado es la perdida de validacion del ajuste LoRA: `eval_loss = 0,8746` en la epoca 2 y `eval_loss = 0,8967` en la epoca 3.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en f16, 3,5 GB en Q8_0 y 2,0-2,5 GB en Q4_K_M (estimaciones a partir del numero de parametros y del formato GGUF; la model card no publica cifras).
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer moderna. Una RTX 3060 de 12 GB o una RTX 4090 de 24 GB permiten ejecutar f16 sin problemas; una RTX 3050 de 8 GB o una GPU integrada con 4-6 GB de memoria compartida son suficientes para Q4_K_M.
- Cabe en GPU consumer: si, en todas las cuantizaciones, incluidas tarjetas de gama media y portatiles con GPU dedicada de 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF) y cualquier runtime compatible con GGUF. El repositorio incluye `classroom_chat.py` como script de chat de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (3B) y las cuantizaciones Q4_K_M/Q8_0, se espera una generacion interactiva en tiempo real en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF | 3,09B | No disponible | No disponible | GGUF (f16, Q8_0, Q4_K_M) | Ajuste LoRA tematico sobre Qwen2.5-3B-Instruct; orientado a docencia en ciberseguridad |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | No disponible en esta ficha | No disponible en esta ficha | safetensors, GGUF | Modelo generalista; no especializado en ciberseguridad ni en docencia |
| trashman136/qwen3-4b-ethical-hacking-lab-assistant-GGUF | No disponible | No disponible | No disponible | GGUF | Variante del mismo autor sobre Qwen3-4B-Instruct-2507, entrenada con QLoRA 4-bit en Kaggle T4, max_len=1024, 3 epocas |
| trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora | 3,09B (base) | No disponible | No disponible | Adaptador LoRA | Adaptador V2 del mismo ajuste, para aplicar sobre el modelo base |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al estar ajustado sobre material docente de un instructor concreto, puede reflejar sesgos de ese corpus y de las herramientas o practicas que cubre.
- Riesgo de alucinacion: como cualquier modelo de 3B, puede generar comandos, rutas o sintaxis incorrectas; en un contexto de ciberseguridad esto es especialmente sensible, por lo que las respuestas deben validarse en laboratorio antes de aplicarse.
- Limitaciones de contexto: no se declara la longitud de contexto del modelo base en la model card; el entrenamiento LoRA uso max_len=512, y el script de chat limita el historial a 2 turnos, lo que restringe el seguimiento de conversaciones largas.
- Restricciones de licencia: la licencia no aparece en los metadatos del Hub ni en la model card, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue productivo.
- Caveats para produccion: el modelo esta pensado para laboratorio docente y entornos autorizados. No debe usarse como fuente unica de instrucciones de seguridad ofensiva sin supervision; su ajuste tematico no garantiza precision en vulnerabilidades recientes ni en herramientas no cubiertas por el dataset.
- El repositorio ocupa 21,8 GB, lo que refleja la inclusion de las tres cuantizaciones; conviene descargar solo la variante necesaria.
- No se documentan idiomas soportados; aunque el modelo base Qwen2.5 es multilingue, el ajuste se realizo presumiblemente en ingles y el rendimiento en castellano no esta verificado.

## Enlaces

- Repositorio principal: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-v2-GGUF
- Adaptador LoRA: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora
- Carpeta del adaptador V2: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora/tree/main/v2
- Variante Qwen3-4B: https://huggingface.co/trashman136/qwen3-4b-ethical-hacking-lab-assistant-GGUF
- Carpeta Qwen3-4B del adaptador: https://huggingface.co/trashman136/qwen2.5-3b-ethical-hacking-lab-assistant-lora/tree/main/qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
