# superbolt-labs/Qwen3.8-27B-GGUF

## Resumen

SuperBolt Qwen3.8-27B-GGUF es un repositorio de cuantizaciones GGUF no uniformes del modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros y 64 capas. Lo publica superbolt-labs bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM, SGLang y el runtime Basalt.

La propuesta diferencial frente a una cuantizacion GGUF convencional es la asignacion de precision por tensor: en lugar de comprimir todos los tensores con el mismo esquema, cada build reparte bits segun un perfilado de sensibilidad estatico y con hooks de forward (Model X-Ray, 665 tensores 2D escaneados y 32 outliers identificados) combinado con una matriz de importancia autocalibrada on-policy de 120 chunks en GPU. Los tensores criticos se elevan de nivel (embeddings `token_embd` en BF16, bloques de alta sensibilidad promovidos un nivel, bloques MTP especulativos bloqueados en Q4_K o superior) mientras se comprimen las proyecciones feed-forward y de expertos de mayor volumen.

El resultado es una matriz de 10 variantes GGUF verificadas por divergencia KL en cinco dominios (coding, chat, long_context, math, tool_use), con tiers Platinum, Gold, Silver y Extreme, mas una rama complementaria en ExLlamaV3 (EXL3-SC) de 4 niveles de bits por peso. El repo se publico el 17 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes, con un tamano de repositorio de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas (modelo base Qwen3.8-27B) |
| Parametros totales | 27.000 millones (27B, modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la matriz de hardware menciona escenarios de 32K y 128K tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M; ExLlamaV3 EXL3-SC: 4.00bpw, 3.50bpw, 3.00bpw, 2.50bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y EXL3-SC (ExLlamaV3) |
| Tamano de variantes GGUF | De 11,18 GiB (SB-IQ1_M) a 28,16 GiB (SB-Q8_0) |
| Tamano de variantes EXL3-SC | De 8,02 GiB (2.50bpw_sc) a 12,27 GiB (4.00bpw_sc) |
| Calibracion | Matriz de importancia en GPU de 120 chunks, autocalibracion on-policy |
| Verificacion | Divergencia KL forward y acuerdo Top-1 frente a logits BF16 de referencia |

## Arquitectura y entrenamiento

El modelo cuantizado deriva de Qwen/Qwen3.8-27B, un transformer denso de 64 capas. El repositorio no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Qwen y no estan disponibles en la informacion proporcionada.

La innovacion tecnica del repositorio es el pipeline de cuantizacion, estructurado en tres etapas. La primera, Model X-Ray, escanea 665 tensores de peso 2D, marca 32 tensores outlier y promueve un nivel de precision los bloques de alta sensibilidad [0, 1, 3, 21, 50, 51, 54, 58, 59, 63], ademas de proteger los bloques MTP/NextN especulativos [64] con un minimo de Q4_K. La segunda, autocalibracion on-policy, combina rollouts autenticos del modelo con un corpus multidominio disjunto por SHA-256 para calcular una matriz de importancia de 120 chunks en GPU sin deriva de calibracion. La tercera, verificacion KLD en cinco dominios, mide la divergencia KL forward y el acuerdo Top-1 frente a los logits BF16 nativos sobre 8 chunks por dominio en coding, chat, long_context, math y tool_use. Los anclajes de precision mantienen `token_embd` en BF16 y elevan dinamicamente las proyecciones sensibles de atencion y estado.

## Capacidades

- Generacion de texto en el pipeline text-generation, heredada del modelo base Qwen3.8-27B.
- Razonamiento, codigo, matematicas y uso de herramientas: la verificacion KLD cubre explicitamente los dominios coding, chat, long_context, math y tool_use, lo que indica que el modelo base esta orientado a esas tareas.
- Soporte de tool calling / function calling: el dominio tool_use forma parte del conjunto de evaluacion de la cuantizacion.
- Contexto largo: la matriz de hardware contempla escenarios de 32K y 128K tokens, con calculo de KV cache maxima por variante.
- Capacidades de agentes: la tabla de idoneidad de hardware incluye una columna especifica de "128K Agents" con el numero de agentes simultaneos que caben en memoria.
- Decodificacion especulativa: los bloques MTP/NextN [64] estan protegidos con precision minima Q4_K, lo que preserva el mecanismo de prediccion multi-token del modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: la variante SB-Q5_K_XL (20,82 GiB) ofrece 41K tokens de KV cache en Q8_0 y 78K en Q4_0 sobre una GPU de 24 GB, suficiente para conversaciones multi-turno con historial extenso y KLD de chat de 0,0036.
- Generacion de codigo en produccion: SB-Q4_K_XL (18,95 GiB, tier Platinum, Top-1 96,98%) mantiene un KLD de coding de 0,0263 y puede integrarse en pipelines de CI/CD con llama.cpp o vLLM, con soporte de tool calling verificado en el dominio tool_use.
- Agentes autonomos de largo horizonte: SB-IQ2_XXS (11,76 GiB) es la unica variante de 16 GB VRAM que permite un agente con 128K tokens de contexto usando KV cache Q4_0 (155K tokens maximos), a costa de un KLD medio de 0,23263 y Top-1 de 86,36%.
- Razonamiento matematico asistido: las variantes Platinum (Q8_0 a Q4_K_XL) mantienen KLD de math entre 0,0144 y 0,0543, adecuadas para resolucion de problemas paso a paso donde la precision aritmetica es critica.
- Despliegue en estaciones de trabajo con 24 GB: SB-Q5_K_XL y SB-Q4_K_XL caben en RTX 3090/4090 con 22K a 78K tokens de contexto segun la cuantizacion del KV cache, cubriendo chat interactivo y analisis de documentos largos.
- Servicio de inferencia en servidor con vLLM o SGLang: SB-Q8_0 (28,16 GiB, KLD medio 0,00496, Top-1 99,03%) es la variante mas fiel al BF16 y esta pensada para GPUs de 40 GB o superiores en despliegues de alta concurrencia.
- Evaluacion comparativa de cuantizaciones: la matriz KLD por dominio y la rama EXL3-SC permiten a investigadores medir el impacto de la compresion en tareas concretas antes de elegir un build para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio unicamente proporciona metricas de fidelidad de cuantizacion (divergencia KL y acuerdo Top-1 frente a BF16), que se recogen a continuacion.

| Variante | Tamano | Coding KLD | Chat KLD | Long Ctx KLD | Math KLD | Tool KLD | Mean KLD | Top-1 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 28,16 GiB | 0,0068 | 0,0009 | 0,0006 | 0,0144 | 0,0022 | 0,00496 | 99,03% | Platinum |
| SB-Q6_K_XL | 24,87 GiB | 0,0074 | 0,0016 | 0,0011 | 0,0214 | 0,0014 | 0,00657 | 98,64% | Platinum |
| SB-Q5_K_XL | 20,82 GiB | 0,0082 | 0,0036 | 0,0031 | 0,0426 | 0,0054 | 0,01257 | 97,98% | Platinum |
| SB-Q4_K_XL (por defecto) | 18,95 GiB | 0,0263 | 0,0205 | 0,0089 | 0,0543 | 0,0063 | 0,02326 | 96,98% | Platinum |
| SB-IQ4_XS | 17,73 GiB | 0,0325 | 0,0380 | 0,0131 | 0,0676 | 0,0158 | 0,03339 | 96,28% | Gold |
| SB-Q3_K_XL | 16,11 GiB | 0,0614 | 0,0363 | 0,0316 | 0,0947 | 0,0251 | 0,04982 | 94,53% | Gold |
| SB-IQ3_XXS | 14,84 GiB | 0,1082 | 0,0710 | 0,0601 | 0,1286 | 0,0374 | 0,08105 | 93,45% | Silver |
| SB-Q2_K_XL | 13,39 GiB | 0,1411 | 0,1176 | 0,1051 | 0,2177 | 0,0621 | 0,12871 | 90,66% | Extreme |
| SB-IQ2_XXS | 11,76 GiB | 0,2702 | 0,2494 | 0,2277 | 0,2959 | 0,1199 | 0,23263 | 86,36% | Extreme |
| SB-IQ1_M | 11,18 GiB | 0,4120 | 0,3740 | 0,3590 | 0,4612 | 0,2017 | 0,36159 | 82,72% | Extreme |

Rama EXLlamaV3 (EXL3-SC), medida con `exllamav3/eval/qbench.py` (`noise_floor: true`) frente a referencia BF16 con PPL 1,6867 y suelo de ruido BF16 de 0,000086 nats:

| Rama EXL3-SC | Peso | Mean KLD (nats) | Median KLD | P90 KLD | PPL (BF16 a cuantizado) | Tier |
|---|---:|---:|---:|---:|---:|---|
| 4.00bpw_sc | 12,27 GiB | 0,00596 | 0,00167 | 0,01549 | 1,687 a 1,698 | Platinum |
| 3.50bpw_sc | 10,86 GiB | 0,01079 | 0,00306 | 0,02816 | 1,687 a 1,705 | Gold |
| 3.00bpw_sc | 9,44 GiB | 0,02118 | 0,00608 | 0,05528 | 1,687 a 1,726 | Gold |
| 2.50bpw_sc | 8,02 GiB | 0,04561 | 0,01326 | 0,11871 | 1,687 a 1,773 | Gold |

## Requisitos de hardware

- VRAM estimada para inferencia: de 11,18 GiB (SB-IQ1_M) a 28,16 GiB (SB-Q8_0) en pesos GGUF; de 8,02 GiB a 12,27 GiB en las ramas EXL3-SC. A esto hay que sumar la KV cache, cuyo maximo depende del tipo de cache y del contexto.
- GPU de 16 GB VRAM (RTX 4080, RTX 5080, Mac de 16 GB): SB-Q2_K_XL (13,39 GiB) para chat interactivo de 32K, con KV cache BF16 de 17K tokens, Q8_0 de 33K y Q4_0 de 63K. Para agentes de 128K se recomienda SB-IQ2_XXS (11,76 GiB), con KV cache Q4_0 de hasta 155K tokens y capacidad para 1 agente.
- GPU de 24 GB VRAM (RTX 3090, RTX 4090): SB-Q5_K_XL (20,82 GiB, tier Platinum) para chat interactivo de 32K, con KV cache BF16 de 22K tokens, Q8_0 de 41K y Q4_0 de 78K.
- GPU de 40 GB o superiores (A100, H100): SB-Q8_0 (28,16 GiB) y SB-Q6_K_XL (24,87 GiB) para maxima fidelidad y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4080, RTX 5080, RTX 3090 y RTX 4090 con las variantes indicadas; en GPUs de 16 GB solo con cuantizaciones Q2_K_XL o IQ2_XXS.
- Opciones de despliegue: llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM, SGLang y Basalt (runtime nativo de las builds SuperBolt); ExLlamaV3 para las ramas EXL3-SC.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado datos de benchmarks del modelo base en la informacion disponible, por lo que la comparativa se limita a aspectos estructurales y de licencia.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperBolt Qwen3.8-27B-GGUF | 27B denso | No disponible (escenarios de 32K y 128K) | GGUF y EXL3-SC | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | No disponible | Pesos nativos (no especificado) | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF uniformes de Qwen3.8-27B | 27B denso | No disponible | GGUF | Apache 2.0 | No disponible en la informacion proporcionada |

La diferencia frente al modelo base y frente a cuantizaciones uniformes es la asignacion de precision por tensor guiada por sensibilidad y la verificacion KLD multidominio, no una mejora de capacidades del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; dependen del modelo base Qwen3.8-27B y de su dataset de entrenamiento, no documentado en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; las variantes de tier Extreme (Q2_K_XL, IQ2_XXS, IQ1_M) presentan Top-1 entre 82,72% y 90,66% y KLD medio de 0,12871 a 0,36159, lo que implica degradacion sustancial de la fidelidad respecto a BF16.
- Limitaciones de contexto: el contexto maximo depende del tipo de KV cache y de la VRAM disponible; en 16 GB VRAM con KV cache BF16 no se alcanzan los 128K tokens en ninguna variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B y de los datos de calibracion empleados.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y un tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repo es reciente; verificar la integridad de los archivos antes de desplegar. Las metricas de KLD se midieron con 8 chunks por dominio y no sustituyen a una evaluacion de tareas completa. Las variantes IQ1_M e IQ2_XXS no son recomendables para tareas de precision como matematicas o codigo.
- Los bloques MTP especulativos estan bloqueados en Q4_K o superior, pero no se documenta el impacto de la cuantizacion en la velocidad de decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
