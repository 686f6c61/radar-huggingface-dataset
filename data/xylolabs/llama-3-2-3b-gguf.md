# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es un repositorio de cuantizaciones GGUF del modelo meta-llama/Llama-3.2-3B, publicado por Xylolabs y orientado a su uso con llama.cpp. El modelo base es un transformer decoder-only de 3.212.749.888 parametros (aproximadamente 3,2 mil millones) desarrollado por Meta dentro de la familia Llama 3.2, pensado para generacion de texto en entornos con recursos limitados.

El repositorio ofrece una escalera completa de cuantizaciones que va desde Q2_K (1,36 GB) hasta Q8_0 (3,42 GB), pasando por variantes K-quant e I-quant calibradas con imatrix. Esto permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo con 24 GB o mas de VRAM, manteniendo la ventana de contexto de 32K del modelo original.

Su relevancia actual radica en que facilita el despliegue local y en produccion de un modelo de 3B con licencia Llama 3.2, con metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) publicadas para cada cuantizacion, lo que permite elegir el equilibrio entre tamano y calidad de forma informada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ1_M, IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, IQ2_XS, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-3B de Meta, un transformer decoder-only de aproximadamente 3,2 mil millones de parametros. Esta ficha corresponde a las cuantizaciones GGUF de ese modelo, no a un entrenamiento nuevo: Xylolabs ha convertido los pesos originales (revision `13afe512`) a formato GGUF y los ha cuantizado con calibracion imatrix para su uso con llama.cpp.

La model card no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable del repositorio es la propia escalera de cuantizaciones: incluye variantes K-quant estandar e I-quant (IQ1, IQ2, IQ3, IQ4) con calibracion imatrix, y publica metricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (divergencia KL media y acuerdo top-1), lo que permite evaluar la perdida de calidad de cada nivel de compresion.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.2 3B.
- Generacion de codigo y tareas basicas de matematicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en detalle.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el pipeline declarado es text-generation.
- Ejecucion local mediante llama.cpp con la CLI `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`.

## Casos de uso

- Asistente de texto en local para portatiles y equipos sin GPU: con la cuantizacion Q4_K_M (2,02 GB) o IQ4_XS (1,83 GB) el modelo cabe en memoria RAM y se ejecuta con llama.cpp, ofreciendo generacion de texto con contexto de hasta 32K tokens.
- Generacion de texto en produccion con requisitos de memoria estrictos: las variantes IQ2 e IQ3 (entre 0,87 GB y 1,60 GB) permiten desplegar un modelo de 3B en contenedores o dispositivos con poca memoria, aceptando una perdida de fidelidad medible frente a BF16.
- Prototipado rapido de aplicaciones de chat: la cuantizacion Q8_0 (3,42 GB) conserva un 98,68% de acuerdo top-1 en WikiText-2 frente a la referencia, adecuada para entornos de desarrollo donde prima la fidelidad al modelo original.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo elegir la cuantizacion optima para su presupuesto de VRAM sin tener que re-evaluar cada variante.
- Fine-tuning o destilacion sobre el modelo base convertido a GGUF: util como punto de partida para pipelines de llama.cpp en tareas de generacion de texto acotadas.
- Despliegue en estaciones de trabajo con GPU de 24 GB o mas (RTX 4090, RTX 3090, RTX 5090, H100): la model card indica que Q8_0 con contexto de 32K cabe en estos equipos.
- Integracion en pipelines de CI/CD para tareas de generacion de texto o resumen: el modelo es ligero y puede ejecutarse en CPU con llama.cpp sin dependencias de GPU.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cada cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,36 GB | 0,345659 | 73,42% | 0,450136 | 67,64% |
| Q3_K_M | 1,69 GB | 0,070606 | 87,19% | 0,077884 | 85,46% |
| IQ4_XS | 1,83 GB | 0,031852 | 91,07% | 0,035228 | 90,12% |
| Q4_K_S | 1,93 GB | 0,027127 | 92,01% | 0,030037 | 90,61% |
| Q4_K_M | 2,02 GB | 0,024528 | 92,65% | 0,025705 | 91,30% |
| Q5_K_M | 2,32 GB | 0,009271 | 95,47% | 0,009340 | 94,67% |
| Q6_K | 2,64 GB | 0,004323 | 96,89% | 0,004459 | 96,25% |
| Q8_0 | 3,42 GB | 0,000677 | 98,68% | 0,000849 | 98,21% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1 GB con IQ1_S (0,868 GB de pesos) hasta 3,42 GB con Q8_0, mas el overhead de contexto KV (la model card indica contexto de 32K en GPUs de 24 GB o mas con Q8_0).
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, la mayoria de cuantizaciones Q4 y Q5 caben en GPUs de 8 GB o menos; Q8_0 requiere aproximadamente 3,5 GB de VRAM.
- Opciones de despliegue: llama.cpp (CLI `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (Ollama, servidores basados en llama.cpp). vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF | 3,2B | 32K | llama3.2 | GGUF | Cuantizaciones imatrix de Llama 3.2 3B, con metricas KL publicadas |
| meta-llama/Llama-3.2-3B | 3,2B | 32K | llama3.2 | safetensors | Modelo base original en BF16 |
| Otras cuantizaciones GGUF de Llama-3.2-3B | 3,2B | 32K | llama3.2 | GGUF | Alternativas de la comunidad; no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base Llama 3.2 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 3B; las cuantizaciones agresivas (IQ1, IQ2, Q2_K) incrementan la divergencia frente a BF16 (KL de 0,34-0,45 en Q2_K) y pueden degradar la coherencia.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible; el contexto maximo indicado es de 32K tokens.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial esta sujeto a los terminos de dicha licencia y a la Acceptable Use Policy incluida en el repositorio (`USE_POLICY.md`).
- Caveats para produccion: las cuantizaciones marcadas como "pending" en la model card (IQ4_NL, IQ1_M, IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, IQ2_XS, IQ3_M, IQ3_S, IQ3_XXS) no tienen metricas de fidelidad publicadas; las variantes por debajo de 4,5 bits por peso estan pensadas para entornos con memoria limitada y con perdida de calidad esperada.
- El repositorio ocupa 29,9 GB en total porque incluye todas las cuantizaciones; en produccion conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
- Acceptable Use Policy: https://llama.meta.com/llama3_2/use-policy/
