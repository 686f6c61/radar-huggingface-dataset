# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-5.4GB es una cuantización extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.4B parámetros totales y 5.4B activos. El autor de la cuantización es shinmegamiboson, que aplica su método propietario LookAtMyQuant v4 para comprimir los 18.89 GB de pesos nativos en BF16 hasta 5.378 GB, lo que equivale a 1.65 bits por parámetro de texto. El resultado se distribuye junto con la torre de visión BF16 intacta de 636.6 MB, sumando 6.014 GB en disco.

El problema que resuelve es claro: permitir ejecutar un modelo MoE de 26.4B parámetros con capacidades de razonamiento, código, matemáticas y visión en hardware de consumo, tanto en Apple Silicon como en GPUs NVIDIA con 16 GB de VRAM o más. La compresión se logra mediante una combinación de optimización con restricción de tasa (RCO) en múltiples pasadas y un proceso de cuantización consciente de la cuantización (QAD) de 160 pasos con presupuesto de bytes cero.

La relevancia actual del modelo radica en su relación entre compresión y degradación: frente a la compilación anterior de 5.4 GB (v5), esta versión reduce la divergencia KL en 13 idiomas un 38% (de 0.2662 a 0.1657 nats/token) y alcanza 0.1107 nats/token en trazas de pensamiento reservadas. En la evaluación completa de 1.206 ítems resuelve el 77.8%, frente al 63.5% de la versión v5 y el 81.4% del profesor BF16 sin tocar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente de 3 pasadas (capas 6-17) y 48 visitas lógicas de capa; torre de visión BF16 |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B (a lo largo de 48 visitas lógicas de capa) |
| Longitud de contexto | no disponible (la evaluación usa un techo de 8.192 tokens y una prueba de recall multi-aguja de 16K) |
| Tipos de cuantizacion | LookAtMyQuant v4 (RCO multi-visita + QAD de 160 pasos), 1.65 bits por parámetro de texto; drafter especulativo de 4 bits opcional |
| Idiomas soportados | inglés y multilingüe (la evaluación KL cubre 13 idiomas; la model card declara `en` y `multilingual`) |
| Licencia | apache-2.0 |
| Formato de pesos | artefactos empaquetados para el runtime `lookatmyquant` (no safetensors ni GGUF estándar); torre de visión en BF16 |
| Tamano en disco | 5.378 GB de pesos de texto + 636.6 MB de visión = 6.014 GB totales (repo de 27.2 GB por los artefactos adicionales) |
| Runtime requerido | `lookatmyquant >= 0.8.0` |
| Plataformas | Apple Silicon (MLX) y NVIDIA CUDA |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.4B parámetros totales y 5.4B activos, organizado en un bucle recurrente de tres pasadas sobre las capas 6 a 17, lo que genera 48 visitas lógicas de capa. La cuantización no modifica la topología: compila una biblioteca candidata compartida de 24 capas y 48 visitas, calibrada sobre secuencias verificadas contra fugas de datos que incluyen prosa en inglés, código, 13 idiomas y trazas de pensamiento generadas on-policy.

El método LookAtMyQuant v4 aplica dos técnicas combinadas. Por un lado, RCO multi-visita asigna de forma conjunta anchos de bits entre embeddings, proyecciones de atención, cabeza de salida y buckets de expertos bajo un límite exacto de bytes de texto; en las tres pasadas del bucle recurrente, cada capa física acumula curvatura de Hessiana a través de las tres visitas en lugar de aproximarla solo desde la pasada cero. Por otro, un QAD de 160 pasos con presupuesto de bytes cero refina los pesos cuantizados por debajo de los dos bits por parámetro, donde las tres pasadas del bucle amplifican el error de cuantización puro. La torre de visión se mantiene en BF16 sin tocar.

## Capacidades

- Generación de texto conversacional y de prosa en inglés y multilingüe.
- Razonamiento de alta exigencia con modo de pensamiento (etiquetas think) y esfuerzo configurable.
- Resolución de problemas matemáticos y de concurso (AIME, MATH-500, GSM8K).
- Generación y reparación de código (HumanEval en modo con y sin pensamiento).
- Llamada a herramientas y function calling, con la clase `tools` evaluada explícitamente en la tabla KL.
- Comportamiento agéntico multi-paso (clase `agentic` evaluada con KL de 0.1671 nats/token).
- Comprensión de imágenes mediante la torre de visión BF16 conservada.
- Recuperación de contexto largo: 100% en la prueba de 16K multi-needle recall (16/16).
- Decodificación especulativa sin pérdida opcional mediante el drafter DSpark de 4 bits (179 MB).

## Casos de uso

- Asistente de razonamiento matemático en local: con 96.0% en GSM8K y 77.5% en MATH-500 en modo de alto esfuerzo, el modelo sirve para tutores o verificadores de problemas que deben ejecutarse sin conexión en un portátil Apple Silicon o una RTX 4090.
- Generación de código en pipelines de CI/CD: el 92.1% en HumanEval (idéntico con y sin pensamiento) y el soporte de tool calling permiten integrarlo en tareas de autocompletado, generación de tests y revisión automática de parches.
- Atención al cliente multilingüe: la evaluación KL sobre 13 idiomas (0.1657 nats/token) y la clase `multilingual` (0.1215) respaldan conversaciones multi-turno en varios idiomas con un coste de memoria de 6 GB.
- Agentes autónomos con herramientas: la clase `agentic` y `tools` están medidas específicamente; el modelo puede encadenar llamadas a APIs y razonamiento multi-paso en entornos con VRAM limitada.
- Análisis de documentos con imágenes: la torre de visión BF16 intacta permite responder preguntas sobre capturas, diagramas o formularios sin degradación por cuantización en el componente visual.
- Procesamiento de contexto largo en local: el 100% en recall de 16K multi-needle lo hace apto para resumir contratos, informes o hilos de conversación extensos en hardware de consumo.
- Despliegue en portátiles Apple Silicon: el runtime `lamq` con backend MLX permite chat interactivo con decodificación especulativa sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación completa de 1.206 ítems en 9 suites, con techo de 8.192 tokens, temperatura 1.0 en suites de pensamiento de alto esfuerzo y greedy en las demás. Artefactos empaquetados verificados contra el runtime CUDA nativo.

| Suite (ítems) | BF16 sin tocar (18.89 GB) | LookAtMyQuant v4 5.4 GB | v5 5.4 GB anterior | Majorana-1 (5.59 GB) |
|---|---:|---:|---:|---:|
| AIME (60, alto esfuerzo) | 53.3% (32/60) | 48.3% (29/60) | 10.0% (6/60) | 48.3% (29/60) |
| MATH-500 (200, alto esfuerzo) | 77.0% (154/200) | 77.5% (155/200) | 62.0% (124/200) | 78.0% (156/200) |
| GPQA (198, alto esfuerzo) | 57.6% (114/198) | 46.0% (91/198) | 18.7% (37/198) | 54.0% (107/198) |
| HumanEval (164, alto esfuerzo) | 97.6% (160/164) | 92.1% (151/164) | 83.5% (137/164) | 96.3% (158/164) |
| MMLU-Pro (200, alto esfuerzo) | 75.5% (151/200) | 74.5% (149/200) | 58.0% (116/200) | 73.0% (146/200) |
| GSM8K (200, alto esfuerzo) | 96.0% (192/200) | 96.0% (192/200) | 93.5% (187/200) | 97.0% (194/200) |
| HumanEval (164, sin pensamiento) | 97.0% (159/164) | 92.1% (151/164) | 86.0% (141/164) | 93.9% (154/164) |
| Recall multi-needle 16K (16) | 100.0% (16/16) | 100.0% (16/16) | 87.5% (14/16) | 100.0% (16/16) |
| VQA de visión (4) | 100.0% (4/4) | 100.0% (4/4) | 100.0% (4/4) | 100.0% (4/4) |
| Total resuelto (1.206) | 81.4% (982/1.206) | 77.8% (938/1.206) | 63.5% (766/1.206) | 79.9% (964/1.206) |

Divergencia KL por clase de plantilla de chat (5.4 GB, nats/token):

| Clase | KL |
|---|---:|
| Media de 6 clases | 0.1591 |
| Razonamiento | 0.0822 |
| Multilingüe | 0.1215 |
| Prosa | 0.1474 |
| Agéntico | 0.1671 |
| Código | 0.2026 |
| Tool calling | 0.2338 |

## Requisitos de hardware

- VRAM estimada: 6.014 GB en disco (5.378 GB de texto + 0.637 GB de visión); con caché KV en FP16 el consumo crece según la longitud de contexto. En GPUs NVIDIA de 16 GB o más, `lamq` activa `--global-kv auto` y conmuta a caché KV de dos niveles `k2v1` cuando falta margen.
- GPU recomendadas: NVIDIA con 16 GB o más (RTX 4090, RTX 4080, A100, H100) para CUDA; Apple Silicon con backend MLX.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más; también en equipos Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: runtime `lookatmyquant >= 0.8.0` (`lamq generate`, `lamq chat`), con drafter especulativo opcional de 4 bits para decodificación sin pérdida. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Para contextos largos en CUDA se recomienda omitir `--drafter`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Total resuelto (1.206) | Licencia |
|---|---|---:|---|---:|---|
| Inkling-2-Mini LookAtMyQuant v4 5.4 GB | 26.4B totales / 5.4B activos | 6.014 GB | no disponible | 77.8% | apache-2.0 |
| Inkling-2-Mini LookAtMyQuant v5 5.4 GB | 26.4B totales / 5.4B activos | 5.38 GB | no disponible | 63.5% | apache-2.0 |
| Majorana-1 | no disponible | 5.59 GB | no disponible | 79.9% | no disponible |
| Inkling-2-Mini BF16 (profesor) | 26.4B totales / 5.4B activos | 18.89 GB | no disponible | 81.4% | apache-2.0 |

## Limitaciones y advertencias

- La cuantización a 1.65 bits por parámetro introduce degradación medible: la KL general en inglés es 0.1169 nats/token y la de 13 idiomas 0.1657, frente a 0.0106 y 0.0159 en la compilación de 12.8 GB.
- La clase `tool calling` es la más afectada (KL 0.2338 nats/token) y `code` la segunda (0.2026); conviene validar estas rutas antes de usarlas en producción.
- GPQA cae del 57.6% al 46.0% y AIME del 53.3% al 48.3% respecto al profesor BF16, con una pérdida de 4.4 puntos en el total de 1.206 ítems.
- La model card declara inglés y multilingüe, pero el campo `language` de Hugging Face solo lista `en`; el soporte real de otros idiomas no está cuantificado más allá de la KL de 13 idiomas.
- Requiere el runtime propietario `lookatmyquant`; no hay pesos en safetensors ni GGUF estándar, lo que limita la portabilidad a vLLM, llama.cpp u Ollama.
- El repo ocupa 27.2 GB aunque el artefacto principal sean 6.014 GB, por los artefactos adicionales empaquetados.
- Riesgo de alucinación inherente al modelo base; la cuantización agresiva puede amplificarlo en tareas de razonamiento de alta dificultad.
- Licencia apache-2.0, que permite uso comercial, pero se recomienda verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del proyecto: https://lookatmyquant.com
- Drafter especulativo 4-bit: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Cuantización 12.8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Cuantización 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Cuantización 8.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Cuantización 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Cuantización 3.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
