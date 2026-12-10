# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base meta-llama/Llama-3.2-3B, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribucion optimizada del modelo de Meta de 3.212.749.888 parametros, calibrada con imatrix y evaluada frente a una referencia BF16 mediante divergencia KL y acuerdo top-1. El paquete cubre un rango amplio de cuantizaciones, desde Q2_K (1,36 GB) hasta Q8_0 (3,42 GB), ademas de variantes propias de Xylolabs (IQ1_S, IQ1_M, IQ2_XXS, IQ4_NL) pensadas para entornos con memoria muy limitada.

La relevancia de esta publicacion radica en que ofrece una escalera de cuantizaciones con metricas de fidelidad explicitas (KL y top-1 sobre WikiText-2 y prosa reservada), lo que permite elegir el compromiso tamano/calidad con datos objetivos en lugar de estimaciones. Esta orientada a desarrolladores que quieren desplegar un modelo de 3B en hardware consumer, estaciones de trabajo o servidores modestos sin renunciar a la licencia Llama 3.2.

El modelo hereda las capacidades del Llama-3.2-3B original: generacion de texto, razonamiento, codigo y soporte multilingue, con una ventana de contexto de 32K tokens segun la tabla de hardware de la model card. La ficha se centra en lo que aporta esta distribucion cuantizada y en las limitaciones inherentes al proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B); cuantizacion GGUF para llama.cpp |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ1_M, IQ1_S, IQ2_XXS |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: cuantiza el checkpoint meta-llama/Llama-3.2-3B (revision `13afe512`) a formato GGUF para llama.cpp. El modelo base es un transformer decoder-only de 3.212.749.888 parametros con atencion causal estandar y ventana de contexto de 32K tokens. El proceso de cuantizacion emplea calibracion imatrix, que ajusta los pesos cuantizados usando estadisticas de activaciones para reducir la perdida de fidelidad, especialmente en cuantizaciones de baja precision.

La model card documenta la fidelidad de cada cuantizacion frente a una referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservada. Los resultados muestran una progresion monotona: Q2_K presenta una KL de 0,345659 y un top-1 del 73,42% en WikiText-2, mientras que Q8_0 alcanza una KL de 0,000677 y un top-1 del 98,68%. Las variantes IQ de Xylolabs (IQ1_S, IQ1_M, IQ2_XXS) figuran como "pending" y por debajo de 4,5 bits por peso, orientadas a uso con memoria limitada. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), que corresponden a la model card original de Meta.

## Capacidades

- Generacion de texto: el modelo base soporta generacion autoregresiva de texto en varios idiomas, aunque la lista concreta de idiomas no esta disponible en esta ficha.
- Razonamiento y matematicas: hereda las capacidades del Llama-3.2-3B original para tareas de razonamiento y resolucion de problemas matematicos.
- Generacion de codigo: el modelo base esta entrenado para tareas de programacion; la cuantizacion conserva esta capacidad con la perdida de fidelidad indicada por las metricas KL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta distribucion; depende del modelo base y del formato de prompt empleado.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la model card; el contexto de 32K permite conversaciones y cadenas de razonamiento largas.
- Capacidades multilingues: heredadas del modelo base; la lista de idiomas no esta disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en esta distribucion; es exclusivamente text-generation.

## Casos de uso

- Despliegue en hardware consumer: con Q4_K_M (2,02 GB) o Q4_K_S (1,93 GB) el modelo cabe en GPUs de 8 GB o menos y en CPU con llama.cpp, lo que permite ejecutar un 3B con contexto de 32K en portatiles y equipos de gama media.
- Prototipado rapido de aplicaciones de texto: usar Q8_0 (3,42 GB) en una RTX 4090 o 3090 para obtener la maxima fidelidad (top-1 del 98,68% en WikiText-2) durante el desarrollo antes de pasar a cuantizaciones menores en produccion.
- Asistentes conversacionales de contexto largo: la ventana de 32K permite gestionar conversaciones multi-turno o documentos extensos; Q5_K_M (2,32 GB) ofrece un equilibrio razonable con top-1 del 95,47%.
- Generacion de codigo en entornos con recursos limitados: Q4_K_M mantiene un top-1 del 92,65% y cabe en GPUs de 8 GB, adecuado para autocompletado o generacion de fragmentos en pipelines locales.
- Procesamiento por lotes en CPU: las variantes IQ1_S (0,868 GB) e IQ1_M (0,924 GB) permiten ejecutar el modelo en maquinas sin GPU, a costa de una fidelidad notablemente menor, para tareas de clasificacion o generacion tolerante a errores.
- Educacion e investigacion: la escalera de cuantizaciones con metricas KL y top-1 publicadas sirve para estudiar el impacto de la cuantizacion en la calidad del modelo sin necesidad de recalibrar.
- Despliegue en servidores con multiples instancias: Q3_K_M (1,69 GB) o IQ4_XS (1,83 GB) permiten alojar varias copias del modelo en una sola GPU de 24 GB para atender peticiones concurrentes.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se presentan a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,345659 | 73,42% | 0,450136 | 67,64% |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19% | 0,077884 | 85,46% |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07% | 0,035228 | 90,12% |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01% | 0,030037 | 90,61% |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65% | 0,025705 | 91,30% |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47% | 0,009340 | 94,67% |
| Q6_K | 2,64 GB | 0,004323 | 96,89% | 0,004459 | 96,25% |
| Q8_0 | 3,42 GB | 0,000677 | 98,68% | 0,000849 | 98,21% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1 GB (IQ1_S, 0,868 GB) hasta 3,5 GB (Q8_0, 3,42 GB) solo para los pesos; anadir memoria para el contexto KV segun la longitud de secuencia.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) con Q8_0 y contexto de 32K; Mac Studio M5 Max (128 GB) tambien con Q8_0 a 32K.
- Cabe en GPU consumer: si. Q4_K_M (2,02 GB) y Q4_K_S (1,93 GB) caben en GPUs de 8 GB; Q8_0 (3,42 GB) cabe en GPUs de 6-8 GB o superiores con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, otros runners que lo soporten (Ollama, LM Studio, etc.); la model card solo documenta llama.cpp de forma explicita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Llama-3.2-3B-GGUF | 3,21B | 32K | GGUF (Q2_K a Q8_0, IQ) | llama3.2 | Hugging Face (4.694 descargas) |
| meta-llama/Llama-3.2-3B | 3,21B | 32K (segun modelo base) | safetensors | llama3.2 | Hugging Face (oficial) |
| Otras cuantizaciones GGUF de Llama-3.2-3B | 3,21B | 32K | GGUF | llama3.2 | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo en benchmarks de tareas entre estas alternativas en la informacion proporcionada. La diferencia principal de esta distribucion frente al modelo base es el formato GGUF y la calibracion imatrix con metricas de fidelidad publicadas.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: las variantes de baja precision (Q2_K, IQ1_S, IQ1_M, IQ2_XXS) presentan divergencias KL elevadas y un acuerdo top-1 bajo (67,64% en Q2_K sobre prosa reservada), lo que puede degradar tareas de razonamiento y codigo.
- Las cuantizaciones IQ1_S, IQ1_M, IQ2_XXS e IQ4_NL figuran como "pending" en la model card; sus metricas de fidelidad no estan publicadas y deben validarse antes de usarlas en produccion.
- Sesgos conocidos: no documentados en esta distribucion; heredados del modelo base Llama-3.2-3B, cuyos sesgos no se detallan en la informacion disponible.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado en cuantizaciones de baja precision.
- Limitaciones de contexto o idioma: la lista de idiomas no esta disponible; el contexto de 32K requiere memoria KV adicional que puede exceder la VRAM en GPUs pequenas.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de redistribucion que deben revisarse en el texto oficial de Meta antes de desplegar en produccion.
- Caveat para produccion: al ser una cuantizacion de la comunidad, no cuenta con el soporte oficial de Meta; conviene fijar la revision del modelo y validar la calidad en el dominio concreto de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
