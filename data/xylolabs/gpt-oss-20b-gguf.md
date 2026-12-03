# Xylolabs/gpt-oss-20b-GGUF

## Resumen

Xylolabs/gpt-oss-20b-GGUF es una distribucion en formato GGUF del modelo openai/gpt-oss-20b, publicada por Xylolabs. El modelo base es el gpt-oss-20b de OpenAI, un transformer de tipo mezcla de expertos (MoE) con 20.914.757.184 parametros totales, liberado bajo licencia Apache 2.0. Esta ficha describe especificamente la cuantizacion GGUF, pensada para ejecutarse con llama.cpp sobre CUDA, Metal o CPU.

El repositorio incluye dos ficheros de pesos: una version BF16 de 13,79 GB y una version MXFP4 de 12,11 GB, ademas de una matriz de importancia (imatrix) de 56,18 MB empleada para generar los niveles cuantizados. La particularidad tecnica de esta conversion es que preserva los pesos MXFP4 originales de los expertos del MoE, mantiene atencion, embeddings y LM head en BF16 (fichero BF16) o Q8_0 (fichero MXFP4), y deja normas, sesgos y router en F32.

Su relevancia practica radica en que permite desplegar un modelo de 20.000 millones de parametros con pesos de baja precision en hardware de consumo mediante llama.cpp, con una degradacion de calidad medida y documentada frente a los pesos originales. El repositorio acumula 3141 descargas y fue creado el 26 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), pesos de expertos en MXFP4 |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | BF16 y MXFP4 en este repo; la model card referencia tambien Q8_0, Q6_K, Q5_K_M, Q4_K_M y variantes UD (Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `gpt-oss-20b-BF16.gguf` y `gpt-oss-20b-MXFP4.gguf`), mas `gpt-oss-20b.imatrix` |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE). En esta conversion GGUF, los expertos conservan los pesos MXFP4 originales del modelo de OpenAI; las proyecciones de atencion, los embeddings y la LM head se almacenan en BF16 en el fichero BF16 y en Q8_0 en el fichero MXFP4; las normas, los sesgos y el router se mantienen en F32. Esta mezcla de precisiones busca preservar la fidelidad numerica de los componentes mas sensibles (router y normas) mientras se reduce el tamano de los tensores de mayor volumen.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. La model card de esta conversion documenta el proceso de cuantizacion y la evaluacion de divergencia KL respecto a los pesos originales, pero no el entrenamiento. Se incluye una matriz de importancia (`gpt-oss-20b.imatrix`) generada para guiar la cuantizacion de los distintos niveles.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y `text-generation`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructura de inferencia tipo API.
- Ejecucion multiplataforma: los ficheros GGUF funcionan con llama.cpp sobre CUDA, Metal o CPU.
- Soporte de plantillas de chat: el ejemplo de ejecucion usa `--jinja`, lo que habilita el renderizado de plantillas de conversacion.
- Capacidades especificas del modelo base (razonamiento, codigo, tool calling, agentes, multilingue): no disponibles en la informacion proporcionada; deben consultarse en la model card de openai/gpt-oss-20b.

## Casos de uso

- Despliegue local en estaciones de trabajo: ejecutar `gpt-oss-20b-MXFP4.gguf` con llama.cpp en una GPU de consumo o en CPU para prototipado de asistentes conversacionales, aprovechando el tamano de 12,11 GB.
- Servidor de inferencia ligero: lanzar `llama-server` con `--jinja -ngl 99 -c 32768` para exponer un endpoint compatible con la API de chat y consumirlo desde aplicaciones cliente.
- Evaluacion de calidad de cuantizaciones: usar la tabla de divergencia KL y top-1 de la model card para elegir el nivel de cuantizacion que mejor equilibra tamano y fidelidad en funcion del caso (por ejemplo, MXFP4 frente a Q8_0, ambos de 12,11 GB, con KL de 0,068532 en WikiText-2).
- Investigacion sobre MoE cuantizados: comparar el comportamiento de expertos en MXFP4 con router y normas en F32 para estudiar el impacto de la precision mixta en tareas de generacion.
- Entornos con requisitos de licencia permisiva: al ser Apache 2.0, integrar el modelo en productos o pipelines internos sin las restricciones de licencias no comerciales.
- Prototipado en Apple Silicon: ejecutar la version GGUF con Metal para desarrollo local en portatiles, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos originales, evaluadas en WikiText-2, chat y texto reservado (40/20/20 fragmentos de 512 tokens). No son benchmarks de tarea (MMLU, HumanEval, GSM8K) sino de preservacion de la distribucion de salida.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 13,79 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Unsloth F16 | 13,79 GB | 0,017810 | 93,27% | 0,016416 | 95,84% | 0,018097 | 92,51% |
| Unsloth UD-Q8_K_XL | 13,20 GB | 0,040798 | 89,08% | 0,058024 | 92,53% | 0,043103 | 87,29% |
| Unsloth Q8_0 | 12,11 GB | 0,068532 | 84,85% | 0,140264 | 88,23% | 0,078544 | 82,25% |
| MXFP4 | 12,11 GB | 0,068532 | 84,85% | 0,140264 | 88,23% | 0,078544 | 82,25% |
| Unsloth Q6_K | 12,04 GB | 0,070146 | 84,15% | 0,181486 | 86,78% | 0,077090 | 82,23% |
| Unsloth UD-Q6_K_XL | 12,04 GB | 0,070146 | 84,15% | 0,181486 | 86,78% | 0,077090 | 82,23% |
| Unsloth UD-Q4_K_XL | 11,87 GB | 0,147855 | 71,09% | 0,234847 | 83,82% | 0,141692 | 73,20% |
| Unsloth Q5_K_M | 11,72 GB | 0,420841 | 53,50% | 4,194308 | 30,51% | 0,559205 | 47,14% |
| Unsloth Q4_K_M | 11,62 GB | 0,307567 | 59,23% | 0,921590 | 64,33% | 0,435747 | 53,69% |

Observacion: la cuantizacion MXFP4 de este repositorio obtiene exactamente los mismos valores que Unsloth Q8_0 (12,11 GB), lo que es coherente con que ambos ficheros compartan tamano y esquema de precision mixta segun la model card.

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,1 GB para el fichero MXFP4 y 13,8 GB para el fichero BF16, sin contar el espacio para el contexto KV cache (que crece con `-c`).
- GPU recomendadas: no especificadas en la informacion proporcionada; el ejemplo usa `-ngl 99` (descarga todas las capas a GPU) sobre CUDA, y la model card menciona compatibilidad con Metal.
- GPU de consumo: el tamano de 12,11 GB (MXFP4) encaja en GPUs con 16 GB o mas de VRAM; el fichero BF16 de 13,79 GB requiere margen adicional para el contexto. No se confirma compatibilidad con GPUs de 8-12 GB en la informacion disponible.
- Opciones de despliegue: llama.cpp (`llama-server`), con requisito minimo de commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-GGUF | 20.914.757.184 | no disponible | GGUF (BF16, MXFP4) | Apache 2.0 | Conversion con expertos en MXFP4 y router/normas en F32 |
| openai/gpt-oss-20b | 20.914.757.184 | no disponible | safetensors (original) | Apache 2.0 | Modelo base de referencia; pesos originales |
| Unsloth Q8_0 (referenciado) | 20.914.757.184 | no disponible | GGUF | Apache 2.0 | 12,11 GB; KL WikiText-2 0,068532, top-1 84,85% |
| Unsloth F16 (referenciado) | 20.914.757.184 | no disponible | GGUF | Apache 2.0 | 13,79 GB; KL WikiText-2 0,017810, top-1 93,27% |

Las alternativas de otros autores (SandLogicTechnologies, axteam, bartowski, lmstudio-community) se mencionan en el historial de actualizaciones del repositorio, pero no se dispone de sus especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: incluso el nivel MXFP4 presenta una divergencia KL de 0,068532 y un acuerdo top-1 del 84,85% en WikiText-2 frente a los pesos originales; en chat el top-1 baja al 88,23%.
- Niveles de cuantizacion agresivos: Q5_K_M y Q4_K_M muestran degradaciones severas (top-1 de 53,50% y 59,23% en WikiText-2, respectivamente), por lo que no son recomendables para tareas sensibles a la calidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben evaluarse en el modelo base openai/gpt-oss-20b.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la model card de esta conversion; el ejemplo de ejecucion usa 32768 tokens, pero no se confirma como maximo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a los ficheros `LICENSE`, `USAGE_POLICY` y `NOTICE`, que deben revisarse antes de produccion.
- Dependencia de version de llama.cpp: se requiere un commit concreto o posterior; versiones anteriores pueden no cargar correctamente la plantilla Jinja o los tensores de precision mixta.
- Caveat de produccion: al tratarse de una cuantizacion de terceros, la responsabilidad de validacion de calidad frente al modelo original recae en el integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL media: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/gpt-oss-20b-GGUF/resolve/main/accuracy-top1-dark.png
