# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Mistral-7B-Instruct-v0.3-GGUF es una familia de cuantizaciones en formato GGUF del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer decoder-only denso de 7.248.023.552 parametros (~7,25 mil millones) desarrollado por Mistral AI, afinado para instrucciones y conversacion, con una ventana de contexto de 32.768 tokens.

El repositorio resuelve el problema practico de desplegar el modelo en hardware de consumo o en servidores modestos: ofrece cuatro niveles de cuantizacion (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS con importance matrix) con metricas de fidelidad respecto a BF16 (KL media y coincidencia top-1), de modo que el usuario puede elegir el equilibrio entre tamano en disco, VRAM y perdida de calidad. El archivo mas pequeno ocupa 3,91 GB y el mayor 5,14 GB, lo que permite ejecutar el modelo en GPUs de 24 GB con contexto completo de 32K.

La relevancia actual del modelo reside en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en la inclusion de una importance matrix (10,04 MB) que mejora la fidelidad de las cuantizaciones de 4 bits. El autor declara soporte para ingles y coreano, y recomienda una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) para garantizar la compatibilidad del chat template y las banderas de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Mistral 7B Instruct v0.3) |
| Parametros totales | 7.248.023.552 (~7,25 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q5_K_M (5,14 GB), Q4_K_M (4,37 GB), IQ4_XS (3,95 GB), IQ4_XS-imat (3,91 GB) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo por cuantizacion, con tokenizer y chat template incluidos) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 7,25 mil millones de parametros, afinado por Mistral AI para seguir instrucciones y mantener conversaciones multi-turno. Esta publicacion no reentrena ni modifica la arquitectura: Xylolabs convierte los pesos originales a GGUF y aplica cuantizacion por bloques con llama.cpp, generando cuatro variantes. La model card no detalla el volumen de tokens de preentrenamiento, la composicion del dataset ni si el afinado original incluyo RLHF o DPO; esos datos corresponden a la model card del modelo base de Mistral AI, que la ficha de Xylolabs remite como referencia de citacion.

La innovacion tecnica de esta publicacion es la inclusion de una importance matrix (`Mistral-7B-Instruct-v0.3.imatrix`, 10,04 MB) empleada en la variante IQ4_XS-imat, que reduce la KL media frente a BF16 de 0,0291 (IQ4_XS estandar) a 0,0226 y eleva la coincidencia top-1 de 92,14% a 93,22% con un archivo ligeramente mas pequeno (3,91 GB frente a 3,95 GB). Las metricas de fidelidad se calcularon sobre 16.288 posiciones de texto en ingles y coreano, comparando cada cuantizacion contra una pasada BF16 de referencia en transformers. El repositorio incluye tambien un archivo `BENCHMARKS.md` y un CSV (`accuracy-by-size.csv`) con las comparativas frente a cuantizaciones rivales.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat incluida en cada archivo GGUF.
- Seguimiento de instrucciones y respuesta a prompts conversacionales, heredado del afinado Instruct v0.3 de Mistral AI.
- Generacion de codigo y resolucion de tareas de razonamiento basico propias de un modelo de 7B.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues declaradas para ingles y coreano; el resto de idiomas no esta garantizado por el autor.
- Compatibilidad con `llama-server` y con la bandera `--jinja` para aplicar el chat template, lo que habilita su uso detras de una API compatible con OpenAI.
- Ejecucion en CUDA, Metal y CPU mediante llama.cpp, sin dependencia de frameworks de inferencia adicionales.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto, lo que permite mantener historiales largos sin truncar; la licencia Apache 2.0 elimina friccion para integrarlo en productos comerciales.
- Generacion de codigo en entornos con GPU de consumo: con la cuantizacion Q5_K_M (5,14 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y deja espacio para el contexto completo, por lo que sirve para autocompletado y explicacion de codigo en estaciones de trabajo locales.
- Procesamiento de documentos en lote: la ventana de 32K permite resumir o extraer informacion de informes, contratos o articulos sin dividirlos en fragmentos, ejecutando el modelo en CPU o en una unica GPU H100.
- Despliegue en dispositivos con memoria unificada: en Mac Studio con 128 GB o en DGX Spark, la variante Q5_K_M se ejecuta integramente en Metal o CPU, lo que habilita prototipos de IA generativa sin infraestructura de datacenter.
- Traduccion y atencion al cliente en ingles y coreano: el autor declara soporte para ambos idiomas y las metricas de fidelidad se calcularon sobre texto en esas dos lenguas, por lo que es una opcion razonable para mercados que cubran ese par linguistico.
- Backend de API compatible con OpenAI: `llama-server` acepta las mismas banderas que `llama-cli` y expone un endpoint HTTP, lo que permite sustituir servicios en la nube por inferencia local en pruebas de integracion y entornos de desarrollo.
- Evaluacion y experimentacion con cuantizaciones: la disponibilidad de cuatro niveles con metricas KL y top-1 documentadas facilita comparar el impacto de la cuantizacion en la calidad antes de fijar una variante en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL media vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Q5_K_M | 5,14 GB | 0,0079 | 95,84% |
| Q4_K_M | 4,37 GB | 0,0224 | 93,39% |
| IQ4_XS | 3,95 GB | 0,0291 | 92,14% |
| IQ4_XS-imat | 3,91 GB | 0,0226 | 93,22% |

Las metricas cubren 16.288 posiciones de texto en ingles y coreano, con una pasada BF16 en transformers como referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,91 GB (IQ4_XS-imat) y 5,14 GB (Q5_K_M) solo para los pesos; a ello hay que sumar la memoria de la cache KV para el contexto, que crece con la longitud de secuencia.
- GPU recomendadas por la model card: RTX 4090, RTX 3090 o RTX 5090 para la variante Q5_K_M con contexto de 32K; RTX 6000 Ada o dos GPUs de 24 GB para 48 GB de memoria; una H100 de 80 GB, una B200 de 192 GB o una B300 de 288 GB para despliegues en datacenter.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM para las cuantizaciones de 4 bits con contexto moderado; la model card cita explicitamente RTX 4090, RTX 3090 y RTX 5090.
- Memoria unificada: soportado en Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) y DGX Spark (128 GB unificados).
- Opciones de despliegue: llama.cpp (compilacion con `-DGGML_CUDA=ON` para NVIDIA), `llama-cli` y `llama-server`; el autor exige el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. No se mencionan vLLM, TGI ni Ollama en la model card, aunque el formato GGUF es compatible con Ollama por diseno.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar el rendimiento de este modelo frente a alternativas. La comparativa se limita a caracteristicas objetivas:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-GGUF | ~7,25 mil millones | 32.768 | Apache 2.0 | GGUF | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | ~7,25 mil millones | 32.768 | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones GGUF de Mistral 7B Instruct v0.3 | ~7,25 mil millones | 32.768 | Apache 2.0 (heredada) | GGUF | Hugging Face |

La diferencia principal frente al modelo original es el formato GGUF y la cuantizacion, que reducen el peso de 14-15 GB en BF16 a 3,91-5,14 GB a costa de una perdida de fidelidad documentada. Frente a otras cuantizaciones GGUF del mismo modelo base, la model card incluye un archivo `BENCHMARKS.md` con comparativas, pero su contenido no se reproduce en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo afinado por instrucciones, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion inherente a un modelo de 7B: no dispone de mecanismos de verificacion factual y puede generar afirmaciones incorrectas con aparente seguridad.
- Cobertura idiomatica limitada: el autor solo declara ingles y coreano; el rendimiento en castellano no esta garantizado ni evaluado.
- Las metricas de fidelidad de cuantizacion se calcularon sobre 16.288 posiciones de texto, una muestra acotada que puede no representar todos los dominios de uso.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original de Mistral AI y citarlo segun indique su model card.
- Requiere una version concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no interpretar correctamente el chat template o las banderas `--jinja`.
- El repositorio tiene 0 likes y 3.830 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria independiente.
- No se publican resultados de benchmarks de tareas, por lo que no es posible comparar su calidad real frente a otros modelos de 7B sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit recomendado de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks de cuantizaciones (referenciado en la model card): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano (referenciado en la model card): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
