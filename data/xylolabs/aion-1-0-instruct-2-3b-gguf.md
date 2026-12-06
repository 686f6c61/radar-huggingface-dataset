# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion 1.0 Instruct 2.3B GGUF es la versión cuantizada en formato GGUF del modelo instructivo Aion 1.0 Instruct 2.3B desarrollado por Microsoft, publicada por Xylolabs para su uso con llama.cpp. El modelo base cuenta con 2.288.831.488 parámetros (aproximadamente 2,3 mil millones) y está orientado a generación de texto conversacional y tareas de instrucción. Esta versión GGUF resuelve el problema de despliegue local: permite ejecutar el modelo en hardware de consumo mediante cuantizaciones que van desde F16 (4,59 GB) hasta Q2_K (1,01 GB).

La relevancia de esta publicación radica en dos factores. Primero, la arquitectura `aion` no está soportada por llama.cpp estándar, por lo que Xylolabs distribuye un parche (`aion-llama.cpp.patch`) que debe aplicarse sobre un commit concreto del repositorio. Segundo, el autor proporciona métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1) frente a una referencia en transformers con pesos BF16, lo que permite elegir el archivo adecuado según el compromiso entre tamaño y precisión.

El modelo soporta ocho idiomas (inglés, alemán, español, portugués, italiano, francés, chino y japonés), se distribuye bajo licencia MIT y está pensado para despliegues con llama.cpp usando `--jinja` y una ventana de contexto de hasta 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aion (transformer; requiere parche `aion-llama.cpp.patch` para llama.cpp) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama.cpp) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su identificador `aion` y de que llama.cpp necesita un parche específico para reconocerla, lo que sugiere una variante de transformer no estándar. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es `microsoft/Aion-1.0-Instruct-2.3B`, una variante instructiva.

La innovación técnica destacable de esta publicación es el proceso de cuantización: Xylolabs proporciona una matriz de importancia (`Aion-1.0-Instruct-2.3B.imatrix.gguf`) y publica métricas de fidelidad para cada cuantización, medidas como divergencia KL media y acuerdo top-1 frente a una referencia en transformers con pesos BF16, evaluadas sobre WikiText-2, un conjunto de chat y un conjunto held-out. El parche de llama.cpp se aplica sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones (modelo etiquetado como `chat` e `instruct`).
- Generación de texto multilingüe en ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Compatibilidad con plantillas de chat mediante `--jinja` en llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para despliegues en estaciones de trabajo o portátiles con GPU de consumo usando Q4_K_M (1,57 GB).
- Atención al cliente en varios idiomas: al soportar ocho idiomas, puede atender consultas en español, inglés, alemán, francés, italiano, portugués, chino y japonés desde un único modelo, reduciendo la infraestructura necesaria.
- Generación de texto en aplicaciones de escritorio: con cuantizaciones de 1 a 2 GB, se puede integrar en aplicaciones locales mediante llama.cpp sin depender de servicios en la nube.
- Prototipado rápido de chatbots: la licencia MIT y el tamaño reducido permiten iterar sobre plantillas de chat y prompts sin costes de API.
- Procesamiento de documentos con contexto largo: la ventana de 32K tokens permite resumir o extraer información de documentos extensos en una sola pasada.
- Despliegue en hardware con memoria unificada: el modelo F16 (4,59 GB) cabe holgadamente en Mac Studio, DGX Spark o GPUs profesionales con 24 GB o más, según la tabla de hardware del autor.
- Evaluación de técnicas de cuantización: las métricas de divergencia KL publicadas permiten usar el modelo como caso de estudio para comparar cuantizaciones en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 | 4,59 GB | 0,00027 | 98,92% | 0,00019 | 99,25% | 0,00025 | 98,96% |
| Q8_0 | 2,44 GB | 0,00212 | 97,61% | 0,00180 | 98,12% | 0,00238 | 97,25% |
| Q6_K | 2,03 GB | 0,00272 | 97,17% | 0,00292 | 97,65% | 0,00320 | 96,97% |
| Q5_K_M | 1,77 GB | 0,00404 | 96,34% | 0,00388 | 97,30% | 0,00454 | 96,43% |
| Q4_K_M | 1,57 GB | 0,00716 | 95,24% | 0,00656 | 96,46% | 0,00787 | 95,31% |
| Q4_K_S | 1,40 GB | 0,01446 | 93,84% | 0,01298 | 95,16% | 0,01687 | 93,16% |
| IQ4_XS | 1,28 GB | 0,02268 | 92,24% | 0,02136 | 93,87% | 0,02575 | 91,43% |
| IQ3_M | 1,18 GB | 0,04580 | 89,40% | 0,04892 | 90,67% | 0,05419 | 87,92% |
| Q2_K | 1,01 GB | 0,17564 | 79,48% | 0,17004 | 83,64% | 0,20950 | 77,38% |

Velocidad medida en Mac mini M4 (32 GB) con llama-bench (b12531, commit `e4b620af1` + parche, Metal) y Q4_K_M: prompt processing pp512 de 757,34 ± 0,64 tok/s y generación tg128 de 57,53 ± 0,22 tok/s, con `-ngl 99`, batch 1 y media de 3 repeticiones.

## Requisitos de hardware

- VRAM estimada: entre 1,01 GB (Q2_K) y 4,59 GB (F16) para los pesos; añadir memoria para el contexto KV según la ventana configurada (hasta 32K tokens).
- GPU recomendadas según el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200, B300 y RTX PRO 6000 Blackwell; también Mac Studio M5 Max/Ultra y DGX Spark con memoria unificada.
- Cabe en GPU de consumo: sí, prácticamente cualquier GPU con 6-8 GB o más puede ejecutar las cuantizaciones Q4 y Q5; el F16 requiere unos 5 GB solo para pesos.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con el parche `aion-llama.cpp.patch` aplicado y la flag `--jinja` obligatoria. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: en Mac mini M4 con Q4_K_M, 757 tok/s de prompt processing y 57,5 tok/s de generación (batch 1, profundidad 0). No hay datos para otras GPU en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan una comparación de rendimiento fiable con otros modelos. La siguiente tabla compara únicamente características estructurales con alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Aion 1.0 Instruct 2.3B (GGUF) | 2,3B | 32K | MIT | GGUF | Requiere parche de llama.cpp |
| Modelos comparables de 2-3B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo requiere un parche no oficial de llama.cpp (`aion-llama.cpp.patch`) aplicado sobre un commit concreto; llama.cpp estándar no reconoce la arquitectura `aion`, lo que complica el mantenimiento y las actualizaciones.
- La flag `--jinja` es obligatoria para el correcto funcionamiento de la plantilla de chat.
- Las cuantizaciones agresivas pierden fidelidad de forma notable: Q2_K cae a 79,48% de acuerdo top-1 en WikiText-2, frente al 98,92% de F16; no se recomienda Q2_K para producción.
- No se han publicado resultados de benchmarks de tareas (razonamiento, código, matemáticas), por lo que el rendimiento real en esas áreas es desconocido.
- No hay información sobre sesgos, riesgo de alucinación ni datos de entrenamiento, lo que limita la evaluación de riesgos.
- El soporte de tool calling y de agentes no está documentado en la información disponible.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base de Microsoft antes de un uso comercial a gran escala.
- La fecha de creación del repositorio (2026-11-19) y las referencias a hardware como RTX 5090 o B300 indican que la ficha se basa en la información publicada por el autor; los datos de velocidad solo cubren un dispositivo (Mac mini M4).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/blob/main/LICENSE
- Parche de llama.cpp: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
