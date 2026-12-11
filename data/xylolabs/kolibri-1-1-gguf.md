# Xylolabs/Kolibri-1.1-GGUF

## Resumen

Kolibri-1.1-GGUF es la distribución cuantizada en formato GGUF del modelo Aleph-Alpha/Kolibri-1.1, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 75.112.665.344 parámetros totales, entrenado y publicado originalmente por Aleph Alpha, y orientado a generación de texto conversacional en alemán e inglés. Esta versión GGUF resuelve el problema práctico de desplegar un modelo de ese tamaño en hardware heterogéneo: desde una sola RTX 4090 con offload de expertos a CPU hasta una B300 con 288 GB de memoria, pasando por Mac Studio con memoria unificada.

La relevancia de esta ficha radica en dos aspectos. Primero, la cuantización no es un simple reempaquetado: Xylolabs mantiene todas las matrices no-expertas (atención, expertos compartidos, FFN densas de las capas 0 y 1 y embeddings) en Q8_0 y degrada únicamente los tensores de expertos enrutados de las capas centrales, lo que produce archivos más pequeños que los equivalentes de Aleph Alpha con una pérdida de calidad medida y documentada. Segundo, requiere una compilación específica de llama.cpp (PR #32891), ya que la versión master solo carga Kolibri-1 y no Kolibri-1.1.

El paquete incluye ocho niveles de cuantización (de Q8_0 a Q2_K), una importance matrix entrenada sobre 1,49 M tokens de texto alemán e inglés más 0,46 M tokens de chat, y tablas de precisión frente a los pesos BF16 originales. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 75.112.665.344 |
| Parámetros activos | no disponible |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card); 32K en configuraciones con offload |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con importance matrix `.imatrix` |

## Arquitectura y entrenamiento

El modelo base Kolibri-1.1 de Aleph Alpha es un transformer con arquitectura de mezcla de expertos (MoE), según indican las etiquetas y la descripción de la model card. La model card de esta distribución GGUF no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo original, que no forma parte de la información proporcionada. Lo que sí se documenta es la estructura de capas relevante para la cuantización: capas 0 y 1 con FFN densas, expertos compartidos y expertos enrutados en las capas centrales.

La innovación técnica principal de esta distribución es la estrategia de cuantización selectiva. Todos los tensores no-expertos se mantienen en Q8_0, y solo los tensores de expertos enrutados de las capas intermedias bajan un tipo de cuantización. Esto explica que Q6_K, Q5_K_M, Q4_K_M, IQ4_XS y Q3_K_M sean cada uno más pequeños que el archivo homónimo de Aleph Alpha. La importance matrix cubre 1,49 M tokens de alemán e inglés más 0,46 M tokens de chat y un refuerzo de alemán, y se usa para calibrar los niveles cuantizados. El Q8_0 usa el tipo Q8_0 estándar en todos los tensores y contiene los mismos datos que el Q8_0 de Aleph Alpha, con metadatos distintos.

## Capacidades

- Generación de texto conversacional multi-turno en alemán e inglés, con soporte de plantilla de chat vía `--jinja`.
- Razonamiento y respuesta a preguntas, evaluado en la model card mediante pruebas de sentido común (el ejemplo de "Sally tiene 2 hermanas" indica que el BF16 original falla 1 de 7 preguntas).
- Capacidad multilingüe limitada a alemán e inglés; no se documentan otros idiomas.
- Compatibilidad con llama.cpp en CUDA, Metal y CPU, lo que permite despliegue en GPU, Apple Silicon y servidores sin GPU.
- Soporte de contexto largo de hasta 256K tokens en configuraciones con memoria suficiente (con KV cache en f16).
- Modo de razonamiento o "thinking": no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional en alemán para atención al cliente: el modelo gestiona diálogos multi-turno con contexto largo (hasta 256K tokens en configuraciones con 48 GB o más de memoria), lo que permite mantener historiales extensos de conversación sin truncar. La cuantización Q4_K_M (45,48 GB) cabe en una RTX 6000 Ada o en dos GPUs de 24 GB.
- Generación de documentación técnica bilingüe alemán-inglés: con Q5_K_M (53,36 GB) en una H100 de 80 GB se obtiene un equilibrio razonable entre calidad (KL de 0,038642 en WikiText-2) y velocidad, adecuado para pipelines de generación de documentación.
- Procesamiento de contratos y textos legales en alemán: la ventana de 256K tokens permite analizar documentos completos; la cuantización Q6_K (61,72 GB) mantiene un top-1 del 92,86% en alemán, cercano al Q8_0.
- Despliegue en estaciones de trabajo Apple Silicon: con un Mac Studio M5 Max o Ultra (128-256 GB de memoria unificada) se puede ejecutar Q8_0 (79,95 GB) con contexto de 256K, útil para desarrollo local y prototipado sin GPU dedicada.
- Servicio de generación de texto en CPU con offload de expertos: en una RTX 4090 o 5090 (24-32 GB) se ejecuta Q4_K_M con `--n-cpu-moe 50`, manteniendo los pesos de expertos en RAM del sistema y 32K de contexto, lo que permite ofrecer inferencia local a bajo coste.
- Evaluación comparativa de cuantizaciones: el paquete incluye ocho niveles con métricas de KL y top-1 frente a BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización selectiva en modelos MoE de 75B.
- Investigación en lingüística computacional alemana: la importance matrix incluye un refuerzo específico de alemán, y las métricas de KL en alemán permiten seleccionar el nivel de cuantización adecuado para tareas de análisis morfosintáctico o generación controlada.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente a los pesos BF16 originales, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación.

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Alemán KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 79,95 GB | 0,033185 | 93,09% | 0,027771 | 93,78% | 0,033388 | 92,47% | 0,022904 | 93,71% |
| Q6_K | 61,72 GB | 0,037349 | 92,38% | 0,029260 | 93,84% | 0,033871 | 92,59% | 0,023578 | 92,86% |
| Q5_K_M | 53,36 GB | 0,038642 | 92,38% | 0,035284 | 93,35% | 0,036133 | 92,55% | 0,024266 | 93,12% |
| Q4_K_M | 45,48 GB | 0,042334 | 91,57% | 0,039790 | 92,90% | 0,042232 | 91,39% | 0,029751 | 92,49% |
| Q4_K_S | 42,75 GB | 0,043994 | 91,62% | 0,039677 | 92,53% | 0,042005 | 91,45% | 0,033432 | 92,02% |
| IQ4_XS | 40,14 GB | 0,050141 | 90,99% | 0,039278 | 92,88% | 0,045060 | 91,08% | 0,037808 | 91,72% |
| Q3_K_M | 35,96 GB | 0,060112 | 89,98% | 0,047926 | 91,47% | 0,055180 | 89,82% | 0,046146 | 90,92% |
| Q2_K | 27,54 GB | 0,109661 | 85,93% | 0,082128 | 87,53% | 0,100483 | 86,69% | 0,089554 | 85,96% |

Nota: el BF16 original acierta 6 de 7 preguntas de una prueba de sentido común (falla la de "Sally tiene 2 hermanas"). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del archivo. Q2_K requiere 27,54 GB, Q4_K_M 45,48 GB, Q8_0 79,95 GB. Con KV cache en f16, el contexto de 256K exige memoria adicional no cuantificada en la tabla.
- GPU recomendadas: RTX 4090 / 3090 (24 GB) y RTX 5090 (32 GB) con offload de expertos a CPU; RTX 6000 Ada o 2×24 GB (48 GB) para Q3_K_M con 256K de contexto; H100 (80 GB) para Q6_K; RTX PRO 6000 Blackwell (96 GB), B200 (192 GB) y B300 (288 GB) para Q8_0.
- Cabe en GPU de consumo: sí, con offload. En RTX 4090/3090 (24 GB) y RTX 5090 (32 GB) se ejecuta Q4_K_M con `--n-cpu-moe 50` y 32K de contexto, manteniendo los expertos en RAM del sistema.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB) ejecutan Q8_0 con 256K de contexto.
- Opciones de despliegue: llama.cpp compilado desde el PR #32891, con `llama-server`, `--jinja`, `-ngl 99` y `--n-cpu-moe` para offload. No se documentan vLLM, TGI, Ollama ni otros motores en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con modelos de la misma categoría (MoE de ~75B, licencia permisiva, alemán/inglés). La model card menciona "rivals" en BENCHMARKS.md, pero ese archivo no forma parte de la información proporcionada. Se indica "no disponible" para la comparativa de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1.1-GGUF (Xylolabs) | 75,1B | 256K | Apache 2.0 | GGUF | Hugging Face |
| Aleph-Alpha/Kolibri-1.1 (original) | 75,1B | no disponible | Apache 2.0 | safetensors (BF16) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a alemán e inglés; no se documenta soporte de castellano ni de otros idiomas, por lo que el rendimiento fuera de esos dos idiomas es incierto.
- Riesgo de alucinación inherente a los modelos generativos; la model card no documenta evaluaciones de factualidad ni de sesgo.
- El BF16 original falla 1 de 7 preguntas de una prueba de sentido común simple, lo que sugiere limitaciones en razonamiento básico que la cuantización puede agravar en niveles bajos (Q2_K baja a 85,93% de top-1 en WikiText-2).
- Requiere una compilación específica de llama.cpp (PR #32891); la versión master solo carga Kolibri-1, no Kolibri-1.1. Esto complica el despliegue en producción y exige mantenimiento de la build.
- Los archivos Q8_0 y Q6_K están divididos en dos partes; es necesario iniciar la carga por la primera parte.
- El contexto de 256K solo es alcanzable con 48 GB o más de memoria; en GPUs de 24-32 GB con offload el contexto práctico es de 32K.
- Licencia Apache 2.0, pero sujeta a los términos de la model card original de Aleph Alpha; conviene revisar el NOTICE y las condiciones del modelo base antes de uso comercial.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento, por lo que no debe asumirse su disponibilidad en producción.
- El repositorio ocupa 387,7 GB, lo que exige espacio de almacenamiento considerable si se descargan varios niveles de cuantización.

## Enlaces

- Hugging Face (esta distribución): https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/32891
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado, no incluido en la información): https://huggingface.co/Xylolabs/Kolibri-1.1-GGUF/blob/main/BENCHMARKS.md
