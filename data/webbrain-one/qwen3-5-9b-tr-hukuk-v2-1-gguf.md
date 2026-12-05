# webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-GGUF

## Resumen

Qwen 3.5 9B Türkçe Hukuk v2.1 es un ajuste fino del modelo base Qwen/Qwen3.5-9B orientado especificamente al dominio juridico turco (hukuk). Lo desarrolla webbrain-one como modelo por defecto de su aplicacion de escritorio PekBilen, una herramienta que asiste en tareas de derecho: resumenes de sentencias, redaccion de demandas, notas de procedimiento y consultas sobre legislacion. El modelo se distribuye unicamente en formato GGUF cuantizado para inferencia local con llama.cpp.

La version v2 se entreno mediante LoRA (rango 32, alfa 64, aplicado a todas las capas lineales) sobre 6.013 ejemplos generados en el formato de prompt propio de la aplicacion, con documentos como fuente en contexto. La v2.1 anade una fase de DPO con 202 pares de preferencia para penalizar respuestas con citas de tribunal, importes o articulos no presentes en la fuente. El modelo tiene 8.953.803.264 parametros y una ventana de contexto configurada en 32.768 tokens en los ejemplos de uso.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de especializacion vertical (LoRA + DPO + verificadores de atribucion) sobre un modelo denso de ~9B, empaquetado en cuantizaciones IQ4_XS e IQ3_M que caben en GPU de consumo. La licencia es propietaria y privada, lo que limita seriamente su reutilizacion fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B); sin capa MTP en el ajuste |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server`); maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS (5,20 GB) e IQ3_M (4,42 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Propietaria y privada (`proprietary-private`, `license: other`); distribucion no autorizada prohibida |
| Formato de pesos | GGUF (llama.cpp b11724 o superior); incluye fichero `imatrix_v2.1.dat` |
| Tamano del repo | 9,6 GB |
| Metodo de ajuste | LoRA (r 32, alfa 64) + DPO (202 pares de preferencia) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros. El ajuste fino se realizo con LoRA de rango 32 y alfa 64 aplicado a todas las capas lineales del modelo de lenguaje, sobre 6.013 ejemplos construidos en el formato de prompt de la aplicacion PekBilen: documentos aportados como fuente en el contexto, reglas de la aplicacion, esqueletos de demandas y plantillas de pasos. Cada respuesta objetivo paso por verificadores de atribucion y de tarea de la propia aplicacion, ademas de controles de calidad adicionales que descartan importes, fechas, articulos y referencias judiciales ausentes en la fuente.

La version 2.1 anade una etapa de DPO sobre 202 pares de preferencia. En cada par, la respuesta rechazada es una generacion del propio v2 que no supero los verificadores en tareas nuevas de los documentos de entrenamiento (mayoritariamente citas de tribunal inexistentes), y la respuesta elegida es la que si paso el control para el mismo prompt. La cuantizacion se genero con importance matrix calculada sobre 400 prompts en el formato de la aplicacion. La capa MTP (multi-token prediction) no fue entrenada y se elimino del fichero, quedando 32 capas, con los metadatos corregidos en consecuencia. No se documentan en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del corpus mas alla de los 6.013 ejemplos citados.

## Capacidades

- Generacion de texto en turco juridico: resumenes de sentencias, respuestas a preguntas sobre documentos y vision general de casos.
- Redaccion de escritos procesales: demandas de apelacion (istinaf) y de casacion (temyiz), con estructura de esqueleto y pasos de plantilla.
- Notas de procedimiento y de riesgo procesal.
- Consulta sobre legislacion (mevzuat) cuando los articulos estan presentes en el contexto o en el entrenamiento.
- Modo de razonamiento activable y desactivable mediante `chat_template_kwargs: {"enable_thinking": true|false}`.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo tras una API compatible con OpenAI mediante llama.cpp.
- Capacidad de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de sentencias para despachos: el modelo condensa resoluciones judiciales turcas manteniendo la estructura de hechos, fundamentos y fallo, con la ventaja de que el entrenamiento penalizo explicitamente la invencion de referencias judiciales.
- Redaccion asistida de demandas de apelacion y casacion: genera el esqueleto completo del escrito a partir de los documentos del caso, adecuado para un primer borrador que el abogado revisa y firma.
- Consulta documental en escritorio: al ejecutarse en local con llama.cpp sobre una GPU de consumo, permite cargar PDFs y expedientes sin enviar datos de clientes a servicios en la nube, algo critico por secreto profesional.
- Notas de riesgo procesal: produce listados de plazos, cargas y puntos debiles detectados en el expediente, utiles como checklist antes de presentar un escrito.
- Formacion interna de juristas: banco de preguntas y respuestas sobre legislacion turca con contexto de 32.768 tokens para incluir varios articulos y comentarios en el mismo prompt.
- Integracion en la aplicacion PekBilen: es el modelo por defecto de la app de escritorio, servido con `llama-server -m ... --jinja -c 32768 -ngl 99` y muestreo temperatura 0,3 / top-p 0,9.
- Prototipado de asistentes juridicos en turco: sirve como referencia de un pipeline LoRA + DPO + verificadores de atribucion replicable en otros dominios regulados.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre 20 sentencias de 2026 no vistas en entrenamiento (139 tareas de un solo turno de la aplicacion) y 40 preguntas de legislacion con articulos no usados en entrenamiento. Inferencia con IQ4_XS, llama.cpp y los ajustes de muestreo de la aplicacion.

| Benchmark | v1 | v2 | v2.1 |
|---|---:|---:|---:|
| Tareas de la aplicacion, thinking activado (por defecto) | 82 / 139 | 96-97 | 102 |
| Tareas de la aplicacion, thinking desactivado | 87 / 139 | 89-93 | 97 |
| Preguntas de legislacion (40) | 5 / 40 | 39 | 38 |
| TRLawBench (97 preguntas OSYM, thinking desactivado) | 44 | 46 | 47 |
| HukukBERT cloze (750 preguntas) | 47,7 % | 47,3 % | 47,7 % |

El propio autor advierte que en TRLawBench el margen de ruido con 97 preguntas es de mas o menos 5 preguntas, por lo que las diferencias entre versiones no son significativas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6 GB para IQ4_XS (fichero de 5,20 GB) y 4,8-5,2 GB para IQ3_M (4,42 GB), contando cache KV para contextos moderados.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 8 GB entra IQ3_M con contexto reducido. Con `-ngl 99` se descargan todas las capas a GPU.
- GPU de datacenter: A100, H100 y L40S sobradas para este tamano; utiles solo si se necesita alto throughput concurrente.
- Despliegue: llama.cpp (`llama-server` b11724 o posterior) es la via documentada; Ollama y otros runners basados en llama.cpp son viables al ser GGUF estandar, aunque no estan verificados por el autor. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Contexto: el ejemplo oficial usa `-c 32768`; con IQ4_XS en 8 GB de VRAM habria que reducir contexto o usar offload parcial a CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B TR Hukuk v2.1 (este) | 8,95 B denso | 32.768 (configurado) | Ajuste juridico turco, LoRA + DPO | Propietaria privada | GGUF en HF, 238 descargas |
| Qwen/Qwen3.5-9B (base) | ~9 B denso | No disponible | Proposito general multilingue | Segun el modelo base | Publico en HF |
| Modelos juridicos turcos de proposito general | No disponible | No disponible | Ajuste juridico | Variable | No disponible |
| Modelos densos ~8-9B cuantizados (familia Llama/Mistral) | 7-9 B | 8k-128k segun variante | Proposito general | Licencias abiertas habituales | Amplia |

No se dispone de datos de benchmarks comparables entre este modelo y alternativas de la misma categoria en la informacion proporcionada; las unicas cifras publicadas son las internas del autor frente a sus propias versiones v1 y v2.

## Limitaciones y advertencias

- Licencia propietaria y privada: prohibida la distribucion no autorizada; el uso comercial fuera del ecosistema PekBilen/WebBrain no esta permitido por los terminos indicados.
- Solo turco: el ajuste esta orientado a turco juridico; el rendimiento en otros idiomas no esta evaluado y probablemente degrade respecto al modelo base.
- Riesgo de alucinacion juridica: aunque el DPO se diseno para reducir citas inventadas, el autor exige verificar articulos, numeros de expediente e importes en la fuente primaria.
- Las salidas no constituyen asesoramiento juridico segun el propio aviso del autor.
- Evaluacion limitada: 139 tareas y 40 preguntas de legislacion; TRLawBench con solo 97 preguntas y margen de ruido de mas o menos 5, por lo que las mejoras entre versiones no son concluyentes.
- Sin capa MTP: se pierde la decodificacion especulativa multi-token del modelo base, lo que reduce el throughput frente al original.
- Fichero `imatrix_v2.1.dat` necesario solo para recuantizar; no para inferencia.
- Sin datos publicos sobre sesgos, comportamiento en contextos muy largos ni estabilidad en produccion con alta concurrencia.
- Dependencia de una version minima de llama.cpp (b11724) para cargar correctamente los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento y resultados detallados: https://huggingface.co/webbrain-one/hukuk-dataset-v2
- Web del desarrollador: https://webbrain.one/
- Repositorio del proyecto WebBrain: https://github.com/webbrain-one/webbrain
- llama.cpp (runtime requerido, b11724 o superior): https://github.com/ggml-org/llama.cpp
