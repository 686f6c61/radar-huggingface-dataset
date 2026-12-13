# Sidd4U/ai-engineer-portfolio

## Resumen

`Sidd4U/ai-engineer-portfolio` no es un modelo de lenguaje, sino un repositorio de portafolio que agrupa tres proyectos practicos de ingenieria de LLM: una aplicacion de preguntas y respuestas sobre documentos con RAG (chunking, embeddings, base de datos vectorial, respuestas con citas, FastAPI y Docker), una bateria de evaluacion de ese mismo sistema RAG (conjunto dorado, hit@k, MRR, fidelidad mediante LLM-as-judge y pruebas de rechazo) y un agente analista de datos SQL con uso de herramientas, bucle de autocorreccion y salvaguardas de solo lectura. Incluye ademas un adaptador fine-tuneado con QLoRA sobre un modelo abierto pequeno para text-to-SQL, publicado por separado en `Sidd4U/qwen2.5-1.5b-text2sql-lora`.

El repositorio esta pensado como material didactico y de demostracion: el codigo esta escrito y las herramientas y comprobaciones de seguridad del agente SQL estan probadas en local, pero el propio autor indica que las cifras de benchmark estan marcadas como TBD hasta que se ejecuten las evaluaciones. La licencia es MIT y el repositorio no tiene descargas ni likes en el momento de la consulta.

Es relevante como referencia de patrones de ingenieria (RAG con citas, evaluacion rigurosa, agentes con tool calling y sandbox de seguridad) mas que como artefacto de modelo desplegable. No se dispone de informacion sobre arquitectura, parametros ni contexto del modelo base, salvo la referencia al adaptador QLoRA sobre Qwen2.5-1.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de proyectos; el adaptador asociado se basa en Qwen2.5-1.5B) |
| Parametros totales | no disponible (modelo base del adaptador: 1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fine-tuning usa QLoRA, cuantizacion de 4 bits durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el adaptador LoRA se publica en el repositorio `Sidd4U/qwen2.5-1.5b-text2sql-lora`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia. El componente con entrenamiento es un adaptador LoRA obtenido mediante QLoRA sobre un modelo abierto pequeno, Qwen2.5-1.5B, orientado a la tarea text-to-SQL. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El resto de proyectos son sistemas de ingenieria alrededor de LLM: un pipeline RAG con chunking, generacion de embeddings, indexacion en base de datos vectorial y respuestas con citas; un marco de evaluacion con conjunto dorado, metricas de recuperacion (hit@k, MRR), fidelidad evaluada por LLM-as-judge y pruebas de rechazo; y un agente SQL con uso de herramientas, bucle de autocorreccion y controles de solo lectura. El agente SQL del quickstart se apoya en la API de Anthropic, no en el modelo fine-tuneado.

## Capacidades

- Generacion de respuestas sobre documentos con citas a las fuentes (RAG).
- Recuperacion semantica mediante embeddings y base de datos vectorial.
- Evaluacion de sistemas RAG: hit@k, MRR, fidelidad con LLM-as-judge y pruebas de rechazo.
- Uso de herramientas (tool calling) en el agente SQL.
- Razonamiento multi-paso con bucle de autocorreccion en la generacion de consultas SQL.
- Salvaguardas de solo lectura para evitar escrituras en la base de datos.
- Generacion de graficos a partir de resultados de consultas.
- Text-to-SQL especializado mediante el adaptador QLoRA sobre Qwen2.5-1.5B.
- Despliegue como servicio con FastAPI y Docker.

## Casos de uso

- Preguntas y respuestas sobre documentacion interna: el pipeline RAG indexa PDFs y devuelve respuestas con citas, adecuado para equipos que necesitan trazabilidad de las fuentes.
- Evaluacion de calidad de un sistema RAG en produccion: el marco con conjunto dorado, hit@k, MRR y fidelidad LLM-as-judge permite medir regresiones antes de desplegar cambios.
- Analisis de datos en lenguaje natural: el agente SQL traduce preguntas a consultas, las ejecuta en modo solo lectura y genera graficos, util para equipos de negocio sin conocimientos de SQL.
- Generacion de SQL con modelos pequenos: el adaptador QLoRA sobre Qwen2.5-1.5B permite evaluar la precision de ejecucion en entornos con recursos limitados.
- Base para formacion y portafolio: los tres proyectos sirven como referencia reproducible de patrones de ingenieria de LLM.
- Prototipado de agentes con autocorreccion: el bucle del agente SQL puede reutilizarse para otras tareas con herramientas y validacion de resultados.
- Despliegue containerizado de servicios LLM: FastAPI y Docker facilitan llevar el RAG a un entorno de staging o produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cifras de benchmark estan marcadas como TBD hasta que se ejecuten las evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el repositorio; para el adaptador sobre Qwen2.5-1.5B, la inferencia en 4 bits requiere aproximadamente 1-2 GB de VRAM (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si para el adaptador de 1.5B, aunque no se confirma en la informacion.
- Opciones de despliegue: FastAPI y Docker para los servicios; el agente SQL usa la API de Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio es un portafolio de proyectos y no un modelo comparable con alternativas de la misma categoria. El unico artefacto de modelo asociado es el adaptador `Sidd4U/qwen2.5-1.5b-text2sql-lora`, para el que no se proporcionan datos comparativos.

## Limitaciones y advertencias

- No es un modelo desplegable: es un repositorio de proyectos; quien busque pesos o un modelo listo para inferencia debe acudir al adaptador enlazado.
- Las cifras de benchmark estan sin publicar (TBD); no hay evidencia cuantitativa de rendimiento.
- El agente SQL del quickstart depende de la API de Anthropic y de una clave externa, lo que implica coste y dependencia de un proveedor.
- El adaptador fine-tuneado se basa en un modelo de 1.5B, con capacidad limitada para tareas complejas de SQL.
- No se especifican sesgos conocidos, riesgo de alucinacion medido ni limitaciones de idioma.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias del modelo base Qwen2.5 y de las dependencias.
- Las herramientas y comprobaciones de seguridad del agente SQL solo estan probadas en local segun el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sidd4U/ai-engineer-portfolio
- Adaptador fine-tuneado: https://huggingface.co/Sidd4U/qwen2.5-1.5b-text2sql-lora
