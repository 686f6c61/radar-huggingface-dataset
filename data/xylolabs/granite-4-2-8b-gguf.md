# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Xylolabs/granite-4.2-8b-GGUF es una familia de cuantizaciones GGUF del modelo ibm-granite/granite-4.2-8b, publicada por Xylolabs para su uso con llama.cpp y otros runtimes compatibles con GGUF. El modelo base es un transformer denso de IBM con 8.791.592.960 parametros (aproximadamente 8,8 mil millones), orientado a generacion de texto conversacional y disponible bajo licencia Apache 2.0.

El repositorio incluye una escalera completa de cuantizaciones que va desde Q2_K (3,41 GB) hasta Q8_0 (9,35 GB), ademas de variantes IQ propias de Xylolabs (IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S) calibradas con imatrix. Las cuantizaciones estandar estan acompanadas de una evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de compresion en funcion del presupuesto de memoria y la perdida de calidad aceptable.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo Granite 4.2 de 8B en hardware de consumo y estaciones de trabajo, con tamanos que van desde los 2,1 GB de las variantes IQ1 hasta los 9,35 GB de Q8_0, y con soporte declarado de contextos de hasta 32K tokens en las configuraciones de hardware listadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM perteneciente a la familia Granite 4.2, con 8.791.592.960 parametros. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base ibm-granite/granite-4.2-8b, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: las variantes GGUF han sido calibradas con imatrix (importance matrix) y evaluadas frente a una referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada. Las variantes IQ de Xylolabs (IQ1 a IQ4) estan marcadas como "pending" en la model card y algunas descienden por debajo de 4,5 bits por peso, por lo que el autor las recomienda para entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta "conversational".
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Granite 4.2 de 8B (no detalladas en la model card del cuantizado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la variante Q8_0 (9,35 GB) el modelo cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090 y permite contextos de 32K tokens, lo que facilita prototipado y pruebas sin depender de la nube.
- Inferencia en equipos con memoria limitada: las variantes IQ1_S (2,117 GB) e IQ2_XXS (2,546 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU, a costa de una mayor divergencia KL frente a BF16.
- Integracion en pipelines de llama.cpp: el formato GGUF y la compatibilidad con llama-cli (`llama-cli -hf Xylolabs/granite-4.2-8b-GGUF:Q4_K_M`) permiten incorporar el modelo a herramientas existentes basadas en llama.cpp sin conversion adicional.
- Atencion al cliente automatizada: un modelo conversacional de 8B con contexto de 32K puede gestionar conversaciones multi-turno con historial extenso, desplegado en local para evitar el envio de datos a terceros.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en hardware propio y bajo licencia Apache 2.0, es adecuado para procesar documentacion interna o datos sensibles sin salir de la infraestructura de la organizacion.
- Evaluacion comparativa de cuantizaciones: las tablas de divergencia KL y acuerdo top-1 publicadas por el autor permiten seleccionar la cuantizacion optima para un presupuesto de memoria dado, lo que resulta util en tareas de investigacion sobre compresion de modelos.
- Servicio de generacion de texto en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max con 128 GB y Q8_0 a 32K de contexto, lo que permite desplegar el modelo en entornos macOS.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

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

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (IQ1_S) y 9,35 GB (Q8_0) solo para los pesos; hay que anadir la memoria para el contexto KV, que crece con la longitud de contexto utilizada.
- GPU recomendadas segun el autor: RTX 4090 / 3090 (24 GB) con Q8_0 y 32K de contexto; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: si, con las cuantizaciones Q4_K_M (5,35 GB) o inferiores en GPUs de 8-12 GB, y con Q8_0 en GPUs de 24 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque la model card solo menciona explicitamente llama.cpp.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF | 8,79B | 32K | Apache 2.0 | GGUF | Hugging Face |
| ibm-granite/granite-4.2-8b (base) | 8,79B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas de 7-9B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato. No se han identificado en la informacion disponible modelos comparables concretos de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ1 e IQ2) presentan una divergencia KL elevada frente a BF16; por ejemplo, Q2_K alcanza un 72,28% de acuerdo top-1 en WikiText-2, lo que implica una degradacion notable de la calidad.
- Las variantes IQ propias de Xylolabs estan marcadas como "pending" en la model card, lo que sugiere que su evaluacion no esta finalizada.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base; esa informacion deberia consultarse en la model card de ibm-granite/granite-4.2-8b.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones y atribuciones concretas deben verificarse en el texto de la licencia y en la model card del modelo base.
- El rendimiento real depende de la implementacion de llama.cpp y del hardware; la model card no publica latencias ni throughput, por lo que no se pueden garantizar cifras de produccion.
- El repositorio ocupa 78,3 GB en total; descargar la escalera completa de cuantizaciones requiere un espacio de almacenamiento considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
