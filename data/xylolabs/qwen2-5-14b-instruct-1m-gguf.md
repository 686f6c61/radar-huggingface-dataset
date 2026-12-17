# Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen2.5-14B-Instruct-1M, generadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 14.770.033.664 parametros (~14,8 B) desarrollado por Alibaba Qwen, ajustado para instrucciones y con una ventana de contexto extendida a 1 millon de tokens, lo que lo convierte en una opcion interesante para tareas de contexto largo en hardware de consumo.

Este repositorio no aporta un modelo nuevo, sino variantes cuantizadas calibradas con imatrix que cubren desde Q2_K (5,77 GB) hasta Q8_0 (15,70 GB). La relevancia practica reside en que permite ejecutar un modelo de 14,8 B con contexto de hasta 1M tokens en GPUs de 24 GB o en Apple Silicon, algo inviable con los pesos en BF16 originales. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base; la model card indica uso practico hasta 32K en configuraciones de 24 GB |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14,8 B de parametros de la familia Qwen2.5, ajustado con instrucciones y con extension de contexto hasta 1 millon de tokens. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

Las cuantizaciones de Xylolabs se han calibrado con imatrix (importance matrix) para reducir la degradacion en cuantizaciones bajas. La model card publica metricas de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

## Capacidades

- Generacion de texto conversacional y de instrucciones, con soporte de conversaciones multi-turno.
- Razonamiento de contexto largo: el modelo base soporta hasta 1M de tokens, lo que habilita tareas sobre documentos extensos.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen2.5-14B-Instruct).
- Soporte de tool calling y function calling segun las capacidades del modelo base.
- Capacidades multilingues segun el modelo base; la lista concreta de idiomas no esta disponible en la informacion proporcionada.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o libros completos gracias a la ventana de hasta 1M tokens del modelo base, resumiendo o respondiendo preguntas sobre el contenido sin fragmentacion.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo, usando la cuantizacion Q4_K_M (8,99 GB) en una GPU de 24 GB para mantener latencia baja.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante llama.cpp o vLLM para revision de codigo, generacion de tests o explicacion de fragmentos, aprovechando el soporte de tool calling del modelo base.
- Asistentes de investigacion: busqueda y sintesis sobre corpus grandes (articulos, patentes) donde el contexto largo evita perder informacion relevante.
- Despliegue en Apple Silicon: ejecucion local en Macs con memoria unificada de 32 GB o mas usando Q6_K (12,12 GB) o Q8_0 (15,70 GB) para prototipado y uso personal.
- Razonamiento y matematicas en entornos con recursos limitados: variantes Q3_K_M (7,34 GB) o IQ4_XS (8,12 GB) permiten ejecutar el modelo en GPUs de 12-16 GB con una degradacion controlada (top-1 del 87-91% frente a BF16).
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar la cuantizacion optima para un presupuesto de VRAM concreto.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a la referencia BF16 (divergencia KL media y acuerdo top-1) en WikiText-2 y en prosa reservada:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,77 GB | 0,310999 | 77,70% | 0,173807 | 82,22% |
| Q3_K_M | 7,34 GB | 0,112328 | 87,08% | 0,049788 | 90,09% |
| IQ4_XS | 8,12 GB | 0,050306 | 91,30% | 0,019878 | 93,46% |
| Q4_K_S | 8,57 GB | 0,047955 | 91,59% | 0,019115 | 93,75% |
| Q4_K_M | 8,99 GB | 0,039923 | 92,10% | 0,015616 | 94,27% |
| Q5_K_M | 10,51 GB | 0,014438 | 95,09% | 0,006158 | 96,40% |
| Q6_K | 12,12 GB | 0,005507 | 96,55% | 0,002529 | 97,35% |
| Q8_0 | 15,70 GB | 0,001555 | 98,14% | 0,000883 | 98,77% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,77 GB (Q2_K) y 15,70 GB (Q8_0) solo para pesos; hay que sumar la memoria de la cache KV, que crece con la longitud de contexto.
- GPUs recomendadas: la model card indica que el modelo cabe en GPUs de 24 GB o mas y en Apple Silicon Macs con hasta 32K de contexto usando Q8_0 (15,70 GB). Para contexto cercano a 1M tokens se requiere hardware con mucha mas memoria o tecnicas de cache KV comprimida.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizaciones Q3_K_M o IQ4_XS, y en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q4_K_M, Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF tambien Ollama y otros runners basados en llama.cpp; la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF | ~14,8 B | Hasta 1M (modelo base) | Apache 2.0 | GGUF | Hugging Face, llama.cpp |
| Qwen/Qwen2.5-14B-Instruct-1M | ~14,8 B | Hasta 1M | Apache 2.0 | Safetensors | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | ~14,8 B | 128K | Apache 2.0 | Safetensors | Hugging Face |
| Otras cuantizaciones GGUF de Qwen2.5-14B-Instruct-1M | ~14,8 B | Hasta 1M | Apache 2.0 | GGUF | Hugging Face |

El modelo base Qwen2.5-14B-Instruct-1M y su variante sin extension de contexto comparten arquitectura y licencia; la diferencia principal es la ventana de contexto (1M frente a 128K). Frente a otras cuantizaciones GGUF del mismo modelo base, la aportacion de este repositorio es la calibracion imatrix y las metricas KL/top-1 publicadas para cada nivel. No se dispone de datos de benchmarks de tareas para comparar el rendimiento real frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; el contexto muy largo no elimina este riesgo y puede agravarlo si la informacion relevante queda diluida.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) degradan notablemente la fidelidad: Q2_K solo alcanza un 77,70% de acuerdo top-1 en WikiText-2 frente a BF16.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada; conviene verificar el soporte del idioma objetivo en la model card del modelo base.
- Aunque el modelo base soporta 1M de tokens, la model card de esta cuantizacion solo garantiza uso hasta 32K en configuraciones de 24 GB; contextos mayores requieren mas memoria y pueden degradar la calidad.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base Qwen2.5-14B-Instruct-1M.
- El repositorio ocupa 132,1 GB en total por incluir todas las cuantizaciones; descargar solo el archivo de la variante deseada.
- No se dispone de informacion sobre sesgos especificos ni sobre evaluaciones de seguridad de esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
