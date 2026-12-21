# Xylolabs/gpt-oss-20b-GGUF

## Resumen

`Xylolabs/gpt-oss-20b-GGUF` es una cuantizacion en formato GGUF del modelo `openai/gpt-oss-20b` de OpenAI, preparada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 20.914.757.184 parametros totales y pesos nativos en MXFP4 para los expertos, lo que permite inferencia local en hardware de consumo con un unico archivo de 12,11 GB.

La aportacion de esta ficha no es un modelo nuevo, sino una distribucion optimizada: mantiene los pesos MXFP4 originales de los expertos, cuantiza atencion, embeddings y LM head a Q8_0, y deja normas, sesgos y router en F32. Incluye una matriz de importancia (`gpt-oss-20b.imatrix`) y una reconstruccion con OBS/GPTQ del archivo MXFP4 de 12,11 GB. Es relevante porque permite desplegar un MoE de ~21B en GPUs consumer y en CPU con llama.cpp usando el mismo formato de pesos que el modelo original, con perdidas de calidad medidas y documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), pesos de expertos en MXFP4 |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (`-c 32768`); maxima no disponible |
| Tipos de cuantizacion | MXFP4 (expertos), Q8_0 (atencion, embedding, LM head), F32 (normas, sesgos, router); archivo BF16 retirado el 2026-12-17 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas archivo de matriz de importancia `.imatrix` |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con capas Mixture-of-Experts: los tensores de los expertos se almacenan en MXFP4, mientras que atencion, embeddings y LM head se mantienen en Q8_0 en esta distribucion GGUF, y las normas, sesgos y el router en F32. Esta combinacion reduce el tamano a 12,11 GB sin recuantizar los expertos, que conservan los pesos originales del modelo de OpenAI.

La cuantizacion se ha reconstruido con OBS/GPTQ (changelog del 2026-12-06) y se ha generado una matriz de importancia (`gpt-oss-20b.imatrix`, 56,18 MB) para los niveles cuantizados. La model card reporta divergencia KL y acuerdo top-1 frente a los pesos originales (expertos MXFP4, resto BF16) sobre WikiText-2, chat y texto reservado, en bloques de 512 tokens con reparto 40/20/20. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints tipo OpenAI (`endpoints_compatible` en los tags del Hub).
- Soporte de plantilla Jinja en llama-server (`--jinja`), necesaria para el formato de chat del modelo.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).

## Casos de uso

- Inferencia local en estacion de trabajo: cargar el GGUF de 12,11 GB con llama-server (`-ngl 99 -c 32768`) para disponer de un MoE de ~21B en una GPU consumer con 16 GB o mas de VRAM, o en CPU con suficiente RAM.
- Servidor de chat autoalojado: exponer el endpoint compatible con la API de OpenAI que ofrece llama-server para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Prototipado de aplicaciones conversacionales: usar el formato chat con plantilla Jinja (`--jinja`) para validar prompts y flujos multi-turno antes de pasar a un despliegue mayor.
- Evaluacion de cuantizaciones: emplear el archivo `.imatrix` y las metricas KL/top-1 publicadas para comparar el impacto de distintas cuantizaciones sobre el modelo base en tareas propias.
- Despliegue en entornos sin GPU dedicada: ejecutar en CPU con llama.cpp cuando no hay acelerador disponible, aceptando la penalizacion de latencia del MoE en CPU.
- Integracion en pipelines de generacion de texto por lotes: procesar documentos o respuestas con contexto de hasta 32.768 tokens en el ejemplo documentado, siempre que la VRAM/RAM lo permita.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a los pesos originales (expertos MXFP4, resto BF16), no benchmarks de tareas:

| Quant | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MXFP4 | 12,11 GB | 0,064593 | 84,72% | 0,084704 | 84,99% | 0,063324 | 87,78% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` para comparaciones externas y rivales, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: ~12,1 GB solo para los pesos en MXFP4; con cache KV para 32.768 tokens hay que sumar varios GB adicionales, por lo que se recomienda 16 GB o mas de VRAM para el contexto documentado.
- GPU recomendadas: no se especifican modelos concretos en la informacion; llama.cpp soporta CUDA y Metal, por lo que encajan GPUs NVIDIA con 16 GB o mas y Apple Silicon con memoria unificada suficiente.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas (por ejemplo, gama RTX 4080/4090) con contexto reducido; en 12 GB no cabe con el contexto completo.
- Opciones de despliegue: llama.cpp (`llama-server` o binarios equivalentes), version `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-GGUF | ~20,9B (MoE) | 32.768 en ejemplo | GGUF (MXFP4 + Q8_0 + F32) | Apache 2.0 | Cuantizacion de openai/gpt-oss-20b con imatrix y metricas KL publicadas |
| openai/gpt-oss-20b | ~20,9B (MoE) | no disponible | safetensors (MXFP4/BF16) | Apache 2.0 | Modelo base original; requiere mas memoria y no usa llama.cpp |
| gpt-oss-20b-BF16.gguf (retirado) | ~20,9B (MoE) | no disponible | GGUF BF16, 13,79 GB | Apache 2.0 | Retirado del repo el 2026-12-17; mayor tamano, misma familia |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible: KL de 0,0646 en WikiText-2 y acuerdo top-1 del 84,72%, por debajo del modelo original en BF16/MXFP4 de referencia.
- Los parametros activos del MoE no se detallan, lo que dificulta estimar el coste real por token.
- No hay informacion sobre idiomas soportados; el rendimiento fuera del ingles no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion, hereda los del modelo base.
- Licencia Apache 2.0, pero la model card menciona archivos `USAGE_POLICY` y `NOTICE` que pueden anadir condiciones de uso; conviene revisarlos antes de un despliegue comercial.
- Requiere una version concreta o posterior de llama.cpp (`caea914e9d05153aa32b96a846dca543e7cb16be`); versiones antiguas pueden no cargar correctamente el archivo.
- El archivo BF16 se retiro del repositorio; quien necesite mayor precision debera acudir al modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Guia de ejecucion de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/blob/main/BENCHMARKS.md
