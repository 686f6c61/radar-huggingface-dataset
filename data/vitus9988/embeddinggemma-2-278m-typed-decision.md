# vitus9988/embeddinggemma-2-278m-typed-decision

## Resumen

`embeddinggemma-2-278m-typed-decision` es un modelo especializado de clasificación de texto desarrollado por el usuario vitus9988, obtenido mediante fine-tuning del backbone de codificador de texto de 270 millones de parámetros de `google/embeddinggemma-2` (Google DeepMind, licencia Apache 2.0). El modelo implementa lo que su autor denomina un "Span-Prefix Typed Decision Model": responde en un único pase de inferencia decisiones definidas en tiempo de ejecución de tres tipos (`choice`, `noul` y `score`), con calibración por dominio, abstención selectiva y conjuntos de predicción conformal al 90 %.

La propuesta es relevante porque traslada la lógica de decisión estructurada (enrutamiento, clasificación probabilística, puntuación ordinal) a un modelo pequeño de 278 millones de parámetros que puede ejecutarse en hardware modesto, en lugar de depender de un modelo generativo grande. Incorpora mecanismos técnicos específicos como máscaras de atención 4D de prefijo compartido para eliminar el sesgo por orden de opciones, temperature scaling por dominio, histogram binning y predicción conformal LAC.

El modelo está orientado a inglés, se distribuye en `safetensors` en `bfloat16` (531 MB) y requiere `transformers >= 5.19.0` con `trust_remote_code=True`. En el momento de la consulta registra 0 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Shared-Prefix 4D Attention + Option-Span Mean-Pooling + Gated Prior-Fused Residual (PFR) + transformer cross-option de 2 capas, sobre backbone `embedding_gemma2_text` |
| Parametros totales | 278.234.149 (270,87 M codificador de texto + 7,36 M cabeza Span-Prefix v2) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | `max_len = 1024`; `head_max_len = 256` |
| Tipos de cuantizacion | No disponible (pesos nativos en `bfloat16`; el autor advierte de no usar `float16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, 531 MB en `bfloat16`) |

## Arquitectura y entrenamiento

El modelo parte únicamente del codificador de texto `embedding_gemma2_text` de 270,87 millones de parámetros de `google/embeddinggemma-2`; los codificadores de visión y audio del modelo base fueron eliminados. Sobre ese backbone se añade una cabeza Span-Prefix v2 de 7,36 millones de parámetros que combina atención 4D de prefijo compartido (Shared-Prefix 4D Attention), mean-pooling sobre el span de cada opción, un bloque residual con puerta y fusión de prior (Gated Prior-Fused Residual, PFR) y un transformer cross-option de dos capas. Esta disposición permite evaluar todas las opciones de una pregunta en un solo pase y elimina el sesgo por orden de presentación de las opciones, lo que el autor reporta como "Opt Stability" de 1,0000.

El entrenamiento es un fine-tuning supervisado sobre tres conjuntos de datos: `LocalLLaMA/typed-decisions`, `tasksource/tasksource-jev-typed-decisions` y `tasksource/procedural-typed-decisions`. El autor clasifica la pista de evaluación como `fine_tuned` (especialista), advirtiendo de que no debe compararse directamente con filas zero-shot de leaderboards. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta la calibración posterior: temperaturas por dominio para `choice`, `score` y `noul`, histogram binning de 15 bins en el perfil global OOD, y umbrales de predicción conformal Split-Conformal LAC al 90 % (`global_q` de 0,626 a 0,849 según dominio). La entrada se renderiza como texto plano con pares `key: value` y tablas en línea, precedida del prefijo oficial `task: classification | query: `.

## Capacidades

- Decisión estructurada de tipo `choice`: selección entre opciones con criterios definidos en tiempo de ejecución.
- Decisión de tipo `noul`: probabilidad booleana calibrada (sí/no).
- Decisión de tipo `score`: nivel ordinal esperado en el rango `[0, K-1]` con criterios ordenados.
- Calibración por dominio mediante perfiles (`None`, `procedural`, `tasksource_jev`, `typed_decisions`) con temperaturas e histogram binning específicos.
- Abstención selectiva: el modelo puede declinar responder y reportar cobertura y precisión selectiva.
- Conjuntos de predicción conformal al 90 % (Split-Conformal LAC) con `global_q` por dominio.
- Estabilidad frente al orden de opciones (Opt Stability = 1,0000 en el benchmark reportado).
- Clasificación de texto en inglés; no soporta otros idiomas según los metadatos.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de incidencias en operaciones: el modelo recibe un estado en formato `key: value` (prioridad, violaciones de SLA, etc.) y devuelve una acción entre `auto_resolve`, `escalate` o `request_info`, además de una decisión booleana de paginación y una severidad ordinal, todo en un único pase y con conjuntos conformales para marcar casos ambiguos.
- Clasificación probabilística en pipelines de datos: para etiquetar registros con categorías definidas en tiempo de ejecución sin reentrenar, aprovechando la calibración por dominio y el ECE reportado (0,1122 en el perfil por dominio).
- Sistemas de decisión con abstención: en flujos donde es preferible derivar a revisión humana antes que arriesgar una respuesta errónea, usando la cobertura de abstención (0,680 con precisión selectiva de 0,887 en el perfil por dominio).
- Puntuación ordinal de riesgo o calidad: evaluación de severidad, prioridad o nivel de cumplimiento en escalas de K niveles mediante el tipo `score`, con MAE reportado de 0,2647.
- Filtrado y moderación con umbral calibrado: uso del tipo `noul` para decisiones booleanas con probabilidad calibrada (exactitud de 0,8233 en el benchmark reportado).
- Evaluación de conformidad en entornos regulados: los conjuntos de predicción conformal al 90 % permiten reportar garantías de cobertura (0,885 con tamaño medio de 1,35 en el perfil por dominio) en lugar de una única etiqueta.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 278 millones de parámetros en `bfloat16` (531 MB), puede ejecutarse en portátiles con Apple Silicon (MPS) o GPU consumer, según la propia guía de inicio rápido del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en los splits de test retenidos, con hardware Apple Silicon (MPS, `bfloat16`). El benchmark principal es `typed_decisions`:

| Modelo | Choice Acc | Noul Acc | Score MAE | ECE | Brier | AURC | Sel@50 | Soft KL | Opt Stability | Abstain Cov / Sel Acc | Conformal Cov / Size / 1-Set |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Domain-Calibrated (Default) | 0,7417 | 0,8233 | 0,2647 | 0,1122 | 0,1549 | 0,0867 | 0,9350 | 0,1188 | 1,0000 | 0,680 / 0,887 | 0,885 / 1,35 / 0,68 (0,870) |
| Global OOD Calibrated | 0,7417 | 0,8233 | 0,2671 | 0,1091 | 0,1570 | 0,1027 | 0,9097 | 0,1176 | 1,0000 | 0,077 / 1,00 | no disponible |

Los resultados de los benchmarks `tasksource_jev` y `procedural` no se detallan en la información proporcionada, aunque sí se publican sus perfiles de calibración (`global_q` de 0,803 y 0,849 respectivamente). El autor advierte de que la pista es `fine_tuned` y no debe compararse directamente con filas zero-shot.

## Requisitos de hardware

- VRAM estimada: aproximadamente 531 MB para los pesos en `bfloat16`; en `float32` el peso sería de en torno a 1,1 GB. La memoria total dependerá de la longitud de secuencia (`max_len = 1024`) y del tamaño de los estados de atención.
- GPU recomendadas: cualquier GPU con soporte `bfloat16` (Ampere o posterior, p. ej. RTX 3090, RTX 4090, A100, H100) o Apple Silicon vía MPS. En GPU sin `bfloat16` o en CPU, el autor recomienda `float32`.
- Cabe en GPU consumer: sí, con amplio margen, al tratarse de un modelo de 278 millones de parámetros.
- Opciones de despliegue: `transformers >= 5.19.0` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, `torch`, `safetensors` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la evaluación se realizó en Apple Silicon (MPS, `bfloat16`).
- Advertencia crítica: no usar `float16` con EmbeddingGemma-2, ya que provoca desbordamiento y valores NaN según la model card.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de referencia documentado es el propio modelo base `google/embeddinggemma-2` (270 millones de parámetros en el codificador de texto, Apache 2.0), del que este modelo hereda el backbone y al que añade la cabeza Span-Prefix v2 de 7,36 millones de parámetros. Las comparaciones con otros modelos de decisión estructurada o clasificadores calibrados de tamaño similar no están disponibles.

## Limitaciones y advertencias

- Especialista en inglés: los metadatos declaran únicamente `en`; no hay soporte multilingüe documentado.
- Pista de evaluación `fine_tuned`: el autor advierte explícitamente de que no debe compararse directamente con filas zero-shot de leaderboards.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea: la exactitud en `choice` es de 0,7417 y el MAE en `score` de 0,2647 en el benchmark reportado, por lo que no es un modelo de precisión perfecta.
- Dependencia de `trust_remote_code=True`: el modelo requiere ejecutar código remoto del repositorio, lo que implica revisar el código antes de desplegarlo en producción.
- Restricción de precisión numérica: no usar `float16`; debe usarse `bfloat16` o `float32`.
- Calibración dependiente del dominio: los perfiles de calibración están ajustados a dominios concretos (`procedural`, `tasksource_jev`, `typed_decisions`); para entradas fuera de dominio debe usarse `domain=None`, con umbral conformal de 0,826.
- Cobertura de abstención variable: en el perfil global OOD la cobertura de abstención cae a 0,077 frente a 0,680 en el perfil por dominio, lo que indica que el comportamiento de abstención es sensible al perfil seleccionado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes al modelo base de Google DeepMind.
- Longitud de contexto limitada: `max_len = 1024` y `head_max_len = 256`, insuficiente para documentos largos sin troceado previo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción comunitaria ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitus9988/embeddinggemma-2-278m-typed-decision
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Dataset `LocalLLaMA/typed-decisions`: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset `tasksource/tasksource-jev-typed-decisions`: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset `tasksource/procedural-typed-decisions`: https://huggingface.co/datasets/tasksource/procedural-typed-decisions
- Referencias arXiv citadas en los metadatos: `arxiv:2610.37364` y `arxiv:2608.05148` (no se proporcionan URLs directas en la información disponible)
