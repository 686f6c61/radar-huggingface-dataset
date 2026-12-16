# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-8.9GB es una cuantizacion extrema del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario shinmegamiboson bajo el metodo LookAtMyQuant v4. El modelo original es un transformer MoE de 26.4B parametros totales con 5.4B activos repartidos en 48 visitas logicas de capa (una biblioteca compartida de 24 capas con un bucle recurrente de tres pasadas en las capas 6-17). Esta version comprime los 18.89 GB de pesos nativos en texto a 8.849 GB (8.24 GiB, 2.72 bits por parametro) manteniendo intacta la torre de vision BF16 de 636.6 MB, para un total de 9.485 GB en disco.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 26.4B parametros con capacidades de razonamiento, codigo, tool calling y vision en hardware de consumo, tanto en Apple Silicon (via MLX) como en NVIDIA CUDA (via Triton). El metodo combina optimizacion con restriccion de tasa (RCO) en una sola pasada, passthrough nativo de NVFP4 en los buckets de expertos mas sensibles y decodificacion especulativa sin perdida mediante un drafter DSpark de 179 MB en 4 bits.

El modelo esta orientado a generacion de texto conversacional y multilingue (13 idiomas evaluados), con soporte de modo de razonamiento de alto esfuerzo y trazas de pensamiento, y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE recurrente (biblioteca compartida de 24 capas, 48 visitas logicas, bucle de tres pasadas en capas 6-17) |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | 5.4B |
| Longitud de contexto | no disponible (la evaluacion menciona recall multi-needle a 16K, pero no se declara la ventana maxima oficial) |
| Tipos de cuantizacion | LookAtMyQuant v4 RCO one-shot + NVFP4 passthrough (2.72 bits/parametro en texto); torre de vision en BF16 sin tocar; drafter DSpark en 4 bits |
| Idiomas soportados | Ingles y multilingue (evaluado en 13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios del runtime LookAtMyQuant (libreria `trellis`), compatibles con MLX y CUDA/Triton; no se indica GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer MoE con 26.4B parametros totales y 5.4B activos. Su rasgo distintivo es una arquitectura recurrente: una biblioteca compartida de 24 capas fisicas que se visitan 48 veces en total, con un bucle de tres pasadas sobre las capas 6-17. Esta compresion estructural reduce el numero de capas fisicas manteniendo profundidad efectiva. El modelo incluye ademas una torre de vision BF16 de 636.6 MB, lo que le confiere capacidades de respuesta a preguntas visuales (4/4 en la evaluacion citada).

El proceso de cuantizacion LookAtMyQuant v4 calibra una biblioteca candidata de 24 capas y 48 visitas sobre secuencias filtradas contra fugas (leak-checked) de prosa en ingles, codigo, 13 idiomas y trazas de pensamiento on-policy. En el bucle recurrente de tres pasadas, cada capa fisica acumula curvatura Hessiana a lo largo de las tres visitas en lugar de aproximarla solo desde la pasada cero. La optimizacion con restriccion de tasa (RCO) reparte de forma conjunta los anchos de bits entre embeddings, proyecciones de atencion, cabeza de salida y buckets de expertos bajo un limite exacto de bytes de texto. En los tiers de 8.9, 11.2 y 12.8 GB, el passthrough nativo de NVFP4 en los buckets de expertos mas sensibles mejora la divergencia KL en 13 idiomas entre un 21% y un 24% respecto a builds v5 previos, y elimina por completo el adaptador de steering de 121.8 MB. No se dispone de datos sobre el dataset de preentrenamiento original, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue (13 idiomas evaluados).
- Razonamiento de cadena larga con modo de pensamiento de alto esfuerzo (hasta 8.192 tokens de techo en evaluacion).
- Generacion de codigo y resolucion de problemas matematicos (evaluado en MATH-500, AIME, MMLU-Pro, GPQA).
- Tool calling y function calling (clase `tools` evaluada con KL de 0.1617 nats/token).
- Comportamiento agente y razonamiento multi-paso (clase `agentic` evaluada).
- Capacidades de vision: respuesta a preguntas visuales con la torre BF16 intacta (4/4 en la evaluacion citada).
- Recuerdo de contexto largo: 16/16 en recall multi-needle a 16K.
- Decodificacion especulativa sin perdida mediante el drafter DSpark de 179 MB en 4 bits (opcional en Apple Silicon).
- Etiquetas think para trazas de razonamiento (mencionadas en la model card).

## Casos de uso

- Asistente de codigo en local: el modelo soporta generacion de codigo y tool calling, y con 8.9 GB de pesos puede ejecutarse en un portatil con GPU de consumo o Apple Silicon, integrándose en editores o pipelines de CI/CD para autocompletado y revision de parches.
- Razonamiento matematico asistido: con modo de pensamiento de alto esfuerzo y techo de 8.192 tokens, es adecuado para resolver problemas de MATH-500 o AIME en entornos sin acceso a API externa, por ejemplo en aulas o entornos air-gapped.
- Agente autonomo de multiples pasos: la clase `agentic` y el soporte de tool calling permiten construir agentes que planifican, llaman a herramientas y verifican resultados, con la ventaja de que todo el modelo cabe en memoria unificada de un Mac o en una GPU de 12-16 GB.
- Analisis de documentos con imagenes: la torre de vision BF16 intacta permite responder preguntas sobre capturas, diagramas o documentos escaneados sin perder calidad visual respecto al modelo original.
- Atencion al cliente multilingue: el modelo cubre 13 idiomas y mantiene recall multi-needle a 16K, lo que lo hace apto para conversaciones multi-turno con historial largo en varios idiomas.
- Procesamiento de codigo en produccion con presupuesto de memoria ajustado: al comprimir 18.89 GB a 8.849 GB, permite desplegar un MoE de 26.4B en servidores con GPU de 12 GB, reduciendo coste de infraestructura frente al modelo BF16.
- Evaluacion de tecnicas de cuantizacion: los tiers publicados (3.9, 4.7, 5.4, 8.9, 11.2 y 12.8 GB) con sus metricas KL permiten estudiar el compromiso entre tamano y fidelidad en modelos MoE recurrentes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) para esta version de 8.9 GB. En su lugar reporta divergencia KL frente al profesor BF16 sin tocar, y resultados de una suite de evaluacion de 1.206 items para el tier de 5.4 GB (no para el de 8.9 GB).

Divergencia KL (nats/token) frente al profesor BF16:

| Build | Tamano texto (GB) | Bits/param | KL ingles general | KL 13 idiomas | KL 6 clases | KL thinking |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18.89 | 5.80 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| LookAtMyQuant 12.8 GB | 12.739 | 3.91 | 0.0106 | 0.0159 | 0.0597 | 0.0101 |
| LookAtMyQuant 11.2 GB | 11.159 | 3.42 | 0.0166 | 0.0243 | 0.0741 | 0.0151 |
| **Este archivo (8.9 GB)** | **8.849** | **2.72** | **0.0348** | **0.0497** | **0.0930** | **0.0296** |
| LookAtMyQuant 5.4 GB | 5.378 | 1.65 | 0.1169 | 0.1657 | 0.1591 | 0.1107 |
| LookAtMyQuant 4.7 GB | 4.716 | 1.45 | 0.1735 | 0.2518 | 0.1987 | 0.1506 |
| LookAtMyQuant 3.9 GB | 3.846 | 1.18 | 0.2590 | 0.3935 | 0.2467 | 0.2469 |

Desglose por clase del tier de 8.9 GB (KL media de 6 clases: 0.0930 nats/token):

| Clase | KL (nats/token) |
|---|---:|
| Razonamiento | 0.0552 |
| Multilingue | 0.0845 |
| Prosa | 0.0839 |
| Agentico | 0.1031 |
| Codigo | 0.0695 |
| Tool calling | 0.1617 |

Resultados de la suite de 1.206 items para el tier de 5.4 GB v4 (no para el de 8.9 GB), con pensamiento de alto esfuerzo y techo de 8.192 tokens: 938/1.206 resueltos (77.8%) frente a 766/1.206 (63.5%) de la version v5. Mejoras destacadas: AIME 10.0% a 48.3%, GPQA 18.7% a 46.0%, MATH-500 62.0% a 77.5%, MMLU-Pro 58.0% a 74.5%, recall multi-needle 16K de 14/16 a 16/16. Vision: 4/4 en VQA en todos los tiers en memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9.5 GB en disco (8.849 GB de texto + 636.6 MB de torre de vision). Con cache KV y overhead del runtime, se recomienda al menos 12 GB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA con soporte CUDA y Triton (el runtime elige el formato de cache KV segun la memoria disponible); Apple Silicon via MLX. GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080) son suficientes para el modelo en memoria; A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM, y en Macs con 16 GB o mas de memoria unificada.
- Opciones de despliegue: runtime propio LookAtMyQuant (`lamq generate`, `lamq chat`) con soporte MLX y CUDA; drafter DSpark opcional para decodificacion especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona decodificacion especulativa sin perdida con el drafter de 179 MB, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant 8.9 GB (este) | 26.4B totales / 5.4B activos | no disponible | Apache 2.0 | Hugging Face, runtime LookAtMyQuant | 2.72 bits/param, vision BF16 intacta |
| Inkling-2-Mini-LookAtMyQuant 12.8 GB | 26.4B / 5.4B | no disponible | Apache 2.0 | Hugging Face | 3.91 bits/param, KL 13 idiomas 0.0159 |
| Inkling-2-Mini-LookAtMyQuant 5.4 GB | 26.4B / 5.4B | no disponible | Apache 2.0 | Hugging Face | 1.65 bits/param, KL 13 idiomas 0.1657 |
| Inkling-2-Mini BF16 (profesor) | 26.4B / 5.4B | no disponible | Apache 2.0 | Hugging Face | 18.89 GB texto + 636.6 MB vision |

No se dispone de datos sobre otros modelos de la misma categoria (MoE de ~26B con vision y razonamiento) en la informacion proporcionada, por lo que no se incluye comparativa con alternativas externas.

## Limitaciones y advertencias

- La cuantizacion a 2.72 bits/parametro introduce divergencia respecto al profesor BF16: KL de 0.0348 en ingles general y 0.0497 en 13 idiomas, con un pico de 0.1617 en la clase de tool calling, que es la mas degradada.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion para esta version cuantizada; la degradacion en tool calling sugiere precaucion en flujos agenticos con llamadas a herramientas criticas.
- El modelo base es de noviembre de 2026 y la cuantizacion de diciembre de 2026; no hay historial de mantenimiento ni garantias de soporte a largo plazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el runtime LookAtMyQuant se instala desde un repositorio GitHub (`ShinMegamiBoson/lookatmyquant`) cuya licencia no se detalla en la informacion disponible; conviene verificarla antes de uso en produccion.
- El formato de pesos es propietario del runtime LookAtMyQuant (libreria `trellis`), no GGUF ni safetensors estandar; esto limita la portabilidad a vLLM, llama.cpp, Ollama u otros servidores.
- La longitud de contexto oficial no esta declarada; aunque se evalua recall a 16K, no se debe asumir una ventana mayor sin verificacion.
- Los benchmarks de la suite de 1.206 items corresponden al tier de 5.4 GB, no al de 8.9 GB; no hay resultados de tareas completas para esta version concreta.
- La torre de vision se mantiene en BF16 (636.6 MB) y no se cuantiza, por lo que el ahorro de memoria no aplica a la parte visual.
- El modelo se distribuye como cuantizacion de terceros (shinmegamiboson), no por el desarrollador original (thinkingmachines); la calidad y el soporte dependen del autor de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Tier 12.8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Tier 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Tier 5.4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Tier 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Tier 3.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
