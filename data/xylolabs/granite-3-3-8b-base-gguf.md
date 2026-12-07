# Xylolabs/granite-3.3-8b-base-GGUF

## Resumen

Xylolabs/granite-3.3-8b-base-GGUF es una familia de cuantizaciones GGUF del modelo base ibm-granite/granite-3.3-8b-base de IBM, calibradas con imatrix y publicadas para su uso con llama.cpp. El modelo subyacente es un transformer decoder-only de 8.170.835.968 parametros (aproximadamente 8,17 mil millones), entrenado por IBM Research como modelo base de la familia Granite 3.3, pensado para ser afinado posteriormente y para tareas de generacion de texto en ingles.

La aportacion de esta publicacion no es el modelo en si, sino la escalera de cuantizaciones: ocho variantes que van desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), todas calibradas con matrices de importancia (imatrix) y evaluadas frente a una referencia BF16 en WikiText-2 y en prosa reservada, con metricas de divergencia KL y acuerdo top-1. Esto permite elegir el compromiso entre tamano y fidelidad con datos medidos, no estimados.

Es relevante ahora porque el modelo base de IBM emplea licencia Apache 2.0, lo que facilita su uso comercial, y porque las cuantizaciones Q4_K_M y Q5_K_M ofrecen perdidas muy contenidas (KL de 0,021 y 0,008 respectivamente en WikiText-2) con tamanos de 4,94 GB y 5,80 GB, lo que las hace viables en GPUs de consumo. La model card declara soporte de contexto de 32K en el despliegue recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de IBM Granite 3.3); la model card de la cuantizacion no detalla variantes internas |
| Parametros totales | 8.170.835.968 (aproximadamente 8,17 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo original. El modelo base ibm-granite/granite-3.3-8b-base es un transformer decoder-only de IBM Research; la model card de Xylolabs no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO, por lo que esos datos deben consultarse en la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: las ocho variantes se han calibrado con matrices de importancia (imatrix) para llama.cpp, y se han evaluado frente a una referencia BF16 midiendo divergencia KL media y acuerdo top-1 de token en WikiText-2 y en un conjunto de prosa reservada. El repositorio tiene un tamano de 42,4 GB, coherente con la suma de las ocho variantes publicadas.

## Capacidades

- Generacion de texto autoregresiva: es un modelo base, sin ajuste de instrucciones, por lo que completa texto en lugar de seguir ordenes de forma conversacional.
- Razonamiento y conocimiento general: capacidad heredada del modelo base de IBM, sin datos de benchmarks especificos en la informacion disponible.
- Generacion de codigo y matematicas: no se documenta de forma especifica en la model card de la cuantizacion; depende del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada; al ser un modelo base, no incorpora plantillas de herramientas de serie.
- Soporte de agentes y razonamiento multi-paso: no disponible; requiere afinado o un modelo instruct.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles; no se declaran en la informacion proporcionada.
- Ejecucion local con llama.cpp: soportada de forma nativa mediante el formato GGUF y el comando `llama-cli -hf Xylolabs/granite-3.3-8b-base-GGUF:Q4_K_M`.

## Casos de uso

- Afinado sobre dominio propio con recursos limitados: al ser un modelo base Apache 2.0, se puede partir de la cuantizacion Q8_0 (8,68 GB) para experimentar en una sola GPU de 24 GB, o del modelo en safetensors para un afinado completo con QLoRA sobre las variantes de 4 bits.
- Generacion de texto y completado en local: la variante Q4_K_M (4,94 GB) permite ejecutar el modelo en una RTX 4090 o 3090 con 32K de contexto, util para prototipos de generacion sin conexion y sin coste de API.
- Evaluacion de la perdida por cuantizacion en pipelines propios: las metricas KL y top-1 publicadas permiten elegir la variante adecuada; por ejemplo, Q5_K_M mantiene un 95,75% de acuerdo top-1 en WikiText-2 con 5,80 GB, un compromiso razonable para produccion en una sola GPU.
- Destilacion y generacion de datos sinteticos: un modelo base de 8B en Q8_0 (98,68% de acuerdo top-1 frente a BF16) puede generar corpus de texto a gran escala en un servidor con H100, manteniendo alta fidelidad respecto al modelo sin cuantizar.
- Despliegue en hardware Apple Silicon: la tabla de la model card indica que Q8_0 con contexto de 32K cabe en un Mac Studio M5 Max de 128 GB, lo que permite inferencia local en estaciones de trabajo sin GPU dedicada.
- Servicio de completado en endpoints compatibles: la etiqueta endpoints_compatible sugiere integracion con infraestructura de inferencia tipo endpoint; util para tareas de autocompletado o reescritura en aplicaciones internas.
- Investigacion sobre calibracion imatrix: el repositorio publica la metodologia y las graficas de KL y top-1, lo que sirve como referencia para comparar tecnicas de cuantizacion en modelos de 8B.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,221830 | 80,48% | 0,352184 | 72,08% |
| Q3_K_M | 4,00 GB | 0,076613 | 88,48% | 0,087755 | 85,02% |
| IQ4_XS | 4,43 GB | 0,027557 | 93,09% | 0,029445 | 90,87% |
| Q4_K_S | 4,69 GB | 0,026113 | 93,17% | 0,026606 | 91,51% |
| Q4_K_M | 4,94 GB | 0,021326 | 93,83% | 0,021222 | 92,57% |
| Q5_K_M | 5,80 GB | 0,008197 | 95,75% | 0,008204 | 95,20% |
| Q6_K | 6,71 GB | 0,002839 | 97,56% | 0,003299 | 97,06% |
| Q8_0 | 8,68 GB | 0,000843 | 98,68% | 0,001109 | 98,14% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,1 GB (Q2_K) hasta 8,68 GB (Q8_0) solo para los pesos; hay que anadir la memoria de la cache KV para el contexto elegido.
- GPU recomendadas segun la model card: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: si, la mayoria de variantes; Q4_K_M (4,94 GB) y Q5_K_M (5,80 GB) son viables en GPUs de 8-12 GB con contexto reducido, y Q8_0 en GPUs de 24 GB con contexto completo.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 y 32K de contexto segun la model card.
- Opciones de despliegue: llama.cpp (soporte nativo del formato GGUF); la etiqueta endpoints_compatible sugiere integracion con endpoints compatibles; no se documentan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales y de licencia.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| granite-3.3-8b-base (esta cuantizacion) | 8,17B | 32K | GGUF | Apache 2.0 | Hugging Face, llama.cpp |
| Llama 3.1 8B | 8,03B | 128K | safetensors, GGUF | Llama 3.1 Community License | Hugging Face, multiples runtimes |
| Qwen2.5 7B | 7,62B | 128K | safetensors, GGUF | Apache 2.0 (mayoria de variantes) | Hugging Face, multiples runtimes |
| Mistral 7B v0.3 | 7,24B | 32K | safetensors, GGUF | Apache 2.0 | Hugging Face, multiples runtimes |

Los datos de contexto de los modelos alternativos corresponden a sus model cards publicas; el rendimiento comparado en tareas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no sigue ordenes de forma fiable ni mantiene formato conversacional sin afinado previo.
- La model card no declara los idiomas soportados; no se debe asumir un rendimiento multilingue sin evaluacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos de evaluacion especificos en la informacion disponible.
- La cuantizacion introduce degradacion medible: Q2_K pierde aproximadamente un 20% de acuerdo top-1 en WikiText-2 frente a BF16, por lo que no es recomendable para tareas sensibles a la fidelidad.
- Las metricas de fidelidad publicadas se basan en WikiText-2 y prosa reservada; no garantizan el mismo comportamiento en dominios especializados como codigo, matematicas o textos juridicos.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base original de IBM por si hubiera terminos adicionales no recogidos en la informacion proporcionada.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Fecha de creacion y actualizacion del repositorio (diciembre de 2026) posterior a la fecha de la informacion de referencia; conviene comprobar la vigencia de los datos.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no se incluye enlace directo en la informacion proporcionada; el comando de ejecucion usa `llama-cli`
