# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Xylolabs/Qwen3.5-27B-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del modelo multimodal Qwen/Qwen3.5-27B, publicada por Xylolabs para su uso con llama.cpp. Con 27.320.697.856 parametros en el modelo base y un repo de 251,1 GB que agrupa 18 niveles de cuantizacion desde IQ1_S hasta Q8_0, resuelve el problema de desplegar un modelo de vision-lenguaje de 27B en hardware heterogeneo, desde GPUs de 12 GB hasta configuraciones de 48 GB o mas.

La relevancia actual reside en el incluir los pesos nativos MTP (multi-token prediction) en todos los niveles de cuantizacion y proyectores de vision en Q8_0 y BF16, algo poco comun en repos cuantizados de terceros. Ademas, la model card documenta metricas de divergencia KL frente a BF16 sobre WikiText-2, lo que permite elegir el nivel de cuantizacion en funcion del presupuesto de memoria con datos objetivos (por ejemplo, Q5_K_M con 0,0074 de KL medio y 97,25 % de top-1).

El pipeline declarado es image-text-to-text, la licencia es Apache 2.0 y la inferencia se realiza con llama-cli o llama-mtmd-cli. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, etc.) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), base Qwen3.5-27B; detalles internos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware (con Q8_0 y 48 GB+); 32K en configuraciones de 12-24 GB |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores de vision en Q8_0 y BF16; calibracion imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen3.5-27B) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un entrenamiento nuevo: los pesos derivan de Qwen/Qwen3.5-27B y se comprimen con el formato GGUF para llama.cpp. La model card indica que las cuantizaciones estan calibradas con imatrix y que cada archivo incluye pesos nativos MTP (multi-token prediction) en los 18 niveles, lo que habilita decodificacion especulativa nativa si el runtime lo soporta. Los proyectores de vision se ofrecen por separado en Q8_0 y BF16 (archivo mmproj), necesarios para la entrada de imagenes via llama-mtmd-cli.

No se proporciona informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre procesos de RLHF/DPO del modelo base. La unica informacion cuantitativa de calidad es la evaluacion de las cuantizaciones: divergencia KL y acuerdo top-1 frente a la referencia BF16, con `-ngl 99 -c 512` sobre 80 chunks de WikiText-2 y 40 chunks held-out. El modelo base es de 27,3B parametros; la arquitectura interna (atencion, capas, tipos de capa) no esta documentada en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Entrada de imagenes: pipeline image-text-to-text, con proyector multimodal mmproj para llama-mtmd-cli.
- Descripcion y analisis de imagenes, incluida la lectura de graficas (la model card propone un ejemplo con un grafico de divergencia KL).
- Pesos MTP embebidos, lo que permite decodificacion especulativa nativa en runtimes compatibles.
- Compatible con endpoints (tag `endpoints_compatible`).
- Razonamiento multi-paso, tool calling y soporte de agentes: no documentados en la informacion disponible; el prompt de arranque rapido orientado a agentes de programacion sugiere compatibilidad con flujos agente, pero no se detallan capacidades.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 12-16 GB: usar IQ1_M (7,9 GB) o IQ3_XXS (11,4 GB) con contexto de 32K para asistencia conversacional y analisis de imagenes sin depender de la nube.
- Analisis de graficas y documentos visuales: con el mmproj en Q8_0 y Q4_K_M, el modelo puede describir tendencias en graficos y respuesta visual en procesos de informes tecnicos; la model card incluye un ejemplo directo con `llama-mtmd-cli`.
- Servidor de inferencia en una RTX 4090 o similar de 24 GB: Q5_K_M (19,5 GB) con 32K de contexto ofrece un equilibrio de calidad (KL 0,0074, top-1 97,25 %) y memoria para el proyector y el KV cache.
- Entornos con 32 GB de VRAM: Q6_K (22,4 GB) con 64K de contexto para tareas que requieren ventanas largas de conversacion o codigo, manteniendo KL 0,0061 y top-1 97,96 %.
- Investigacion sobre cuantizacion y calidad: el repo publica accuracy-by-size.csv, accuracy-mean-kl-dark.png y accuracy-top1-dark.png, utiles para estudios de compromiso entre tamano y fidelidad frente a BF16.
- Integracion con agentes de programacion: la model card propone un prompt para que un agente de codigo ejecute el modelo en llama.cpp, lo que facilita prototipado automatizado y pipelines de evaluacion.
- Despliegue en A100/H100 o configuraciones de 48 GB o mas: Q8_0 (29,0 GB) con 256K de contexto para cargas de vision-lenguaje de alta fidelidad (KL 0,0033, top-1 98,80 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL Wiki | Top-1 Wiki | KL Held-out | Top-1 Held-out |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,0033 | 98,80 % | 0,0007 | 98,72 % |
| Q6_K | 22,431 GB | 0,0061 | 97,96 % | 0,0019 | 98,06 % |
| Q5_K_M | 19,536 GB | 0,0074 | 97,25 % | 0,0041 | 97,19 % |
| Q4_K_M | 16,811 GB | 0,0159 | 95,31 % | 0,0138 | 95,47 % |
| IQ4_NL | 15,948 GB | 0,0178 | 94,87 % | 0,0186 | 94,54 % |
| Q4_K_S | 15,825 GB | 0,0178 | 94,71 % | 0,0166 | 95,23 % |
| IQ4_XS | 15,309 GB | 0,0188 | 94,79 % | 0,0185 | 94,35 % |
| Q3_K_M | 13,501 GB | 0,0460 | 90,92 % | 0,0556 | 91,36 % |
| IQ3_M | 12,844 GB | 0,0538 | 90,53 % | 0,0629 | 90,35 % |
| IQ3_S | 12,683 GB | 0,0527 | 90,68 % | 0,0622 | 90,30 % |
| IQ3_XXS | 11,450 GB | 0,0987 | 87,36 % | 0,0924 | 88,11 % |
| Q2_K | 10,865 GB | 0,1215 | 85,60 % | 0,1678 | 83,68 % |
| IQ2_M | 10,268 GB | 0,1490 | 83,67 % | 0,1743 | 83,57 % |
| IQ2_S | 9,626 GB | 0,1980 | 81,47 % | 0,2303 | 81,39 % |
| IQ2_XS | 9,354 GB | 0,2096 | 80,97 % | 0,2511 | 80,58 % |
| IQ2_XXS | 8,696 GB | 0,2933 | 77,48 % | 0,3326 | 76,82 % |
| IQ1_M | 7,894 GB | 0,5008 | 70,72 % | 0,5757 | 69,64 % |
| IQ1_S | 7,413 GB | 0,7389 | 64,30 % | 0,7864 | 64,64 % |

Medicion realizada con `-ngl 99 -c 512`, 80 chunks de WikiText-2 con 40 chunks held-out. Los datos de throughput y latencia no se reportan.

## Requisitos de hardware

- VRAM segun la tabla de la model card (incluye KV cache, proyector de imagen y 1 GB de buffers):
  - 12 GB: IQ1_M (7,9 GB), contexto 32K.
  - 16 GB: IQ3_XXS (11,4 GB), contexto 32K.
  - 24 GB: Q5_K_M (19,5 GB), contexto 32K.
  - 32 GB: Q6_K (22,4 GB), contexto 64K.
  - 48 GB o mas: Q8_0 (29,0 GB), contexto 256K.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 con Q5_K_M o Q4_K_M/Q6_K segun margen; en 12-16 GB con cuantizaciones IQ1/IQ3.
- GPU de clase servidor recomendadas: A100, H100 u otras con 48 GB o mas para Q8_0 y 256K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli) y compatibilidad declarada con endpoints; no se documentan opciones vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas del modelo base Qwen3.5-27B ni de otros modelos comparables en la informacion proporcionada, por lo que no puede establecerse una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-27B-GGUF | 27,3B | 32K-256K segun VRAM | GGUF (18 niveles) | Apache 2.0 | Cuantizado desde Qwen3.5-27B, MTP embebido, mmproj Q8_0/BF16 |
| Qwen/Qwen3.5-27B (base) | 27,3B | no disponible | safetensors | Apache 2.0 | Modelo de referencia BF16 |
| Otras cuantizaciones de Qwen3.5-27B | 27,3B | no disponible | GGUF | Apache 2.0 | No disponible: no se han consultado |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no se reporta evaluacion de fidelidad factual ni de tasas de alucinacion; es un riesgo a evaluar en produccion.
- Idiomas soportados: no disponibles; no puede asumirse multilingue sin verificacion.
- Licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de la licencia; el modelo base Qwen/Qwen3.5-27B es tambien Apache 2.0.
- En cuantizaciones bajas (IQ2 y especialmente IQ1) la degradacion es notable: IQ1_S cae a 0,7389 de KL y 64,30 % de top-1, insuficiente para tareas sensibles.
- El contexto de 256K solo es alcanzable con Q8_0 y 48 GB o mas de memoria; en 12-24 GB el limite practico es 32K.
- La evaluacion de calidad se limita a WikiText-2; no hay evidencia de rendimiento en codigo, matematicas o razonamiento.
- No se documenta soporte de tool calling, agentes o modo thinking en esta cuantizacion; no asumirlos sin pruebas.
- Los archivos mmproj son necesarios para imagenes; omitirlos deja el modelo solo en texto.
- El repo ocupa 251,1 GB, lo que exige descargar solo los archivos necesarios (por ejemplo, `hf download` con nombres explicitos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: disponible en el repositorio (ruta relativa)
- accuracy-by-size.csv: disponible en el repositorio (ruta relativa)
