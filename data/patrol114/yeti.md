# patrol114/Yeti

## Resumen

Yeti es un modelo de lenguaje de gran tamano (39.072.596.736 parametros, aproximadamente 39,1 mil millones) publicado por el usuario patrol114 en Hugging Face. Se trata de un ajuste fino (fine-tune) derivado de DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored, que a su vez se apoya en la familia Qwen (la etiqueta `qwen3_5_text` sugiere una base Qwen 3.5 de texto). El modelo esta orientado a generacion de texto conversacional y razonamiento, con un enfasis explicito en contenido sin censura ("uncensored"), y se distribuye tanto en safetensors como en formato GGUF para inferencia local.

La relevancia de Yeti radica en su tamano (cerca de 40B) combinado con la disponibilidad de cuantizaciones GGUF, lo que permite desplegarlo en hardware de gama alta orientado a consumidor o en servidores con GPU profesionales. El repositorio es considerablemente grande (350,7 GB), lo que refleja la presencia de multiples variantes de cuantizacion. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La informacion publica disponible es limitada: no se detallan los datos de entrenamiento, el proceso de ajuste ni resultados de benchmarks. Esta ficha se limita a los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, etiqueta `qwen3_5_text`); detalles no disponibles |
| Parametros totales | 39.072.596.736 (~39,1B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes en el repo); niveles concretos no disponibles |
| Idiomas soportados | ingles (en), polaco (pl) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Yeti es un fine-tune sobre DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored, que a su vez parte de la familia Qwen. La etiqueta `qwen3_5_text` apunta a una arquitectura transformer de la linea Qwen 3.5 en su variante de texto, con aproximadamente 39,1 mil millones de parametros. El modelo emplea tecnicas de ajuste fino con LoRA (la etiqueta `lora` figura en el repositorio) sobre el modelo base, orientadas a conversacion y razonamiento sin las restricciones de alineacion habituales.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco constan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Todos estos datos deben considerarse "no disponibles".

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (la etiqueta `reasoning` figura en el repositorio; el modo "thinking" concreto no esta documentado).
- Generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ingles y polaco segun las etiquetas del repositorio.
- Contenido sin censura ("uncensored"): el ajuste elimina parte de las restricciones de alineacion del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible`): puede servirse mediante infraestructura de inferencia estandar.

## Casos de uso

- Generacion de texto creativo sin restricciones de contenido: util para escritura de ficcion, guiones o narrativa donde se requiere menor filtrado editorial, aprovechando el ajuste "uncensored" sobre una base de ~39B.
- Asistencia conversacional en ingles y polaco: el modelo cubre ambos idiomas segun sus etiquetas, lo que lo hace adecuado para atencion al cliente o asistentes en esos mercados.
- Investigacion sobre alineacion y seguridad: al ser un modelo deliberadamente sin censura, sirve como objeto de estudio para analizar comportamientos y sesgos en modelos sin RLHF restrictivo.
- Despliegue local con GGUF: las cuantizaciones permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta o en configuraciones con memoria unificada, para prototipado offline.
- Generacion de datos sinteticos: un modelo de ~39B sin filtros puede emplearse para producir corpus de entrenamiento o evaluacion en dominios donde otros modelos rechazan generar contenido.
- Experimentacion con fine-tuning posterior: al distribuirse en safetensors, sirve como base para ajustes adicionales con LoRA sobre tareas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~39B, las cuantizaciones GGUF de 4 bits requieren del orden de 20-24 GB, y las de 8 bits en torno a 40 GB (estimaciones generales, no confirmadas para este modelo).
- GPU recomendadas: no disponible en la informacion del repositorio.
- Compatibilidad con GPU de consumidor: probable con cuantizaciones bajas en GPUs de 24 GB (por ejemplo, RTX 4090) o mediante memoria unificada; no confirmado.
- Opciones de despliegue: llama.cpp / Ollama para GGUF; vLLM o TGI para safetensors (compatibilidad no verificada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yeti (patrol114) | ~39,1B | no disponible | other (gated) | safetensors, GGUF | Fine-tune uncensored sobre base Qwen |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored | ~40B (segun nombre) | no disponible | no disponible | no disponible | Modelo base directo de Yeti |
| Familia Qwen 3.5 (base) | variable | no disponible | no disponible | safetensors, GGUF | Modelo original sin ajuste uncensored |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificables; los datos de rendimiento y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": carece de las salvaguardas de alineacion habituales, por lo que puede generar contenido sensible, ofensivo o inapropiado sin filtros.
- Riesgo elevado de alucinacion: no consta evaluacion de fidelidad ni benchmarks que lo cuantifiquen.
- Cobertura idiomatica limitada: solo ingles y polaco segun las etiquetas; el rendimiento en castellano no esta garantizado.
- Licencia "other" con acceso restringido: es necesario aceptar condiciones en Hugging Face; el uso comercial debe verificarse contra los terminos exactos, que no se detallan.
- Sin documentacion de contexto maximo: planificar el despliegue sin asumir una ventana concreta.
- Repositorio muy grande (350,7 GB): la descarga completa exige almacenamiento considerable; conviene descargar solo la cuantizacion necesaria.
- Procedencia del ajuste no documentada: no se especifican datos, metodologia ni autor responsable mas alla del usuario patrol114.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrol114/Yeti
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored
