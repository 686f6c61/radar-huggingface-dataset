# shahji007/multicrm-script-writer

## Resumen

`multicrm-script-writer` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct creado por el usuario `shahji007`, orientado a la generacion de guiones de ventas B2B en formato JSON estructurado. Se presenta como LLM de respaldo (fallback) para un sistema llamado Multi-CRM Orchestrator, encargado de generar contenido para llamadas (`CALL`), correos (`EMAIL`), SMS (`SMS`) y propuestas (`PROPOSAL`) cuando el proveedor principal (Gemini) no esta disponible.

El modelo parte de la version cuantizada en 4 bits de Qwen2.5-3B-Instruct de Unsloth y se entrena mediante QLoRA con un conjunto de datos muy reducido: 64 ejemplos de ventas B2B validados por esquema (54 de entrenamiento y 10 de validacion). Su relevancia radica en que demuestra un caso de uso muy concreto: forzar a un modelo de 3B a producir siempre JSON valido con secciones y limites de longitud exactos, algo que el modelo base solo logra en el 40% de los casos.

La ficha refleja un modelo de nicho, con muy poca difusion (56 descargas, 0 likes) y documentacion limitada, por lo que varios parametros tecnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4-bit NF4; el ajuste se realizo con QLoRA (rank 16, alpha 32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen2.5-3B-Instruct, un modelo de 3.000 millones de parametros de la familia Qwen2.5. El ajuste se realizo con QLoRA sobre la version `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, usando cuantizacion 4-bit NF4, rango LoRA de 16, alpha de 32 y enmascaramiento de respuesta solo en el turno del asistente (assistant-only response masking), una tecnica habitual para que el modelo aprenda el formato de salida sin penalizar el contexto de entrada.

El conjunto de entrenamiento consta de 64 ejemplos de ventas B2B validados por esquema (54 de entrenamiento y 10 de validacion), con 4 epocas, tasa de aprendizaje de 0,0002 con decaimiento coseno y un pico de VRAM de 9,48 GB durante el entrenamiento. No se mencionan tecnicas de RLHF, DPO ni innovaciones arquitectonicas adicionales; el objetivo del ajuste es puramente de formato y adherencia a reglas (JSON valido, encabezados exactos, limites de palabras y caracteres, reglas de grounding y seguridad).

## Capacidades

- Generacion de texto en ingles orientada a guiones de ventas B2B.
- Salida en JSON estructurado y validado por esquema, con encabezados de seccion exactos.
- Generacion de cuatro tipos de contenido: llamadas (`CALL`), correos (`EMAIL`), SMS (`SMS`) y propuestas (`PROPOSAL`).
- Cumplimiento de limites de longitud en palabras y caracteres.
- Aplicacion de reglas de grounding y seguridad (segun la evaluacion del autor, 100% de cumplimiento tanto en el modelo base como en el ajustado).
- Actua como respaldo de un orquestador multi-CRM cuando el proveedor principal no esta disponible.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de guiones de llamada comercial: el modelo produce el guion completo en JSON con las secciones y limites de longitud exigidos, lo que permite al orquestador enviarlo directamente a un CRM sin post-procesado.
- Redaccion de correos de prospeccion B2B: genera el cuerpo del correo respetando el esquema y las reglas de seguridad, util en flujos automatizados de outbound marketing.
- Mensajes SMS de seguimiento: al estar entrenado con limites estrictos de caracteres, es adecuado para canales con restricciones de longitud como SMS.
- Generacion de propuestas comerciales: produce el borrador estructurado de la propuesta con las secciones exactas que espera el orquestador.
- Respaldo (fallback) de alta disponibilidad: cuando la API de Gemini falla o no esta disponible, el orquestador puede redirigir la peticion a este modelo local sin romper el contrato de formato JSON.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo de 3B ejecutable localmente, permite generar guiones sin enviar datos de clientes a APIs externas.
- Prototipado de pipelines de ventas asistidas por IA: sirve como componente de bajo coste para validar el orquestador antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion en el split de validacion reservado (10 ejemplos), segun el autor:

| Metrica | Modelo base | Ajustado |
|---|---:|---:|
| JSON valido | 60,0% | 100,0% |
| Encabezados de seccion exactos | 40,0% | 100,0% |
| Limites de palabras y caracteres | 40,0% | 100,0% |
| Reglas de grounding y seguridad | 100,0% | 100,0% |
| Cumplimiento de produccion completo | 40,0% | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion se limita a metricas de conformidad de formato sobre un conjunto de validacion muy pequeno (10 ejemplos), por lo que la significacion estadistica es limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento alcanzo un pico de 9,48 GB con QLoRA en 4 bits, lo que da una referencia del orden de magnitud. La inferencia en 4 bits de un modelo de 3B suele situarse en el rango de 2 a 4 GB, pero el dato no esta confirmado en la documentacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se realizo con Unsloth, compatible con GPUs NVIDIA consumer y de datacenter.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no hay confirmacion explicita.
- Opciones de despliegue: no documentadas; al estar en formato safetensors y derivar de Qwen2.5, seria compatible con frameworks estandar como vLLM, llama.cpp, Ollama o TGI, pero el autor no lo especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multicrm-script-writer | No disponible (base Qwen2.5-3B) | No disponible | Guiones de ventas JSON | No disponible | Hugging Face (56 descargas) |
| Qwen2.5-3B-Instruct (base) | 3B | 32K (segun documentacion de Qwen2.5) | Instrucciones generales | Apache 2.0 (segun Qwen) | Ampliamente disponible |
| Otros fine-tunes de Qwen2.5-3B | Variable | Variable | Variable | Variable | Comunidad |

No se dispone de comparativas publicadas con modelos de la misma categoria dentro de la informacion proporcionada. La unica comparacion documentada es frente al modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (64 ejemplos), lo que limita la generalizacion a dominios o formatos no vistos.
- Evaluacion sobre solo 10 ejemplos de validacion; los porcentajes del 100% deben interpretarse con cautela.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia no especificada: no se puede confirmar si se permite uso comercial, por lo que conviene verificar los terminos del modelo base Qwen2.5-3B-Instruct antes de produccion.
- Modelo de nicho con escasa adopcion (56 descargas, 0 likes) y sin mantenimiento documentado.
- Riesgo de alucinacion inherente a un modelo de 3B, aunque el ajuste prioriza el cumplimiento de formato sobre la veracidad del contenido.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.
- El tamano del repo (12,4 GB) es notablemente superior al esperado para un modelo de 3B en 4 bits, lo que podria indicar pesos duplicados o checkpoints intermedios; conviene revisar los archivos antes del despliegue.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran llamadas a funciones.

## Enlaces

- Hugging Face: https://huggingface.co/shahji007/multicrm-script-writer
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
