# YellowPlus/AirDecision-4B-v1.3

## Resumen

AirDecision-4B-v1.3 es un modelo de decisión estructurada de 4B parámetros desarrollado por YellowPlus, construido como un fine-tuning de `unsloth/Qwen3.5-4B`. A diferencia de los modelos generativos convencionales, no produce texto libre: evalúa preguntas de decisión tipadas (`choice`, `noul` binaria y `score` ordinal) en un único forward pass causal, con cero tokens de salida generados. Esto lo convierte en un motor de scoring determinista y reproducible, pensado para evaluación en benchmarks como JevBench y para cargas de trabajo de decisión de un solo paso.

El modelo adopta la formulación de decisión enmascarada de Intern-Decision sobre un esqueleto de asistente con etiquetas decision, y aplica un escalado de temperatura post-hoc (`T = 0.97893069720783`) para calibrar las probabilidades. Soporta hasta 16 preguntas por petición y hasta 62 opciones candidatas por pregunta (símbolos de un solo token: A–Z, a–z, 0–9), con una longitud máxima de contexto de 8192 tokens de entrada.

Su relevancia actual radica en el nicho que ocupa: sustituye pipelines de generación con chain-of-thought, muestreo y reintentos por una única pasada determinista, lo que simplifica la evaluación reproducible y el despliegue en contenedores aislados (`--network none --read-only`). Incluye un motor de inferencia nativo (`inference.py`) y un servidor HTTP loopback compatible con TypeSafe (`serve.py`, `serve.sh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `Qwen3_5ForConditionalGeneration` (base `unsloth/Qwen3.5-4B`), torre de visión congelada, formulación Intern-Decision |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada (truncación prohibida) |
| Tipos de cuantizacion | no disponible (entrenado e inferido en `bfloat16`; el repo no lista cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3.5-4B`, un transformer causal multimodal (`Qwen3_5ForConditionalGeneration`) con torre de visión, que en este fine-tuning se mantiene congelada. La innovación central es la adopción del protocolo Intern-Decision: en lugar de generar una respuesta token a token, el modelo puntúa opciones candidatas mediante un único prefill causal sobre un esqueleto de asistente enmascarado con etiquetas decision. Cada opción se representa como un símbolo de un solo token, y la probabilidad de cada una se obtiene directamente de la distribución del modelo en esa posición, sin muestreo ni decodificación autoregresiva.

El resultado es una inferencia determinista con `output_tokens = 0`, sin chain-of-thought, sin reintentos y sin ensembles. Sobre las probabilidades brutas se aplica un escalado de temperatura post-hoc (`T = 0.97893069720783`), almacenado y verificado por SHA-256 en `calibration/calibration.json`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La precisión de inferencia es `bfloat16` con atención `sdpa` en `transformers` nativo, sin requerir el runtime de XTuner.

## Capacidades

- Scoring de decisiones tipadas: preguntas `choice` (selección entre opciones), `noul` (probabilidad binaria sí/no) y `score` (expectativa ordinal).
- Evaluación de hasta 16 preguntas por petición y hasta 62 opciones candidatas por pregunta en una sola pasada causal.
- Probabilidades calibradas mediante escalado de temperatura post-hoc verificado en memoria.
- Política `commit` opcional para respuestas sí/no en la ruta `/v1/systemone`, que evita reportar probabilidades en la banda de abstención (0,19–0,81) desplazándolas al borde hacia el que ya se inclina la respuesta, sin cambiar nunca el lado del 0,5.
- Servidor HTTP compatible con OpenAI en rutas básicas (`/v1/models`, `/v1/systemone`, `/v1/decisions` con alias `/v1/jev` y `/api/alpha/decisions`).
- Ejecución en contenedores aislados de solo lectura y sin red (`HF_HUB_OFFLINE=1`, cero escrituras a disco).
- Capacidad multimodal heredada de la base (image-text-to-text), aunque la torre de visión está congelada y no se documenta su uso en el contrato de inferencia.
- No soporta tool calling ni razonamiento multi-paso generativo por diseño: es un modelo de clasificación/decisión de un solo paso.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un ticket (por ejemplo, una factura cobrada dos veces), el modelo puntúa en una sola pasada la categoría de decisión adecuada entre un conjunto cerrado de opciones, sin generar texto y con latencia predecible.
- Triaje binario en pipelines de automatización: preguntas `noul` con política `commit` permiten obtener decisiones sí/no estables para umbrales operativos, útiles en sistemas que requieren respuestas deterministas y auditables.
- Evaluación reproducible de benchmarks: integración con JevBench mediante el adaptador `typesafe`, con resultados deterministas y ledger de ejecución, adecuado para comparar versiones del modelo sin variabilidad de muestreo.
- Clasificación de texto con opciones cerradas: al ser un modelo de `text-classification` con puntuación de opciones, sirve para etiquetar documentos en categorías predefinidas (hasta 62 por pregunta) recuperando la probabilidad calibrada de cada clase.
- Scoring ordinal en encuestas o evaluaciones: la modalidad `score` permite estimar la expectativa ordinal de una respuesta (por ejemplo, valoraciones en escala), útil en análisis de opinión con categorías ordenadas.
- Despliegue en entornos air-gapped: el runtime de solo lectura y sin red permite ejecutar el modelo en contenedores de evaluación aislados, sin acceso a Hugging Face ni escrituras en disco, para auditorías de seguridad o cumplimiento.
- Servicio de decisiones de baja latencia: al no generar tokens de salida, el coste por petición se limita a un prefill de hasta 8192 tokens, adecuado para servicios con alto volumen y requisitos de determinismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluación sobre JevBench y proporciona el harness de ejecución, pero no incluye cifras de rendimiento comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 9 GB solo para pesos (4.539 millones de parámetros × 2 bytes), más memoria para activaciones y caché KV; en la práctica se recomienda al menos 12–16 GB de VRAM para contexto largo.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090 (24 GB) para desarrollo y cargas moderadas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 16 GB o más en `bfloat16`; en GPUs con menos VRAM requeriría cuantización, que no está documentada en el repo.
- Opciones de despliegue: motor nativo `inference.py` con `transformers` y `sdpa`, y servidor loopback `serve.py`/`serve.sh` compatible con TypeSafe. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el servidor serializa los forward passes con un lock (una petición por pasada, sin batching), lo que limita el throughput a una petición concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AirDecision-4B-v1.3 | 4.539 M | 8.192 | Decisión tipada de una pasada, 0 tokens de salida | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Generación multimodal autoregresiva | no disponible | Hugging Face |
| Intern-Decision (formulación) | no disponible | no disponible | Protocolo de decisión enmascarada | no disponible | GitHub |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de AirDecision-4B-v1.3 con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y enfoque.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Modelo especializado en decisión estructurada: no es adecuado para generación de texto libre, razonamiento multi-paso, tool calling ni conversación abierta.
- Riesgo de alucinación inherente a la base Qwen3.5-4B; la calibración mitiga la sobreconfianza pero no elimina errores de puntuación.
- La política `commit` de la ruta `/v1/systemone` modifica las probabilidades sí/no dentro de la banda (0,19–0,81) para evitar abstenciones; para probabilidades calibradas sin modificar debe usarse `/v1/decisions` o `noul_policy="calibrated"`.
- Límites estrictos: entradas de más de 8192 tokens devuelven HTTP 422 (`max_tokens_exceeded`), al igual que más de 62 opciones o la presencia del token reservado decision en la evidencia.
- Sin batching en el servidor: cada forward pass se serializa con un lock, lo que puede convertirse en cuello de botella en producción de alto volumen.
- La torre de visión está congelada y su uso no está documentado en el contrato de inferencia; no debe asumirse capacidad visual operativa.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la base Qwen3.5-4B y de la formulación Intern-Decision por separado.
- Modelo con muy baja adopción (72 descargas, 0 likes) y creado en noviembre de 2026; no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YellowPlus/AirDecision-4B-v1.3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Intern-Decision (GitHub): https://github.com/InternLM/Intern-Decision
- JevBench (GitHub): https://github.com/fstandhartinger/jevbench
- JevBench (benchmark): https://benchmarkheaven.com
