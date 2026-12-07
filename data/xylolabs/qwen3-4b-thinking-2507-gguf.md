# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Qwen3-4B-Thinking-2507-GGUF es una familia de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) desarrollado por Alibaba Qwen, especializado en razonamiento con modo thinking (etiquetas think) y orientado a generacion de texto conversacional. Esta version GGUF resuelve el problema de despliegue en hardware modesto: ofrece desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB), permitiendo ejecutar el modelo en GPU de consumo.

La relevancia de esta publicacion reside en la calibracion con imatrix y en la evaluacion de precision frente a la referencia BF16, con metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada. Esto permite elegir el nivel de cuantizacion con criterio cuantitativo en lugar de por intuicion. El repo ocupa 21,4 GB en total por incluir toda la escalera de cuantizaciones.

La licencia es Apache 2.0, lo que facilita el uso comercial. La informacion disponible no incluye detalles sobre la longitud de contexto nativa del modelo base, la composicion del dataset de entrenamiento ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); solo se aportan metricas de fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (las tablas de hardware citan 32K en las pruebas) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4B parametros de la familia Qwen3, en su variante Thinking-2507, que incorpora un modo de razonamiento explicito mediante etiquetas think antes de emitir la respuesta final. La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card del modelo base, no incluida aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se generan ocho niveles GGUF calibrados con imatrix (matriz de importancia) y se evalua cada uno frente a una referencia BF16 en GGUF, midiendo divergencia KL media y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservada. Los resultados muestran una degradacion controlada: Q4_K_M alcanza un 92,47% de acuerdo top-1 en WikiText-2, Q5_K_M sube al 95,20% y Q8_0 llega al 98,28%. El salto mas pronunciado se da entre Q2_K (76,69%) y Q3_K_M (86,38%), lo que desaconseja Q2_K para tareas sensibles a la precision.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) antes de la respuesta final.
- Razonamiento matematico y resolucion de problemas de varios pasos (heredado del modelo base Thinking).
- Generacion de codigo (capacidad del modelo base; no verificada con benchmarks en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: previsible por el modo thinking, sin confirmacion explicita en la model card.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (el pipeline declarado es text-generation).

## Casos de uso

- Asistente de razonamiento en local: desplegar Q4_K_M o Q5_K_M con llama.cpp en una estacion de trabajo para resolver problemas logicos y matematicos con traza de razonamiento visible, aprovechando el modo thinking.
- Prototipado en GPU de consumo: usar Q4_K_M (2,50 GB) en una RTX 3060 o superior para iterar sobre prompts y flujos conversacionales sin coste de API.
- Generacion de codigo en entornos con restricciones de red: ejecutar Q5_K_M o Q6_K en local para autocompletado y explicacion de fragmentos, manteniendo el codigo dentro de la infraestructura propia.
- Educacion y tutoria: emplear el modo thinking para mostrar el razonamiento paso a paso en explicaciones de matematicas o fisica, con Q5_K_M como equilibrio entre calidad y tamano.
- Evaluacion de cuantizaciones: usar la tabla de divergencia KL y acuerdo top-1 del repo para seleccionar el nivel adecuado segun la tolerancia a errores del caso de uso (Q8_0 para maxima fidelidad, Q4_K_M para uso general).
- Despliegue en Apple Silicon: ejecutar Q8_0 (4,28 GB) en un Mac Studio con memoria unificada para inferencia local con contexto de 32K segun la tabla de hardware del autor.
- Servicio de chat interno de baja latencia: servir Q4_K_S o IQ4_XS con llama.cpp server en una unica GPU para atencion interna con contexto moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

## Requisitos de hardware

- VRAM estimada: desde 1,67 GB (Q2_K) hasta 4,28 GB (Q8_0) solo para los pesos; anadir memoria para el contexto KV segun la ventana configurada.
- GPU recomendadas por el autor: RTX 4090 / 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: si, todas las cuantizaciones caben en GPUs de 8 GB o mas; Q4_K_M (2,50 GB) es adecuado para tarjetas de 6-8 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, frontends como Ollama o LM Studio que acepten GGUF de llama.cpp. vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-GGUF | 4,02B | no disponible (32K en pruebas) | Apache 2.0 | GGUF | Cuantizacion con imatrix y evaluacion KL publicada |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | 4,02B | no disponible | Apache 2.0 | GGUF | Sin datos de calibracion ni metricas KL en la informacion disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben evaluarse antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a modelos de 4B; el modo thinking no elimina este riesgo y puede aumentar la latencia.
- Q2_K presenta una degradacion notable (76,69% de acuerdo top-1); no se recomienda para tareas que requieran precision.
- No se especifican los idiomas soportados; el rendimiento fuera de ingles y chino es incierto.
- La longitud de contexto nativa no se detalla; las tablas de hardware citan 32K, pero no se confirma como limite del modelo.
- El soporte de tool calling y function calling no esta confirmado en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y los terminos del modelo base Qwen3-4B-Thinking-2507.
- El repo incluye todas las cuantizaciones (21,4 GB); descargar solo el archivo necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
