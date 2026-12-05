# oidlabs/cue-reflex-4B

## Resumen

CueReflex-E4B es un adaptador LoRA de tipo System-1 desarrollado por OidLabs sobre el modelo base `google/gemma-4-E4B-it`. A diferencia de un modelo generativo convencional, CueReflex no produce texto: recibe un estado (estructurado o no estructurado), una pregunta de decisión y un conjunto acotado de criterios u opciones, y devuelve en un único forward pass una distribución de probabilidad calibrada sobre esas opciones. La arquitectura combina un adaptador LoRA (`r=32`, `alpha=64`) con una cabeza de lectura de letras de respuesta derivada de los embeddings de salida del modelo base, aplicando softcapping sobre los logits (`30.0`).

El modelo resuelve el problema de tomar decisiones discretas y calibradas sin coste de generación autoregresiva. Soporta tres tipos de decisión: `choice` (selección categórica entre 2 y 16 opciones), `noul` (verificación binaria no/yes) y `score` (gradación ordinal sobre niveles de rúbrica ordenados). La ventana de contexto es de 8.192 tokens de prompt, con rechazo explícito de entradas más largas en lugar de truncarlas.

La relevancia actual reside en su enfoque: en lugar de forzar a un LLM generativo a emitir una decisión en texto y parsearla, CueReflex expone directamente una distribución calibrada. En la evaluación diagnóstica pública de JevBench (231 ítems) mejora la precisión zero-shot del modelo base del 64,94% al 80,09%, y reduce la ECE de 0,2569 a 0,0946, lo que indica una calibración sustancialmente mejor. Se distribuye con licencia Apache-2.0 y un runtime de inferencia autónomo incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (`r=32`, `alpha=64`) sobre `google/gemma-4-E4B-it` + cabeza de lectura de letras de respuesta derivada de los embeddings de salida del base, con softcapping de logits (`30.0`) |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 0,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens de prompt (entradas mayores se rechazan, sin truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `google/gemma-4-E4B-it` |

## Arquitectura y entrenamiento

CueReflex-E4B no es un modelo completo, sino un adaptador PEFT sobre Gemma-4-E4B-it. La innovación principal es la sustitución de la generación de texto por una lectura directa de logits: se construye una cabeza de lectura sobre las letras de respuesta (`A`–`P`, hasta 16 opciones) a partir de los embeddings de salida del modelo base, y se aplica softcapping con valor `30.0` para estabilizar los logits. El formato de prompt es `sandwich` (Pregunta, Estado, Pregunta, Opciones). La inferencia autónoma no necesita `decision_head.pt`.

El entrenamiento se realizó sobre ejemplos estructurados de decisión de tipo comercial-friendly, cubriendo las tareas `choice`, `noul` y `score`. No se documenta el número de tokens ni la composición exacta del dataset. La calibración de temperatura se ajustó sobre 5.000 decisiones de validación con una política de no afilado (`T >= 1.0`): `choice: 1.0135042228440614`, `noul: 1.0`, `score: 1.0332528501042386`. Los 231 ítems públicos de JevBench se usaron únicamente como evaluación diagnóstica externa, no en entrenamiento ni para ajustar parámetros o temperaturas. El release v0.3 incorpora además un ajuste opcional de banda de compromiso para `noul` (`noul_commit_band`), que transforma probabilidades `yes` en `(0.20, 0.50)` a `0.199` y en `[0.50, 0.80)` a `0.801`; está activado por defecto en `inference_config.json`.

## Capacidades

- Selección categórica calibrada (`choice`) entre 2 y 16 opciones, devolviendo la opción elegida y la distribución de probabilidad completa.
- Verificación binaria (`noul`) con etiquetas `no`/`yes` y probabilidades calibradas.
- Gradación ordinal (`score`) sobre niveles de rúbrica ordenados de `0` a `K-1`.
- Decisión en un único forward pass, sin generación autoregresiva de texto.
- Procesamiento de estados estructurados o no estructurados junto con criterios acotados.
- Ajuste de calibración de temperatura por tipo de decisión, almacenado en `inference_config.json`.
- Banda de compromiso opcional para decisiones binarias (`noul`).
- Servicio HTTP y evaluación JevBench mediante el runtime incluido en `inference/`.
- No soporta tool calling generativo, agentes multi-paso ni modos de razonamiento extendido: su función es la decisión puntual, no la conversación.

## Casos de uso

- Selección de herramienta en agentes: dado un estado de conversación y un catálogo de herramientas con descripciones, el modelo devuelve la herramienta correcta con probabilidad calibrada; el ejemplo público de JevBench reserva una mesa de restaurante eligiendo `book_restaurant`. Es adecuado porque evita el parseo de texto y expone incertidumbre directamente.
- Enrutamiento de tickets de soporte: clasificar una consulta entrante entre categorías predefinidas (facturación, técnico, cuenta, etc.) en un solo forward pass, con la distribución de probabilidad para decidir si se escala a un humano cuando la confianza es baja.
- Verificación de requisitos o guardrails: usar `noul` para comprobar si un texto cumple una condición binaria (por ejemplo, si una respuesta contiene datos personales) con probabilidad calibrada y banda de compromiso configurable.
- Evaluación ordinal de calidad: aplicar `score` para puntuar respuestas generadas o contenido según una rúbrica ordenada, aprovechando la calibración de temperatura específica para este tipo de tarea.
- Triaje de decisiones operativas: elegir entre acciones acotadas (reintentar, escalar, descartar, notificar) a partir de un estado del sistema, con latencia de un único paso y sin coste de decodificación.
- Clasificación de intenciones en pipelines de voz o chat: mapear una transcripción a una de hasta 16 intenciones con distribución de probabilidad para umbrales de confianza y fallback.
- Evaluación automática de pipelines de decisión: servir como componente reproducible en tests y benchmarks internos, ya que el release incluye instrucciones de reproducción y un evaluador offline.

## Benchmarks y rendimiento

Resultados diagnósticos locales sobre los 231 ítems públicos de JevBench (`original.jsonl`, `easy.jsonl`, `hard.jsonl`), medidos con el evaluador offline usando las temperaturas del release (`noul_commit_band` desactivado, ECE de 10 bins). La precisión es argmax local, no una puntuación oficial de leaderboard.

| Metrica | Zero-shot (`gemma-4-E4B-it`) | CueReflex-E4B v0.3 |
|---|---:|---:|
| Accuracy | 64,94% (150/231) | 80,09% (185/231) |
| Log Loss | 1,1725 | 0,5715 |
| Brier Score | 0,5639 | 0,2952 |
| ECE | 0,2569 | 0,0946 |
| Coverage | 100,0% | 100,0% |

Precisión por nivel público:

| Nivel | Items | Zero-shot | CueReflex-E4B v0.3 |
|---|---:|---:|---:|
| Easy | 48 | 48/48 (100,00%) | 48/48 (100,00%) |
| Original | 72 | 65/72 (90,28%) | 70/72 (no disponible el resto del desglose en la información proporcionada) |
| Hard | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El adaptador LoRA pesa 0,9 GB, pero la inferencia requiere cargar el modelo base `google/gemma-4-E4B-it`, cuyo tamaño y requisitos de VRAM no se detallan en la información disponible.
- VRAM estimada para inferencia: no disponible (depende del modelo base y de la cuantización, no documentadas).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime propio incluido en el paquete `inference/` (instalable con `pip install ./inference`), con soporte de servicio HTTP y evaluación JevBench. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño de un único forward pass sin generación sugiere menor coste que la decodificación autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de decisión calibrada en la información proporcionada. La referencia natural es el propio modelo base en modo zero-shot, cuyos resultados en JevBench se recogen en la tabla de benchmarks: CueReflex-E4B v0.3 supera al base en precisión (80,09% frente a 64,94%), log loss (0,5715 frente a 1,1725), Brier score (0,2952 frente a 0,5639) y ECE (0,0946 frente a 0,2569).

| Modelo | Parametros | Contexto | JevBench accuracy | Licencia |
|---|---|---|---|---|
| CueReflex-E4B v0.3 | no disponible (LoRA sobre Gemma-4-E4B-it) | 8.192 tokens | 80,09% | Apache-2.0 |
| `google/gemma-4-E4B-it` (zero-shot) | no disponible | no disponible | 64,94% | licencia Gemma (requiere aceptar términos) |
| Otros modelos de decisión calibrada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no genera texto: solo emite distribuciones sobre opciones acotadas; no sirve para diálogo, redacción ni razonamiento abierto.
- Límite estricto de 8.192 tokens de prompt; las entradas más largas se rechazan en lugar de truncarse, lo que exige preprocesado en producción.
- Máximo de 16 opciones (`A`–`P`) por pregunta de decisión.
- No se documentan los idiomas soportados; el rendimiento fuera del inglés es incierto.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que limita la reproducibilidad del ajuste.
- Riesgo de alucinación de decisión: al devolver siempre una distribución sobre las opciones dadas, puede elegir una opción incorrecta con alta confianza si el estado de entrada es ambiguo o queda fuera de la distribución de entrenamiento.
- Los resultados de JevBench son diagnósticos locales, no puntuaciones oficiales de leaderboard; el desglose por nivel `hard` no está disponible en la información proporcionada.
- La banda de compromiso `noul` altera artificialmente las probabilidades `yes` hacia valores fijos; si se usa, debe documentarse el efecto en los umbrales de decisión.
- La licencia Apache-2.0 cubre el adaptador, pero el uso requiere aceptar los términos de acceso del modelo base Gemma; conviene revisar las condiciones del base para uso comercial.
- La calibración de temperatura se ajustó sobre 5.000 decisiones de validación; su transferencia a dominios muy distintos no está garantizada.
- El runtime de inferencia descarga automáticamente el modelo base, lo que requiere autenticación previa (`hf auth login`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oidlabs/cue-reflex-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía de inferencia autónoma: https://huggingface.co/oidlabs/cue-reflex-4B/blob/main/inference/README.md
- Ejemplo público de JevBench: https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/datasets/public/easy.jsonl#L44
