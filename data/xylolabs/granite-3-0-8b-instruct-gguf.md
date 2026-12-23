# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

`Xylolabs/granite-3.0-8b-instruct-GGUF` es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo `ibm-granite/granite-3.0-8b-instruct`, publicado por Xylolabs para su uso con `llama.cpp` y otros motores compatibles con el formato GGUF. El modelo subyacente es un transformer denso de 8.170.848.256 parámetros (aproximadamente 8,17 mil millones) desarrollado por IBM, orientado a generación de texto conversacional e instrucciones.

El repositorio cubre un rango amplio de niveles de cuantización, desde `IQ1_S` (1,836 GB) hasta `Q8_0` (8,684 GB), lo que permite desplegar el modelo en hardware muy diverso: desde GPUs de consumo con 12 GB de VRAM hasta configuraciones de mayor capacidad con contexto extendido. La calibración con imatrix busca minimizar la degradación de calidad en cuantizaciones agresivas (por debajo de 4 bits), un aspecto crítico cuando se comprime un modelo de este tamaño.

Su relevancia actual radica en que ofrece una alternativa Apache 2.0, ejecutable localmente y con métricas de fidelidad publicadas (divergencia KL y acuerdo top-1 frente a la referencia BF16/F16), lo que facilita decisiones informadas sobre qué nivel de cuantización usar según el presupuesto de memoria y la tolerancia a pérdida de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: `ibm-granite/granite-3.0-8b-instruct`) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K según la model card (con `Q8_0`, 8,7 GB) |
| Tipos de cuantizacion | GGUF: `IQ1_S`, `IQ1_M`, `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ2_M`, `Q2_K`, `IQ3_XXS`, `IQ3_S`, `IQ3_M`, `Q3_K_M`, `IQ4_XS`, `IQ4_NL`, `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo subyacente, `ibm-granite/granite-3.0-8b-instruct`, es un transformer denso de aproximadamente 8,17 mil millones de parámetros. Esta ficha corresponde a la versión cuantizada en GGUF, por lo que la información disponible se centra en el proceso de cuantización más que en el entrenamiento original: no se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica destacable de esta publicación es el uso de calibración con imatrix (importance matrix) para generar las cuantizaciones. La model card reporta métricas de fidelidad frente a la referencia BF16/F16 evaluadas con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks de evaluación y 40 de held-out), incluyendo divergencia KL media y acuerdo top-1. Los niveles altos (`Q8_0`, `Q6_K`) mantienen una fidelidad muy cercana a la referencia (KL 0,0016 y 0,0044 respectivamente; top-1 superior al 97 %), mientras que las cuantizaciones por debajo de 2,5 bits (`IQ2_XS`, `IQ2_XXS`, `IQ1_M`, `IQ1_S`) muestran degradaciones severas (top-1 por debajo del 65 % y hasta el 28,18 % en held-out para `IQ1_S`).

## Capacidades

- Generación de texto conversacional e instrucciones (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones en formato chat, heredado del modelo base `granite-3.0-8b-instruct`.
- Ejecución local mediante `llama.cpp` y motores compatibles con GGUF (Ollama, LM Studio, entre otros).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portátil con Apple Silicon o en una GPU de consumo de 12 GB o más usando `Q4_K_M` (4,9 GB) o `Q8_0` (8,7 GB), gestionando conversaciones multi-turno con hasta 32K tokens de contexto.
- Generación de texto en entornos sin conexión: al ser un GGUF ejecutable con `llama.cpp`, permite desplegar un asistente de redacción o resumen en máquinas aisladas sin acceso a APIs externas.
- Prototipado de aplicaciones de chat: la etiqueta `endpoints_compatible` y la disponibilidad de cuantizaciones ligeras (`Q4_K_S`, 4,7 GB) facilitan pruebas rápidas en entornos de desarrollo con recursos limitados.
- Evaluación de compromiso precisión/memoria: las métricas de KL y top-1 publicadas permiten a un equipo elegir el nivel de cuantización adecuado según su presupuesto de VRAM y su tolerancia a pérdida de calidad, por ejemplo `Q5_K_M` (5,8 GB, top-1 96,02 %) frente a `Q4_K_M` (4,9 GB, top-1 93,32 %).
- Despliegue en GPUs de gama media: con 12 GB de VRAM se puede usar `Q8_0` con contexto extendido, lo que resulta adecuado para tareas de resumen de documentos largos o análisis de conversaciones extensas.
- Integración en pipelines de generación de texto por lotes: mediante `llama.cpp` o servidores compatibles, el modelo puede servir como componente de generación en flujos de trabajo internos con licencia Apache 2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16/F16 (WikiText-2, 80 chunks de evaluación, 40 de held-out, `-ngl 99 -c 512`):

| Quant | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| `Q8_0` | 8,684 GB | 0,0016 | 98,11 % | 0,0019 | 97,84 % |
| `Q6_K` | 6,705 GB | 0,0044 | 97,21 % | 0,0048 | 96,68 % |
| `Q5_K_M` | 5,797 GB | 0,0096 | 96,02 % | 0,0092 | 95,25 % |
| `Q4_K_M` | 4,943 GB | 0,0295 | 93,32 % | 0,0285 | 91,69 % |
| `Q4_K_S` | 4,686 GB | 0,0344 | 92,62 % | 0,0328 | 91,14 % |
| `IQ4_NL` | 4,672 GB | 0,0433 | 92,10 % | 0,0394 | 90,51 % |
| `IQ4_XS` | 4,428 GB | 0,0442 | 92,00 % | 0,0404 | 90,50 % |
| `Q3_K_M` | 3,997 GB | 0,1076 | 87,69 % | 0,1109 | 84,91 % |
| `IQ3_M` | 3,739 GB | 0,1138 | 87,30 % | 0,1195 | 84,30 % |
| `IQ3_S` | 3,615 GB | 0,1412 | 86,34 % | 0,1281 | 83,85 % |
| `IQ3_XXS` | 3,201 GB | 0,2229 | 82,75 % | 0,2132 | 79,50 % |
| `Q2_K` | 3,104 GB | 0,3079 | 79,88 % | 0,3644 | 73,52 % |
| `IQ2_M` | 2,837 GB | 0,3881 | 76,36 % | 0,4034 | 72,00 % |
| `IQ2_S` | 2,622 GB | 0,4689 | 73,93 % | 0,5757 | 66,91 % |
| `IQ2_XS` | 2,501 GB | 0,6051 | 70,60 % | 0,7220 | 63,00 % |
| `IQ2_XXS` | 2,266 GB | 0,8424 | 65,69 % | 1,0303 | 55,47 % |
| `IQ1_M` | 1,997 GB | 1,3333 | 56,23 % | 2,0360 | 38,60 % |
| `IQ1_S` | 1,836 GB | 1,8146 | 49,57 % | 3,1417 | 28,18 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores miden únicamente la fidelidad de la cuantización respecto al modelo de referencia.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización elegida, desde 1,8 GB (`IQ1_S`) hasta 8,7 GB (`Q8_0`) solo para los pesos; hay que añadir el espacio del contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que el modelo cabe en GPUs de 12 GB o más y en Apple Silicon Macs con hasta 32K de contexto usando `granite-3.0-8b-instruct-Q8_0.gguf` (8,7 GB). No se especifican modelos concretos como A100, H100 o RTX 4090 en la información proporcionada.
- GPU de consumo: sí, cabe en GPUs de 12 GB o superiores; con cuantizaciones de 4 bits (`Q4_K_M`, 4,9 GB) el margen es amplio para contexto moderado.
- Opciones de despliegue: `llama.cpp` (comando de ejemplo en la model card: `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M`), y por extensión cualquier motor compatible con GGUF (Ollama, LM Studio, entre otros).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-GGUF` | 8,17 B | Hasta 32K (segun model card) | Apache 2.0 | GGUF | Cuantizaciones calibradas con imatrix, metricas de fidelidad publicadas |
| `ibm-granite/granite-3.0-8b-instruct` | 8,17 B | No disponible en esta ficha | Apache 2.0 | Safetensors | Modelo base original sin cuantizar |
| Otras cuantizaciones GGUF de Granite 3.0 8B Instruct | 8,17 B | Variable | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone en la información proporcionada de comparativas con modelos de otros autores de la misma categoría (por ejemplo, Llama 3.1 8B u otros modelos de 7-8 B); por tanto, la comparación se limita al modelo base y a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión medible: por debajo de `Q4_K_M` la degradación se acelera notablemente, y las variantes de 2 bits o menos (`IQ2_*`, `IQ1_*`) presentan top-1 muy bajo (hasta 28,18 % en held-out para `IQ1_S`), lo que las hace inadecuadas para producción.
- Las métricas publicadas miden fidelidad respecto al modelo base, no calidad de tareas (razonamiento, código, matemáticas); no hay benchmarks de tareas en la información disponible.
- Riesgo de alucinación: inherente al modelo base; no se documentan tasas específicas en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `ibm-granite/granite-3.0-8b-instruct` y la atribución indicada (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.).
- El repositorio ocupa 71,6 GB, ya que contiene todas las cuantizaciones; en despliegue solo se descarga el archivo GGUF seleccionado.
- La fecha de creación del repositorio en el Hub aparece como 2026-12-03, dato que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guía de ejecución en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF/blob/main/accuracy-by-size.csv
