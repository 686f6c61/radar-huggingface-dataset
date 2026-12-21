# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la colección de cuantizaciones en formato GGUF del modelo Kolibri-1.1 de Aleph-Alpha, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. Se trata de un modelo de arquitectura MoE (mixture of experts) orientado a generación de texto conversacional, con soporte para alemán e inglés, y con un total de 75.112.665.344 parámetros en los pesos completos según los metadatos del Hub.

La relevancia de esta release radica en que ofrece un abanico de cuantizaciones (desde Q8_0 hasta Q2_K) con métricas de fidelidad frente a los pesos originales en BF16, permitiendo ejecutar un modelo de gran tamaño en hardware de consumo mediante offload parcial o en GPUs de 48-96 GB con contexto de hasta 256K. Incluye un fichero imatrix para mejorar la calibración de las cuantizaciones de baja precisión.

El modelo requiere una build específica de llama.cpp (PR #32891), ya que la rama master solo carga Kolibri-1 y no esta versión 1.1. La licencia es Apache 2.0, sujeta a los términos de la model card original de Aleph-Alpha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles concretos de capas y expertos no disponibles |
| Parametros totales | 75.112.665.344 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K (según tabla de hardware de la model card); ejemplo de ejecución con 32K |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 (con términos de la model card original) |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix asociado (839,47 MB) |

## Arquitectura y entrenamiento

Kolibri-1.1 es un modelo de tipo MoE según las etiquetas del repositorio y la model card. No se dispone de información detallada sobre el número de capas, número de expertos, dimensión de las representaciones ni parámetros activos por token. Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset) ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones.

La model card de esta release se centra en el proceso de cuantización: los pesos originales en BF16 se convierten a GGUF y se cuantizan con una imatrix de 839,47 MB. Se publican métricas de divergencia KL y acuerdo top-1 frente a BF16 en cuatro conjuntos (WikiText-2, Chat, Held-out y alemán), lo que permite evaluar la pérdida de fidelidad de cada nivel de cuantización. Como referencia, el propio BF16 acierta 6 de 7 preguntas de un test cualitativo mencionado en la model card.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado mediante acuerdo top-1 frente a BF16 en WikiText-2 y conjuntos held-out).
- Conversación multi-turno (etiqueta `conversational` y métricas específicas de Chat KL).
- Ejecución local mediante llama.cpp en CUDA, Metal y CPU.
- Soporte de contexto largo: hasta 256K tokens según la tabla de hardware de la model card (32K en el ejemplo de servidor).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en alemán e inglés: el modelo puede gestionar diálogos multi-turno con contexto de hasta 256K tokens, adecuado para despliegues on-premise donde no se quiere enviar datos a la nube.
- Procesamiento de documentos largos en alemán: con ventana de 256K y cuantizaciones Q3_K_M o superiores, se pueden resumir o extraer información de contratos, informes o expedientes extensos.
- Inferencia en estaciones de trabajo con GPU de 48 GB: la cuantización Q3_K_M (36,0 GB) permite cargar el modelo completo con contexto de 256K en una GPU de 48 GB.
- Servicio de generación de texto con llama-server: el ejemplo de la model card (`llama-server -m ... --jinja -ngl 99 -c 32768`) sirve para exponer el modelo como API compatible con endpoints.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas KL y top-1 publicadas permiten seleccionar el nivel de cuantización según el compromiso entre tamaño y fidelidad.
- Despliegue en hardware de consumo con offload parcial: con 24 GB de VRAM y offload a CPU/RAM se puede ejecutar el modelo con contexto de 32K, útil para prototipado y pruebas.
- Fine-tuning o destilación sobre la base cuantizada: aunque el formato GGUF no es el ideal para entrenamiento, las cuantizaciones Q8_0 o Q6_K pueden servir como referencia de evaluación o para extracción de comportamiento.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cada cuantización frente a los pesos originales en BF16 (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Aleman KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona un test cualitativo de 7 preguntas donde BF16 acierta 6.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 24 GB con offload parcial hasta 96 GB para Q8_0 completo (según tabla de la model card).
- GPU recomendadas según la model card:
  - 24 GB: offload, contexto 32K.
  - 48 GB: Q3_K_M (36,0 GB), contexto 256K.
  - 80 GB: Q6_K (61,7 GB), contexto 256K.
  - 96 GB: Q8_0 (80,0 GB), contexto 256K.
- Cabe en GPU de consumo solo con offload parcial: con 24 GB de VRAM se ejecuta con contexto de 32K; el modelo completo no cabe en una RTX 4090 (24 GB) sin offload.
- Opciones de despliegue: llama.cpp (CUDA, Metal, CPU) con build desde el PR #32891; llama-server con flag `--jinja`; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona que existen "rivals" en el fichero BENCHMARKS.md, pero no se incluyen sus nombres ni sus resultados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; las métricas publicadas miden fidelidad frente a BF16, no corrección factual.
- Idiomas: solo alemán e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0, pero sujeta a los términos de la model card original de Aleph-Alpha/Kolibri-1.1, que deben revisarse antes de uso comercial.
- Dependencia de una build no estándar de llama.cpp (PR #32891): la rama master solo carga Kolibri-1, por lo que el despliegue en producción requiere compilar desde ese PR o esperar a su integración.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran una degradación notable en KL y top-1; para uso en producción se recomienda Q4_K_M o superior.
- El tamaño del repositorio (387,7 GB) implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no deben asumirse en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/kolibri-1.1-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #32891 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32891
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
