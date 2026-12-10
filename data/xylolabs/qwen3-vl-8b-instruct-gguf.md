# Xylolabs/Qwen3-VL-8B-Instruct-GGUF

## Resumen

Qwen3-VL-8B-Instruct-GGUF es la coleccion de cuantizaciones GGUF del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base lo desarrolla el equipo Qwen de Alibaba y combina un transformer de lenguaje de aproximadamente 8.190 millones de parametros con un codificador visual, lo que permite entrada de imagenes y texto y generacion de texto. Esta publicacion no entrena un modelo nuevo: convierte los pesos BF16 originales a formatos GGUF calibrados con imatrix, desde IQ1_M (2,256 GB) hasta Q8_0 (8,71 GB), e incluye los proyectores multimodales mmproj en BF16 y Q8_0.

La relevancia practica esta en que permite ejecutar un modelo vision-lenguaje de 8B en hardware de consumo y en estaciones de trabajo sin GPU de datacenter, manteniendo el pipeline multimodal completo (texto e imagen) dentro de llama.cpp. El autor publica ademas una evaluacion de fidelidad de cada cuantizacion frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de compresion con datos objetivos en lugar de heuristica.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. El contexto maximo documentado en la model card para los despliegues propuestos es de 32K tokens. No se proporcionan datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador visual); pesos cuantizados en GGUF para llama.cpp |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | IQ1_M, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); calibracion imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un modelo vision-lenguaje de la familia Qwen3-VL: un transformer de lenguaje de 8.190 millones de parametros acoplado a un codificador visual que procesa imagenes y las proyecta al espacio del modelo de lenguaje. Esta publicacion de Xylolabs no modifica la arquitectura ni reentrena: parte del checkpoint BF16 del modelo base (referencia de commit `0c351dd0`) y genera una escalera de cuantizaciones GGUF calibradas con imatrix, con evaluacion de fidelidad frente a la referencia BF16. Se incluyen dos variantes adicionales de muy baja tasa de bits (IQ3_S a 3,701 bpw e IQ1_M a 2,204 bpw) pensadas para entornos con memoria muy limitada.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal especificas de esta cuantizacion. La innovacion tecnica de esta publicacion es la calibracion imatrix y la medicion de divergencia KL y acuerdo top-1 por cuantizacion, que permite cuantificar la perdida de fidelidad respecto a BF16.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y el pipeline `text-generation`.
- Procesamiento de entrada multimodal (imagen + texto) mediante los proyectores mmproj en BF16 o Q8_0, ejecutables con `llama-mtmd-cli`.
- Comprension de imagenes y respuesta en lenguaje natural a partir de ellas (capacidad heredada del modelo base Qwen3-VL-8B-Instruct).
- Uso en llama.cpp con soporte de endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de vision por imagen en local: con `llama-mtmd-cli` y el proyector mmproj, el modelo puede describir, resumir o responder preguntas sobre imagenes en una maquina de sobremesa, sin enviar datos a servicios externos.
- Procesamiento de documentos escaneados: extraccion de informacion de capturas y fotos de documentos combinando la entrada visual con generacion de texto, en un flujo totalmente offline.
- Despliegue en estaciones con GPU de consumo: la cuantizacion Q8_0 (8,71 GB) cabe en una RTX 4090 o 3090 de 24 GB con contexto de 32K, lo que permite servir un VLM de 8B en hardware asequible.
- Entornos con memoria muy restringida: las variantes IQ1_M (2,256 GB) e IQ3_S (3,790 GB) permiten ejecutar el modelo en equipos con poca VRAM o RAM, a costa de mayor divergencia KL frente a BF16.
- Prototipado e investigacion reproducible: la tabla de divergencia KL y acuerdo top-1 por cuantizacion permite seleccionar el nivel de compresion adecuado segun la tolerancia a perdida de fidelidad del experimento.
- Integracion en pipelines llama.cpp existentes: al usar el formato GGUF y ser compatible con endpoints, el modelo se puede enchufar en aplicaciones ya construidas sobre llama.cpp sin cambiar de runtime.
- Evaluacion comparativa de cuantizaciones: util para estudiar el impacto de la compresion en un VLM de 8B con datos medidos (KL y top-1) en lugar de estimaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una evaluacion de fidelidad de cuantizacion frente a la referencia BF16 GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,28 GB | 0,209577 | 80,50% | 0,212153 | 81,34% |
| Q3_K_M | 4,12 GB | 0,060863 | 89,05% | 0,059914 | 89,25% |
| IQ4_XS | 4,56 GB | 0,023000 | 93,26% | 0,021234 | 93,88% |
| Q4_K_S | 4,80 GB | 0,022811 | 93,43% | 0,019342 | 94,08% |
| Q4_K_M | 5,03 GB | 0,020018 | 93,75% | 0,016494 | 94,30% |
| Q5_K_M | 5,85 GB | 0,009959 | 95,22% | 0,006901 | 96,22% |
| Q6_K | 6,73 GB | 0,005222 | 96,25% | 0,003209 | 97,43% |
| Q8_0 | 8,71 GB | 0,002069 | 97,79% | 0,001020 | 98,47% |

Las variantes IQ3_S (3,790 GB, 3,701 bpw) e IQ1_M (2,256 GB, 2,204 bpw) figuran como pendientes de evaluacion en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2,3 GB (IQ1_M) hasta 8,71 GB (Q8_0) solo para los pesos del modelo de lenguaje; hay que sumar el proyector mmproj (1,163 GB en BF16 o 0,752 GB en Q8_0) para entrada multimodal.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, con Q8_0 en 24 GB o con cuantizaciones menores en tarjetas de 8-16 GB; las variantes IQ1_M e IQ3_S estan pensadas para equipos con memoria muy limitada.
- Apple Silicon: la model card cita Mac Studio M5 Max con 128 GB para Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para multimodal) y runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere integracion con servidores de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-GGUF | 8,19B | 32K | GGUF (IQ1_M a Q8_0) | Apache 2.0 | Cuantizaciones imatrix con evaluacion KL/top-1 publicada |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,19B | no disponible en esta ficha | safetensors/BF16 | Apache 2.0 | Modelo original; requiere mas memoria que las variantes GGUF |
| Otras cuantizaciones GGUF del mismo modelo base | 8,19B | no disponible | GGUF | Apache 2.0 | No se dispone de datos comparativos de fidelidad en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto a BF16: Q2_K baja a 80,50% de acuerdo top-1 en WikiText-2, por lo que no es recomendable para tareas que exijan maxima precision.
- Las variantes IQ1_M e IQ3_S no tienen evaluacion de fidelidad publicada en la model card (figuran como pendientes); su calidad real es desconocida.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de este.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es un riesgo inherente a los modelos generativos y puede aumentar con cuantizaciones agresivas.
- Idiomas soportados: no disponibles; la cobertura multilingue del modelo base no se documenta en esta publicacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los componentes visuales.
- Para entrada multimodal es imprescindible cargar el proyector mmproj correcto; sin el, el modelo solo procesa texto.
- El contexto documentado en la tabla de hardware es de 32K; no se confirma en la informacion disponible si el modelo base soporta ventanas mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Organizacion del autor: https://huggingface.co/Xylolabs
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
