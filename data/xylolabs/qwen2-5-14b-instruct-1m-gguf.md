# Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF

## Resumen
Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen2.5-14B-Instruct-1M, desarrollada por Xylolabs Inc. y publicada bajo licencia Apache 2.0. El modelo base es un transformer denso de Qwen con 14.770.033.664 parametros y una ventana de contexto extendida de 1M de tokens, orientado a generacion de texto conversacional y tareas de instrucciones.

El repositorio resuelve el problema de desplegar un modelo de 14B con contexto muy largo en hardware de consumo y servidores modestos mediante cuantizaciones que van desde IQ1_S (3,608 GB) hasta Q8_0 (15,702 GB), todas generadas con llama.cpp. Es relevante ahora porque incluye datos empiricos de divergencia KL frente a la referencia BF16/F16 en WikiText-2, lo que permite elegir el compromiso optimo entre tamano y fidelidad sin pruebas ciegas.

La model card indica una guia de hardware para 16 GB de RAM/VRAM con IQ4_NL y 24 GB o mas con Q8_0, ambas a 32K de contexto. El repo ocupa 132,1 GB en total y acumula 23.756 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Qwen2.5-14B-Instruct-1M |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplicable (modelo denso) |
| Longitud de contexto | 1M de tokens en el modelo base; guia de hardware a 32K segun la model card |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card de esta ficha corresponde unicamente a una conversor de cuantizacion: no contiene informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: las variantes GGUF estan calibradas con **imatrix** (importance matrix) para preservar los canales mas sensibles durante la cuantizacion en baja precision. El autor reporta metricas de fidelidad frente a BF16/F16 medidas con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks) y un conjunto held-out de 40 chunks.

Los datos de divergencia KL muestran que las cuantizaciones de 8 bits mantienen un comportamiento casi identico al original: Q8_0 obtiene KL 0.0016 en WikiText y 0.0009 en held-out, con agreement top-1 de 98,14% y 98,77% respectivamente. Q4_K_M, la opcion habitual de consumo, registra KL 0.0399 y 0.0156 con agreement 92,10% y 94,27%.

## Capacidades
- Generacion de texto y seguimiento de instrucciones conversacional (tag `conversational`).
- Capacidad de contexto extendida heredada del modelo base de 1M de tokens.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Ejecutable con llama.cpp y la familia de herramientas compatibles (llama-cli, llama-server).
- Cuantizaciones desde IQ1_S hasta Q8_0 para ajustar tamano frente a precision.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso
- **Despliegue en estacion de trabajo con 16 GB de VRAM**: usar IQ4_NL (8,5 GB) con 32K de contexto segun la guia del autor, dejando margen para el KV cache y 1 GB de buffers. Adecuado cuando no se dispone de GPU de 24 GB o superior.
- **Inferencia autoalojada con llama.cpp en servidor**: integrar `llama-server` con Q8_0 (15,7 GB) en un nodo con 24 GB o mas, obteniendo un top-1 de 98,14% en WikiText, muy cercano al modelo original.
- **Procesamiento de documentos largos**: aprovechar la ventana de 1M tokens del modelo base pararesumir o razonar sobre libros, informes o repositorios extensos, reduciendo el troceado de documentos.
- **Prototipado rapido de aplicaciones conversacionales**: levantar un endpoint compatible usando el comando `llama-cli -hf Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF:Q4_K_M` y validar calidad antes de migrar a un despliegue de mas escala.
- **Pipelines de investigacion reproducibles**: elegir la cuantizacion con la curva KL/agreement publicada (`accuracy-by-size.csv`) para fijar el compromiso optimo entre memoria y calidad de forma medible.
- **Despliegue en portatiles o equipos con 8 GB de VRAM**: optar por IQ3_M (6,9 GB) o IQ2_M (5,3 GB) aceptando un agreement top-1 de 85,58% o 76,80% en WikiText, util para tareas menos sensibles a la precision.
- **Evaluacion comparativa de cuantizaciones**: usar las tablas KL y top-1 como referencia para decidir que archivo usar en cada entorno concreto.

## Benchmarks y rendimiento
La informacion disponible solo incluye metricas de fidelidad de cuantizacion (divergencia KL y agreement top-1 frente a BF16/F16), medidas con `-ngl 99 -c 512`, WikiText-2 (80 chunks) y held-out (40 chunks):

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15,702 GB | 0.0016 | 98,14% | 0.0009 | 98,77% |
| Q6_K | 12,125 GB | 0.0055 | 96,55% | 0.0025 | 97,35% |
| Q5_K_M | 10,509 GB | 0.0144 | 95,09% | 0.0062 | 96,40% |
| Q4_K_M | 8,988 GB | 0.0399 | 92,10% | 0.0156 | 94,27% |
| Q4_K_S | 8,573 GB | 0.0480 | 91,59% | 0.0191 | 93,75% |
| IQ4_NL | 8,549 GB | 0.0497 | 91,27% | 0.0196 | 93,50% |
| IQ4_XS | 8,120 GB | 0.0503 | 91,30% | 0.0199 | 93,46% |
| Q3_K_M | 7,339 GB | 0.1123 | 87,08% | 0.0498 | 90,09% |
| IQ3_M | 6,914 GB | 0.1433 | 85,58% | 0.0618 | 89,13% |
| IQ3_S | 6,693 GB | 0.1416 | 85,66% | 0.0624 | 88,88% |
| IQ3_XXS | 5,947 GB | 0.2137 | 81,83% | 0.1068 | 86,02% |
| Q2_K | 5,770 GB | 0.3110 | 77,70% | 0.1738 | 82,22% |
| IQ2_M | 5,356 GB | 0.3332 | 76,80% | 0.1884 | 81,65% |
| IQ2_S | 5,004 GB | 0.4238 | 74,03% | 0.2574 | 78,58% |
| IQ2_XS | 4,704 GB | 0.4603 | 72,38% | 0.2999 | 76,97% |
| IQ2_XXS | 4,313 GB | 0.5953 | 68,28% | 0.4769 | 70,22% |
| IQ1_M | 3,872 GB | 1.0563 | 58,82% | 0.9078 | 60,38% |
| IQ1_S | 3,608 GB | 1.5480 | 51,49% | 1.3157 | 52,40% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- La model card recomienda:
  - 16 GB de memoria: archivo IQ4_NL (8,5 GB) con 32K de contexto.
  - 24 GB o mas: archivo Q8_0 (15,7 GB) con 32K de contexto.
- Cada archivo recomendado es el que menor KL medio obtiene cabeindo con su KV cache y 1 GB de buffers.
- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el KV cache y los buffers. Para Q8_0 el peso ronda los 15,7 GB; para Q4_K_M, 9,0 GB aproximadamente.
- GPU recomendadas: no disponibles en la model card; dada la guia de memoria, encajan GPUs de 16 GB (por ejemplo, RTX 4060 Ti 16 GB o A4000) con IQ4_NL y tarjetas de 24 GB o mas (RTX 4090, RTX 3090, L4, A10G) con Q8_0.
- Cabe en GPU de consumo: si, segun la guia de 16 GB (IQ4_NL) y 24 GB (Q8_0).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier frontline compatible con ficheros GGUF. No se documentan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF | 14,77B | 1M (base); 32K en guia de hardware | GGUF cuantizado | Apache 2.0 | Cuantizaciones imatrix IQ1_S a Q8_0 con KL y top-1 publicados |
| Qwen/Qwen2.5-14B-Instruct-1M (modelo base) | 14,77B | 1M | Safetensors (BF16/F16) | Apache 2.0 | Referencia de precision; mayor uso de memoria |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct-1M | 14,77B | 1M (base) | GGUF | Apache 2.0 | No se dispone de datos comparativos especificos en la informacion disponible |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento extremo a extremo con alternativas.

## Limitaciones y advertencias
- Al ser una cuantizacion, introduce perdida de fidelidad medible: por debajo de Q4_K_M, la divergencia KL y el agreement top-1 se degradan rapidamente (por ejemplo, IQ1_S cae a 51,49% top-1 en WikiText).
- Las cuantizaciones IQ1_* e IQ2_* (por debajo de ~5 GB) presentan KL elevada y no son recomendables para tareas sensibles a la precision.
- No se documentan idiomas soportados en la model card, por lo que el rendimiento multilingue no esta verificado para este paquete.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede incrementarlo en niveles bajos.
- No se documentan resultados de benchmarks de tarea ni evaluaciones de seguridad, sesgos o toxicidad.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir tambien las condiciones del modelo base Qwen/Qwen2.5-14B-Instruct-1M.
- El contexto efectivo en la guia de hardware esta acotado a 32K; usar el 1M del modelo base exige mucha mas memoria.
- El repositorio ocupa 132,1 GB en total, por lo que descargar el paquete completo requiere almacenamiento significativo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (activos): https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Comparativas de cuantizaciones (referenciadas en la model card): BENCHMARKS.md y accuracy-by-size.csv (rutas relativas del repositorio, sin URL absoluta disponible)
