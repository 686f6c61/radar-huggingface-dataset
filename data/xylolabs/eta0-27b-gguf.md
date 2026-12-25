# Xylolabs/ETA0-27B-GGUF

## Resumen

ETA0-27B-GGUF es la version cuantizada en formato GGUF del modelo OpenMOSS-Team/ETA0-27B, un modelo multimodal de 27.000 millones de parametros desarrollado por el equipo OpenETA de Shanghai Innovation Institute. Se trata de un agente encarnado (embodied agent) capaz de procesar multiples vistas de camara junto con el estado de un robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que un entorno de ejecucion interpreta para devolver observaciones. El paquete GGUF lo publica Xylolabs y cubre un rango de cuantizaciones desde Q8_0 hasta IQ1_S, pensado para ejecutarse en llama.cpp.

El modelo base es un derivado afinado de Qwen3.8-27B con arquitectura Qwen3_5ForConditionalGeneration, contexto maximo de 262.144 tokens y pesos de prediccion multi-token (MTP) entrenados. Esta version cuantizada anade ficheros mmproj en Q8_0 y BF16 para entrada de imagen, y permite desplegar el modelo en GPU de consumo con cuantizaciones de 4 bits (Q4_K_M ocupa 16,30 GB). Es relevante ahora porque baja el coste de acceso a un agente encarnado de 27B publicando metricas de precision cuantizada frente a BF16 medidas sobre WikiText-2, chat y texto reservado.

La relevancia practica reside en que el autor publica una tabla completa de divergencia KL y tasa de acierto top-1 por cada nivel de cuantizacion, lo que permite elegir el compromiso tamano/precision con datos verificables y no con estimaciones genericas. La licencia Apache 2.0 y el soporte de llama.cpp con `--jinja` facilitan la integracion en entornos de produccion y en servidores con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (modelo base de Qwen3.8-27B; procesa imagen y texto, emite llamadas a herramientas) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (maximo en la configuracion del modelo base; el contexto util depende del runtime) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas ficheros mmproj en Q8_0 y BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal derivado de Qwen3.8-27B mediante fine-tuning. La configuracion declarada es Qwen3_5ForConditionalGeneration y requiere Transformers 5.12.1. El checkpoint original BF16 se distribuye en 18 shards safetensors numerados mas un fichero `model-mtp.safetensors` con los pesos de multi-token prediction entrenados, que deben mantenerse junto con el resto. Los pesos draft de DFlash2 y las variantes NVFP4 son artefactos separados.

El pipeline de evaluacion del modelo base emplea inferencia TP2 con DFlash2 (K=7), lo que indica decodificacion especulativa con decodificacion de borrador multi-token. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO. La cuantizacion GGUF se ha realizado con imatrix y el autor detalla la metodologia en BENCHMARKS.md, comparando cada nivel frente a BF16 en NVIDIA H200 con llama.cpp b12973 y `-ngl 99`.

## Capacidades

- Generacion de texto y razonamiento multimodal: lee multiples vistas de camara y el estado del robot y razona sobre el siguiente paso.
- Emision de llamadas a herramientas estructuradas: produce tool calls que OpenETA ejecuta y devuelve observaciones al modelo para que verifique el resultado y ajuste su siguiente accion.
- Bucle de control multi-paso (multi-step reasoning) cerrado con observaciones del entorno.
- Entrada de imagen y texto, con soporte de `mmproj` para codificar vision.
- Modo conversacional (`conversational`), compatible con el chat template del checkpoint.
- Compatibilidad con endpoints (`endpoints_compatible`) y con `llama-server --jinja`.
- Prediccion multi-token (MTP) entrenada en el modelo base, aprovechable para decodificacion especulativa.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de robotica de manipulacion en simulacion: el modelo recibe vistas de camara y estado de articulaciones y emite tool calls con acciones; el entorno LIBERO/RoboCasa las ejecuta y devuelve nuevas observaciones. Es adecuado porque el modelo base reporta un 89,75% de exito en LIBERO y 52,30% en RoboCasa Cosmos.
- Prototipado de agentes encarnados en laboratorio: con la cuantizacion Q4_K_M (16,30 GB) se puede ejecutar en una GPU de consumo de bajo coste para iterar sobre el control loop sin reservar cluster.
- Evaluacion en equipos con memoria limitada: las cuantizaciones IQ4_XS (14,07 GB) e IQ3_S (12,00 GB) mantienen tasa de acierto top-1 por encima del 90% en WikiText-2 y permiten probar politicas de planificacion en tarjetas de 16 GB.
- Inferencia local en portatil o estacion de trabajo con llama.cpp: con `llama-server -m ... -ngl 99 --jinja` y `--mmproj` se levanta un endpoint compatible con OpenAI para experimentos de vision-lenguaje y control.
- Investigacion de decodificacion especulativa: el modelo base incluye pesos MTP, de modo que permite medir el rendimiento de borradores multi-token frente a decodificacion autoregresiva estandar.
- Integracion en pipelines de simulacion masiva: la cuantizacion Q6_K (21,77 GB) mantiene un 97,18% de top-1 en chat frente a BF16 y reduce el coste frente a los 28,60 GB de Q8_0 en campañas de miles de episodios.

## Benchmarks y rendimiento

El autor publica metricas de degeneracion cuantizada frente a BF16 (WikiText-2, chat y held-out) en llama.cpp b12973 sobre NVIDIA H200, con `-ngl 99`:

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | KL medio | Answer check |
|---|---:|---|---|---|---:|---|
| Q8_0 | 28,60 GB | 0,000767 / 99,00% | 0,029965 / 98,02% | 0,000885 / 98,80% | 0,010539 | 38/40 |
| Q6_K | 21,77 GB | 0,001712 / 98,28% | 0,050997 / 97,18% | 0,002995 / 98,21% | 0,018568 | 36/40 |
| Q5_K_M | 19,70 GB | 0,003076 / 97,72% | 0,058843 / 96,95% | 0,005651 / 97,46% | 0,022523 | 39/40 |
| Q4_K_M | 16,30 GB | 0,009758 / 95,37% | 0,107512 / 94,67% | 0,018343 / 95,08% | 0,045204 | 39/40 |
| Q4_K_S | 15,25 GB | 0,012316 / 95,18% | 0,127915 / 94,06% | 0,024201 / 95,16% | 0,054811 | 39/40 |
| IQ4_XS | 14,07 GB | 0,017091 / 94,36% | 0,158258 / 93,40% | 0,031674 / 94,16% | 0,069008 | 40/40 |
| Q3_K_M | 12,94 GB | 0,035436 / 91,50% | 0,203889 / 91,44% | 0,063045 / 91,72% | 0,100790 | 38/40 |
| IQ3_S | 12,00 GB | 0,047791 / 90,30% | 0,325821 / 89,18% | 0,083048 / 90,03% | 0,152220 | 36/40 |
| IQ3_XXS | 11,47 GB | 0,068247 / 88,56% | 0,426601 / 86,51% | 0,113606 / 88,55% | 0,202818 | 37/40 |
| Q2_K | 9,68 GB | 0,110507 / 85,18% | 0,444262 / 85,04% | 0,180393 / 84,82% | 0,245054 | 38/40 |
| IQ2_XS | 9,52 GB | 0,172757 / 82,22% | 0,818224 / 78,37% | 0,261935 / 81,54% | 0,417639 | 38/40 |
| IQ2_XXS | 7,34 GB | 0,284173 / 76,45% | 0,776469 / 76,37% | 0,410765 / 75,25% | 0,490469 | 38/40 |
| IQ1_S | 6,23 GB | 0,658222 / 65,27% | 1,296433 / 65,83% | 0,756456 / 66,25% | 0,903704 | 30/40 |

Los niveles por debajo de 4,5 bpw estan marcados por el autor como destinados a configuraciones con memoria limitada.

Resultados de simulacion del modelo base (BF16) con CPU simulation y TP2 con DFlash2 (K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min 20 s |
| Overall | 1.307 / 1.638 | 79,79% | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los timeouts se contabilizan como fallo y se excluyeron dos fallos de compresion de contexto clasificados como errores de infraestructura.

No se han publicado resultados de benchmarks para esta version cuantizada en tareas de simulacion ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia, segun tamano del fichero GGUF: desde 6,23 GB (IQ1_S) hasta 28,60 GB (Q8_0), mas la memoria adicional del contexto KV y del `mmproj` (Q8_0 o BF16).
- GPU recomendadas por modelo: el autor reporta mediciones en NVIDIA H200 con `-ngl 99`. Para Q8_0/Q6_K conviene una GPU con 32 GB o superiores (A100 40/80 GB, H100, H200). Para Q4_K_M (16,30 GB) y cuantizaciones inferiores caben en tarjetas de 24 GB como RTX 4090, RTX 3090 o A10G, siempre dejando margen para el KV cache.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 para cuantizaciones de 4 bits o menores (Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S). Las cuantizaciones de 2 bits (IQ2_XXS, 7,34 GB; IQ1_S, 6,23 GB) pueden caber en tarjetas de 12-16 GB, a costa de una caida notable de precision.
- Opciones de despliegue: llama.cpp (build b12973 o posterior) con `llama-server -m ETA0-27B-Q4_K_M.gguf -ngl 99 --jinja` y `--mmproj` para vision; integracion compatible con endpoints y el repositorio OpenETA para el bucle de control. No se mencionan otras opciones de despliegue (vLLM, Ollama, TGI) para la version GGUF.
- Latencia y throughput estimados: no disponibles para la cuantizacion GGUF. Los tiempos por episodio del modelo base (6-19 minutos) incluyen simulacion CPU e inferencia y no son extrapolables a esta variante.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. El autor solo compara cada cuantizacion GGUF con el BF16 de origen, y no con otros modelos de la misma categoria (modelos de agentes encarnados o modelos multimodales de 27B).

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-27B-GGUF | 26.895.998.464 | 262.144 tokens | Simulacion: 79,79% global, LIBERO 89,75%, LIBERO-Pro 82,38%, RoboCasa Cosmos 52,30% (valores del modelo base) | Apache 2.0 | GGUF en Xylolabs; base en OpenMOSS-Team |
| Modelos comparables de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no hay caracterizacion especifica; al emitir tool calls, los errores de formato o de accion pueden propagarse al entorno de ejecucion.
- Limitaciones de contexto: el maximo es 262.144 tokens, pero el contexto util depende del runtime; el autor reporta dos fallos de compresion de contexto en evaluacion base.
- Cuantizacion: las variantes por debajo de 4,5 bpw degradan la precision de forma pronunciada; IQ1_S cae a un 65,27% de top-1 en WikiText-2 y 30/40 en answer check. Las cifras de simulacion son del checkpoint BF16 y no establecen tasas de exito para variantes cuantizadas ni para robots fisicos.
- Idiomas: la cobertura linguistica no esta documentada.
- Licencia: Apache 2.0, sin restriccion comercial explicita, pero se recomienda revisar el LICENSE del repositorio y las condiciones del modelo base.
- Produccion: el modelo GGUF depende de llama.cpp b12973 o superior y de `--jinja`; los ficheros `mmproj` son necesarios para entrada de imagen y el repositorio ocupa 186,5 GB en total por incluir todas las cuantizaciones.
- Entrenamiento: no se dispone de informacion sobre dataset, numero de tokens ni proceso de alineacion (RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Coleccion OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Proyecto y demos: https://openmoss.ai/OpenETA/
- Benchmark completo de cuantizaciones: ./BENCHMARKS.md (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
