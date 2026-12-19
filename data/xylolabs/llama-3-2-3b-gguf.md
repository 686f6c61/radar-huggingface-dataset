# Xylolabs/Llama-3.2-3B-GGUF

## Resumen

Llama-3.2-3B-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo meta-llama/Llama-3.2-3B, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 3.212.749.888 parametros desarrollado por Meta, y esta version ofrece cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0. El repositorio ocupa 29,9 GB e incluye los distintos niveles de cuantizacion, con ficheros individuales que van desde 1,36 GB (Q2_K) hasta 3,42 GB (Q8_0).

La relevancia de esta publicacion radica en que permite ejecutar Llama 3.2 3B en hardware de consumo y Apple Silicon con perdidas de calidad medidas y documentadas frente a la referencia BF16. La model card proporciona metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada para cada nivel de cuantizacion, lo que facilita elegir el compromiso tamano/calidad. El modelo esta pensado para generacion de texto y es compatible con endpoints y con el ecosistema llama.cpp.

La licencia es la Llama 3.2 Community License, con su politica de uso aceptable asociada, lo que impone condiciones especificas para uso comercial y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (con Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B, un transformer denso de Meta con 3.212.749.888 parametros. Esta publicacion no entrena un modelo nuevo: convierte los pesos originales a GGUF y aplica cuantizacion calibrada con imatrix para llama.cpp. La model card indica que la conversion parte del commit `13afe512` de meta-llama/Llama-3.2-3B.

La innovacion tecnica destacable de esta version es la calibracion con imatrix y la publicacion de metricas de fidelidad por nivel de cuantizacion. La model card reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 GGUF sobre WikiText-2 y prosa reservada. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y otros idiomas, segun las capacidades del modelo base Llama 3.2 3B (los idiomas concretos no estan listados en la informacion disponible).
- Razonamiento, codigo y matematicas heredados del modelo base, aunque la model card no detalla evaluaciones especificas.
- Ejecucion local con llama.cpp mediante el comando `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Contexto de hasta 32K tokens segun la model card, usando la cuantizacion Q8_0.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Inferencia local en portatil o sobremesa: con Q4_K_M (2,02 GB) el modelo cabe en GPUs de consumo y en Apple Silicon, permitiendo generar texto sin conexion con una perdida de calidad documentada (KL 0,0245 en WikiText-2, top-1 92,65%).
- Prototipado rapido de aplicaciones de texto: usar Q8_0 (3,42 GB) para maxima fidelidad (top-1 98,68% en WikiText-2) en una GPU de 24 GB o en un Mac con memoria unificada, manteniendo hasta 32K de contexto.
- Despliegue en entornos con memoria limitada: Q2_K (1,36 GB) o Q3_K_M (1,69 GB) permiten ejecutar el modelo en dispositivos con poca VRAM, asumiendo una caida de calidad conocida (top-1 73,42% y 87,19% respectivamente).
- Generacion de texto por lotes en servidores sin GPU dedicada: llama.cpp con cuantizaciones Q4_K_S o Q4_K_M reduce el uso de memoria y permite servir peticiones de generacion de texto en CPU.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion adecuado para un presupuesto de memoria y un requisito de calidad concretos.
- Integracion en pipelines de generacion de texto compatibles con endpoints: el tag `endpoints_compatible` facilita el uso del modelo en infraestructura que expone endpoints de inferencia.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1) frente a la referencia BF16 GGUF:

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

- VRAM estimada para inferencia: entre 1,36 GB (Q2_K) y 3,42 GB (Q8_0) solo para los pesos; hay que anadir memoria para el contexto KV, especialmente a 32K tokens.
- La model card indica que cabe en GPUs de 24 GB o mas y en Apple Silicon Macs con hasta 32K de contexto usando `Llama-3.2-3B-Q8_0.gguf`.
- Cabe en GPUs de consumo: al ser un modelo de 3B, las cuantizaciones Q4_K_M (2,02 GB) y Q5_K_M (2,32 GB) son adecuadas para GPUs de consumo con 6-8 GB de VRAM, aunque la model card no detalla modelos concretos como RTX 4090.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Xylolabs/Llama-3.2-3B-GGUF:Q4_K_M`), y compatibilidad con endpoints segun los tags. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-GGUF | 3,21B | hasta 32K | GGUF (8 cuantizaciones) | llama3.2 | Hugging Face, 11.905 descargas |
| meta-llama/Llama-3.2-3B | 3,21B | no disponible en la informacion | safetensors (modelo base) | llama3.2 | Hugging Face |
| Otras cuantizaciones GGUF de Llama 3.2 3B | 3,21B | no disponible | GGUF | llama3.2 | no disponible |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo; no se dispone de datos de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: Q2_K baja el acuerdo top-1 a 73,42% en WikiText-2 y 67,64% en prosa reservada, por lo que no es recomendable para tareas sensibles a la fidelidad.
- Riesgo de alucinacion heredado del modelo base Llama 3.2 3B; no se documentan mitigaciones especificas en esta publicacion.
- Idiomas soportados no disponibles en la informacion; el modelo base esta orientado principalmente al ingles.
- La licencia Llama 3.2 Community License impone condiciones para uso comercial y redistribucion, con una politica de uso aceptable (`USE_POLICY.md`) que debe revisarse antes de produccion.
- El modelo es solo de texto (pipeline text-generation); no incluye vision ni audio.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta version cuantizada.
- La model card no detalla latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.
- El repositorio ocupa 29,9 GB en total al contener todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
