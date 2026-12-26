# zenlm/zen-router

## Resumen
Zen Router 0.6B es un modelo de enrutamiento experimental desarrollado por Zen AI Team (Hanzo AI) que lee un prompt de entrada y predice qué modelo de un catálogo dado resulta más adecuado para responderlo. Se trata de un encoder-pooled router construido sobre el backbone congelado `zenlm/zen-nano-0.6b` (arquitectura Zen 3, 0.6B densos) al que se añaden unas cabezas de enrutamiento de ~1,2 MB, de modo que solo estas ultimas se entrenan.

El modelo resuelve el problema de la selección de modelo en una pasada hacia adelante: emite simultáneamente la clase de tarea (código, razonamiento, matemáticas, creativo, visión, contexto largo, chat barato, general), una distribución de enrutamiento sobre el catálogo de modelos disponible y un embedding de características que alimenta adaptación por usuario mediante bandits contextuales. Su objetivo de latencia (<50 ms en CPU y <10 ms en Metal a Q4) lo hace apto para ejecutarse delante de cada petición en gateways y dispositivos con recursos limitados.

Es relevante porque convierte una decisión de sistema (qué modelo invocar según coste, latencia y calidad) en un paso de clasificación entrenable y ligero, sin reentrenar el backbone. El modelo se publica con licencia Apache 2.0 y soporte para 32K tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-pooled router sobre backbone causal `ZenForCausalLM` (arquitectura Zen 3), denso |
| Parametros totales | 0,6B (backbone congelado, 596M) + ~1,2 MB de cabezas de enrutamiento |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y MLX (generados por el pipeline `make quantize`) |
| Idiomas soportados | En y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible de forma explícita; el repo se sirve vía `transformers` y el pipeline genera GGUF Q4_K_M y MLX |

## Arquitectura y entrenamiento
Zen Router emplea un backbone transformer causal denso de la arquitectura Zen 3 (`ZenForCausalLM`, 596M de parámetros, dimensión oculta 1024, 28 capas) congelado, sobre el que se añaden tres cabezas específicas que operan sobre el último estado oculto agrupado (pooled): una para clasificación de tarea, otra para la distribución de enrutamiento sobre el catálogo de modelos y otra que produce un embedding de características. El tamaño del head de enrutamiento se deriva del catálogo de modelos enrutables (configuración `classes_from: catalog`), lo que permite añadir un modelo enrutable con una sola fila del catálogo. Además, se entrenó un modo generativo que realiza decodificación restringida de una única etiqueta de ruta con el formato `<route model="..." level="fast|balanced|max"/>` para uso en pasarelas que solo manejan texto de entrada y salida.

El entrenamiento consta de dos etapas: SFT sobre pares `(prompt → tarea, mejor_modelo)` construidos a partir de perfiles de evaluación y telemetría de pasarela, y una segunda etapa de ajuste por recompensa con GRPO sobre la función `quality − λ·cost − μ·latency`, la misma que impone el SLO en el lado de servicio. El catálogo configurable contempla 28 modelos (tres locales de Zen, niveles de Zen cloud, y proveedores externos como Anthropic, OpenAI, Gemini, Grok, Kimi y MiniMax). Los pesos publicados provienen de la ejecución B, con backbone congelado; las métricas declaradas proceden de comandos ejecutados realmente (no proyectados), sobre Apple M4 Max de 128 GB con fp32.

## Capacidades
- Clasificación de tarea en ocho categorías: code, reasoning, math, creative, vision, long-context, cheap-chat y general.
- Enrutamiento sobre un catálogo de hasta 28 modelos, emitiendo una distribución de probabilidad sobre modelos candidatos.
- Decodificación condicionada por SLO del llamador (techo de coste, presupuesto de latencia, suelo de calidad).
- Embedding de características compacto para adaptación personalizada por usuario mediante bandits contextuales en línea.
- Modo generativo con decodificación restringida de una etiqueta de ruta `<route .../>` para gateways de solo texto.
- Ejecución con una única pasada hacia adelante (one forward pass) por prompt.
- Cuantización a GGUF Q4_K_M y MLX para despliegue en dispositivos pequeños.

## Casos de uso
- Gateway de inferencia multi-modelo: colocado antes de cada petición, el router selecciona el modelo del catálogo que mejor equilibra calidad, coste y latencia según el SLO configurado, evitando decidir por reglas fijas o heurísticas.
- Enrutamiento en el borde (edge): gracias a su tamaño de 0,6B y su objetivo de latencia (<50 ms CPU, <10 ms Metal a Q4), puede ejecutarse en dispositivos con recursos limitados para decidir si la petición se atiende localmente o se envía a un modelo en la nube.
- Clasificación previa de solicitudes: la cabeza de tarea permite etiquetar automáticamente cada prompt (código, matemáticas, razonamiento, etc.) como paso previo a colas de procesamiento, presupuestos o filtros de calidad.
- Optimización de coste en producción: la distribución de ruta, entrenada con la función `quality − λ·cost − μ·latency`, permite descartar sistemáticamente modelos caros para prompts que pueden resolverse con modelos más económicos.
- Personalización por usuario: el embedding de características alimenta un bandit contextual que adapta las decisiones de enrutamiento a cada usuario sin reentrenar el router.
- Pasarelas de solo texto: en entornos donde no se puede consumir una salida estructurada, el modo generativo con etiqueta de ruta permite integrar el router mediante texto plano de entrada y salida.
- Evaluación y asignación de tareas en entornos de desarrollo: la clasificación de tarea combinada con la ruta facilita asignar automáticamente peticiones de código o de contexto largo a los modelos especializados del catálogo.

## Benchmarks y rendimiento
Los resultados publicados corresponden a dos ejecuciones reales de SFT sobre datos de uso de un asistente de IA real. Los pesos publicados pertenecen a la ejecución B (backbone congelado, corpus privado).

| Run | Métrica | Valor |
|---|---|---|
| Run A (local, full fine-tune) | task_acc (holdout, n=1.091) | 0.824 |
| Run A | route_acc (holdout) | 0.961 |
| Run A | top3 | 0.999 |

Advertencias declaradas sobre la ejecución A: el desequilibrio de clases es elevado (`claude-opus-4-8` concentra el 94,6 %, `claude-haiku-4-5` el 4,9 %, y 19 modelos del catálogo tienen cero filas; tareas: code 59,6 %, general 24 %, cheap_chat 8,5 %, math 5,3 %, reasoning 2,6 %, long_context 0,07 %, vision y creative 0 %); la `route_acc` apenas supera la línea base mayoritaria del 94,2 % y la cabeza emite solo 2 de 24 modelos, lo que sugiere memorización de etiquetas más que habilidad de enrutamiento. La ejecución B, cuyo detalle de métricas finales no se incluye completo en la información disponible, usó 9.713 filas únicas tras combinar los datos locales con el corpus agéntico privado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es de 0,6B parámetros y el pipeline genera cuantizaciones GGUF Q4_K_M y MLX, lo que permite ejecución en dispositivos pequeños.
- GPU recomendadas: no disponible; las mediciones se realizaron en Apple M4 Max con 128 GB de memoria unificada (MPS, fp32).
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,6B) y la disponibilidad de cuantización Q4_K_M y MLX; el detalle exacto por tarjeta no está confirmado.
- Opciones de despliegue: `transformers` (pipelines de clasificación de texto), GGUF Q4_K_M y MLX; no se indica compatibilidad con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: latencia objetivo <50 ms en CPU y <10 ms en Metal a Q4; no se proporcionan cifras de throughput.

## Comparativa con modelos similares
No se han identificado en la información modelos directamente comparables (routers de selección de modelo con distribución sobre catálogo y embedding de características). Como referencia de arquitectura y tamaño, el backbone base empleado es `zenlm/zen-nano-0.6b`, que comparte los 596M parámetros y la arquitectura Zen 3.

| Modelo | Tipo | Parámetros | Contexto | Licencia |
|---|---|---|---|---|
| zenlm/zen-router | Router encoder-pooled | 0,6B + ~1,2 MB cabezas | 32K | Apache 2.0 |
| zenlm/zen-nano-0.6b | Backbone causal LM base | 0,6B | No disponible | Apache 2.0 |

## Limitaciones y advertencias
- Modelo experimental: la model card lo marca como estado experimental; la fiabilidad del enrutamiento no está validada en producción.
- Desequilibrio de datos: en la ejecución A, el 94,6 % de las etiquetas pertenece a un solo modelo y 19 de los 28 modelos del catálogo no tienen filas; la alta precisión de ruta es en gran medida memorización de etiquetas.
- Distinguir memorización de habilidad: la `route_acc` apenas supera la línea base mayoritaria, por lo que la utilidad real del enrutamiento es incierta.
- Proxy de calidad fijo (`quality = 1.0`): la calidad contrafactual de los modelos no observados no se puede medir, lo que sesga la señal de recompensa.
- Datos de latencia ausentes (`latency_ms = 0` en los registros), lo que limita el entrenamiento de la componente de latencia de la función de recompensa.
- Corpus privado no redistribuible: los pesos publicados provienen de una ejecución entrenada con datos internos que no se pueden reproducir completamente.
- Alcance limitado de tareas: las clases vision, creative y long-context tienen prácticamente cero muestras en la ejecución A.
- Solo inglés y chino como idiomas declarados, con cobertura no documentada para el resto de idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks estándar aconsejan cautela en producción.
- Mapa de IDs de modelo normalizado 1:1 al catálogo; añadir o renombrar modelos exige actualizar el catálogo y, si cambia el número de clases, reentrenar las cabezas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-router
- Backbone base: https://huggingface.co/zenlm/zen-nano-0.6b
- Colección Zen Router: https://huggingface.co/collections/zenlm/zen-router-model-selection
- Sitio del proyecto: https://zenlm.io
- Paper de referencia (arXiv:2403.12031): https://arxiv.org/abs/2403.12031
- Precios de referencia del catálogo: https://pricing.hanzo.ai
