# OpenDeaf/OpenDeaf1-4B

## Resumen
OpenDeaf1-4B es un adaptador LoRA sobre Qwen/Qwen3.5-4B, desarrollado por OpenDeaf, que actúa como planificador semántico de un sistema de puente en tiempo real entre texto o voz y lengua de signos de Hong Kong (HKSL). No es un modelo de traducción visual: el backbone ha sido despojado de visión y el modelo se especializa en extraer estado gramatical, polaridad y roles de eventos en frases cortas, emitiendo además características de la capa 24 y un estado de discurso de 128 dimensiones que alimentan los modelos OpenDeaf1-Motion-32M-Fast y OpenDeaf1-VAE-10M.

El modelo parte de la arquitectura transformer de Qwen3.5-4B (4B parámetros) y se distribuye como safetensors con licencia Apache-2.0. Su propuesta diferencial es el puente de bajas latencias para aplicaciones móviles: el autor declara 59 ms de ping, 110 ms de tiempo hasta el primer token y una huella en cuantización Q4 de aproximadamente 2,5 GB. Está orientado a cantonés (yue), chino (zh), inglés (en) y una sonda multilingüe de 60 lenguas, con foco explícito en el mantenimiento del estado gramatical «NOT_YET» y de la polaridad negativa, un punto donde los modelos base fallan de forma sistemática.

La relevancia práctica reside en que resuelve un cuello de botella concreto: convertir texto o ASR en una representación estructurada consumible por un generador de movimiento 3D a 30 FPS. El repositorio es muy reciente (creado el 19 de diciembre de 2026) y no tiene descargas ni likes al momento de la consulta, por lo que debe tratarse como una publicación incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptación LoRA |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (huella de ~2,5 GB); bfloat16 en uso con Transformers |
| Idiomas soportados | yue (cantonés), zh, en, multilingüe (sonda de 60 lenguas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
OpenDeaf1-4B es un adaptador LoRA de bajo rango sobre Qwen/Qwen3.5-4B, con el backbone de visión eliminado para concentrar la capacidad en el rol de planificador semántico ("thinker") del sistema OpenDeaf1. El modelo no genera movimiento directamente: produce características de la capa 24 y un vector de estado de discurso de 128 dimensiones que condicionan OpenDeaf1-Motion-32M-Fast, que a su vez alimenta OpenDeaf1-VAE-10M para emitir archivos .od3m a 30 FPS. El pipeline completo cubre ASR o chat de texto, planificación semántica, generación de movimiento y codificación VAE.

El entrenamiento se realizó mediante ajuste fino supervisado (SFT) balanceado sobre 3.904 filas estrictamente sin solapamiento con las pruebas ("zero-overlap"), más una destilación desde un modelo de 35B en la versión v2 promocionada. La ablación negativa documentada por el autor es relevante: introducir 744 contraejemplos de una sola letra en el SFT redujo la F1 de habla de 0,7356 a 0,6753 y degradó la extracción de eventos, porque diluyó la proporción de datos de extracción estructurada del 63,1% al 53,0%. Por ello, los contraejemplos se derivaron a optimización de preferencias SimPO en las variantes de 0,8B y 35B-A3B Pro, en lugar de mezclarlos en el SFT. Sin refuerzo con retroalimentación humana documentado ni datos de composición detallada del dataset más allá de las cifras citadas.

## Capacidades
- Clasificación de estado gramatical en seis vías para cantonés, con consistencia entre redacciones originales, habladas y combinadas.
- Detección de polaridad y negación, con énfasis en la recuperación del estado «NOT_YET» que los modelos base confunden con negación simple.
- Extracción estructurada de eventos dirigidos, con pares de rol y evento.
- Estado gramatical multilingüe sobre una sonda de 60 lenguas.
- Generación de texto condicionada por plantilla de chat, con salida consumible como texto estructurado y como características ocultas.
- Emisión de características de la capa 24 y estado de discurso de 128 dimensiones para condicionar los modelos de movimiento y VAE.
- Soporte de inferencia de bajas latencias: 59 ms de ping y 110 ms hasta el primer token, según el autor.
- Capacidad de tool calling y de agentes multietapa: no disponible en la información proporcionada.
- Capacidad de visión y audio nativos: no disponible (el backbone está despojado de visión; el audio entra por un ASR externo).

## Casos de uso
- Puente en vivo de voz a lengua de signos de Hong Kong: el modelo recibe la transcripción ASR y emite el estado gramatical y las características de capa 24 que alimentan el generador de movimiento, con 110 ms hasta el primer token, lo que encaja en un flujo conversacional por streaming.
- Traducción de chat móvil a HKSL: en una aplicación de mensajería, el texto del chat se envía al modelo para extraer estado y roles y luego al modelo de movimiento, que devuelve un archivo .od3m reproducible a 30 FPS.
- Extracción de eventos dirigidos en cantonés: en entornos de atención o logística donde las frases son cortas y la relación entre agente, paciente y acción es crítica, la F1 estricta de 0,7906 permite construir registros estructurados auditables.
- Normalización de polaridad en sistemas de atención al cliente: el modelo discrimina entre negación completa y estado pendiente («NOT_YET») con 355/360 de precisión en la variante v2 sobre cantonés original, evitando interpretaciones erróneas de intenciones.
- Filtrado de calidad de corpus multilingües: la sonda de 60 lenguas con 327/360 permite etiquetar y limpiar frases que los modelos base clasifican de forma errónea, útil para curar conjuntos de datos antes de entrenar.
- Planificación semántica para avatares 3D en movilidad: con una huella Q4 de ~2,5 GB, el modelo puede ejecutarse en dispositivo y alimentar un avatar con generación de movimiento de 36,5 ms en cuatro pasos.
- Evaluación comparativa de robustez lingüística: sirve como referencia interna para medir si los ajustes posteriores mantienen el comportamiento en dos redacciones distintas de la misma frase (original y hablada).
- Prototizado de evaluaciones humanas: el modelo acompaña al canal de evaluación con intérpretes certificados en opendeaf.ai/eval, y su salida estructurada facilita el etiquetado por parte de firmantes nativos de Hong Kong.

## Benchmarks y rendimiento
Los resultados proceden del model-index declarado por el autor. Todas las métricas están marcadas con `verified: false`, es decir, no verificadas de forma independiente.

Tabla de resultados declarados en el model-index:

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Clasificación de estado gramatical en cantonés (6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Exactitud, original /360 | 0,9861 |
| Clasificación de estado gramatical en cantonés (6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Exactitud, hablado /360 | 0,9806 |
| Clasificación de estado gramatical en cantonés (6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Exactitud, ambas redacciones /360 | 0,9694 |
| Estado gramatical en 60 lenguas | OpenDeaf 60-Language Status Probe (360) | Exactitud /360 | 0,9083 |
| Extracción de eventos dirigidos | OpenDeaf Directed-Event Benchmark (833) | F1 estricta | 0,7906 |

Tabla comparativa publicada en la model card (cribado sin solapamiento):

| Modelo | Polaridad cant. orig /360 | Polaridad cant. hablado /360 | Polaridad cant. ambas /360 | Estado 60 lenguas /360 (NOT_YET) | Natural /178 | F1 hablado (107) | F1 evento dirigido (833) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B (base) | 308 | 284 | 260 | 310 (57) | 148 | 0,0000 | — |
| Qwen3.5-4B (base) | 323 | 327 | 291 | 275 (15) | 161 | 0,0000 | — |
| OpenDeaf1-4B v1 (SFT balanceado) | 357 | 356 | 353 | 327 (56) | 162 | 0,7356 | 0,7634 (698/833) |
| OpenDeaf1-4B v2 (35B destilado, promocionado) | 355 | 353 | 349 | 327 (54) | 162 | 0,7436 (92/107) | 0,7906 (720/833) |

Ablación de entrenamiento reportada por el autor:

| Estrategia (backbone 4B) | F1 hablado (107) | F1 evento dirigido (833) | Errores en frases vacías | Estado 60 lenguas /360 |
|---|---:|---:|---:|---:|
| SFT balanceado solo (versión distribuida) | 0,7356 | 0,7634 | 49 | 327 |
| Mezcla directa de 744 contraejemplos en el SFT (rechazada) | 0,6753 (-0,060) | 0,7429 | 20 (-59%) | 317 (-10) |

## Requisitos de hardware
- Huella de inferencia estimada: aproximadamente 2,5 GB en cuantización Q4, según el autor; en bfloat16 el peso del backbone de 4B ocupa previsiblemente más, pero no hay una cifra oficial publicada.
- GPU recomendadas: no disponible en la información proporcionada; no hay referencias explícitas a A100, H100 o RTX 4090.
- Encaje en GPU de consumo: el tamaño Q4 de ~2,5 GB permite, en principio, ejecución en tarjetas de consumo con más de 3-4 GB de VRAM. El autor no confirma modelos concretos.
- Opciones de despliegue: Flux parcial. El código de ejemplo usa Transformers (`AutoModelForCausalLM`, `bfloat16`, `device_map="auto"`). Hay una SDK propia `opendeaf` que envuelve modelo, modelo de movimiento y VAE. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ni ficheros GGUF.
- Latencia y throughput: el autor reporta 59 ms de ping, 110 ms de tiempo hasta el primer token y 36,5 ms de generación de movimiento 3D en cuatro pasos. No hay datos de throughput en tokens por segundo ni de latencia en GPU de consumo.
- Comportamiento multilingüe: no hay información sobre si la cuantización Q4 degrada las métricas de estado gramatical.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDeaf1-4B (v2) | 4B (base Qwen3.5-4B) | No disponible | F1 hablado 0,7436; F1 evento 0,7906; estado 60 lenguas 327/360; cant. orig 355/360 | Apache-2.0 | Hugging Face, transformers y SDK opendeaf |
| Qwen3.5-4B (base) | 4B | No disponible | Cant. orig 323/360; cant. ambas 291/360; NOT_YET 15/60; F1 hablado 0,0000 | Apache-2.0 (modelo base) | Ampliamente disponible en Hugging Face |
| Qwen3-4B (base) | 4B | No disponible | Cant. orig 308/360; cant. ambas 260/360; NOT_YET 57/60 | Apache-2.0 (modelo base) | Ampliamente disponible en Hugging Face |
| Alternativas de traducción a lengua de signos (p. ej. modelos de visión-a-signo) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la familia Qwen porque el autor no cita modelos comparables de traducción textual a lengua de signos por nombre ni por métrica.

## Limitaciones y advertencias
- Validación humana explícitamente ausente: la model card declara `"human_or_deaf_validation": false`. Las métricas son automáticas y están marcadas como no verificadas (`verified: false`). La evaluación formal con firmantes nativos de Hong Kong e intérpretes certificados de HKSL está abierta en opendeaf.ai/eval.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico, regional o de género. Cualquier uso en un contexto de accesibilidad debe considerarse experimental mientras no exista revisión por la comunidad sorda usuaria.
- Riesgo de alucinación en generación de texto libre: el modelo está ajustado para clasificación y extracción estructurada, por lo que no hay métricas de fidelidad en generación abierta; la F1 de evento de 0,7906 implica que en torno a un 13,6% de los 833 casos no se resuelven correctamente.
- Fallos residuales identificados por el autor: en la versión v2 persisten 4 pares de rol incorrectos en 720 aciertos; en la versión v1 había una afirmación falsa sobre 107 casos hablados.
- Longitud de contexto no publicada: no se puede garantizar el rendimiento más allá de frases cortas; la sonda y los benchmarks usan conjuntos de frases individuales.
- Dependencia del pipeline: el modelo solo tiene sentido en combinación con OpenDeaf1-Motion-32M-Fast y OpenDeaf1-VAE-10M; un usuario que no tenga estos componentes obtiene un clasificador de estado gramatical multilingüe, no un traductor a lengua de signos.
- Cobertura lingüística: la especialización es en cantonés y HKSL; el chino mandarín, el inglés y las otras 57 lenguas de la sonda solo se evalúan en la tarea de estado gramatical.
- Licencia: Apache-2.0 permite uso comercial y redistribución bajo las condiciones de la licencia, incluida la conservación del aviso de copyright y del fichero de licencia. El modelo base Qwen/Qwen3.5-4B tiene también Apache-2.0.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el repositorio se creó el 19 de diciembre de 2026 y se actualizó el 20 de diciembre de 2026. No hay historial de estabilidad en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de movimiento: https://huggingface.co/OpenDeaf/OpenDeaf1-Motion-32M-Fast
- Modelo VAE: https://huggingface.co/OpenDeaf/OpenDeaf1-VAE-10M
- Portal de evaluación humana: https://opendeaf.ai/eval/
- Repositorio de código, paper y demo: no disponible en la información proporcionada.
