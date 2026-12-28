# ysf-p4/qwen35-2b-react

## Resumen

Qwen3.5-2B RE&CT Incident-Response Assistant es un modelo de lenguaje de 2.000 millones de parametros afinado a partir de Qwen/Qwen3.5-2B por Fatima Zahra Eljazouly y Youssef Mahni, de la organizacion KNIGHTEYE. Se especializa en respuesta defensiva a incidentes de ciberseguridad siguiendo el marco RE&CT: clasificacion de las fases del ciclo de respuesta (preparacion, identificacion, contencion, erradicacion, recuperacion y lecciones aprendidas), identificacion de acciones de respuesta por su identificador RAxxxx y seleccion de playbooks.

El modelo se ha obtenido mediante ajuste fino con LoRA (r=16, alpha=16) en precision bf16 con Unsloth y TRL SFT, sobre 9.968 ejemplos conversacionales derivados de la base de conocimiento RE&CT, durante 2 epocas (4.984 pasos de optimizacion). El repositorio (7,2 GB) distribuye tanto los pesos completos fusionados en safetensors como cuantizaciones GGUF Q4_K_M y Q8_0, un Modelfile para Ollama, un tokenizer y un proyector de vision opcional en GGUF (que se ignora en uso solo de texto).

Su relevancia radica en ser un asistente especializado muy pequeno y desplegable en portatil (la cuantizacion Q4_K_M ocupa unos 1,3 GB) que responde a preguntas operativas de respuesta a incidentes con terminologia e identificadores concretos de RE&CT, con licencia MIT y soporte directo en llama.cpp y Ollama, lo que permite integrarlo en flujos de SOC o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B); ajuste fino LoRA (r=16, alpha=16) fusionado |
| Parametros totales | aproximadamente 2.000 millones (modelo base 2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~1,3 GB), Q8_0 (GGUF, ~2,0 GB), bf16 (pesos completos) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros, y se ajusta con LoRA de rango 16 y alpha 16 en bf16. El entrenamiento se realizo con Unsloth y TRL SFT durante 2 epocas, lo que equivale a 4.984 pasos de optimizacion, sobre una NVIDIA RTX 4090 en SaladCloud. El proceso conto con checkpointing tolerante a interrupciones: 101 checkpoints verificados y recuperacion automatica ante falta de espacio en disco.

El conjunto de entrenamiento consta de 9.968 ejemplos conversacionales de respuesta a incidentes generados a partir de la base de conocimiento RE&CT: preguntas y respuestas con formato de ticket, clasificacion de fases del incidente, seleccion de playbooks y manejo de consultas fuera de alcance. La model card indica el uso de TRL SFT; no se documenta el empleo de RLHF, DPO ni datos adicionales fuera de la base RE&CT.

## Capacidades

- Generacion de texto conversacional orientada a respuesta defensiva a incidentes de ciberseguridad.
- Identificacion de acciones de respuesta RE&CT por su identificador RAxxxx.
- Clasificacion de un incidente en las etapas del marco RE&CT (preparacion, identificacion, contencion, erradicacion, recuperacion, lecciones aprendidas).
- Seleccion y descripcion de playbooks de respuesta.
- Gestion de consultas fuera de alcance (el modelo esta entrenado para señalarlas como tales).
- Formato conversacional de chat compatible con la plantilla de chat de Qwen (apply_chat_template).
- Capacidad de vision opcional: el repositorio incluye un proyector mmproj en GGUF para uso con llama.cpp, aunque la model card indica que el uso solo de texto lo ignora.
- Soporte multilingue: solo ingles segun la tarjeta del modelo.
- Tool calling y function calling: no documentado en la informacion disponible.
- Uso en agentes multi-paso y modo de razonamiento: no documentado; la model card no menciona etiquetas think.

## Casos de uso

- Triage de alertas en un SOC: dado un ticket con una descripcion de incidente, el modelo clasifica la fase RE&CT y propone los identificadores RAxxxx aplicables, lo que acelera la asignacion inicial de casos a analistas.
- Asistencia a analistas de nivel 1: responde preguntas del tipo "que accion de respuesta verifica un correo de phishing sospechoso", ofreciendo respuestas concisas con terminologia RE&CT util como referencia documental antes de actuar.
- Generacion de plantillas de playbook: a partir de un escenario (por ejemplo, compromiso de credenciales), sugiere secuencias de acciones de respuesta ordenadas por etapa para que un ingeniero las revise y adapte a la organizacion.
- Formacion y simulacion: se puede usar como tutor interno para entrenar a personal junior en el vocabulario RE&CT y en la eleccion de acciones defensivas ante escenarios de prueba, verificando siempre las respuestas.
- Despliegue en entornos aislados: al distribuirse en GGUF Q4_K_M (1,3 GB) y con Modelfile para Ollama, se puede ejecutar en portatiles o maquinas sin GPU conectada en redes air-gapped donde el envio de datos a APIs externas no esta permitido.
- Clasificacion por lotes de tickets historicos: para auditar un lote de casos cerrados y verificar si la fase asignada coincide con la sugerida por el modelo, como control de calidad de las etiquetas existentes.
- Primer filtro de consultas fuera de alcance: en un asistente interno de ciberseguridad, el modelo puede detectar preguntas que no son de respuesta a incidentes y derivarlas a otro sistema, gracias a que fue entrenado con ejemplos de manejo fuera de alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en Q4_K_M, unos 2,0 GB en Q8_0 y alrededor de 4 GB en bf16 (2B parametros a 16 bits, mas overhead de contexto y KV cache, no cuantificada en la informacion).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para bf16; la model card indica que el ajuste fino se hizo en una RTX 4090, aunque la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050, GTX 1660 Ti, RTX 3060 en adelante) y tambien en CPU con llama.cpp usando Q4_K_M.
- Opciones de despliegue: transformers (safetensors bf16), llama.cpp y Ollama (archivos GGUF y Modelfile incluido). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.
- Almacenamiento: el repositorio completo ocupa 7,2 GB, aunque para inferencia solo se necesita una de las cuantizaciones GGUF o los pesos safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B RE&CT IR Assistant | ~2B | no disponible | Respuesta a incidentes RE&CT (LoRA sobre Qwen3.5-2B) | MIT | Hugging Face, GGUF, Ollama |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | no disponible en esta informacion | Generacion de texto general | no disponible en esta informacion | Hugging Face |
| Otros modelos de 2B afinados en ciberseguridad | no disponible | no disponible | no disponible | no disponible | no disponible en esta informacion |

La comparacion con otros modelos especializados de 2B en respuesta a incidentes no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-2B, la diferencia es el ajuste fino con 9.968 ejemplos RE&CT y la disponibilidad de cuantizaciones GGUF y Modelfile ya preparados, con licencia MIT.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas o respuestas en castellano quedan fuera de su ambito declarado.
- La model card advierte explicitamente de que las salidas deben verificarse antes de actuar en entornos de produccion; el modelo puede generar identificadores RAxxxx o procedimientos incorrectos.
- Riesgo de alucinacion en identificadores RE&CT y pasos de playbook: es un modelo de 2B, por lo que la precision en detalles normativos no puede asumirse.
- Sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto: no disponible en la model card; conviene comprobar config.json antes de disenar flujos con historiales largos.
- Uso en ambito defensivo: la model card no documenta restricciones especificas de uso ofensivo, pero la licencia MIT permite uso comercial sin condiciones adicionales.
- El proyector de vision incluido es opcional y la model card indica que el uso solo de texto lo ignora; su calidad en tareas de vision no esta documentada.
- El repositorio ocupa 7,2 GB por incluir pesos bf16, GGUF y tokenizer; en despliegue ligero basta con seleccionar una cuantizacion.
- El ejemplo de codigo de la model card referencia el repositorio "ysf-p4/qwen35-2b-react-merged", mientras que el turno apunta a "ysf-p4/qwen35-2b-react"; verificar las rutas exactas antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysf-p4/qwen35-2b-react
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio fusionado citado en la model card: https://huggingface.co/ysf-p4/qwen35-2b-react-merged
