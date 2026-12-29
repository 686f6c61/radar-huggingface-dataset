# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros (~4,02 B) desarrollado originalmente por Alibaba Qwen. Lo publica Xylolabs como repositorio derivado con relacion `quantized`, pensado para ejecutarse con llama.cpp en CUDA, Metal y CPU via la libreria GGUF y el runtime llama-cpp.

El valor practico de esta publicacion no esta en el modelo base sino en la matriz de cuantizaciones: 18 ficheros de pesos que van de 1,06 GB (IQ1_S) a 4,28 GB (Q8_0), con metricas objetivas de divergencia KL y acuerdo top-1 frente al GGUF en BF16 del modelo original, evaluadas sobre WikiText-2, un corpus de chat y un conjunto held-out de 20 fragmentos de 512 tokens. Esto permite elegir el compromiso tamano-fidelidad con datos medidos, no estimados.

Es relevante ahora por su combinacion de ventana de contexto larga (el ejemplo de arranque usa `-c 32768`), licencia Apache 2.0 y huella muy reducida: la cuantizacion Q8_0 cabe en una GPU de 12 GB con 32K de contexto, y las variantes de 2-3 GB entran en GPU de consumo y en CPU. Lleva 29.456 descargas y el repo actualiza el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); pesos redistribuidos en GGUF |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de arranque documentada (`-c 32768`); maximo nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamanos de fichero por cuantizacion (segun la tabla de accuracy de la model card): Q8_0 4,28 GB; Q6_K 3,31 GB; Q5_K_M 2,89 GB; Q4_K_M 2,50 GB; Q4_K_S 2,38 GB; IQ4_NL 2,38 GB; IQ4_XS 2,27 GB; Q3_K_M 2,08 GB; IQ3_M 1,96 GB; IQ3_S 1,90 GB; IQ3_XXS 1,67 GB; Q2_K 1,67 GB; IQ2_M 1,51 GB; IQ2_S 1,42 GB; IQ2_XS 1,35 GB; IQ2_XXS 1,25 GB; IQ1_M 1,13 GB; IQ1_S 1,06 GB. Tamano del repositorio completo: 37,0 GB.

## Arquitectura y entrenamiento

Se trata de un repositorio de cuantizacion, no de un entrenamiento nuevo. El modelo subyacente, Qwen/Qwen3-4B-Instruct-2507, es un transformer denso de la serie Qwen3 con variante Instruct fechada en julio de 2025 (2507). Xylolabs no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF/DPO; esos datos pertenecen a la model card del modelo base y aqui figuran como no disponibles.

La innovacion tecnica documentada esta en el proceso de cuantizacion: la etiqueta `imatrix` indica uso de matrices de importancia para las cuantizaciones IQ, y el changelog del 6 de diciembre de 2026 recoge que Q8_0 se reconstruyo con "block OBS/GPTQ". La evaluacion se hizo siempre contra el GGUF en BF16 del modelo original con la build `cd959ba` de llama.cpp, sobre WikiText-2 (40 fragmentos), chat (20) y held-out (20 fragmentos de 512 tokens), midiendo divergencia KL y porcentaje de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline `text-generation`, tag `conversational`).
- Razonamiento y seguimiento de instrucciones multi-turno heredados del modelo base Qwen3-4B-Instruct-2507.
- Codigo, matematicas y tareas de conocimiento general propias de la serie Qwen3; no hay resultados de benchmarks publicados en la informacion disponible para confirmarlos numericamente.
- Uso con plantilla Jinja: el comando de arranque pasa `--jinja`, necesario para aplicar la plantilla de chat del modelo.
- Compatibilidad con endpoints: la ficha del Hub incluye el tag `endpoints_compatible`.
- Despliegue en llama.cpp sobre CUDA, Metal y CPU.
- Capacidades de tool calling, agentes, vision, audio, thinking mode o multilingues: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU dedicada: con IQ4_XS (2,27 GB) o Q4_K_M (2,50 GB) el modelo cabe en memoria RAM y se sirve con `llama-server` en CPU, manteniendo un 91-93% de acuerdo top-1 con el original.
- Generacion de codigo integrada en el editor o en el terminal: Q4_K_M a 2,50 GB con 32K de contexto permite autocompletar y explicar ficheros completos en un portatil con GPU de 8 a 12 GB, sin depender de API externa.
- Servicio de chat de largo contexto en una GPU de 12 GB: Q8_0 (4,28 GB) es la configuracion documentada por el autor para 32K de contexto; adecuada para resumir documentos largos o mantener conversaciones con historico extenso sin re-cuantizar el modelo.
- Despliegue en contenedores o dispositivos con 1,5-2 GB de presupuesto de memoria: IQ3_XXS (1,67 GB) mantiene un 80,7% de acuerdo top-1 en WikiText-2, muy por encima de Q2_K del mismo tamano (76,9%), lo que lo hace preferible para entornos muy restringidos.
- Evaluacion y benchmarking reproducible: las tablas de divergencia KL y top-1 permiten usar este repositorio como referencia para calibrar el impacto de la cuantizacion en un modelo Qwen3 de 4B antes de decidir la precision de despliegue.
- Investigacion sobre cuantizacion: al cubrir desde Q8_0 hasta IQ1_S en un mismo autor y protocolo de evaluacion, sirve para estudiar el punto de colapso de fidelidad (por debajo de IQ2_XXS el acuerdo top-1 cae al 49-58% y en IQ1_S al 17-35% en held-out).
- Prototipado de agentes locales en llama.cpp: el flag `--jinja` y la ventana de 32K encajan con flujos de varias llamadas encadenadas, aunque la calidad de tool calling del modelo base no esta verificada en la informacion disponible.

## Benchmarks y rendimiento

La model card publica exclusivamente metricas de fidelidad de cuantizacion frente al GGUF en BF16 de Qwen/Qwen3-4B-Instruct-2507 (llama.cpp `cd959ba`, WikiText-2 40 fragmentos, chat 20, held-out 20 fragmentos de 512 tokens). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98% | 0,001029 | 98,41% | 0,001171 | 98,33% |
| Q6_K | 3,31 GB | 0,003562 | 96,83% | 0,003293 | 97,08% | 0,004247 | 96,92% |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78% | 0,007662 | 96,33% | 0,008508 | 96,00% |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22% | 0,025308 | 93,20% | 0,028534 | 92,49% |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78% | 0,029378 | 92,65% | 0,033345 | 91,88% |
| IQ4_NL | 2,38 GB | 0,034763 | 91,80% | 0,029846 | 92,20% | 0,037214 | 91,37% |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75% | 0,031469 | 92,41% | 0,038051 | 91,33% |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67% | 0,095613 | 87,41% | 0,122130 | 84,41% |
| IQ3_M | 1,96 GB | 0,108891 | 85,68% | 0,094616 | 86,92% | 0,111469 | 84,25% |
| IQ3_S | 1,90 GB | 0,114534 | 85,39% | 0,096059 | 86,65% | 0,118058 | 84,12% |
| IQ3_XXS | 1,67 GB | 0,223205 | 80,73% | 0,195760 | 81,92% | 0,255444 | 77,33% |
| Q2_K | 1,67 GB | 0,318030 | 76,89% | 0,299582 | 78,16% | 0,425826 | 70,82% |
| IQ2_M | 1,51 GB | 0,396547 | 73,55% | 0,345230 | 76,04% | 0,468907 | 69,08% |
| IQ2_S | 1,42 GB | 0,518591 | 70,08% | 0,470756 | 71,43% | 0,641448 | 63,78% |
| IQ2_XS | 1,35 GB | 0,603497 | 68,03% | 0,571938 | 69,00% | 0,774259 | 60,39% |
| IQ2_XXS | 1,25 GB | 0,996246 | 58,70% | 0,968939 | 58,57% | 1,320591 | 49,06% |
| IQ1_M | 1,13 GB | 1,567235 | 49,39% | 1,783026 | 44,78% | 2,250679 | 32,73% |
| IQ1_S | 1,06 GB | 2,632436 | 34,98% | 3,184695 | 27,84% | 3,972533 | 16,57% |

Recomendacion explicita del autor: usar IQ3_XXS (1,67 GB) en lugar de Q2_K (mismo tamano, fidelidad considerablemente superior). La card remite a BENCHMARKS.md para los ficheros completos y las comparativas con otros repositorios.

## Requisitos de hardware

- VRAM para inferencia (estimacion a partir del tamano de fichero, mas overhead de contexto KV): IQ4_XS/Q4_K_M alrededor de 2,5-3,5 GB con contexto moderado; Q8_0 aproximadamente 4,5-5 GB de pesos.
- Dato aportado por el autor: Q8_0 cabe en una GPU de 12 GB con 32K de contexto. El contexto KV consume buena parte de ese margen.
- GPU de consumo: cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; GPU de 8-12 GB (RTX 3070/4060 Ti/4070/4080, segun contexto) soportan cuantizaciones mayores. No se documentan pruebas concretas por modelo de GPU en la informacion disponible.
- GPU de datacenter (A100, H100) y GPUs de 24 GB: sobredimensionadas para un modelo de 4B; utiles solo para servir muchas peticiones concurrentes o contextos largos.
- CPU: todas las cuantizaciones, e incluso el fichero de 4,28 GB, son viables en CPU con llama.cpp; las variantes de 1,5-2,5 GB son las mas practicas en portatiles.
- Opciones de despliegue: llama.cpp (binario `llama-server` con `--jinja -ngl 99 -c 32768`), llama-cpp-python como libreria, y cualquier frontend que consuma GGUF. vLLM, TGI u Ollama no se mencionan en la informacion disponible para este repositorio concreto.
- Version minima del runtime: llama.cpp `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF | 4,02 B denso | GGUF (18 cuantizaciones) | 32K en el arranque documentado | Apache 2.0 | Cuantizacion con imatrix y Q8_0 reconstruido con block OBS/GPTQ; metricas KL publicadas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B denso | safetensors (BF16) | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base original; referencia de las metricas de fidelidad |
| GGUF en BF16 de Qwen/Qwen3-4B-Instruct-2507 | 4,02 B denso | GGUF BF16 | no disponible | Apache 2.0 | Usado como patron de comparacion en la tabla de accuracy |
| Otras cuantizaciones GGUF del mismo modelo base (rivales) | 4,02 B | GGUF | no disponible | Apache 2.0 | Mencionadas en BENCHMARKS.md, sin datos en la informacion proporcionada |

No se dispone de resultados de benchmarks estandar que permitan comparar la calidad absoluta frente a otros modelos de 4B (por ejemplo, Llama 3.2 3B o Gemma 3 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4 bits degradan de forma severa la fidelidad: IQ3_XXS baja al 77,3% de acuerdo top-1 en held-out y Q2_K al 70,8%, con divergencias KL 100-400 veces mayores que Q8_0. No son recomendables para tareas sensibles a la precision.
- Las cuantizaciones de 2 y 1 bit (IQ2_S y menores, IQ1_M, IQ1_S) no son utilizables en produccion: el acuerdo top-1 cae por debajo del 64% en held-out y en IQ1_S llega al 16,57%.
- La model card no declara sesgos conocidos ni evaluaciones de seguridad; el modelo base Qwen3 puede heredar sesgos de su dataset de entrenamiento, pero no hay documentacion al respecto en la informacion disponible.
- No hay resultados de benchmarks publicados en este repositorio (solo metricas de fidelidad de cuantizacion), por lo que no se puede verificar el rendimiento en razonamiento, codigo o matematicas a partir de esta fuente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una advertencia generica aplicable a modelos de 4B.
- Los idiomas soportados no se documentan; el uso en castellano no esta verificado en esta model card.
- Requiere una build de llama.cpp relativamente reciente (`caea914e9d05153aa32b96a846dca543e7cb16be` o superior) y el flag `--jinja`; con versiones anteriores o sin el flag, la plantilla de chat puede no aplicarse correctamente.
- Licencia Apache 2.0: permite uso comercial, reproduccion y derivados, pero hay que respetar `LICENSE` y `NOTICE` del repositorio.
- El repositorio pesa 37,0 GB porque incluye los 18 ficheros; descargar solo la cuantizacion necesaria (`-hf ...:Q4_K_M`) evita consumir todo ese espacio.
- Las cifras de descargas (29.456) y likes (0) indican un uso moderado, pero no hay evaluaciones independientes de calidad de generacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ de Xylolabs (activos y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
