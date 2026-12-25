# superbolt-labs/Qwen3.8-27B-GGUF

## Resumen

SuperBolt Qwen3.8-27B GGUF es una coleccion de cuantizaciones GGUF no uniformes del modelo denso Qwen/Qwen3.8-27B (27.320.697.856 parametros, 64 capas), producida por superbolt-labs mediante perfilado de sensibilidad Model X-Ray y calibracion on-policy. A diferencia de una cuantizacion uniforme, cada tensor recibe una precision asignada segun su sensibilidad estructural y su importancia medida con una matriz de importancia de 120 fragmentos ejecutada en GPU.

El problema que resuelve es el de conservar la fidelidad numerica del modelo base en tamanos de archivo mucho menores: los tensores criticos (`token_embd`, bloques de alta sensibilidad y bloques especulativos MTP/NextN) se mantienen en BF16 o en un nivel superior de precision, mientras que las proyecciones masivas de feed-forward se comprimen. El repositorio publica 10 variantes GGUF verificadas (4 Platinum, 2 Gold) con KLD medido frente a logits BF16 en cinco dominios (codigo, chat, contexto largo, matematicas y tool use), ademas de una rama complementaria ExLlamaV3 (`EXL3-SC`).

Es relevante ahora porque permite ejecutar un modelo de 27.000 millones de parametros en equipos de consumo (16 GB de VRAM) y en servidores de inferencia con llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM y SGLang, con tamanos que van de 11,18 GiB (`SB-IQ1_M`) a 28,16 GiB (`SB-Q8_0`). La documentacion del autor es inusualmente detallada en verificacion: cada nivel declara KLD medio, KLD por dominio y acuerdo Top-1 frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas (bloques especulativos MTP/NextN en el indice 64) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la tabla de hardware menciona configuraciones de KV cache de hasta 128K tokens) |
| Tipos de cuantizacion | GGUF: SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS, SB-IQ1_M; rama ExLlamaV3 EXL3-SC: 4.00, 3.50, 3.00 y 2.50 bpw_sc |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y derivados); EXL3-SC para ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas. Sobre esa arquitectura, superbolt-labs aplica un proceso de cuantizacion en tres etapas: primero un perfilado Model X-Ray que escanea 665 tensores de pesos 2D, identifica 32 tensores outlier de alta curtosis y promueve un nivel de precision a los bloques sensibles `[0, 1, 3, 21, 50, 51, 54, 58, 59, 63]`, ademas de bloquear los bloques especulativos MTP/NextN `[64]` en `Q4_K` o superior y mantener `token_embd` en BF16; despues una calibracion on-policy que combina rollouts autenticos del modelo con un corpus multidominio disjunto (SHA-256) para construir una matriz de importancia de 120 fragmentos en GPU sin deriva de calibracion; y por ultimo una verificacion de divergencia KL en cinco dominios (`coding`, `chat`, `long_context`, `math`, `tool_use`), ocho fragmentos por dominio, contra logits BF16 de referencia.

No se han detallado en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, si hubo RLHF o DPO). La innovacion tecnica diferencial de este repositorio no es de entrenamiento, sino de cuantizacion: asignacion dinamica de precision por tensor guiada por sensibilidad estructural, calibracion sobre las propias salidas del modelo y metrica de fidelidad KLD publicada por variante.

## Capacidades

- Generacion de texto conversacional, etiquetada en el Hub con el tag `conversational`.
- Generacion de codigo, con KLD especifico medido en el dominio `coding` para cada variante.
- Razonamiento matematico, con KLD medido en el dominio `math`.
- Tool calling y function calling, con KLD medido en el dominio `tool_use`.
- Uso en agentes de contexto largo, con KLD medido en el dominio `long_context` y configuraciones de KV cache documentadas hasta 128K tokens.
- Ejecucion en multiples motores: llama.cpp, ik_llama.cpp, Basalt, Ollama, LM Studio, vLLM y SGLang; compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades de thinking: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la variante `SB-Q4_K_XL` (18,95 GiB, KLD medio 0,02326, Top-1 96,98 %) mantiene baja degradacion en el dominio `chat` (KLD 0,0205), lo que permite desplegar conversaciones multi-turno en servidores con 24 GB de VRAM sin salir de llama.cpp.
- Generacion de codigo en produccion: con `SB-Q5_K_XL` (20,82 GiB, KLD `coding` 0,0082, Top-1 97,98 %) la perdida frente a BF16 en codigo es una de las mas bajas de la tabla, adecuada para autocompletado y revision en pipelines de CI/CD.
- Agentes multi-paso con tool calling: la tabla de hardware documenta configuraciones de KV cache para agentes de 128K tokens; `SB-Q4_K_XL` con KV cache Q8_0 permite ventanas amplias manteniendo KLD `tool_use` de 0,0063.
- Razonamiento matematico asistido: el KLD `math` de `SB-Q8_0` es 0,0144 y el de `SB-Q6_K_XL` 0,0214, por lo que las variantes Platinum de mayor tamano son las apropiadas para tutores o validadores matematicos donde un error aritmetico es costoso.
- Procesamiento de documentos largos en local: en un equipo de 16 GB de VRAM con KV cache Q4_0, `SB-Q2_K_XL` alcanza 63K tokens de cache y 13,39 GiB de pesos, suficiente para resumen y extraccion sobre contratos o informes.
- Despliegue en servidor con vLLM o SGLang: al declarar el repositorio compatibilidad con endpoints, las variantes `SB-Q6_K_XL` (24,87 GiB) y `SB-Q8_0` (28,16 GiB) encajan en GPUs de 40-48 GB y ofrecen la fidelidad mas alta (Top-1 de 98,64 % y 99,03 % respectivamente).
- Investigacion de cuantizacion: la matriz KLD por dominio y la rama `EXL3-SC` (con PPL BF16 1,6867 que pasa a 1,698 en 4.00bpw_sc) sirven como referencia reproducible para estudios de compresion en modelos de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. Lo que si publica el autor es una matriz de fidelidad numerica frente a logits BF16:

| Variante | Tamano | KLD coding | KLD chat | KLD long ctx | KLD math | KLD tool | KLD medio | Top-1 | Nivel |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `SB-Q8_0` | 28,16 GiB | 0,0068 | 0,0009 | 0,0006 | 0,0144 | 0,0022 | 0,00496 | 99,03 % | Platinum |
| `SB-Q6_K_XL` | 24,87 GiB | 0,0074 | 0,0016 | 0,0011 | 0,0214 | 0,0014 | 0,00657 | 98,64 % | Platinum |
| `SB-Q5_K_XL` | 20,82 GiB | 0,0082 | 0,0036 | 0,0031 | 0,0426 | 0,0054 | 0,01257 | 97,98 % | Platinum |
| `SB-Q4_K_XL` | 18,95 GiB | 0,0263 | 0,0205 | 0,0089 | 0,0543 | 0,0063 | 0,02326 | 96,98 % | Platinum |
| `SB-IQ4_XS` | 17,73 GiB | 0,0325 | 0,0380 | 0,0131 | 0,0676 | 0,0158 | 0,03339 | 96,28 % | Gold |
| `SB-Q3_K_XL` | 16,11 GiB | 0,0614 | 0,0363 | 0,0316 | 0,0947 | 0,0251 | 0,04982 | 94,53 % | Gold |
| `SB-IQ3_XXS` | 14,84 GiB | 0,1082 | 0,0710 | 0,0601 | 0,1286 | 0,0374 | 0,08105 | 93,45 % | Silver |
| `SB-Q2_K_XL` | 13,39 GiB | 0,1411 | 0,1176 | 0,1051 | 0,2177 | 0,0621 | 0,12871 | 90,66 % | Extreme |
| `SB-IQ2_XXS` | 11,76 GiB | 0,2702 | 0,2494 | 0,2277 | 0,2959 | 0,1199 | 0,23263 | 86,36 % | Extreme |
| `SB-IQ1_M` | 11,18 GiB | 0,4120 | 0,3740 | 0,3590 | 0,4612 | 0,2017 | 0,36159 | 82,72 % | Extreme |

Rama ExLlamaV3 (`EXL3-SC`), medida con `exllamav3/eval/qbench.py` (`noise_floor: true`) frente a BF16 con PPL 1,6867 y ruido de referencia de 0,000086 nats:

| Rama | Huella de pesos | KLD medio (nats) | KLD mediana | KLD P90 | PPL (BF16 a quant) | Nivel |
|---|---:|---:|---:|---:|---:|---|
| `4.00bpw_sc` | 12,27 GiB | 0,00596 | 0,00167 | 0,01549 | 1,687 a 1,698 | Platinum |
| `3.50bpw_sc` | 10,86 GiB | 0,01079 | 0,00306 | 0,02816 | 1,687 a 1,705 | Gold |
| `3.00bpw_sc` | 9,44 GiB | 0,02118 | 0,00608 | 0,05528 | 1,687 a 1,726 | Gold |
| `2.50bpw_sc` | 8,02 GiB | 0,04561 | 0,01326 | 0,11871 | 1,687 a 1,773 | Gold |

## Requisitos de hardware

- VRAM para pesos: de 11,18 GiB (`SB-IQ1_M`) a 28,16 GiB (`SB-Q8_0`). La variante por defecto `SB-Q4_K_XL` ocupa 18,95 GiB y `SB-IQ4_XS` 17,73 GiB.
- GPU de servidor recomendadas: A100, H100 o GPUs de 40-48 GB para `SB-Q6_K_XL` y `SB-Q8_0`; GPUs de 24 GB (RTX 4090, L4, A10G) para `SB-Q4_K_XL` con margen ajustado para KV cache.
- GPUs de consumo: en 16 GB de VRAM (RTX 4080, RTX 5080, Mac de 16 GB) la guia del autor indica `SB-Q2_K_XL` (13,39 GiB) para chat interactivo de 32K, con 17K tokens de KV cache en BF16, 33K en Q8_0 y 63K en Q4_0; ningun build entra completo en 16 GB con 128K de cache.
- Motores de despliegue: llama.cpp, ik_llama.cpp, Basalt, Ollama, LM Studio, vLLM y SGLang; la rama `EXL3-SC` requiere ExLlamaV3.
- Latencia y throughput: no disponibles en la informacion proporcionada. La tabla de hardware del autor solo detalla ajuste de memoria y maximos de KV cache por build.
- El repositorio completo ocupa 191,9 GB por incluir todas las variantes; conviene descargar unicamente la rama necesaria.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. La comparativa interna entre builds del mismo repositorio se resume asi:

| Criterio | `SB-Q8_0` | `SB-Q4_K_XL` | `SB-Q2_K_XL` | Rama `EXL3-SC` 4.00bpw_sc |
|---|---|---|---|---|
| Tamano | 28,16 GiB | 18,95 GiB | 13,39 GiB | 12,27 GiB |
| KLD medio | 0,00496 | 0,02326 | 0,12871 | 0,00596 nats |
| Top-1 | 99,03 % | 96,98 % | 90,66 % | No disponible |
| Nivel | Platinum | Platinum | Extreme | Platinum |
| Motor | llama.cpp y derivados | llama.cpp y derivados | llama.cpp y derivados | ExLlamaV3 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre evaluaciones de seguridad en la informacion proporcionada.
- Alucinacion: las variantes de nivel Extreme (`SB-Q2_K_XL`, `SB-IQ2_XXS`, `SB-IQ1_M`) presentan KLD medio de 0,12871, 0,23263 y 0,36159 y acuerdo Top-1 de 90,66 %, 86,36 % y 82,72 %, por lo que la probabilidad de degradacion de respuestas es alta; no son recomendables para tareas sensibles a exactitud.
- Dominio matematico: el KLD `math` es el mas alto de los cinco dominios en todas las variantes (0,0144 en `SB-Q8_0` frente a 0,0006 en contexto largo), lo que sugiere mayor fragilidad numerica ya en las cuantizaciones de mayor calidad.
- Idiomas: la lista de idiomas soportados no esta disponible en la ficha del Hub; la cuantizacion puede degradar el multilingue de forma desigual al no estar calibrada por idioma (la calibracion cubre cinco dominios de tarea, no de lengua).
- Licencia: Apache 2.0 permite uso comercial, pero cada usuario debe verificar tambien los terminos del modelo base Qwen/Qwen3.8-27B.
- Repositorio de gran tamano: 191,9 GB en total; descargar solo el archivo GGUF o la rama EXL3 necesaria.
- La rama `EXL3-SC` solo es utilizable desde ExLlamaV3, no desde llama.cpp ni Ollama.
- En 16 GB de VRAM ninguna variante admite 128K tokens de contexto simultaneos con KV cache BF16; el maximo documentado es de 63K tokens con KV cache Q4_0 en `SB-Q2_K_XL`.
- Los datos de KLD y Top-1 son mediciones declaradas por el autor; no se han publicado evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Grafica de comparativa de rendimiento (base frente a SuperBolt GGUF): https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/plots/Qwen3.8-27B-benchmarks_bars.png
- Perfil de sensibilidad por capa (Model X-Ray): https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/plots/Qwen3.8-27B-xray_fingerprint.png
- Banner del repositorio: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/banner.png
- Texto completo de la model card: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/raw/main/README.md
- Articulos, papers o demos adicionales: no disponibles en la informacion proporcionada.
