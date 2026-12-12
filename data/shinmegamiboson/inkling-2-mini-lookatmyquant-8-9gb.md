# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-8.9GB es una cuantización agresiva del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mezcla de expertos (MoE) de 26.4B parámetros totales y 5.4B activos por token, distribuido por el usuario shinmegamiboson mediante la herramienta LookAtMyQuant v4. El resultado compila los 18.89 GB de pesos nativos en texto (BF16) a 8.849 GB, es decir, 2.72 bits por parámetro de texto, manteniendo intacta la torre de visión en BF16 (636.6 MB) para un total de 9.485 GB en disco.

La relevancia de esta ficha reside en que demuestra que es posible reducir un modelo MoE de 26B a menos de 9 GB con una divergencia KL controlada frente al profesor original: 0.0348 nats/token en inglés general, 0.0497 en 13 idiomas y 0.0296 en trazas de razonamiento retenidas. Frente a la build v5 previa del mismo tamaño, la v4 reduce la KL multilingüe un 21% y elimina por completo el adaptador de steering de 121.8 MB.

El modelo está pensado para inferencia en Apple Silicon (MLX) y NVIDIA CUDA, con soporte de decodificación especulativa sin pérdida mediante un drafter DSpark de 4 bits de 179 MB. La licencia es Apache 2.0 y el pipeline es text-generation con capacidades conversacionales y multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de 24 capas físicas y 48 visitas lógicas; torre de visión BF16 independiente |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B por token (48 visitas lógicas de capa) |
| Longitud de contexto | no disponible (la model card menciona evaluación multi-needle a 16K, sin declarar ventana oficial) |
| Tipos de cuantizacion | LookAtMyQuant v4 RCO one-shot con passthrough NVFP4 en buckets de expertos sensibles; 2.72 bits/parámetro de texto; torre de visión en BF16 sin tocar |
| Idiomas soportados | en, multilingual (evaluación KL sobre 13 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | formato propietario de la librería `trellis` / `lookatmyquant` (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con un diseño de bucle recurrente: 24 capas físicas que se visitan hasta 48 veces lógicas por token, con 5.4B parámetros activos de un total de 26.4B. Incorpora una torre de visión separada en BF16 (636.6 MB) que se preserva intacta en todas las cuantizaciones de la familia. La model card no detalla la composición exacta del dataset de preentrenamiento ni si hubo RLHF o DPO; solo se menciona que la calibración de la cuantización se hizo sobre secuencias verificadas contra fugas de datos (leak-checked) de prosa en inglés, código, 13 idiomas y trazas de razonamiento on-policy.

La innovación técnica clave es el método LookAtMyQuant v4, que compila el modelo desde una librería candidata compartida de 24 capas y 48 visitas. En el bucle recurrente (capas 6-17) cada capa física acumula curvatura de Hessiano a través de las tres visitas en lugar de aproximarla solo desde la pasada cero, y la Rate-Constrained Optimization multi-visita asigna anchos de bit de forma conjunta entre embeddings, proyecciones de atención, cabeza de salida y buckets de expertos bajo un tope exacto de bytes de texto. El resultado es una cuantización one-shot sin adaptador de steering, con passthrough NVFP4 nativo en los expertos más sensibles.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de cadena larga con modo de pensamiento de alto esfuerzo (hasta 8.192 tokens de techo en la evaluación).
- Razonamiento matemático y resolución de problemas tipo AIME, MATH-500 y MMLU-Pro.
- Generación y comprensión de código, con KL de 0.0695 nats/token en la clase `code`.
- Tool calling y function calling (clase `tools`, KL de 0.1617 nats/token, la más degradada).
- Comportamiento agéntico multi-paso (clase `agentic`, KL de 0.1031 nats/token).
- Capacidades multilingües sobre 13 idiomas.
- Visión: respuesta a preguntas visuales (4/4 en la evaluación VQA reportada), con torre BF16 intacta.
- Decodificación especulativa sin pérdida mediante drafter DSpark de 4 bits (179 MB).

## Casos de uso

- Razonamiento matemático asistido: el modelo resuelve problemas de competición (AIME, MATH-500) con modo de pensamiento de alto esfuerzo y techo de 8.192 tokens, adecuado para tutores o verificación de soluciones paso a paso.
- Generación de código en pipelines de CI/CD: con tool calling y KL baja en la clase `code`, puede integrarse en flujos de revisión automática, generación de tests o parches sugeridos.
- Agentes autónomos multi-paso: la clase `agentic` mantiene una KL de 0.1031 nats/token, suficiente para orquestar llamadas a herramientas en entornos controlados con verificación humana.
- Asistente conversacional multilingüe: cubre 13 idiomas con KL de 0.0497 nats/token, útil para atención al cliente en mercados europeos.
- Análisis de documentos con imágenes: la torre de visión BF16 intacta permite VQA sobre capturas, diagramas o formularios escaneados sin degradación por cuantización.
- Despliegue en estaciones de trabajo Apple Silicon: con 8.849 GB de pesos de texto y soporte MLX, cabe en Macs con 16 GB de memoria unificada o más, permitiendo prototipado local sin GPU dedicada.
- Evaluación de cuantizaciones y reproducibilidad de investigación: la familia de builds (3.9, 4.7, 5.4, 8.9, 11.2, 12.8 GB) permite estudiar la curva calidad-tamaño con métricas KL publicadas.

## Benchmarks y rendimiento

La model card no publica resultados absolutos estándar (MMLU, HumanEval, GSM8K) para esta build de 8.9 GB. Sí reporta divergencia KL frente al profesor BF16 y un conjunto de resultados del tier de 5.4 GB v4 (no de este archivo) que se incluye como referencia del método:

| Metrica | Original BF16 | 12.8 GB | 11.2 GB | 8.9 GB (este) |
|---|---:|---:|---:|---:|
| Tamano texto (GB) | 18.89 | 12.739 | 11.159 | 8.849 |
| Bits por parametro | 5.80 | 3.91 | 3.42 | 2.72 |
| KL ingles general (nats) | 0.0000 | 0.0106 | 0.0166 | 0.0348 |
| KL 13 idiomas (nats) | 0.0000 | 0.0159 | 0.0243 | 0.0497 |
| KL 6 clases con plantilla (nats) | 0.0000 | 0.0597 | 0.0741 | 0.0930 |
| KL thinking retenido (nats) | 0.0000 | 0.0101 | 0.0151 | 0.0296 |

Desglose por clase del tier de 8.9 GB (KL en nats/token): razonamiento 0.0552, multilingüe 0.0845, prosa 0.0839, agéntico 0.1031, código 0.0695, tool calling 0.1617.

Resultados del tier de 5.4 GB v4 (referencia del método, no de este archivo) sobre 1.206 items con pensamiento de alto esfuerzo: 938/1.206 resueltos (77.8%) frente a 766/1.206 (63.5%) en v5; AIME 48.3%, GPQA 46.0%, MATH-500 77.5%, MMLU-Pro 74.5%, recall multi-needle a 16K 16/16. No se han publicado resultados de benchmarks absolutos para el tier de 8.9 GB en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~9.5 GB en disco total; en inferencia se recomienda al menos 12-16 GB de memoria para KV cache FP16 y overhead de runtime.
- GPU NVIDIA: la model card indica que en GPUs con 16 GB de VRAM o más, `lamq` activa `--global-kv auto` (KV en FP16 si hay margen, o `k2v1` de dos niveles si la memoria aprieta). A100, H100, L40S y RTX 4090 (24 GB) son adecuadas; RTX 4080 (16 GB) entra en el límite.
- Apple Silicon: soporte MLX; Macs con 16 GB de memoria unificada o más pueden ejecutarlo.
- Consumer GPU: sí, en RTX 4090, 4080 y equivalentes con 16 GB o más.
- Despliegue: librería `lookatmyquant >= 0.8.0` (comandos `lamq generate` y `lamq chat`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: drafter DSpark de 4 bits (179 MB) para aceleración sin pérdida; en CUDA con contexto largo se recomienda omitir el drafter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant-8.9GB | 26.4B totales / 5.4B activos | no disponible | Apache 2.0 | Hugging Face, runtime `lookatmyquant` | 2.72 bits/param, vision BF16 intacta |
| Inkling-2-Mini-LookAtMyQuant-12.8GB | 26.4B / 5.4B | no disponible | Apache 2.0 | Hugging Face | 3.91 bits/param, KL 13 idiomas 0.0159 |
| Inkling-2-Mini-LookAtMyQuant-5.4GB | 26.4B / 5.4B | no disponible | Apache 2.0 | Hugging Face | 1.65 bits/param, requiere QAD, KL 13 idiomas 0.1657 |
| thinkingmachines/Inkling-2-Mini (BF16) | 26.4B / 5.4B | no disponible | Apache 2.0 | Hugging Face | Profesor original, 18.89 GB de texto |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2.72 bits introduce divergencia medible: KL de 0.0348 nats/token en inglés y 0.0497 en 13 idiomas frente al BF16. Aceptable para muchas tareas, pero no despreciable en producción sensible.
- Tool calling es la clase más degradada (KL 0.1617 nats/token), más del doble que razonamiento (0.0552); conviene validar exhaustivamente flujos de function calling antes de desplegar.
- La clase agéntica también sufre (KL 0.1031), lo que puede traducirse en errores acumulados en cadenas multi-paso largas.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificarlo en dominios poco representados en la calibración.
- La model card no documenta sesgos conocidos ni evaluación de seguridad; se desconoce el comportamiento en dominios sensibles.
- Requiere la librería propietaria `lookatmyquant` (instalación desde GitHub); no hay pesos en safetensors ni GGUF estándar, lo que limita la portabilidad a vLLM, llama.cpp u otros runtimes convencionales.
- El formato de pesos es específico de `trellis`/`lookatmyquant`; migrar a otro stack exige reconversión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la toolchain deben verificarse por separado.
- En CUDA con contexto largo se recomienda desactivar el drafter especulativo, lo que reduce el throughput.
- No se declara ventana de contexto oficial; la evaluación multi-needle a 16K no equivale a un contexto máximo garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark 4-bit: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12.8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 5.4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio de la herramienta: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio web del proyecto: https://lookatmyquant.com
