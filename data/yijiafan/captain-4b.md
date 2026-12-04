# YijiaFan/CaPtain-4B

## Resumen
CaPtain-4B es un agente robótico de código abierto desarrollado por YijiaFan, resultado del post-entrenamiento de Qwen3.5-4B mediante supervisión fina (SFT) y aprendizaje por refuerzo (RL) con un crítico físico. A diferencia de los modelos visión-lenguaje-acción (VLA) convencionales, este modelo no emite acciones ni consignas articulares directamente: en cada petición escribe Python para un único tool `python` dentro de un entorno sandbox persistente (Python 3.11) que expone 22 capacidades robóticas de bajo nivel (percepción, medición geométrica, movimiento protegido a nivel de cinemática inversa) más `finish()`.

El modelo resuelve el problema de controlar un robot mediante un bucle agente-código: observa imágenes de cámara, su propio código y una línea de recibo por cada llamada robótica, y decide por sí mismo cuándo la tarea ha terminado. La percepción se delega a servicios externos (SAM 3 para segmentación y Molmo2-8B para marcado de puntos), combinados con retroproyección de profundidad. Su relevancia radica en que demuestra que un modelo pequeño (5.170 millones de parámetros) puede superar a modelos frontera en tareas robóticas simuladas cuando se le dota de un arnés adecuado y se le entrena con RL sobre ejecuciones reales.

La arquitectura es `Qwen3_5ForConditionalGeneration` con `lm_head` desligado, torre de visión congelada durante el SFT y pesos en bf16 safetensors. Se distribuye bajo licencia Apache 2.0 y su uso efectivo requiere el arnés CaPtain-Harness; fuera de él el modelo se comporta como un VLM pequeño ordinario sin capacidad robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de visión) |
| Parametros totales | 5.174.964.736 (5,17 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 81.920 tokens en servicio (ventana de evaluación de 64k con compactación del arnés) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-4B, un transformer multimodal con torre de visión, y se somete a un proceso de post-entrenamiento en dos fases: SFT sobre el dataset `YijiaFan/CaPtain-SFT-Data` (que superó las 18.000 descargas en Hugging Face) y RL con un crítico físico descrito en el artículo "CaPtain: Post-Training Open Robot-Use Agents with a Physics Critic". Durante el SFT la torre de visión permaneció congelada y el `lm_head` se mantuvo desligado. El checkpoint SFT se publica por separado como `YijiaFan/CaPtain-4B-SFT` y sirve de inicialización y referencia KL para el RL.

La innovación técnica principal es el enfoque "code-as-policy": el modelo no genera acciones de bajo nivel sino código Python que invoca las 22 capacidades del arnés. El RL se apoya en un crítico físico que evalúa la plausibilidad de las ejecuciones y en ablaciones documentadas en la versión 2 del artículo. El entrenamiento se validó en el benchmark LIBERO y sus variantes (LIBERO-PRO, LIBERO-Plus, LIBERO-MAX), usando estados iniciales oficiales reservados (11–16 de las 40 tareas de las cuatro suites estándar) que nunca se emplearon durante el RL. El artículo reporta además un estudio de velocidad en el gemelo simulado SO-101 y ejecución en un brazo SO-101 real sin datos del mundo real.

## Capacidades
- Generación de código Python como política robótica: escribe programas que llaman a las 22 capacidades del arnés (percepción, medición geométrica, movimiento protegido, `finish()`).
- Razonamiento multi-paso y agentes: planifica secuencias de llamadas, lee los recibos de cada llamada robótica y decide cuándo finalizar la tarea.
- Tool calling: usa el esquema del tool `python` (contrato `python-runtime/v1`) con llamadas XML y etiquetas think para razonamiento.
- Percepción multimodal: procesa imágenes de cámara y delega segmentación y marcado de puntos a SAM 3 y Molmo2-8B.
- Autoevaluación: interpreta sus propios resultados y detecta fallos a partir de los recibos de ejecución.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: modo de razonamiento (thinking) activado por defecto en la evaluación, con parser `qwen3`.

## Casos de uso
- Manipulación robótica simulada en LIBERO: el modelo ejecuta episodios completos en las suites LIBERO, LIBERO-PRO, LIBERO-Plus y LIBERO-MAX escribiendo código que invoca percepción y movimiento; es adecuado porque fue entrenado y evaluado exactamente con ese protocolo (60 peticiones, 1.080 s y 150 acciones físicas por episodio).
- Control de un brazo SO-101 real: según el artículo, el modelo funciona en un SO-101 físico sin datos del mundo real, lo que permite desplegarlo en laboratorios con hardware de bajo coste.
- Investigación en agentes encarnados: sirve como base para estudiar RL con crítico físico, ablaciones de componentes y comparativas frente a modelos frontera en el arnés Codex.
- Automatización de tareas de pick-and-place sin macros: al no existir macros de agarre o colocación, el modelo compone primitivas geométricas y de movimiento, útil para tareas que requieren precisión milimétrica.
- Evaluación de pipelines de percepción: al delegar en SAM 3 y Molmo2-8B, permite medir el impacto de cada servicio de percepción en el éxito final de la tarea.
- Generación de datos de entrenamiento robótico: las ejecuciones y recibos del modelo pueden reutilizarse para ampliar el dataset SFT o para entrenar críticos físicos.

## Benchmarks y rendimiento
La model card incluye una tabla de resultados LIBERO (host / strict) que quedó truncada en la información disponible, por lo que no se pueden reproducir las cifras completas. Los datos cualitativos confirmados son:

| Benchmark | Resultado |
|---|---|
| LIBERO (estados 11–16, 40 tareas) | tabla truncada en la fuente; no disponible |
| LIBERO-PRO | no disponible (nunca usado en entrenamiento) |
| LIBERO-Plus | no disponible (nunca usado en entrenamiento) |
| LIBERO-MAX | no disponible (nunca usado en entrenamiento) |
| Velocidad en SO-101 simulado | 4–15× más rápido que modelos frontera en el arnés Codex (según el artículo) |

No se han publicado en la información disponible resultados numéricos completos de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware
- VRAM estimada: en bf16, los 5,17 mil millones de parámetros ocupan aproximadamente 10,4 GB de pesos, por lo que se necesitan al menos 12–16 GB de VRAM para inferencia con overhead; el repositorio pesa 10,4 GB.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM a máxima longitud de contexto (81.920 tokens); RTX 4090 (24 GB) es suficiente para bf16 con contexto reducido.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 16 GB si se reduce la longitud de contexto o se cuantiza (aunque no se publican pesos cuantizados oficiales).
- Despliegue: vLLM 0.29 con flags específicos (`--max-model-len 81920`, `--enable-prefix-caching`, `--limit-mm-per-prompt '{"image":12}'`, `--max-num-seqs 16`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`). Requiere además CaPtain-Harness y los servicios de percepción (SAM 3 en :8114, Molmo2-8B en :8122).
- Latencia y throughput: no disponible; el artículo reporta ventajas de velocidad de 4–15× frente a modelos frontera en el arnés Codex, pero sin cifras absolutas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaPtain-4B | 5,17B | 81.920 | Agente robótico code-as-policy | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | VLM generalista | no disponible | Hugging Face |
| Modelos frontera en arnés Codex | no disponible | no disponible | Agente general | propietaria | API |

La comparación cuantitativa con alternativas de la misma categoría (agentes robóticos open source) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Solo funciona correctamente dentro de CaPtain-Harness: fuera del arnés se comporta como un VLM pequeño sin capacidad robótica y no debe usarse con prompts escritos a mano.
- Idioma: únicamente inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- No es un VLA: no emite acciones ni consignas articulares directamente, lo que limita su uso en pilas de control que esperen salidas de acción.
- Dependencia de servicios externos: requiere SAM 3 y Molmo2-8B para percepción; sin ellos el bucle agente-código no puede operar.
- Riesgo de alucinación en la planificación de código: aunque los recibos mitigan errores, el modelo puede generar llamadas inválidas o secuencias incompletas.
- Restricciones de evaluación: no debe modificarse el texto visible al modelo (TASK.md, descripciones de tools, recibos, plantilla de petición) si se quieren reproducir los resultados del artículo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre seguridad física en robots reales; el despliegue en hardware físico requiere supervisión.
- Sesgos: no documentados en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/YijiaFan/CaPtain-4B
- Artículo: https://arxiv.org/pdf/2610.40799
- Página del proyecto: https://waltstephen.github.io/captain/
- Código del pipeline (SFT, RL): https://github.com/waltstephen/CaPtain
- Arnés (requerido para ejecutar el modelo): https://github.com/waltstephen/CaPtain-Harness
- Checkpoint SFT: https://huggingface.co/YijiaFan/CaPtain-4B-SFT
- Dataset SFT: https://huggingface.co/datasets/YijiaFan/CaPtain-SFT-Data
- Artefactos RL: https://huggingface.co/datasets/YijiaFan/CaPtain-artifacts
