# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Xylolabs/granite-4.2-8b-GGUF es un repositorio de cuantizaciones GGUF del modelo base ibm-granite/granite-4.2-8b, publicado por Xylolabs para su uso con llama.cpp y otros runtimes compatibles con el formato GGUF. El modelo subyacente es un transformer de 8.791.592.960 parametros (~8,8B) desarrollado por IBM bajo licencia Apache 2.0, orientado a generacion de texto conversacional.

El valor anadido de este repositorio no es el modelo en si, sino la escalera completa de cuantizaciones: desde Q2_K (3,41 GB) hasta Q8_0 (9,35 GB), mas una serie de cuantizaciones IQ de Xylolabs (IQ1_S hasta IQ4_NL) calibradas con imatrix. El autor publica ademas metricas de divergencia KL y acuerdo top-1 frente a la referencia en BF16, lo que permite elegir el nivel de compresion en funcion de la memoria disponible y la perdida de calidad aceptable.

Es relevante ahora porque permite desplegar un modelo de 8,8B en GPUs de consumo (RTX 4090, 3090) con ventanas de contexto de hasta 32K segun la tabla de hardware del autor, y porque la licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-8b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 (~8,8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el modelo base si los ofrece) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ibm-granite/granite-4.2-8b (tipo de atencion, capas, dimensiones, datos de entrenamiento, uso de RLHF o DPO). Lo unico confirmado es que se trata de un modelo de generacion de texto de ~8,8B parametros, con pipeline text-generation y etiqueta conversational, y que el autor del repo lo cuantiza a GGUF mediante calibracion imatrix.

La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion: Xylolabs aplica calibracion imatrix y evalua cada nivel de cuantizacion frente a una referencia BF16 en WikiText-2 y en prosa reservada (held-out), reportando divergencia KL media y acuerdo top-1. Los datos muestran que Q8_0 alcanza 97,44% de acuerdo top-1 en WikiText-2 y 97,56% en held-out, mientras que Q4_K_M se queda en 89,21% y 89,34% respectivamente. Por debajo de 4,5 bits por peso (IQ3 y menores), el autor advierte que son cuantizaciones para entornos con memoria muy limitada.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en el repo).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Granite 4.2.
- Capacidad multilingue: no confirmada en la informacion disponible; el campo de idiomas del Hub figura como no disponible.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking o etiquetas think: no mencionado en la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con Q4_K_M (5,35 GB) o Q5_K_M (6,25 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB dejando margen para KV cache a 32K de contexto, lo que permite asistentes de codigo o chat locales sin depender de la nube.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, suficiente para hilos largos de soporte con historial de tickets.
- Generacion de texto en produccion con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de atribucion mas alla de las estandar de la licencia.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo decidir si Q4_K_M (89,21% top-1) es suficiente o si necesita Q6_K (95,43%) para una tarea sensible a la fidelidad.
- Entornos con memoria muy restringida: las cuantizaciones IQ1_S (2,117 GB) e IQ2_XXS (2,546 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o en CPU, a costa de una perdida de calidad significativa.
- Investigacion en eficiencia de inferencia: el repositorio sirve como banco de pruebas para estudiar el compromiso entre bits por peso (bpw) y calidad, con datos de referencia medidos por el propio autor.
- Integracion en pipelines con llama.cpp: mediante `llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M` se puede levantar una instancia de generacion para tareas batch de resumen o clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,41 GB | 0,528974 | 72,28% | 0,646606 | 68,00% |
| Q3_K_M | 4,35 GB | 0,248784 | 82,00% | 0,238110 | 81,22% |
| IQ4_XS | 4,82 GB | 0,119851 | 87,97% | 0,097859 | 87,69% |
| Q4_K_S | 5,09 GB | 0,111676 | 88,14% | 0,090314 | 88,72% |
| Q4_K_M | 5,35 GB | 0,097330 | 89,21% | 0,073322 | 89,34% |
| Q5_K_M | 6,25 GB | 0,050171 | 92,88% | 0,031393 | 93,10% |
| Q6_K | 7,22 GB | 0,023382 | 95,43% | 0,013117 | 95,47% |
| Q8_0 | 9,35 GB | 0,011274 | 97,44% | 0,003813 | 97,56% |

Las cuantizaciones IQ de Xylolabs (IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) figuran como "pending" en la model card y no tienen metricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2,1 GB (IQ1_S) hasta ~9,4 GB (Q8_0) solo para los pesos; hay que sumar la KV cache para el contexto deseado (hasta 32K).
- GPU recomendadas segun el autor: RTX 4090 / 3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB) con Q8_0 y 32K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q8_0 a 32K; en GPUs de 8-12 GB conviene bajar a Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (comando de ejemplo en la model card), Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no estan confirmados en la informacion disponible para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF | ~8,8B | 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix con metricas KL publicadas |
| ibm-granite/granite-4.2-8b | ~8,8B | No disponible | Apache 2.0 | Safetensors (modelo base) | Referencia BF16 del repo |
| Alternativas de ~8B (p. ej. Llama 3.1 8B, Qwen 2.5 7B) | ~7-8B | 128K en algunos casos | Licencias variadas (Llama community, Apache) | GGUF y safetensors | No disponibles en la informacion proporcionada para comparacion directa |

La comparacion con modelos de la misma categoria no puede completarse con datos de la informacion proporcionada; se indica "no disponible" para los detalles de alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el comportamiento del modelo base Granite 4.2, conviene evaluar sesgos antes de uso en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las cuantizaciones de baja precision (IQ3 y menores) incrementan la divergencia respecto a BF16 y pueden degradar la coherencia.
- Limitaciones de contexto: 32K segun la tabla de hardware del autor; el comportamiento mas alla de esa ventana no esta documentado.
- Limitaciones de idioma: el campo de idiomas figura como no disponible; no se confirma soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe cumplir las obligaciones de la licencia (incluir aviso de copyright y licencia).
- Caveats para produccion: las cuantizaciones IQ de Xylolabs estan marcadas como "pending" (sin metricas de calidad publicadas); las cuantizaciones por debajo de 4,5 bpw estan recomendadas solo para entornos con memoria limitada. No hay datos de throughput ni latencia, por lo que el dimensionamiento debe validarse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
