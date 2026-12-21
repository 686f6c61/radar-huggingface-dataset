# ProKope-AI/ProKope-SafeAgent-4B

## Resumen

ProKope-SafeAgent-4B es un modelo de clasificacion de texto y extraccion de caracteristicas desarrollado por ProKope-AI, afinado a partir de Qwen/Qwen3-4B. Su proposito es actuar como guardrail o "decision model" para agentes: evalua si una accion, llamada a herramienta o paso intermedio propuesto por un agente es segura antes de ejecutarla. Se enmarca en la categoria que el autor denomina "system-one" y "safeagents", orientada a la supervision de tool-call safety en pipelines agenticos.

El modelo tiene 4.027.737.097 parametros (aproximadamente 4B) y se distribuye en formato safetensors con codigo personalizado (`prokope_safeagent`), libreria transformers y pipeline `text-classification`. La licencia es Apache 2.0 y el acceso esta restringido (gated): requiere aceptar las condiciones en Hugging Face. El repositorio ocupa 8,1 GB y esta etiquetado unicamente para ingles.

Su relevancia actual radica en la proliferacion de agentes autonomos que ejecutan comandos en terminal, llaman a APIs y encadenan pasos multi-turno: un modelo ligero de ~4B dedicado a decidir si un paso es seguro permite insertar una capa de control de bajo coste en produccion sin depender de un LLM grande para cada verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B (arquitectura Qwen3, con codigo personalizado `prokope_safeagent`) |
| Parametros totales | 4.027.737.097 (aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Qwen/Qwen3-4B |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parametros, y se presenta como un afinado (finetune) del mismo. La model card lo etiqueta con `prokope_safeagent` y `custom_code`, lo que implica que la inferencia requiere codigo propio del autor cargado con `trust_remote_code` en transformers. El pipeline declarado es `text-classification`, coherente con su funcion de decision binaria o categorica sobre seguridad de acciones; tambien aparece `feature-extraction` entre las tareas.

Los datasets referenciados en los metadatos son `ia03/terminal-bench` e `IntelligenceLab/Long-Horizon-Terminal-Bench`, ambos orientados a tareas de terminal y horizontes largos, lo que sugiere que el afinado se ha realizado sobre escenarios de agentes que operan en entornos de terminal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto orientada a seguridad de agentes: evalua si una accion o llamada a herramienta es segura.
- Guardrail para tool-call safety: actua como filtro previo a la ejecucion de funciones o comandos.
- Modelo de decision ("system-one"): emite una decision rapida sobre el paso propuesto por un agente.
- Extraccion de caracteristicas (`feature-extraction`) para representaciones internas del texto de entrada.
- Soporte de agentes y razonamiento multi-paso en la medida en que se use como verificador intermedio de cadenas de acciones.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio, generacion de codigo ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Supervision de agentes de terminal: antes de que un agente ejecute un comando shell, el modelo clasifica la accion como segura o insegura; su tamano de ~4B permite evaluar cada paso con baja latencia en entornos donde el agente base es un LLM mayor.
- Guardrail en pipelines de tool calling: intercalado entre el planificador y el ejecutor de herramientas, filtra llamadas a APIs potencialmente peligrosas (borrado de datos, escritura en produccion, exfiltracion) antes de que se materialicen.
- Control de acciones en agentes de larga duracion: los datasets de referencia (terminal-bench y Long-Horizon-Terminal-Bench) apuntan a tareas de horizonte largo, donde un verificador ligero evita que un error temprano se propague a lo largo de la cadena.
- Filtrado de contenido en sistemas de atencion al cliente automatizada: clasifica respuestas o acciones propuestas por un bot antes de enviarlas, con la ventaja de que el modelo cabe en una GPU consumer.
- Auditoria y registro de decisiones: al ser un clasificador, sus salidas son faciles de loguear y auditar, lo que facilita trazabilidad en entornos regulados.
- Prototipado de capas de seguridad en investigacion sobre agentes: su licencia Apache 2.0 y su acceso via transformers permiten integrarlo en experimentos academicos sin restricciones de uso comercial.
- Verificacion de pasos intermedios en pipelines de CI/CD con agentes que modifican codigo o infraestructura: el modelo decide si un cambio propuesto por el agente es aceptable antes de aplicarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos incluyen la etiqueta `eval-results`, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K ni metricas especificas de seguridad de agentes).

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) alrededor de 8 GB para los pesos; en cuantizacion de 8 bits aproximadamente 4-5 GB; en 4 bits aproximadamente 2,5-3 GB (estimaciones basadas en el tamano de 4.027.737.097 parametros, no en datos oficiales del autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX A6000 para inferencia en una sola GPU.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado `prokope_safeagent`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF, llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| ProKope-SafeAgent-4B | ~4B | No disponible | Clasificacion de seguridad de agentes / guardrail | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen3-4B (modelo base) | ~4B | No disponible en esta ficha | Generacion de texto general | Apache 2.0 | Abierto |
| Clasificadores de seguridad tipo Llama Guard | No disponible en esta ficha | No disponible | Moderacion de contenido | No disponible | No disponible |

El modelo base Qwen3-4B es la referencia natural: mismo tamano y licencia, pero orientado a generacion general en lugar de decision de seguridad. No se dispone de datos de rendimiento comparado con otros guardrails de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar afinado solo en ingles, su comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un clasificador de decision, el riesgo se traslada a falsos negativos (acciones inseguras clasificadas como seguras), que no se cuantifican en la informacion disponible.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no se documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: requiere `trust_remote_code` por el codigo personalizado `prokope_safeagent`, lo que implica revisar el codigo antes de desplegarlo; con 6 descargas y 1 like, el modelo tiene adopcion muy baja y no hay evidencia publica de validacion externa; no se publican cuantizaciones ni benchmarks, por lo que el rendimiento real en produccion debe medirse antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-SafeAgent-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset terminal-bench: https://huggingface.co/datasets/ia03/terminal-bench
- Dataset Long-Horizon-Terminal-Bench: https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench
