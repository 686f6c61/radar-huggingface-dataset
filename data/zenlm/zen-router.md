# zenlm/zen-router

## Resumen

Zen Router es un modelo de enrutamiento (routing) experimental de 0,6B de parámetros desarrollado por Zen AI Team (Hanzo AI) bajo licencia Apache 2.0. Su función es leer un prompt y decidir qué modelo de un catálogo de 28 opciones es el más adecuado para responderlo, devolviendo en un único forward pass tres salidas: la clase de tarea, una distribución de enrutamiento sobre el catálogo de modelos y un embedding de características para personalización online. Está diseñado para ejecutarse en el camino crítico de cada petición, con objetivos de latencia de menos de 50 ms en CPU y menos de 10 ms en Metal con cuantización Q4.

La arquitectura es un backbone causal de tipo Zen 3 (`ZenForCausalLM`) de 0,6B denso y 32K de contexto, congelado, sobre el que se entrenan únicamente unas cabezas de enrutamiento de aproximadamente 1,2 MB. El modelo se sirve a través del backbone `zenlm/zen-embedding-0.6B`. Soporta inglés y chino, y el pipeline declarado es `text-classification`. Su relevancia radica en que propone un enfoque de selección de modelo basado en aprendizaje por refuerzo (GRPO) optimizado contra un objetivo explícito de calidad, coste y latencia, alineado con los SLO del gateway que lo consume.

El proyecto se marca explícitamente como experimental y los pesos publicados provienen de la "Run B" (backbone congelado, con datos privados no redistribuibles). Esto condiciona su reproducibilidad y explica que las métricas reportadas deban leerse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zen 3 (`ZenForCausalLM`), encoder-pooled router con backbone causal congelado y cabezas de routing |
| Parámetros totales | 0,6 mil millones (backbone congelado) + ~1,2 MB en cabezas de routing |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantización | GGUF Q4_K_M y MLX (según script `make quantize`); no se detalla el resto |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,0 GB en Hugging Face; se menciona cuantización GGUF y MLX generada por scripts) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer causal de 596M parámetros (hidden 1024, 28 capas) de la arquitectura Zen 3, servido mediante `zenlm/zen-embedding-0.6B`. Sobre el estado oculto final poolado se aplican tres cabezas: una de clasificación de tarea con 8 clases (code, reasoning, math, creative, vision, long-context, cheap-chat, general), una de routing con tantas clases como modelos del catálogo (28 en la última versión, dimensionada dinámicamente desde `catalog.yaml`) y una de embedding de características de baja dimensionalidad. También se entrena un modo generativo con decodificación restringida de una etiqueta de ruta concreta para gateways que solo admiten texto de entrada y salida.

El entrenamiento se realizó en dos fases. La primera es SFT sobre pares `(prompt → tarea, mejor modelo)` construidos a partir de perfiles de evaluación y telemetría del gateway. La segunda es ajuste por recompensa con GRPO sobre la función `quality − λ·cost − μ·latency`, que replica el objetivo SLO del lado de serving. En la Run A (fine-tune completo, 5.455 filas únicas, batch 16, secuencia 512, una época, ~17 minutos en Apple M4 Max con 128 GB) se obtuvo una precisión de tarea del 0,824 y de routing del 0,961 en holdout, aunque con un desequilibrio severo de clases (94,6% de las filas etiquetadas como `claude-opus-4-8`) que hace que esa cifra sea sospechosa de memorización. La Run B publicada combina datos locales con un corpus agéntico privado de 9,9B tokens y 2,3M muestras, del cual solo 4.420 filas tenían señal de routing extraíble, resultando en 9.713 filas únicas tras deduplicación.

## Capacidades

- Clasificación de tarea en 8 categorías (código, razonamiento, matemáticas, creativo, visión, contexto largo, chat barato, general).
- Enrutamiento probabilístico sobre un catálogo configurable de modelos (28 modelos en la versión actual), con soporte para restricciones de SLO (techo de coste, presupuesto de latencia, suelo de calidad).
- Generación de etiqueta de ruta en modo texto-a-texto mediante decodificación restringida, para gateways sin acceso a las cabezas.
- Emisión de embeddings de características para adaptación online mediante bandit contextual por usuario, sin reentrenamiento.
- Clasificación multilingüe limitada a inglés y chino.
- No se reporta soporte de tool calling, visión, audio ni razonamiento multi-paso; es un modelo de enrutamiento, no de generación general.

## Casos de uso

- Enrutamiento de peticiones en gateways LLM: situar Zen Router delante de cada solicitud permite seleccionar el modelo óptimo en función de la tarea y del SLO del cliente (coste, latencia, calidad), con latencia objetivo inferior a 50 ms en CPU.
- Control de costes en producción: al elegir dinámicamente entre modelos de distintos proveedores (Anthropic, OpenAI, Gemini, tiers locales), se reduce el gasto evitando modelos de gama alta para tareas triviales de tipo `cheap_chat`.
- Personalización por usuario en plataformas de asistentes: el embedding de características alimenta un bandit contextual que ajusta las preferencias de enrutamiento por cliente en producción sin necesidad de reentrenar el modelo.
- Filtrado previo de consultas de contexto largo: detectar solicitudes que requieren ventanas extensas y enviarlas a modelos preparados para ello, evitando truncamientos o fallos.
- Sistemas de clasificación de tareas en plataformas de developer tools: etiquetar prompts entrantes en 8 categorías para enrutar luego a flujos específicos (compilación, generación de código, matemáticas, creatividad).
- Despliegue en dispositivos heterogéneos con GGUF Q4_K_M o MLX: ejecución en equipos Apple o CPUs modestas actuando como enrutador local dentro de un assistant runtime on-device.
- Integración en pipelines agénticos que necesitan decidir entre modelos locales y de proveedores externos en función de presupuestos explícitos (tokens, milisegundos, calidad mínima).

## Benchmarks y rendimiento

| Run | Tarea | Precisión tarea | Precisión routing | Top-3 | Observaciones |
|---|---|---|---|---|---|
| Run A (local logs, full fine-tune) | Holdout n=1.091 | 0,824 | 0,961 | 0,999 | Baselines: 94,2% mayoritario; 19 de 28 modelos sin filas |
| Run B (datos privados, backbone congelado, pesos publicados) | No se reporta métrica final en el extracto | no disponible | no disponible | no disponible | Entrenamiento sobre 9.713 filas únicas tras deduplicación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de la tabla son específicas del problema de enrutamiento y no comparables con benchmarks de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone tiene ~596M parámetros; en fp32 son ~2,4 GB, en bf16 ~1,2 GB y en Q4 (GGUF Q4_K_M) ~350-400 MB. Las cabezas de routing añaden ~1,2 MB.
- GPUs recomendadas: el hardware de entrenamiento reportado es Apple M4 Max con 128 GB de memoria unificada. Para inferencia en servidor: cualquier GPU con 4-6 GB de VRAM es suficiente en bf16, o 1-2 GB en Q4.
- Cabe holgadamente en GPUs de consumo: RTX 3060, 4060, 4070, 4080, 4090 y similares, además de Mac con Apple Silicon mediante MLX o Metal.
- Opciones de despliegue: los tags indican `transformers` y `endpoints_compatible`; el repo incluye scripts para generar GGUF Q4_K_M y MLX, compatibles con llama.cpp y Ollama para el primero, y MLX en Mac para el segundo. No se menciona integración explícita con vLLM ni TGI.
- Latencia objetivo: < 50 ms en CPU y < 10 ms en Metal con Q4. No se reporta throughput medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Router 0.6B | 0,6B + 1,2 MB cabezas | 32K | Enrutamiento y clasificación de tareas | Apache 2.0 | Hugging Face (`zenlm/zen-router`) |
| zenlm/zen-embedding-0.6B | 0,6B | no disponible | Backbone de embeddings usado como base | Apache 2.0 | Hugging Face |
| hanzo-router (`Heuristic::classify`) | no disponible (heurístico) | no disponible | Taxonomía de tareas en gateway Zen | no disponible | Integrado en el stack Zen |
| Modelos de routing tipo Fine-tuned DeBERTa / BERT-base | ~110M-350M | 512-8K | Clasificación de tareas y enrutamiento | Variable por modelo | Ampliamente disponible en HF |

La comparación con otros routers basados en BERT o DeBERTa no está cuantificada en la información disponible. El punto diferencial declarado de Zen Router es la ventana de 32K y la inclusión de un catálogo de routing configurable con cabezas SLO-aware.

## Limitaciones y advertencias

- Modelo marcado como experimental; los pesos publicados provienen de la Run B con backbone congelado y entrenamiento sobre datos privados no redistribuibles, lo que dificulta la reproducción.
- Sesgo de etiquetas severo en la Run A: 94,6% de las filas eran `claude-opus-4-8`, 19 de 28 modelos tenían cero filas y 0% en las clases `vision` y `creative`, lo que limita la generalización del head de routing a proveedores no representados.
- En la Run A el head de routing emitió solo 2 de los 24 modelos disponibles; la precisión de routing del 0,961 parece reflejar memorización de etiquetas y no habilidad de enrutamiento real. El propio autor lo señala como caveat.
- La calidad usada durante el entrenamiento es un proxy fijo (1,0) porque la calidad contrafactual de los modelos que no respondieron es inobservable; además, la latencia figurada en los datos era 0 por no estar en los logs, lo que sesga el término `μ·latency` del objetivo GRPO.
- Idiomas soportados limitados a inglés y chino; no se reporta cobertura de castellano ni de otras lenguas.
- Aunque los datos del backbone son públicos y la licencia es Apache 2.0, el entrenamiento de la versión publicada depende de un corpus agéntico privado no redistribuible, lo que puede afectar a la auditabilidad en producción.
- No se recomienda usar el modelo para tareas de generación general; su función es exclusivamente de enrutamiento y clasificación.
- Riesgo de alucinación no aplica a este tipo de modelo en generación abierta, pero sí puede haber clasificaciones erróneas cuando los prompts caen en categorías poco representadas en los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-router
- Backbone de embeddings: https://huggingface.co/zenlm/zen-embedding-0.6B
- Colección Zen Router: https://huggingface.co/collections/zenlm/zen-router-model-selection
- Sitio del proyecto: https://zenlm.io
- Precios del catálogo de proveedores referenciado: https://pricing.hanzo.ai
- Referencia arXiv incluida en los tags: https://arxiv.org/abs/2403.12031
