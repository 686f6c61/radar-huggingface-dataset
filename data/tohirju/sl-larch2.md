# Tohirju/sl-larch2

## Resumen

`Tohirju/sl-larch2` es un checkpoint de modelo de lenguaje publicado en Hugging Face por el usuario Tohirju. El repositorio contiene pesos en formato safetensors con un tamano total de 4,5 GB, lo que situa al modelo, de forma aproximada, en la horquilla de los 7 a 8 mil millones de parametros en precision de 16 bits (asumiendo pesos densos y sin cuantizar). No se dispone de informacion publica sobre la arquitectura concreta, el proceso de entrenamiento ni los datos utilizados.

El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos, y la licencia aparece etiquetada como "other", sin que se detalle el texto completo de los terminos. El pipeline no esta declarado y no se listan idiomas soportados en las etiquetas del repositorio.

La relevancia de esta ficha es, por tanto, limitada y fundamentalmente descriptiva: se trata de un checkpoint de autoria individual, sin model card tecnica publica, sin benchmarks y sin documentacion de arquitectura. Cualquier evaluacion en produccion requeriria una inspeccion directa de los pesos y de los ficheros de configuracion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (estimacion por tamano de repo: ~7-8 B en fp16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados; acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. El unico dato estructural es el formato de pesos (safetensors) y el tamano del repositorio (4,5 GB), compatible con un transformer denso de aproximadamente 7-8 mil millones de parametros almacenado en fp16 o bf16. No se puede confirmar ni descartar el uso de atencion agrupada (GQA), mezcla de expertos, atencion lineal ni arquitecturas hibridas.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones multilingues), sobre fases de ajuste fino supervisado, RLHF o DPO, ni sobre tecnicas de decodificacion especulativa o modos de razonamiento extendido. Toda esta seccion queda como no disponible hasta que el autor publique una model card o los ficheros de configuracion (`config.json`, `generation_config.json`) sean accesibles tras aceptar las condiciones de acceso.

## Capacidades

- Generacion de texto: capacidad esperable por el formato y tamano del checkpoint, no verificada documentalmente.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no consta que la model card las mencione.

## Casos de uso

Dado que no existe documentacion tecnica publica, los siguientes casos son escenarios plausibles de evaluacion, no usos validados:

- Evaluacion comparativa interna: descargar el checkpoint tras aceptar las condiciones y ejecutar una bateria propia de prompts (MMLU reducido, GSM8K, HumanEval) para determinar si el modelo es competitivo frente a alternativas de 7-8 B.
- Pruebas de concepto de generacion de texto en castellano: validar cualitativamente la fluidez y correccion idiomatica antes de considerar cualquier integracion.
- Experimentacion academica con checkpoints de autoria individual: util como objeto de estudio de practicas de publicacion (licencias "other", acceso gated, ausencia de model card).
- Base para ajuste fino supervisado: si la licencia finalmente lo permite, serviria como punto de partida para LoRA/QLoRA sobre dominios verticales, previa verificacion de los terminos.
- Despliegue local en hardware de consumo: con 4,5 GB en safetensors, una cuantizacion a 4 bits permitiria inferencia en GPUs de 8-12 GB de VRAM, util para prototipos offline.
- Analisis de seguridad y reproducibilidad: auditar los pesos en busca de comportamientos anomalos, sesgos o contaminacion, dada la ausencia de informacion de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 15-16 GB para pesos, mas overhead de KV cache; requiere GPU de 24 GB o superior para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB de pesos; viable en RTX 4080/4090.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4-5 GB de pesos; viable en RTX 3060 12 GB, RTX 4060 Ti 16 GB y similares.
- GPUs recomendadas para fp16: A100 40/80 GB, H100, L40S, RTX 4090 (con contexto limitado).
- Despliegue: no hay ficheros GGUF publicados en el repositorio, por lo que llama.cpp u Ollama requeririan conversion propia desde safetensors. Para vLLM o TGI seria necesario disponer de `config.json` y verificar compatibilidad de arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No es posible establecer una comparativa rigurosa sin datos de arquitectura, contexto ni rendimiento. Se incluye una referencia orientativa por tamano de repositorio:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tohirju/sl-larch2 | no disponible (~7-8 B estimado) | no disponible | other (gated) | Hugging Face, acceso restringido |
| Mistral 7B | 7,3 B | 32k | Apache 2.0 | Abierta |
| Llama 3.1 8B | 8 B | 128k | Llama 3.1 Community License | Abierta con condiciones |
| Qwen2.5 7B | 7,6 B | 128k | Apache 2.0 (mayoria de variantes) | Abierta |

La comparacion se limita a tamano y licencia: no hay datos de rendimiento del modelo evaluado que permitan contrastar calidad.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, filtros de seguridad ni evaluaciones.
- Riesgo elevado de alucinacion no caracterizado: sin benchmarks ni evaluaciones publicadas no se puede acotar la fiabilidad factual.
- Licencia "other" sin texto visible: no se puede confirmar si el uso comercial esta permitido; es imprescindible revisar los terminos antes de cualquier despliegue productivo.
- Acceso gated: la descarga requiere aceptar condiciones, lo que anade friccion a pipelines automatizados y a la reproducibilidad.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en ningun otro idioma concreto.
- Contexto desconocido: no se puede planificar el uso en tareas de contexto largo (RAG, analisis de documentos extensos).
- Sin ficheros GGUF ni cuantizaciones oficiales: el despliegue en entornos de bajos recursos exige conversion propia y validacion de la arquitectura.
- Repositorio sin descargas ni likes: no existe evidencia de uso comunitario ni de validacion externa del checkpoint.
- Fechas de creacion y actualizacion en 2026: conviene verificar la procedencia y la integridad de los pesos antes de ejecutarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-larch2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
