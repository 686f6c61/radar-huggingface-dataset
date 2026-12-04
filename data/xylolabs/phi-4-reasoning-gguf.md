# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-reasoning, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de aproximadamente 14.660 millones de parametros, orientado a tareas de razonamiento de varios pasos y generacion de texto. Esta publicacion no introduce un modelo nuevo, sino una escalera de cuantizaciones calibradas con imatrix que va desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de casi 15.000 millones de parametros en hardware de consumo, desde una RTX 3090 o 4090 de 24 GB hasta un Mac Studio con memoria unificada. La model card incluye metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion en funcion del compromiso entre tamano y fidelidad.

El repositorio tiene un tamano total de 77,1 GB (suma de todos los ficheros GGUF) y se distribuye bajo licencia MIT, lo que facilita su uso comercial. En el momento de la consulta no registra descargas ni likes, y la model card no detalla los idiomas soportados por el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning, un transformer denso de 14.660 millones de parametros. La model card de esta publicacion no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones arquitectonicas especificas mas alla de la propia arquitectura del modelo original.

La aportacion tecnica de esta publicacion es el proceso de cuantizacion: las conversiones GGUF se han calibrado con imatrix, un metodo que ajusta los pesos cuantizados usando estadisticas de activaciones sobre un corpus de calibracion. La model card reporta la divergencia KL y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que documenta la perdida de fidelidad de cada nivel de cuantizacion. El commit del modelo base referenciado es `1de18ec9`.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento de varios pasos, heredado del modelo base Phi-4-reasoning.
- Ejecucion local mediante llama.cpp, con soporte de CLI y servidor compatible con la API de OpenAI (tag `endpoints_compatible`).
- Despliegue en CPU, GPU y memoria unificada (Apple Silicon) gracias al formato GGUF.
- Ajuste del compromiso precision/tamano mediante la eleccion de cuantizacion (de Q2_K a Q8_0).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento local en estaciones de trabajo: con Q8_0 (15,58 GB) cabe en una RTX 4090 de 24 GB y permite ejecutar tareas de razonamiento de varios pasos con 32K de contexto sin depender de servicios en la nube.
- Despliegue en portatiles con GPU de gama alta: la variante Q4_K_M (9,06 GB) deja margen de VRAM para el contexto KV y permite inferencia interactiva en GPUs de 12-16 GB.
- Prototipado rapido con llama.cpp: el comando `llama-cli -hf Xylolabs/Phi-4-reasoning-GGUF:Q4_K_M` descarga y ejecuta el modelo sin pasos de conversion adicionales.
- Servidor de inferencia compatible con la API de OpenAI: el tag `endpoints_compatible` permite sustituir un backend remoto por una instancia local en aplicaciones que ya usan dicha API.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion segun la tolerancia a la perdida de fidelidad en una tarea concreta.
- Ejecucion en Apple Silicon: la tabla de hardware indica que un Mac Studio con 128 GB de memoria unificada puede ejecutar Q8_0 con 32K de contexto, util para desarrollo sin GPU dedicada.
- Entornos con requisitos de licencia permisiva: la licencia MIT del repositorio facilita la integracion en productos comerciales, sujeto a la licencia del modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,127839 | 84,05% | 0,117074 | 84,81% |
| Q3_K_M | 7,37 GB | 0,034101 | 91,45% | 0,029508 | 91,85% |
| IQ4_XS | 8,19 GB | 0,013877 | 94,39% | 0,011266 | 94,69% |
| Q4_K_S | 8,46 GB | 0,014195 | 94,56% | 0,011928 | 94,84% |
| Q4_K_M | 9,06 GB | 0,011360 | 95,07% | 0,009634 | 95,48% |
| Q5_K_M | 10,50 GB | 0,003980 | 96,98% | 0,003024 | 97,54% |
| Q6_K | 12,03 GB | 0,001405 | 98,23% | 0,001054 | 98,38% |
| Q8_0 | 15,58 GB | 0,000336 | 99,16% | 0,000248 | 99,11% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,92 GB (Q2_K) y 15,58 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV para 32K tokens.
- GPUs recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y 32K de contexto.
- Cabe en GPU de consumo: si, con Q8_0 en GPUs de 24 GB o mas; con Q4_K_M (9,06 GB) en GPUs de 12-16 GB, dejando margen para el contexto.
- Memoria unificada: Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (CLI y servidor), con compatibilidad declarada con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-GGUF | 14,66 B | 32K | GGUF (Q2_K-Q8_0) | MIT | Hugging Face |
| microsoft/Phi-4-reasoning | 14,66 B | No disponible | Pesos originales | No disponible | Hugging Face |
| Alternativas de ~14B en GGUF | No disponible | No disponible | GGUF | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos alternativos que permitan una comparacion cuantitativa. La comparacion directa mas relevante es con el propio modelo base en BF16, respecto al cual esta publicacion documenta la perdida de fidelidad por cuantizacion en la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: Q2_K baja al 84,05% de acuerdo top-1 en WikiText-2 frente a la referencia BF16; Q3_K_M al 91,45%. Para tareas sensibles a la precision conviene Q5_K_M o superior.
- La model card no documenta sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente al modelo base; no se aportan evaluaciones especificas en esta publicacion.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue sin validacion previa.
- La licencia MIT del repositorio no sustituye a la licencia del modelo base microsoft/Phi-4-reasoning, que no se detalla en la informacion disponible; conviene verificar las condiciones del modelo original antes de un uso comercial.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la calidad de las cuantizaciones.
- La model card no documenta soporte de tool calling ni de modo de razonamiento explicito con etiquetas think; su disponibilidad depende del modelo base y del template de chat usado en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
