# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base Qwen/Qwen3-1.7B, publicado por Xylolabs para su uso con llama.cpp y otros motores compatibles con el formato GGUF. El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros (2.031.739.904 pesos segun los metadatos del Hub) desarrollado por Alibaba Qwen, orientado a generacion de texto, razonamiento y conversacion.

La relevancia de este repositorio radica en que ofrece una escalera completa de cuantizaciones, desde Q2_K (0,88 GB) hasta Q8_0 (2,17 GB), ademas de variantes IQ de Xylolabs (IQ1_S hasta IQ4_NL) pensadas para entornos con memoria muy limitada. Incluye evaluaciones de divergencia KL y coincidencia top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion segun el compromiso entre calidad y memoria.

El modelo esta publicado bajo licencia Apache 2.0 y se distribuye unicamente en formato GGUF, con soporte de contexto de hasta 32K segun la tabla de hardware de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ2_S, IQ3_M, IQ3_S, IQ2_XS, IQ3_XXS, IQ2_XXS, IQ2_M, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino cuantizaciones del modelo base Qwen/Qwen3-1.7B (commit `70d244cc`). El modelo base es un transformer denso de 1.700 millones de parametros. Las cuantizaciones se han generado con calibracion imatrix, un metodo que ajusta los parametros de cuantizacion usando estadisticas de activacion sobre un corpus de calibracion, lo que reduce la perdida de calidad respecto a cuantizaciones sin calibrar.

La model card incluye evaluaciones de divergencia KL media y coincidencia top-1 frente a la referencia BF16 GGUF sobre WikiText-2 y prosa reservada (held-out). Las variantes IQ por debajo de 4,5 bits por peso (IQ4_NL, IQ3_M, IQ3_S, IQ2_S, IQ2_XS, IQ3_XXS, IQ2_XXS, IQ2_M, IQ1_M, IQ1_S) aparecen marcadas como "pending" y algunas con tipos de tensor ajustados al tamano de cuantizaciones publicas equivalentes; no se proporcionan metricas de calidad para ellas. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que se remite al repositorio de Qwen/Qwen3-1.7B.

## Capacidades

- Generacion de texto en modo conversacional (la etiqueta `conversational` aparece en los metadatos del Hub).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecucion en llama.cpp y motores compatibles con GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada para este repositorio; dependen del modelo base.

## Casos de uso

- Despliegue en equipos con poca VRAM: la variante Q2_K (0,88 GB) o IQ2_S (0,792 GB) permite ejecutar el modelo en GPUs de gama baja o en CPU, a costa de una calidad menor (KL de 0,535 y top-1 del 71,05% en WikiText-2 para Q2_K).
- Asistentes conversacionales locales: Q4_K_M (1,28 GB) ofrece un equilibrio razonable (KL de 0,0607, top-1 del 89,83%) para chatbots en portatiles con GPU consumer.
- Generacion de codigo en entornos de desarrollo integrados: el modelo base Qwen3-1.7B esta orientado a codigo; la cuantizacion Q5_K_M o Q6_K mantiene alta fidelidad (top-1 del 93,45% y 95,67% respectivamente) para autocompletado y explicacion de codigo.
- Prototipado rapido de pipelines de NLP: al cargarse con `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`, permite iterar sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar la cuantizacion optima para un presupuesto de memoria concreto en experimentos de investigacion.
- Inferencia en servidores con contexto largo: con Q8_0 (2,17 GB) y 32K de contexto en GPUs de 24 GB o superiores (RTX 4090, RTX 3090), adecuado para tareas de resumen de documentos extensos.
- Uso en macOS con Apple Silicon: la tabla de hardware indica ejecucion de Q8_0 con contexto de 32K en Mac Studio M5 Max de 128 GB.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion publicadas en la model card (divergencia KL media y coincidencia top-1 frente a BF16 GGUF):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 0,88 GB | 0,535481 | 71,05% | 0,696087 | 65,39% |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28% | 0,201476 | 80,96% |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36% | 0,083841 | 87,41% |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28% | 0,065105 | 88,60% |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83% | 0,060003 | 89,14% |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45% | 0,023577 | 92,66% |
| Q6_K | 1,67 GB | 0,010279 | 95,67% | 0,009906 | 95,56% |
| Q8_0 | 2,17 GB | 0,003164 | 97,50% | 0,003146 | 97,47% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las variantes IQ marcadas como "pending" no incluyen metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,5-0,9 GB para las cuantizaciones IQ1/IQ2 hasta 2,17 GB para Q8_0, mas el espacio del contexto KV (32K de contexto incrementa el consumo).
- GPUs recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 3-4 GB de VRAM usando Q4_K_M o inferior; Q8_0 con 32K de contexto requiere mas margen.
- Opciones de despliegue: llama.cpp (comando oficial `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`), y cualquier motor compatible con GGUF (Ollama, LM Studio, entre otros); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | 1,7B (2.031.739.904) | 32K | GGUF | Apache 2.0 | Cuantizaciones imatrix con metricas KL publicadas |
| Qwen/Qwen3-1.7B | 1,7B | no disponible en la informacion | safetensors (formato del modelo base) | Apache 2.0 | Modelo base original |
| Otras cuantizaciones GGUF de Qwen3-1.7B | 1,7B | no disponible | GGUF | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3, IQ4_NL) estan marcadas como "pending" y carecen de evaluacion de calidad publicada; su uso conlleva riesgo de degradacion significativa.
- Q2_K presenta una coincidencia top-1 del 71,05% en WikiText-2, lo que supone una perdida notable de fidelidad frente a Q8_0 (97,50%).
- Las variantes IQ3_XXS, IQ2_XXS, IQ2_M, IQ1_M e IQ1_S tienen tipos de tensor ajustados al tamano de cuantizaciones publicas equivalentes, no calibrados especificamente; la model card las etiqueta como "pending".
- Riesgo de alucinacion: inherente a un modelo de 1,7B; no se han publicado evaluaciones de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada; el rendimiento multilingue del modelo base no se detalla aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3-1.7B.
- El contexto de 32K aparece en la tabla de hardware de la model card; no se especifica si es el maximo nativo del modelo base o una configuracion recomendada.
- No se proporcionan datos de latencia ni throughput para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de llama.cpp (implicita en la model card, no enlazada): no disponible
