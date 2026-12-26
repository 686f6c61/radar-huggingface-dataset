# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B), orientado a generacion de texto conversacional y con capacidad de instrucciones.

El modelo base fue desarrollado por Qwen (Alibaba) bajo la revision 2507 de la familia Qwen3 Instruct. Esta version cuantizada conserva la licencia Apache 2.0 del original y cubre un amplio abanico de niveles de cuantizacion, desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB), con metricas de divergencia KL y acuerdo top-1 publicadas frente al GGUF en BF16 de referencia.

Su relevancia practica radica en que permite ejecutar un modelo de 4B parametros en hardware de consumo con una degradacion medible y documentada segun el nivel de cuantizacion. El repositorio acumula 26.895 descargas y ocupa 37,0 GB en el Hub al incluir todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server del autor) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.022.468.096 parametros con aproximadamente 4B de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La contribucion especifica de Xylolabs es la cuantizacion a GGUF para llama.cpp. El autor indica que las cuantizaciones se construyeron con el metodo imatrix (tag `imatrix` en el Hub) y que la variante Q8_0 se reconstruyo el 2026-12-06 con "block OBS/GPTQ". Las metricas de fidelidad se evaluaron contra el GGUF en BF16 de Qwen/Qwen3-4B-Instruct-2507 usando llama.cpp commit cd959ba, sobre wiki 40 chunks, chat 20 chunks y 20 chunks held-out de 512 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Seguimiento de instrucciones (variante Instruct del modelo base).
- Compatibilidad con plantillas jinja en llama.cpp (`--jinja` en el ejemplo del autor).
- Ejecucion en CUDA, Metal y CPU mediante llama.cpp.
- Soporte de contextos de 32.768 tokens en la configuracion de ejemplo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre tool calling, function calling, modo agente o capacidades de vision/audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil: con Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) el modelo cabe en GPUs de consumo y puede servir como chatbot offline con 32.768 tokens de contexto.
- Generacion de texto en edge computing: la variante IQ3_XXS (1,67 GB) o IQ2_M (1,51 GB) permiten desplegar en dispositivos con poca memoria manteniendo una fidelidad razonable segun las metricas KL publicadas.
- Prototipado de pipelines de IA en CPU: llama.cpp en CPU permite integrar el modelo en entornos sin GPU usando el binario `llama-server` con la configuracion indicada por el autor.
- Servicio de inferencia en endpoints compatibles: el tag `endpoints_compatible` sugiere que puede servirse a traves de infraestructura de endpoints sin reescritura del modelo.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas para 18 niveles permiten a investigadores elegir el punto de equilibrio tamano/fidelidad para sus experimentos.
- Automatizacion de tareas de redaccion en aplicaciones de escritorio: al ser un modelo de 4B con licencia Apache 2.0, se puede incrustar en herramientas locales sin restricciones de uso comercial.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor frente al GGUF BF16 de Qwen/Qwen3-4B-Instruct-2507 (llama.cpp cd959ba; 40 chunks wiki, 20 chat, 20 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Wiki top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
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

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,2 GB (IQ1_S) y 4,3 GB (Q8_0) solo para los pesos; anadir margen para el contexto KV, que crece con los 32.768 tokens configurados.
- Recomendacion equilibrada segun las metricas del autor: Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) para calidad cercana al BF16 con huella reducida; IQ3_XXS (1,67 GB) como alternativa al Q2_K segun indica el propio autor.
- GPU: cabe holgadamente en cualquier GPU de consumo con 8 GB o mas (RTX 3060/4060/4070/4090). Para el nivel Q8_0 conviene disponer de al menos 8 GB. No se especifican GPUs de datacenter (A100, H100) porque el modelo no las necesita.
- Despliegue: llama.cpp (CUDA, Metal, CPU). El ejemplo del autor es `llama-server -hf Xylolabs/Qwen3-4B-Instruct-2507-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`. No se mencionan vLLM, TGI u Ollama en la informacion disponible, aunque al ser GGUF estandar llama.cpp, Ollama es compatible por formato.
- Version minima de llama.cpp recomendada por el autor: commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF | 4,02 B | 32.768 (ejemplo) | 18 niveles GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| no disponible | - | - | - | - | - |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables (por ejemplo, variantes GGUF de terceros del mismo base) para completar la tabla.

## Limitaciones y advertencias

- Las metricas de fidelidad publicadas son frente al GGUF BF16 del modelo base; no sustituyen benchmarks de tareas y no indican calidad absoluta en MMLU, codigo o matematicas.
- La degradacion es severa por debajo de IQ3_S: IQ2_XXS (1,25 GB) baja a 49-58% de acuerdo top-1 e IQ1_S (1,06 GB) cae al 16-35%. No se recomienda su uso en produccion.
- La longitud de contexto de 32.768 tokens aparece en el ejemplo de ejecucion del autor; no se especifica si es el maximo entrenado o una configuracion recomendada.
- No se dispone de informacion sobre idiomas soportados oficialmente, sesgos del modelo base ni riesgo de alucinacion especifico.
- La licencia Apache 2.0 permite uso comercial del artefacto; sin embargo, las cuantizaciones no aplican restricciones adicionales segun el autor.
- Requiere una version concreta de llama.cpp (commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior); versiones anteriores pueden no cargar los ficheros correctamente.
- El repositorio ocupa 37,0 GB en el Hub por contener todas las variantes; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- [Xylolabs/Qwen3-4B-Instruct-2507-GGUF en Hugging Face](https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF)
- [Modelo base Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-gguf/)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [XylolabsInc/tensix-bfp-gptq (activos graficos del autor)](https://github.com/XylolabsInc/tensix-bfp-gptq)
