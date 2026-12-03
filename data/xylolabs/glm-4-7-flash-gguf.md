# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es una distribucion cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs. El repositorio contiene unicamente dos ficheros de pesos cuantizados en IQ4_XS (con y sin matriz de importancia) pensados para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer de aproximadamente 31.220 millones de parametros, y esta distribucion permite ejecutarlo en GPUs de consumo con 24 GB de VRAM.

El problema que resuelve es el de hacer accesible un modelo de ~31B en hardware asequible: con el fichero IQ4_XS (16,9 GB) cabe en una RTX 4090 o RTX 3090 con 32K de contexto, y en GPUs de 32 GB o mas permite 128K de contexto. La licencia MIT facilita su adopcion tanto en investigacion como en productos comerciales.

Es relevante ahora porque el ecosistema llama.cpp permite desplegar el modelo sin dependencias de frameworks pesados, y la model card incluye una tabla de precision frente a BF16 con divergencia KL y acuerdo top-1 para decenas de cuantizaciones, lo que permite elegir el nivel de compromiso entre tamano y fidelidad con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.7-Flash; la model card del GGUF no detalla la arquitectura interna) |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K soportado en GPUs con 32 GB o mas; 32K en GPUs de 24 GB (segun tabla de hardware del autor) |
| Tipos de cuantizacion | IQ4_XS e IQ4_XS con matriz de importancia (imatrix); la tabla de precision compara ademas Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K y variantes UD de Unsloth, pero los ficheros publicados en este repo son solo IQ4_XS e IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta distribucion no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Se sabe que el modelo original es zai-org/GLM-4.7-Flash, de la familia GLM, con 31.221.488.576 parametros. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

En cuanto al proceso de cuantizacion, Xylolabs convirtio los pesos originales a GGUF y los cuantizo a IQ4_XS. El repositorio incluye una matriz de importancia (`GLM-4.7-Flash.imatrix`, 144,88 MB) generada para los niveles cuantizados, anadida el 2026-11-29. La model card proporciona metricas de fidelidad frente a BF16: el IQ4_XS sin imatrix tiene una divergencia KL de 0,104733 en WikiText-2 con un acuerdo top-1 del 87,230%, y en held-out KL de 0,112765 con top-1 del 88,069%. La version con imatrix presenta KL de 0,116921 en WikiText-2 con top-1 del 87,593%, y held-out KL de 0,161118 con top-1 del 87,490%. Para comparar, el Q8_0 de llama.cpp alcanza un top-1 del 96,578% en WikiText-2.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y `text-generation`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a traves de infraestructura compatible con la API de Hugging Face.
- Ejecucion en llama.cpp: soporta `llama-cli` y `llama-server` con la flag `--jinja` para plantillas de chat.
- Idiomas: ingles y coreano segun los metadatos del repositorio.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, vision, modo thinking): no disponibles en la informacion proporcionada; deben consultarse en la model card de zai-org/GLM-4.7-Flash.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 24 GB: cargando `GLM-4.7-Flash-IQ4_XS.gguf` con `-ngl 99` en una RTX 4090 o RTX 3090 se obtiene un modelo de ~31B con 32K de contexto, adecuado para asistentes de codigo o analisis de documentos sin depender de la nube.
- Servicio de inferencia self-hosted: `llama-server` con la misma flag `--jinja` permite exponer el modelo como API HTTP para integrarlo en aplicaciones internas, con la ventaja de que la licencia MIT no impone restricciones de uso comercial.
- Procesamiento de documentos largos: en GPUs con 32 GB o mas (RTX 5090, RTX 6000 Ada, H100, H200, B200) el modelo admite 128K de contexto, lo que permite resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Prototipado e investigacion: la licencia MIT y el formato GGUF facilitan experimentar con el modelo en entornos academicos y comparar su comportamiento con otras cuantizaciones usando la tabla de precision publicada.
- Aplicaciones en coreano e ingles: los idiomas declarados permiten usarlo en tareas de traduccion o generacion de contenido bilingue entre ambos idiomas.
- Despliegue en hardware Apple Silicon: la tabla del autor incluye Mac Studio M5 Max y M5 Ultra con memoria unificada de 128, 256 y 512 GB, por lo que puede ejecutarse en Metal con contexto completo de 128K.
- Evaluacion de cuantizaciones: el repositorio incluye la imatrix y metricas KL/top-1 frente a BF16, lo que permite a un equipo decidir con datos si IQ4_XS es suficiente para su caso o si necesita una cuantizacion mayor de otro repositorio.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para este modelo. Lo que si publica son metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 33,201 GB | 0,012020 | 96,578% | 0,032733 | 96,363% |
| Unsloth UD-Q6_K_XL | 26,175 GB | 0,022205 | 96,044% | 0,045145 | 95,696% |
| llama.cpp Q5_K_M | 22,171 GB | 0,046130 | 92,554% | 0,058460 | 92,686% |
| llama.cpp Q4_K_M | 18,905 GB | 0,272657 | 87,010% | 0,136810 | 88,520% |
| IQ4_XS (este repo) | 16,876 GB | 0,104733 | 87,230% | 0,112765 | 88,069% |
| IQ4_XS-imat (este repo) | 16,713 GB | 0,116921 | 87,593% | 0,161118 | 87,490% |
| llama.cpp Q3_K_M | 14,984 GB | 0,373296 | 79,897% | 0,244977 | 82,029% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,9 GB para el fichero IQ4_XS (16,876 GB) e IQ4_XS-imat (16,713 GB), mas el espacio de cache KV correspondiente al contexto configurado.
- GPUs de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) con 32K de contexto; en RTX 5090 (32 GB) permite 128K. La model card no confirma otros modelos de consumo.
- GPUs profesionales y de centro de datos: RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB), todos con 128K de contexto segun la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB), con 128K de contexto.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; soporte CUDA, Metal y CPU. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento en tareas de otros modelos comparables, por lo que la comparacion se limita a las alternativas de cuantizacion del mismo modelo base presentes en la tabla de precision:

| Alternativa | Tamano | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Este repo (IQ4_XS / IQ4_XS-imat) | 16,7-16,9 GB | 32K en 24 GB; 128K en 32 GB+ | MIT | Hugging Face, llama.cpp |
| llama.cpp Q8_0 | 33,2 GB | limitado por VRAM (no cabe en 24 GB) | MIT (modelo base) | llama.cpp |
| llama.cpp Q4_K_M | 18,9 GB | limitado por VRAM | MIT (modelo base) | llama.cpp |
| Unsloth UD-Q4_K_XL | 17,5 GB | limitado por VRAM | MIT (modelo base) | Hugging Face (Unsloth) |

Comparativa con modelos de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se publican dos ficheros de pesos (IQ4_XS e IQ4_XS-imat); no hay versiones de mayor precision en este repositorio.
- La cuantizacion IQ4_XS introduce perdida de fidelidad medible: top-1 del 87,230% en WikiText-2 frente al 96,578% del Q8_0. Para tareas sensibles a la precision puede ser insuficiente.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones especificas del modelo base en la model card de esta distribucion.
- La licencia MIT se aplica a esta conversion; deben verificarse los terminos del modelo base zai-org/GLM-4.7-Flash antes de un uso comercial.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar el modelo correctamente.
- El contexto de 128K solo es viable con 32 GB o mas de VRAM o memoria unificada; en 24 GB queda limitado a 32K.
- El repositorio tiene solo 2 likes y 3700 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Licencia en el repositorio: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/LICENSE
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/resolve/main/accuracy-top1-dark.png
