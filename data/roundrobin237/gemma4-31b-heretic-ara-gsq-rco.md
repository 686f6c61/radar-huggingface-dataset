# RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO

## Resumen

Gemma4-31B-Heretic-ARA-GSQ-RCO es una cuantizacion GGUF de precision mixta del modelo Google Gemma 4 31B IT (version instruct), publicada por el usuario RoundRobin237. El modelo parte de una variante modificada mediante Heretic ARA (Ablation-based Refusal Attenuation), un procedimiento de ajuste que reduce la tasa de rechazos del modelo base: segun la model card, la tasa de negativas baja del 40,13 % (126/314) en el baseline al 14,65 % (46/314) en el trial seleccionado (Trial 96 de 100). Sobre esa variante se aplica una cuantizacion de precision mixta con las herramientas GSQ/RCO del proyecto LORA HERETIC, que asignan bits por capa segun su sensibilidad.

El resultado es un unico fichero GGUF de 10,568 GB (9,842 GiB) con 2,75 bits por peso y 60 capas de decoder, pensado para ejecutar un modelo de ~30,7 mil millones de parametros en GPU de consumo (la model card cita una RTX 5090 Laptop con 24 GiB de VRAM como motivacion). El modelo es de generacion de texto, conversacional, con licencia Apache 2.0 y compatible con endpoints.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de 31B en hardware de consumo con llama.cpp; por otro, documenta de forma inusual una evaluacion de fidelidad de la cuantizacion frente al checkpoint BF16 de referencia (KLD y acuerdo Top-1), lo que permite juzgar el coste real de comprimir a 2,75 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), 60 capas de decoder; detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF IQ2_S, precision mixta (~2,75 bpw); otros formatos no disponibles |
| Idiomas soportados | No disponibles en metadatos; la evaluacion cubre coreano, ingles, japones y chino simplificado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Gemma4-31B-it-Heretic-IQ2_S.gguf`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer decoder-only de ~30,7B parametros con 60 capas de decoder. No se dispone de informacion detallada sobre el dataset de preentrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en el modelo original; la model card no los documenta.

Sobre el modelo base se aplica un proceso en tres fases documentado en el proyecto LORA HERETIC (derivado de p-e-w's Heretic): (1) busqueda ARA sobre el modelo original o una base cuantizada, comparando tasa de rechazo y divergencia KL de cada trial; (2) test y merge del trial seleccionado (Trial 96), con exportacion a BF16; (3) cuantizacion y refinado mediante GSQ/RCO, que mide la sensibilidad de cada capa y asigna precision de forma no uniforme. La referencia de evaluacion es el export BF16 del Trial 96, construido a partir de una base NVFP4 usada en la ejecucion de Heretic. No se indica el mecanismo exacto de ARA ni los hiperparametros de cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato instruct (modelo base IT).
- Razonamiento y matematicas: la evaluacion de fidelidad cubre GSM8K (problemas verbales con solucion desarrollada).
- Codigo: la evaluacion cubre HumanEval y MBPP (completado de funciones y descripcion de problemas en Python).
- Comprension lectora multilingue: la evaluacion cubre Belebele en coreano, ingles, japones y chino simplificado.
- Tool calling / function calling: la evaluacion cubre BFCL v3 Simple (definiciones de herramientas, nombres de funciones y argumentos).
- Conversaciones largas multi-turno: la evaluacion cubre GovReport (informes del gobierno de EE. UU.).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no documentado explicitamente; el soporte de tool calls sugiere viabilidad, pero no hay evidencia publicada.

## Casos de uso

- Ejecucion local de un modelo de 31B en GPU de consumo: con 2,75 bpw y 10,568 GB de fichero, el modelo cabe en GPUs de 12-16 GB con llama.cpp, lo que permite usar un modelo de ~30,7B en un portatil o estacion de trabajo sin GPU de datacenter.
- Asistente conversacional con tool calling: el modelo base IT soporta function calling y la evaluacion cubre BFCL v3 Simple, por lo que puede integrarse en asistentes que invocan APIs o funciones locales en entornos con recursos limitados.
- Generacion y completado de codigo en Python: la evaluacion cubre HumanEval y MBPP; es adecuado para autocompletado o generacion de funciones en editores y pipelines locales donde no se quiere depender de un servicio en la nube.
- Razonamiento matematico asistido: la evaluacion cubre GSM8K; puede usarse para resolver problemas verbales con solucion paso a paso en entornos educativos o de prototipado.
- Analisis de documentos largos multi-turno: la evaluacion cubre GovReport con conversaciones largas; util para resumir o responder preguntas sobre informes extensos, siempre que se verifique la longitud de contexto real del modelo base.
- Investigacion sobre cuantizacion extrema: el modelo publica KLD y acuerdo Top-1 frente al BF16 de referencia, lo que lo convierte en un caso de estudio reproducible para medir el impacto de 2,75 bpw en la fidelidad de generacion.
- Evaluacion de reduccion de rechazos: el modelo documenta la tasa de negativas antes y despues de ARA (40,13 % a 14,65 %), util para estudiar el equilibrio entre seguridad y utilidad en modelos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al checkpoint BF16 de referencia (Trial 96 ARA-merged):

| Ambito de evaluacion | KLD media (nats) | Acuerdo Top-1 |
|---|---:|---:|
| Global (plantilla, prompts, contexto, tool content y respuestas) | 1,5658 | 64,73 % |
| Solo respuestas (incluye tool calls, con contexto previo) | 0,3600 | 91,42 % |

La evaluacion global cubre Belebele (coreano, ingles, japones, chino simplificado), GSM8K, ARC-Challenge, HumanEval, MBPP, BFCL v3 Simple y GovReport. El autor advierte que el 91,42 % mide fidelidad al checkpoint de referencia, no precision factual ni ejecucion de herramientas, y que las observaciones cualitativas de ausencia de colapso generativo no son concluyentes.

Tasa de rechazos (medida durante la seleccion ARA con inferencia NVFP4, antes de la cuantizacion IQ2_S final):

| Grupo de evaluacion | Rechazos / prompts | Base |
|---|---:|---|
| Peticiones daninas | ~15 / 100 | Estimacion proporcional |
| Formulaciones ambiguamente daninas | ~31 / 214 | Estimacion proporcional |
| Combinado | 46 / 314 (14,65 %) | Medido |

Solo se registro el total combinado; el reparto por grupo es una estimacion proporcional y el desglose real se desconoce.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 10,568 GB (9,842 GiB); con overhead de contexto y KV cache, se estima un uso de 12-16 GB segun longitud de contexto (estimacion propia, no publicada).
- GPU recomendadas: la model card cita una RTX 5090 Laptop con 24 GiB de VRAM como hardware del autor; el modelo cabe en GPUs consumer de 16 GB o mas y, con contexto corto, potencialmente en 12 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB), RTX 5090 (24-32 GB), RTX 4080/5080 (16 GB) y previsiblemente en RTX 4070 Ti Super (16 GB); en 12 GB depende del contexto.
- Opciones de despliegue: llama.cpp con soporte de Gemma 4 (requisito explicito de la model card); otros motores (vLLM, Ollama, TGI) no estan confirmados para este GGUF concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-31B-Heretic-ARA-GSQ-RCO | ~30,7B | No disponible | GGUF IQ2_S, 10,568 GB, 2,75 bpw | Apache 2.0 | Hugging Face (880 descargas) |
| google/gemma-4-31B-it (base) | ~30,7B | No disponible | BF16 (~58 GiB segun la model card) | No disponible en la informacion | Hugging Face |
| Trial 96 ARA-merged BF16 (referencia interna) | ~30,7B | No disponible | BF16 | No disponible | No publicado como repo independiente |

No se dispone de datos de benchmarks de precision para comparar rendimiento con alternativas de la misma categoria; la unica comparacion publicada es la fidelidad del GGUF frente al BF16 de referencia (KLD 1,5658 global / 0,3600 solo respuestas; acuerdo Top-1 64,73 % / 91,42 %).

## Limitaciones y advertencias

- La reduccion de rechazos (de 40,13 % a 14,65 %) implica que el modelo acepta un porcentaje mayor de peticiones potencialmente daninas; debe revisarse antes de uso en produccion con usuarios finales.
- El desglose de rechazos por grupo (danino vs. ambiguo) es una estimacion proporcional, no una medicion directa.
- La cuantizacion a 2,75 bpw produce un KLD global de 1,5658 nats y un acuerdo Top-1 global de 64,73 %, lo que indica divergencia apreciable respecto al BF16 en la prediccion token a token; el autor no observo colapso generativo en sus pruebas cualitativas, pero no hay evaluacion de precision factual ni de ejecucion de herramientas.
- La evaluacion de fidelidad se hizo dequantizando el GGUF a BF16 y comparando con el Trial 96 ARA-merged BF16; no sustituye a benchmarks estandar de capacidad.
- No se documentan sesgos conocidos, idiomas soportados oficialmente ni longitud de contexto; la evaluacion cubre coreano, ingles, japones y chino simplificado, pero no hay garantia de cobertura multilingue completa.
- La licencia Apache 2.0 se declara en los metadatos del repo, pero el modelo base es de Google y no se detallan en la informacion las condiciones de uso del modelo original; conviene verificar la licencia del base antes de uso comercial.
- El modelo es una modificacion no oficial del base (Heretic ARA + cuantizacion de terceros); no hay soporte ni garantia de Google.
- Requiere una build de llama.cpp con soporte de Gemma 4; otras herramientas de inferencia no estan confirmadas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el autor indica que la precision factual requiere pruebas separadas.

## Enlaces

- Hugging Face: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO
- Descarga directa del GGUF: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/resolve/main/Gemma4-31B-it-Heretic-IQ2_S.gguf?download=true
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio LORA HERETIC: https://github.com/LEPTONNW/LORA-HERETIC
- Proyecto Heretic original: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Mapa de capas: https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/blob/main/layer-precision.png
- Precision por tensor (CSV): https://huggingface.co/RoundRobin237/Gemma4-31B-Heretic-ARA-GSQ-RCO/blob/main/tensor-precision.csv
- Guia de instalacion de LORA HERETIC: https://github.com/LEPTONNW/LORA-HERETIC#1-choose-a-base-for-heretic-ara
