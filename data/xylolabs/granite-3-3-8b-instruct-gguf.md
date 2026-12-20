# Xylolabs/granite-3.3-8b-instruct-GGUF

## Resumen

`Xylolabs/granite-3.3-8b-instruct-GGUF` es un paquete de cuantizaciones GGUF calibradas con imatrix del modelo `ibm-granite/granite-3.3-8b-instruct` de IBM, publicado por Xylolabs para su uso con `llama.cpp` y otros motores compatibles con GGUF. El modelo base cuenta con 8.170.864.640 parámetros (aproximadamente 8,17 mil millones) y está orientado a generación de texto conversacional en inglés, con licencia Apache 2.0.

El repositorio ofrece un rango de cuantizaciones desde `Q2_K` (3,10 GB) hasta `Q8_0` (8,87 GB), lo que permite desplegar el modelo en hardware muy diverso: desde equipos con 12 GB de VRAM o Macs con Apple Silicon hasta servidores con GPU de datacenter. La calibración con imatrix busca preservar la calidad del modelo original en BF16 a tamaños de archivo reducidos, y el autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 para cada nivel de cuantización.

La relevancia de esta ficha radica en que permite evaluar rápidamente el compromiso entre tamaño, calidad y requisitos de hardware antes de integrar el modelo en un pipeline local o en producción con `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-3.3-8b-instruct`); detalles específicos de arquitectura no disponibles en la información proporcionada |
| Parametros totales | 8.170.864.640 (aproximadamente 8,17 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (según la model card, "up to 32K context" con `Q8_0`) |
| Tipos de cuantizacion | GGUF: `Q2_K`, `Q3_K_M`, `IQ4_XS`, `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`, calibradas con imatrix |
| Idiomas soportados | No disponibles en los metadatos del Hub; el modelo base de IBM está orientado principalmente a inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-3.3-8b-instruct`, un transformer denso de aproximadamente 8,17 mil millones de parámetros desarrollado por IBM. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La contribución de Xylolabs es la cuantización GGUF calibrada con imatrix, una técnica que utiliza un conjunto de calibración para ajustar los factores de cuantización y minimizar la pérdida de calidad respecto al modelo en BF16. El autor publica métricas de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que permite cuantificar el impacto de cada nivel de compresión. La cuantización `Q4_K_M` (4,94 GB) mantiene un acuerdo top-1 del 89,56% en WikiText-2 y del 91,90% en held-out, mientras que `Q8_0` (8,87 GB) alcanza el 97,03% y el 98,34% respectivamente.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Razonamiento y respuesta a preguntas en inglés (según el modelo base de IBM).
- Generación de código y tareas de programación (capacidad heredada del modelo base; no se detalla en la información proporcionada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en los metadatos; el modelo base está orientado a inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, lo que permite mantener el historial de una sesión extensa en un equipo con 12 GB de VRAM usando `Q8_0` o en GPUs de gama media con `Q4_K_M`.
- Generación de código en entornos sin conexión: al ejecutarse con `llama.cpp` en hardware consumer, puede integrarse en editores o CLI locales para autocompletado y generación de fragmentos de código sin depender de servicios en la nube.
- Procesamiento de documentos largos: con 32K tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos en un flujo local.
- Prototipado rápido de aplicaciones de IA: la disponibilidad de cuantizaciones desde 3,10 GB (`Q2_K`) hasta 8,87 GB (`Q8_0`) permite ajustar el modelo al hardware disponible durante el desarrollo y escalar la calidad en producción.
- Atención al cliente automatizada: el formato instruct y el contexto de 32K permiten gestionar conversaciones multi-turno con historial de cliente, aunque la cobertura multilingüe debe validarse para cada caso.
- Evaluación comparativa de cuantizaciones: las métricas de divergencia KL y acuerdo top-1 publicadas por el autor facilitan seleccionar el nivel de cuantización óptimo según las restricciones de memoria y los requisitos de calidad del caso de uso.
- Despliegue en Macs con Apple Silicon: la model card indica compatibilidad con Apple Silicon a través de `llama.cpp`, lo que facilita el uso en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q2_K | 3,10 GB | 0,519240 | 74,15% | 0,379258 | 72,79% |
| Xylolabs Q3_K_M | 4,00 GB | 0,257491 | 82,72% | 0,109553 | 84,65% |
| Xylolabs IQ4_XS | 4,43 GB | 0,155124 | 87,53% | 0,041407 | 90,78% |
| Xylolabs Q4_K_S | 4,69 GB | 0,073664 | 89,44% | 0,035161 | 91,00% |
| Xylolabs Q4_K_M | 4,94 GB | 0,073503 | 89,56% | 0,029003 | 91,90% |
| Xylolabs Q5_K_M | 5,80 GB | 0,090813 | 92,86% | 0,008531 | 95,71% |
| Xylolabs Q6_K | 6,71 GB | 0,017088 | 95,61% | 0,004124 | 96,75% |
| Xylolabs Q8_0 | 8,87 GB | 0,017847 | 97,03% | 0,001240 | 98,34% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (`Q2_K`) y 8,87 GB (`Q8_0`) solo para los pesos; hay que añadir la memoria del contexto KV cache, que crece con la longitud de contexto (hasta 32K tokens).
- GPU recomendadas: la model card indica que cabe en GPUs de 12 GB o más y en Macs con Apple Silicon usando `Q8_0` (8,9 GB) hasta 32K de contexto. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en GPUs de 12 GB o superiores con `Q8_0`; con cuantizaciones menores (`Q4_K_M`, 4,94 GB) cabe en GPUs de 8 GB o incluso menos, dependiendo del contexto.
- Opciones de despliegue: `llama.cpp` (comando de ejemplo: `llama-cli -hf Xylolabs/granite-3.3-8b-instruct-GGUF:Q4_K_M`), y cualquier motor compatible con GGUF (Ollama, llama-cpp-python, entre otros). No se mencionan vLLM ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparativas publicadas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, otros modelos instruct de 8B en GGUF). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card del modelo base `ibm-granite/granite-3.3-8b-instruct`.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo de lenguaje, existe riesgo de generar contenido incorrecto, especialmente en cuantizaciones agresivas como `Q2_K` (acuerdo top-1 del 74,15% en WikiText-2).
- Limitaciones de contexto o idioma: el contexto máximo indicado es de 32K tokens; los idiomas soportados no están detallados en los metadatos y el modelo base está orientado a inglés, por lo que el rendimiento en castellano debe validarse empíricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, deben revisarse los términos del modelo base de IBM.
- Caveats para producción: las cuantizaciones `Q2_K` y `Q3_K_M` muestran una degradación notable de calidad (acuerdo top-1 inferior al 85%); para producción se recomienda `Q4_K_M` o superior. La memoria del contexto KV cache no está cuantificada en la información proporcionada y debe dimensionarse según el contexto efectivo utilizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.3-8b-instruct-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
