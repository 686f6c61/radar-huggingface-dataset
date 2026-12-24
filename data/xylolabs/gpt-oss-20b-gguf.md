# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una cuantizacion en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de OpenAI con 20.914.757.184 parametros totales, y esta version conserva los pesos MXFP4 originales de los expertos MoE mientras cuantiza a Q8_0 las tensoras de atencion, embedding y LM head, manteniendo en F32 las normas, sesgos y el router.

El paquete incluye un unico fichero de pesos de 12,11 GB (`gpt-oss-20b-MXFP4.gguf`) y un fichero imatrix de 56,18 MB, y esta pensado para ejecutarse con llama.cpp (`llama-server`) con una ventana de contexto configurable (el ejemplo de la model card usa 32768 tokens). La cuantizacion reporta una divergencia KL media de 0,067570 sobre WikiText-2 frente a los pesos originales de referencia, con una tasa de coincidencia top-1 del 85,08%.

Resulta relevante porque permite desplegar un modelo MoE de ~21.000 millones de parametros en hardware consumer sin reentrenamiento, manteniendo los pesos MXFP4 nativos de los expertos en lugar de recuantizarlos a formatos de menor precision. La licencia es Apache 2.0, con ficheros adicionales `USAGE_POLICY` y `NOTICE` que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada en la model card; el ejemplo de ejecucion usa 32768 tokens |
| Tipos de cuantizacion | MXFP4 (expertos MoE), Q8_0 (atencion, embedding y LM head), F32 (normas, sesgos y router) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, openai/gpt-oss-20b, es un transformer con capas Mixture-of-Experts. Esta cuantizacion no modifica la arquitectura: mantiene los pesos MXFP4 originales de los expertos MoE y aplica Q8_0 a las tensoras de atencion, embedding y LM head, y F32 a normas, sesgos y router. El resultado es un fichero GGUF de 12,11 GB acompanado de un imatrix de 56,18 MB generado para cuantizacion guiada por importancia.

La model card indica que el fichero MXFP4 de 12,11 GB fue reconstruido el 6 de diciembre de 2026 con OBS/GPTQ. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

La evaluacion de precision compara contra los pesos originales (expertos MXFP4 y resto en BF16) sobre tres conjuntos: WikiText-2, texto de chat sin plantilla y texto de retencion (chunks de 512 tokens en proporcion 40/20/20):

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,067570 | 85,08% |
| Chat (sin plantilla) | 0,083791 | 83,84% |
| Held-out | 0,077734 | 83,49% |

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Ejecucion local en llama.cpp sobre CUDA, Metal y CPU.
- Compatible con endpoints (tag `endpoints_compatible`), es decir, desplegable en infraestructura de inferencia compatible con la API de llama.cpp.
- Uso como modelo base para tareas de generacion de texto en general; no se documentan capacidades especificas de vision, audio, tool calling o modo thinking en la model card.
- El soporte de plantillas de chat depende de la opcion `--jinja` en `llama-server`; la model card la incluye en el comando de ejemplo.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Capacidades de agentes y razonamiento multi-paso: no documentadas en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: cargar `gpt-oss-20b-MXFP4.gguf` con `llama-server --jinja -ngl 99 -c 32768` permite servir un MoE de ~21 mil millones de parametros en una GPU consumer o en CPU, sin depender de APIs externas.
- Prototipado de chatbots conversacionales: el tag `conversational` y el soporte de plantillas via `--jinja` permiten montar un endpoint de chat con contexto de hasta 32768 tokens para pruebas de producto.
- Evaluacion de cuantizaciones: los datos de KL y top-1 frente a los pesos originales permiten comparar esta build con otras cuantizaciones GGUF del mismo modelo base antes de decantarse por una.
- Despliegue en entornos con GPU con memoria limitada: al mantener los expertos en MXFP4 (4 bits) y el resto en Q8_0, el fichero de 12,11 GB encaja en GPUs de 16-24 GB de VRAM, algo inviable con los pesos BF16 originales.
- Procesamiento por lotes en CPU: llama.cpp permite ejecutar el modelo sin GPU, util para tareas offline donde el throughput no es critico.
- Integracion en pipelines que consumen una API compatible con `llama-server` (endpoints compatibles), por ejemplo para generacion de texto en aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es la divergencia KL y el top-1 frente a los pesos originales:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MXFP4 | 12,11 GB | 0,067570 | 85,08% | 0,083791 | 83,84% | 0,077734 | 83,49% |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 12,11 GB; con KV cache y overhead de llama.cpp, se recomienda al menos 16 GB de VRAM para contexto moderado y 24 GB para contextos largos (el ejemplo usa `-c 32768`).
- GPU recomendadas: no se especifican en la model card; por tamano de pesos encaja en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de clase A100/H100 si se quiere margen para batch y contexto largo.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas, siempre que se ajuste el contexto; en 12 GB el margen es minimo.
- Opciones de despliegue: llama.cpp (`llama-server`) en CUDA, Metal o CPU; requiere la revision `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior. No se documenta soporte en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros ficheros GGUF del mismo modelo base ni de modelos comparables en la informacion proporcionada; la model card menciona un `BENCHMARKS.md` con los "rivals", pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/gpt-oss-20b-GGUF | 20,9 mil millones (MoE) | no especificado (ejemplo con 32768) | KL 0,0676 en WikiText-2, top-1 85,08% | Apache 2.0 | GGUF para llama.cpp |
| openai/gpt-oss-20b | 20,9 mil millones (MoE) | no disponible | referencia | Apache 2.0 | pesos originales en HF |
| Otras cuantizaciones GGUF de gpt-oss-20b | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: el top-1 frente a los pesos originales baja hasta el 83,49% en el conjunto held-out y el KL llega a 0,083791 en chat sin plantilla.
- No se han publicado resultados de benchmarks de capacidades (razonamiento, codigo, matematicas) para esta build; no se puede asumir que el rendimiento sea equivalente al del modelo en BF16.
- Los idiomas soportados no estan documentados en el Hub ni en la model card.
- El modelo base es un MoE con parametros activos no disponibles en la informacion; el coste por token puede ser mayor de lo que sugiere el tamano total si se despliega con precision insuficiente.
- La licencia es Apache 2.0, pero incluye ficheros `USAGE_POLICY` y `NOTICE` cuyo contenido no esta en la informacion disponible; deben revisarse antes de un uso comercial.
- Requisito estricto de version: se necesita llama.cpp `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior; versiones antiguas pueden fallar al leer los tipos de tensor MXFP4.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; no se documentan mitigaciones especificas en esta build.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` (en el repo del modelo): https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/BENCHMARKS.md
