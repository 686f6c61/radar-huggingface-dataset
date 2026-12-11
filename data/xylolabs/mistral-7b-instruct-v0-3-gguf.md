# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-GGUF es una publicacion de pesos cuantizados en formato GGUF del modelo mistralai/Mistral-7B-Instruct-v0.3, preparada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. No se trata de un modelo nuevo: es una conversion y cuantizacion del checkpoint instruct original de Mistral AI, con el tokenizador y la plantilla de chat originales incluidos en cada fichero. El modelo base es un transformer denso de 7.248.023.552 parametros (7,25 mil millones) con licencia Apache 2.0.

La relevancia de esta ficha esta en el trabajo de cuantizacion: Xylolabs publica cuatro niveles (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS con importance matrix) acompanados de metricas de divergencia (KL medio y coincidencia top-1) frente a una pasada BF16 en transformers, medidas sobre 16.288 posiciones de texto en ingles y coreano. Tambien distribuye la importance matrix empleada, lo que permite reproducir o generar cuantizaciones propias con llama.cpp.

El modelo hereda las capacidades del Mistral 7B Instruct v0.3 original: generacion de texto conversacional, soporte de tool calling nativo y una ventana de contexto ampliada respecto a versiones anteriores de la familia. Esta pensado para despliegue en hardware de consumo y en entornos de inferencia local, no para cargas de trabajo de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), modelo base Mistral 7B Instruct v0.3 |
| Parametros totales | 7.248.023.552 (7,25 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card); la model card de ejemplo usa `-c 8192` |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat (con importance matrix) |
| Idiomas soportados | en, ko (segun metadatos y evaluacion de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por cuantizacion); incluye tokenizador y chat template |
| Tamano del repo | 17,4 GB |
| Libreria | gguf / llama.cpp |
| Importance matrix | `Mistral-7B-Instruct-v0.3.imatrix` (10,04 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es el Mistral 7B Instruct v0.3 de Mistral AI, un transformer decoder-only denso de 7,25 mil millones de parametros. Esta publicacion no entrena ni afina el modelo: se limita a convertir los pesos originales a GGUF y a cuantizarlos. Por tanto, la composicion del dataset de entrenamiento, el numero de tokens vistos y las fases de alineacion (SFT, RLHF/DPO) corresponden al modelo original de Mistral AI y no se detallan en la informacion disponible de esta ficha.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion. Xylolabs genera una importance matrix propia (`Mistral-7B-Instruct-v0.3.imatrix`) y la aplica al nivel IQ4_XS, lo que reduce el KL medio frente a BF16 de 0,0291 (IQ4_XS estandar) a 0,0226 (IQ4_XS-imat) y eleva la coincidencia top-1 de 92,14% a 93,22%, con un fichero ligeramente menor (3,91 GB frente a 3,95 GB). Las metricas se calculan sobre 16.288 posiciones de texto en ingles y coreano, usando como referencia una pasada BF16 en transformers. La model card indica que se requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en cada fichero GGUF.
- Soporte de tool calling / function calling nativo, heredado de Mistral 7B Instruct v0.3 (se recomienda usar `--jinja` en llama.cpp para aplicar correctamente la plantilla).
- Razonamiento de varios pasos y uso como base para pipelines de agentes sencillos.
- Generacion de codigo y tareas de transformacion de texto.
- Capacidades multilingues limitadas: los metadatos declaran ingles y coreano; el resto de idiomas no esta validado en esta publicacion.
- Ejecucion en CPU, CUDA y Metal mediante llama.cpp, con soporte de offload total a GPU (`-ngl 99`).
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode) en esta variante.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con contexto de hasta 32K tokens, lo que permite mantener historiales largos o documentos de referencia en la ventana sin truncar. Adecuado para prototipos y herramientas de escritorio que deben funcionar sin conexion.
- Despliegue en estacion de trabajo con GPU de consumo: con el fichero Q5_K_M (5,1 GB) cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y deja espacio para cache KV a contexto completo, segun la tabla de hardware del autor.
- Servicio de inferencia ligero con `llama-server`: al exponer una API compatible con OpenAI, puede sustituir a un endpoint remoto en entornos de desarrollo o pruebas internas con requisitos de privacidad.
- Automatizacion de tareas de texto en pipelines: clasificacion, resumen, extraccion de entidades y reescritura sobre lotes de documentos, ejecutando el modelo en CPU o en una unica GPU.
- Base para agentes con tool calling: la plantilla de chat y el soporte de function calling permiten conectar el modelo a herramientas externas (APIs, bases de datos) en flujos de varios pasos.
- Evaluacion y comparacion de cuantizaciones: los ficheros con metricas KL y top-1 publicadas permiten medir el impacto de la cuantizacion en una tarea concreta antes de fijar un nivel para produccion.
- Entornos con memoria unificada (Mac Studio, DGX Spark): el autor documenta ejecucion con el mismo fichero Q5_K_M en equipos con 128 GB o mas de memoria unificada, util para laboratorios sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Lo que si aporta son metricas de fidelidad de la cuantizacion frente a una pasada BF16 en transformers, sobre 16.288 posiciones de texto en ingles y coreano:

| Cuantizacion | Tamano | KL medio vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Q5_K_M | 5,14 GB | 0,0079 | 95,84% |
| Q4_K_M | 4,37 GB | 0,0224 | 93,39% |
| IQ4_XS | 3,95 GB | 0,0291 | 92,14% |
| IQ4_XS-imat | 3,91 GB | 0,0226 | 93,22% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas la cache KV. Q5_K_M ocupa 5,1 GB de pesos; Q4_K_M, 4,37 GB; IQ4_XS, 3,95 GB; IQ4_XS-imat, 3,91 GB.
- GPU recomendadas por el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM usando Q4_K_M o IQ4_XS; el autor valida contexto de 32K con Q5_K_M en 24 GB.
- Memoria unificada: Mac Studio M5 Max / M5 Ultra y DGX Spark (128 GB o mas) segun la tabla del autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato, otros runners que consuman GGUF (Ollama, LM Studio, etc.), aunque el autor solo valida llama.cpp en el commit indicado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7,25 mil M | 32K | GGUF (Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat) | Apache 2.0 | Cuantizacion con importance matrix y metricas KL/top-1 publicadas |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 mil M | 32K | safetensors (BF16/FP16) | Apache 2.0 | Modelo original; requiere conversion a GGUF para llama.cpp |
| Otras cuantizaciones GGUF de Mistral 7B Instruct v0.3 | 7,25 mil M | 32K | GGUF | Apache 2.0 | Niveles y metricas variables; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento en tareas para establecer una comparacion cuantitativa con alternativas; la comparacion anterior se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 7B de la generacion de Mistral 7B; puede inventar hechos, citas o APIs, especialmente en tareas de conocimiento factual.
- Sesgos: no se documentan evaluaciones de sesgo en esta publicacion; los sesgos del modelo original se heredan sin cambios.
- Idiomas: solo ingles y coreano estan declarados y evaluados; el rendimiento en castellano no esta validado y puede degradarse notablemente.
- Contexto: la tabla del autor indica 32K, pero el ejemplo de ejecucion usa `-c 8192`; conviene validar la calidad a contextos largos antes de produccion.
- Cuantizacion: Q4_K_M e IQ4_XS introducen divergencia medible (KL 0,0224 y 0,0291 respectivamente); para tareas sensibles a la precision, Q5_K_M es la opcion con menor perdida (KL 0,0079).
- Dependencia de version: el autor exige llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no interpretar correctamente los metadatos o la plantilla.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y citar el modelo original de Mistral AI segun indica la model card.
- Tool calling: requiere `--jinja` para aplicar la plantilla de chat; sin esa opcion el formato de llamadas a herramientas puede fallar.
- No hay garantias de soporte ni mantenimiento por parte de Xylolabs mas alla de las actualizaciones registradas (noviembre de 2026).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Licencia en el repo: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/LICENSE
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/accuracy-by-size.csv
- Grafico KL y top-1: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/resolve/main/kl-dark.png
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
