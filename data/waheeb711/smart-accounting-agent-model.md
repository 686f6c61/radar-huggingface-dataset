# waheeb711/smart-accounting-agent-model

## Resumen

`waheeb711/smart-accounting-agent-model` no es un modelo de lenguaje con pesos publicados, sino un repositorio de configuracion y documentacion para un agente de contabilidad inteligente en arabe. Lo publica el autor independiente Waheeb Mohammed Mohsen (`waheeb711`) bajo licencia MIT y contiene un unico archivo relevante, `config.json`, que define la identidad del propietario, el modelo linguistico por defecto, las fuentes de datos y los controles de seguridad (guardrails) que restringen el comportamiento del agente.

El diseno delega la inferencia linguistica en un proveedor externo, Groq, usando por defecto `llama-3.3-70b-versatile`, mientras que la clasificacion local de transacciones se apoya en un modelo LSTM separado (`waheeb711/Smart-Accounting-LSTM-Model`). El repositorio actua, por tanto, como capa de orquestacion y politicas: define el alcance contable, impone consultas SQL de solo lectura, exige anclaje estricto de cifras y nombres a los resultados de la base de datos y establece tres modos de respuesta (`db`, `web`, `hybrid`).

Su relevancia es limitada pero ilustrativa: muestra un patron de agente vertical para contabilidad en arabe con guardrails explicitos, pensado para reducir alucinaciones en dominios donde un numero o un nombre de cliente inventado tiene consecuencias reales. No aporta arquitectura, tamano ni ventana de contexto propios, porque no publica pesos de LLM. Cuenta con 77 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de configuracion; el LLM subyacente es `llama-3.3-70b-versatile` servido por Groq) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | No disponible (solo `config.json` y `README.md`; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no describe ninguna arquitectura de red neuronal propia ni un proceso de entrenamiento. Su contenido es declarativo: un `config.json` con ajustes de sistema, guardrails y enlaces a recursos, y un `README.md` en arabe que documenta esos ajustes. La generacion de lenguaje se externaliza a Groq mediante el modelo `llama-3.3-70b-versatile`, y la clasificacion de transacciones se realiza con un modelo LSTM alojado en un repositorio hermano.

Las innovaciones tecnicas destacables son de tipo operativo, no arquitectonico: consultas SQL restringidas a lectura (`READ_ONLY_SELECT_WITH`), anclaje estricto a resultados (`STRICT_GROUNDING`) para evitar cifras o nombres no presentes en la consulta, una regla de resolucion de entidades (`IsCustomer=false` implica proveedor; `IsCustomer=true` implica cliente) y separacion de fuentes en el modo hibrido. No se documentan volumenes de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en arabe orientada al dominio contable: tablas, clientes, proveedores, beneficios, perdidas, asientos y auditoria.
- Rechazo explicito de consultas fuera de alcance, segun el guardrail de dominio.
- Consulta de bases de datos mediante SQL de solo lectura, sin permitir comandos de modificacion.
- Respuestas ancladas a resultados de consulta, con prohibicion de inferir cifras o nombres ausentes.
- Tres modos de respuesta: `db` (solo resultado SQL), `web` (resumen de fuentes web) y `hybrid` (combinacion con separacion de fuentes).
- Clasificacion local de transacciones mediante el modelo LSTM asociado.
- Resolucion de entidades cliente frente a proveedor mediante la regla `IsCustomer`.
- Soporte de RAG y guardrails, segun las etiquetas del repositorio.
- No se documentan tool calling generico, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Consulta de informes contables en arabe: el agente traduce preguntas en lenguaje natural a consultas SQL de solo lectura y devuelve cifras ancladas a la base de datos, lo que reduce el riesgo de importes inventados en cierres mensuales.
- Clasificacion de transacciones: el modelo LSTM asociado etiqueta movimientos entrantes y salientes, y el agente aplica la regla `IsCustomer` para decidir si el movimiento corresponde a un cliente o a un proveedor.
- Auditoria y conciliacion: en modo `db`, el agente responde unicamente con resultados de consulta, lo que facilita la trazabilidad de cada cifra hasta su origen en la base de datos.
- Atencion a usuarios internos del area financiera: el guardrail de dominio rechaza preguntas ajenas a contabilidad, evitando que el asistente derive hacia temas no soportados.
- Enriquecimiento con fuentes externas: en modo `hybrid`, el agente combina datos internos con informacion web manteniendo las fuentes separadas, util para contextualizar tipos de cambio o normativa.
- Prototipado de agentes verticales: el repositorio sirve como plantilla de configuracion de guardrails, alcance y enrutado de modelos para equipos que construyan asistentes de dominio restringido.
- Integracion con Groq como backend: al delegar la inferencia en `llama-3.3-70b-versatile`, el despliegue no requiere GPU propia para la parte linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el repositorio, que no contiene pesos. La inferencia linguistica se realiza en Groq, por lo que no consume VRAM local.
- GPU recomendadas: no disponibles. El modelo LSTM asociado (`waheeb711/Smart-Accounting-LSTM-Model`) es de clasificacion y, por su naturaleza, cabe previsiblemente en CPU o en GPU consumer, aunque no se publican requisitos concretos.
- GPU consumer: no se documenta compatibilidad ni tamano del LSTM; no hay datos para confirmarlo.
- Opciones de despliegue: el LLM se sirve via API de Groq segun `config.json`; el LSTM asociado requeriria un runtime de inferencia local no especificado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni metricas, y no se identifican en la informacion proporcionada alternativas comparables de agentes contables en arabe con guardrails documentados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `waheeb711/smart-accounting-agent-model` | No disponible (sin pesos) | No disponible | No disponible | MIT | Hugging Face, 77 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos de LLM: no puede ejecutarse como modelo autonomo y depende del proveedor Groq y del modelo `llama-3.3-70b-versatile`.
- Cobertura linguistica limitada al arabe (`ar`); no se documenta soporte de otros idiomas.
- Riesgo de alucinacion mitigado solo por politica (`STRICT_GROUNDING`), no por entrenamiento; la eficacia real del guardrail no esta medida con benchmarks.
- El alcance restringido a contabilidad provoca rechazo de consultas legitimas fuera de ese dominio.
- Dependencia de un servicio externo (Groq) para la generacion de texto, con implicaciones de disponibilidad, coste y privacidad de datos contables.
- La licencia MIT permite uso comercial, pero no se documentan garantias ni auditorias de seguridad sobre el tratamiento de datos financieros.
- El proyecto tiene adopcion muy baja (77 descargas, 1 like) y no se ha validado en produccion segun la informacion disponible.
- La documentacion esta redactada en arabe, lo que puede dificultar su mantenimiento por equipos no araboparlantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/waheeb711/smart-accounting-agent-model
- Dataset del agente: `waheeb711/smart-accounting-agent-dataset` (referenciado en la model card)
- Dataset de clasificacion de transacciones: `waheeb711/Smart-Accounting-Dataset` (referenciado en la model card)
- Modelo de clasificacion LSTM: `waheeb711/Smart-Accounting-LSTM-Model` (referenciado en la model card)
- Proveedor LLM por defecto: Groq, modelo `llama-3.3-70b-versatile` (referenciado en la model card)
