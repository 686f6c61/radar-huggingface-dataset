# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.0-8b-instruct-GGUF es una coleccion de cuantizaciones GGUF del modelo ibm-granite/granite-3.0-8b-instruct de IBM, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo base de 8.170.848.256 parametros, calibrada con imatrix y evaluada frente a la referencia BF16 mediante divergencia KL. El objetivo es ofrecer una escalera de cuantizaciones desde Q2_K hasta Q8_0, ademas de variantes IQ propias del autor, para adaptar el consumo de memoria a distintos entornos de hardware.

El modelo base es un transformer decoder-only de 8B parametros orientado a instrucciones, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta cuantizacion resulta relevante para desarrolladores que necesitan ejecutar un modelo de 8B en GPU de consumo o en equipos con memoria limitada, manteniendo una fidelidad medible respecto al original en BF16.

La publicacion incluye 21 ficheros GGUF con tamanos desde 1.836 GB (IQ1_S) hasta 8.68 GB (Q8_0), y una tabla de precision que reporta divergencia KL y acuerdo top-1 frente a la referencia en WikiText-2 y prosa reservada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ibm-granite/granite-3.0-8b-instruct) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 8B parametros de la familia Granite 3.0 de IBM, afinado para instrucciones. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card del modelo base y no se incluye en la informacion disponible.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion: calibracion con imatrix, evaluacion de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, y la generacion de variantes IQ propias (IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) con tipos de tensor ajustados al tamano de cuantizaciones publicas equivalentes. Las variantes por debajo de 4.5 bits por peso se marcan explicitamente como destinadas a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del modelo base granite-3.0-8b-instruct.
- Razonamiento y generacion de codigo segun las capacidades del modelo base (no detalladas en la model card de la cuantizacion).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Uso con llama.cpp mediante llama-cli y el flag -hf.
- Soporte de contexto de 32K segun la tabla de hardware de la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modos de razonamiento especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con Q4_K_M (4.94 GB) o Q4_K_S (4.69 GB) el modelo cabe en tarjetas de 8-12 GB de VRAM, permitiendo ejecutar un 8B afinado para instrucciones en estaciones de trabajo modestas.
- Inferencia en CPU con llama.cpp: las variantes IQ2 e IQ3 (desde 1.836 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, a costa de una mayor divergencia respecto a BF16.
- Prototipado rapido de asistentes conversacionales: el flag -hf de llama-cli descarga y ejecuta el modelo en un solo comando, adecuado para validar prompts y flujos antes de pasar a produccion.
- Evaluacion de calidad de cuantizacion: la tabla de divergencia KL y acuerdo top-1 permite elegir el nivel de compresion segun el compromiso aceptable entre memoria y fidelidad, por ejemplo Q5_K_M (95,78% top-1 en WikiText-2) frente a Q2_K (79,98%).
- Servicio de generacion de texto en servidores con GPU profesional: Q8_0 (8.68 GB) en RTX 4090, RTX 6000 Ada, H100 o RTX PRO 6000 con contexto de 32K, segun la tabla de hardware del autor.
- Integracion en pipelines de CI/CD o herramientas internas: al ser GGUF compatible con llama.cpp y con licencia Apache 2.0, puede incorporarse en automatizaciones sin restricciones de uso comercial.
- Ejecucion en Apple Silicon: la model card cita Mac Studio M5 Max con 128 GB ejecutando Q8_0 con contexto de 32K.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K), pero si una evaluacion de fidelidad de cuantizacion frente a la referencia BF16 en WikiText-2 y prosa reservada:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3.10 GB | 0.305592 | 79.98% | 0.365238 | 73.28% |
| Q3_K_M | 4.00 GB | 0.109187 | 87.59% | 0.112910 | 84.87% |
| IQ4_XS | 4.43 GB | 0.043943 | 92.06% | 0.040426 | 90.65% |
| Q4_K_S | 4.69 GB | 0.036546 | 92.34% | 0.036182 | 90.89% |
| Q4_K_M | 4.94 GB | 0.031078 | 93.16% | 0.030345 | 91.63% |
| Q5_K_M | 5.80 GB | 0.011178 | 95.78% | 0.011061 | 94.98% |
| Q6_K | 6.71 GB | 0.003906 | 97.45% | 0.004314 | 96.75% |
| Q8_0 | 8.68 GB | 0.001120 | 98.54% | 0.001423 | 98.40% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 2 GB para IQ1_S (1.836 GB de fichero) hasta 8.68 GB para Q8_0, mas el espacio de contexto y overhead de llama.cpp.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, por ejemplo Q4_K_M (4.94 GB) en tarjetas de 8 GB o superiores; Q8_0 en tarjetas de 12 GB o mas.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 y contexto de 32K segun el autor.
- Opciones de despliegue: llama.cpp (llama-cli con -hf), y por formato GGUF es compatible con el ecosistema llama.cpp en general.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | 8.17B | 32K | apache-2.0 | GGUF | Cuantizacion con evaluacion KL publicada |
| ibm-granite/granite-3.0-8b-instruct | 8.17B | no disponible | apache-2.0 | safetensors | Modelo base original en BF16 |
| Otras cuantizaciones GGUF del mismo modelo base | 8.17B | no disponible | apache-2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ2, IQ3, Q2_K) presentan una divergencia notable respecto a BF16: Q2_K logra solo 79,98% de acuerdo top-1 en WikiText-2 y 73,28% en prosa reservada.
- Las variantes IQ propias del autor estan marcadas como "pending" en la model card, es decir, sin evaluacion de precision publicada en el momento de la publicacion.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base; deben consultarse en la model card de ibm-granite/granite-3.0-8b-instruct.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- El rendimiento real depende de la implementacion de llama.cpp, la version y el hardware; los datos de KL no sustituyen una evaluacion en la tarea concreta de produccion.
- No se dispone de informacion sobre idiomas soportados ni sobre capacidades de tool calling o agentes en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta de ejecucion: llama.cpp (llama-cli)
