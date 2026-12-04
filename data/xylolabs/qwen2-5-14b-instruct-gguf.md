# Xylolabs/Qwen2.5-14B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo Qwen2.5-14B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y convertido a GGUF por Xylolabs para su ejecucion con llama.cpp. El repositorio contiene un unico fichero de pesos en cuantizacion Q4_K_M de 8,988 GB, lo que permite desplegar un modelo de 14.770 millones de parametros en GPU de consumo con 24 GB de VRAM, como una RTX 4090 o una RTX 3090.

El modelo base es un transformer decoder-only denso de la familia Qwen2.5, entrenado con un contexto nativo de 32.768 tokens y capacidades de generacion de texto, razonamiento, codigo y matematicas. La cuantizacion Q4_K_M mantiene una fidelidad alta respecto a los pesos BF16 de referencia, con una divergencia KL de 0,057313 sobre WikiText-2 y un top-1 del 91,118%, segun las metricas publicadas por el autor de la conversion.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 14B en hardware asequible sin renunciar a la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial. El repositorio incluye una tabla de recomendaciones de hardware y metricas comparativas entre distintas cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M), lo que ayuda a elegir el equilibrio entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en el repo); el autor referencia Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M en su tabla comparativa |
| Idiomas soportados | en, ko (segun tags del repo); el modelo base Qwen2.5 soporta multiples idiomas, pero el repo declara solo en y ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso con 14.770 millones de parametros, desarrollado por el equipo Qwen de Alibaba Cloud. La model card de esta conversion no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce en este repositorio. El contexto nativo es de 32.768 tokens, segun la tabla de recomendaciones de hardware del autor.

La innovacion tecnica de este repositorio es la conversion a GGUF y la cuantizacion Q4_K_M, que reduce el peso a 8,988 GB manteniendo una calidad medida. El autor publica metricas de divergencia KL y top-1 frente a los pesos BF16 de referencia: Q4_K_M obtiene 0,057313 de KL y 91,118% de top-1 en WikiText-2, y 0,021913 de KL y 93,549% de top-1 en el conjunto held-out. Para comparar, Q8_0 alcanza 0,001612 de KL y 98,343% de top-1, y Q3_K_M cae a 0,172863 de KL y 84,157% de top-1. La ejecucion se realiza con llama.cpp (build referenciado en la model card) y el flag `--jinja` para plantillas de chat.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen2.5-14B-Instruct.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base (no se detallan benchmarks en este repo).
- Soporte de tool calling / function calling: no disponible en la informacion del repositorio; depende de la implementacion del modelo base y del runtime.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion del repositorio.
- Capacidades multilingues: el repo declara en y ko; el modelo base Qwen2.5 soporta mas idiomas, pero no se confirma en esta conversion.
- Capacidades especiales (thinking mode, vision, audio): no disponible; el modelo base es text-only y no se declaran modos especiales.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con 8,988 GB en Q4_K_M cabe en una RTX 4090 o RTX 3090 de 24 GB y permite conversaciones multi-turno con hasta 32K tokens de contexto, util para prototipos y uso interno sin depender de la nube.
- Generacion de codigo en entornos con GPU de consumo: el modelo base esta orientado a instrucciones y codigo; la cuantizacion Q4_K_M permite integrarlo en editores o CLIs locales con llama.cpp, manteniendo un top-1 del 91,118% respecto a BF16.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, con el modelo ejecutandose en una unica GPU de 24 GB.
- Despliegue en DGX Spark o Mac Studio con memoria unificada: la tabla del autor confirma compatibilidad con 128 GB unificados y contextos de 32K, adecuado para laboratorios que quieran servir el modelo en hardware compacto.
- Evaluacion y benchmarking de cuantizaciones: las metricas KL y top-1 publicadas permiten comparar Q4_K_M frente a Q8_0 o Q3_K_M y decidir el equilibrio tamano/calidad para un pipeline concreto.
- Fine-tuning ligero o adaptacion posterior: al estar bajo Apache 2.0 y en formato GGUF, se puede usar como base para experimentos de adaptacion o como referencia de calidad frente a otras cuantizaciones del mismo modelo.
- Servicio de inferencia en una H100 o H200: con 9 GB de pesos, una sola GPU de 80 GB o 141 GB puede alojar el modelo con margen para KV cache y servir varias peticiones concurrentes con llama.cpp.

## Benchmarks y rendimiento

El repositorio no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 15,702 GB | 0,001612 | 98,343% | 0,000891 | 98,588% |
| llama.cpp Q6_K | 12,125 GB | 0,007014 | 96,284% | 0,003269 | 97,402% |
| llama.cpp Q5_K_M | 10,509 GB | 0,017084 | 94,686% | 0,007034 | 96,206% |
| Q4_K_M | 8,988 GB | 0,057313 | 91,118% | 0,021913 | 93,549% |
| llama.cpp Q4_K_M | 8,988 GB | 0,057313 | 91,118% | 0,021913 | 93,549% |
| llama.cpp Q3_K_M | 7,339 GB | 0,172863 | 84,157% | 0,077580 | 88,343% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,988 GB de pesos en Q4_K_M; hay que sumar la KV cache para el contexto deseado (hasta 32K tokens) y el overhead del runtime.
- GPU recomendadas segun el autor: RTX 4090 / RTX 3090 (24 GB) con contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificados); Mac Studio M5 Max (128 GB unificados); H200 (141 GB); B200 (192 GB); Mac Studio M5 Ultra (256 GB y 512 GB unificados); B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con Q4_K_M y contexto de 32K, segun la tabla del autor.
- Opciones de despliegue: llama.cpp (build referenciado en la model card), con `llama-cli -m Qwen2.5-14B-Instruct-Q4_K_M.gguf --jinja`. No se mencionan vLLM, TGI ni Ollama en el repositorio, aunque al ser GGUF es compatible con runtimes que soporten ese formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-GGUF (esta ficha) | 14,77B | 32K | GGUF Q4_K_M, 8,988 GB | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14,77B | 32K | safetensors BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (Q8_0, Q6_K, Q5_K_M, Q3_K_M) | 14,77B | 32K | GGUF, 7,339-15,702 GB | apache-2.0 | Referenciadas en la tabla del autor |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de otros desarrolladores; la comparativa se limita al modelo base y a las cuantizaciones del mismo autor.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de fidelidad medible: 0,057313 de KL y 91,118% de top-1 en WikiText-2 frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni limitaciones especificas del modelo base; esa informacion debe consultarse en la ficha de Qwen/Qwen2.5-14B-Instruct.
- El repositorio declara solo los idiomas en y ko; el rendimiento en castellano no esta verificado en esta conversion, aunque el modelo base soporte mas idiomas.
- El contexto maximo documentado en la tabla de hardware es de 32K tokens; no se confirma soporte de contextos mayores en esta conversion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y citar la release original de Qwen2.5 14B Instruct.
- Solo se publica un fichero GGUF (Q4_K_M); no hay variantes Q8_0, Q6_K ni Q3_K_M disponibles en este repositorio, aunque se referencian en las metricas.
- La fecha de creacion del repositorio (2026-11-15) y la actualizacion (2026-11-29) figuran en los metadatos; verificar la vigencia del build de llama.cpp referenciado antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia en el repo: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/blob/main/LICENSE
- Grafico de KL media: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-GGUF/resolve/main/accuracy-top1-dark.png
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
