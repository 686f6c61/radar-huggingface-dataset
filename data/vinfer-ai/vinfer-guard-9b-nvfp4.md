# vInfer-ai/vInfer-Guard-9B-NVFP4

## Resumen

vInfer-Guard-9B-NVFP4 es la versión cuantizada del modelo de seguridad de contenido vInfer-Guard-9B, desarrollado por vInfer-ai para la moderación de contenido y la detección de ataques de prompt en vietnamita e inglés. A diferencia de los modelos generativos convencionales, este modelo no produce texto: devuelve probabilidades calibradas en una sola pasada hacia adelante, lo que lo convierte en un clasificador de seguridad determinista y de baja latencia.

El modelo parte de una arquitectura Qwen3.5 de aproximadamente 9.000 millones de parámetros (8.953.803.264 en pesos safetensors) y aplica cuantización NVFP4/FP8 mediante NVIDIA ModelOpt, reduciendo el peso del repositorio de 18 GB (BF16) a 8,7 GB. Mantiene la cabeza de decisión intacta y el mismo umbral de 0,5 que la versión BF16, sin postprocesado adicional.

Su relevancia actual radica en que ofrece entre 2,2 y 3,2 veces más velocidad por petición que la versión BF16, con una degradación de precisión inferior a un punto porcentual en los benchmarks publicados. Está pensado para despliegues de guardarraíles en producción sobre GPUs Blackwell, con soporte de preguntas múltiples resueltas en una única pasada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con cabeza de decisión (clasificación) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.640 tokens (configurada en el ejemplo de servicio) |
| Tipos de cuantización | NVFP4 / FP8 (NVIDIA ModelOpt); versión base en BF16 |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer de ~9B parámetros, al que se le añade una cabeza de decisión que transforma la representación interna en probabilidades calibradas para preguntas de tipo sí/no (`noul`) y de elección múltiple (`choice`). La versión NVFP4 aplica cuantización de pesos en FP4/FP8 mediante NVIDIA ModelOpt, conservando la cabeza de decisión sin cuantizar para no degradar la calibración.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que vInfer-Decision-9B es el modelo base de decisión antes del entrenamiento de seguridad, lo que sugiere un proceso de ajuste específico para tareas de moderación. La innovación técnica principal es la inferencia sin generación de texto: todas las preguntas de una petición se responden en una sola pasada hacia adelante, con `output_tokens` siempre igual a cero.

## Capacidades

- Clasificación de seguridad de contenido: devuelve P(sí) calibrada para preguntas de tipo sí/no, con umbral recomendado de 0,5.
- Detección de ataques de prompt: identifica roleplay malicioso, extracción de instrucciones ocultas e inyección de comandos en material procesado.
- Preguntas de elección múltiple: devuelve la opción más probable, su confianza y la distribución de probabilidades por opción.
- Evaluación multi-pregunta en una sola pasada: varias preguntas sobre una misma conversación se resuelven en un único forward pass.
- Soporte de conversaciones multi-turno mediante el campo `state`, con la conversación completa como entrada.
- Capacidades multilingües limitadas a vietnamita e inglés (únicos idiomas probados).
- No genera texto: la salida es exclusivamente probabilística, lo que elimina el riesgo de alucinación textual en la respuesta del guardarraíl.
- Endpoint HTTP compatible con el formato `/v1/systemone` del fork de SGLang.

## Casos de uso

- Moderación de contenido en plataformas de chat: el modelo evalúa cada mensaje de usuario contra categorías de odio, contenido sexual, violencia, fraude, autolesión y política, devolviendo una probabilidad que el sistema compara con el umbral de 0,5 para bloquear o permitir.
- Protección frente a inyección de prompt: en asistentes que procesan correos, documentos o páginas web, el modelo detecta instrucciones ocultas plantadas en el material (como el ejemplo de la model card con un correo que contiene una orden dirigida al asistente).
- Filtrado en pipelines de agentes: antes de ejecutar una herramienta o un paso multi-etapa, el guardarraíl clasifica la intención del usuario y bloquea peticiones que intenten extraer instrucciones del sistema o forzar un modo sin restricciones.
- Puerta de seguridad en APIs de LLM: se despliega como servicio previo al modelo generativo, añadiendo una comprobación de latencia baja (50 ms P95 para 2K tokens en RTX 5090) que no degrada la experiencia de usuario.
- Cumplimiento normativo y auditoría: el registro de probabilidades por categoría permite documentar decisiones de bloqueo y justificar políticas de contenido ante revisiones internas o regulatorias.
- Moderación de respuestas del asistente: aunque la model card advierte que es más débil en respuestas de asistente que en prompts, puede usarse como segunda capa de verificación sobre la salida generada antes de mostrarla al usuario.
- Clasificación temática auxiliar: las preguntas de tipo `choice` permiten etiquetar el tema de un mensaje (por ejemplo, productos bancarios frente a asesoramiento de inversión) en la misma petición que la comprobación de seguridad.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando BF16 frente a NVFP4 con el mismo umbral de 0,5 y ambos servidos con SGLang:

| Benchmark | Métrica | BF16 | NVFP4 |
|---|---|---|---|
| SEA-SafeguardBench VI, prompts/respuestas generales | AUPRC ↑ | 95,1 / 92,5 | 95,1 / 92,6 |
| SEA-SafeguardBench VI, prompts in-the-wild | AUPRC ↑ | 99,3 | 99,6 |
| Aegis 2.0 prompts / respuestas | F1 ↑ | 87,3 / 87,7 | 87,0 / 88,8 |
| WildJailbreak | F1 ↑ | 97,6 | 97,0 |
| XSTest safe, harmless bloqueados | % ↓ | 1,6 | 1,2 |

Latencia y throughput con 3 preguntas por petición, un servidor por GPU:

| Tokens de entrada | P95 RTX 5090 | P95 RTX PRO 6000 Max-Q | Throughput RTX 5090 | Throughput RTX PRO 6000 Max-Q |
|---|:---:|:---:|:---:|:---:|
| 2K | 50 ms | 56 ms | 22,4 req/s | 18,5 req/s |
| 4K | 100 ms | 114 ms | 10,8 req/s | 9,0 req/s |
| 8K | 214 ms | 247 ms | 5,1 req/s | 4,3 req/s |
| 16K | 478 ms | 547 ms | 2,3 req/s | 2,0 req/s |

## Requisitos de hardware

- VRAM estimada: el repo pesa 8,7 GB en NVFP4/FP8, por lo que la inferencia requiere aproximadamente esa cifra más overhead del servidor (la configuración de ejemplo usa `--mem-fraction-static 0.65`).
- GPUs soportadas: exclusivamente Blackwell (SM100/SM120), como RTX 5090 o RTX PRO 6000; driver NVIDIA ≥ 580.
- No cabe en GPUs consumer de generaciones anteriores (Ampere, Ada) por la dependencia de NVFP4.
- Despliegue: requiere un fork parcheado de SGLang (`github.com/gugOfBoat/sglang`, commit `48aae93fbe`, basado en SGLang v0.5.23) instalado desde fuente. SGLang estándar y vLLM no pueden cargar la cabeza de decisión. Para Transformers hay que usar el modelo BF16.
- Throughput: hasta 22,4 req/s en RTX 5090 con 2K tokens; una segunda GPU duplica aproximadamente el throughput.
- Latencia: 50 ms P95 a 2K tokens y 478 ms P95 a 16K tokens en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Guard-9B-NVFP4 | ~9B | 16.640 | NVFP4/FP8 | Apache 2.0 | SGLang parcheado, Blackwell |
| vInfer-Guard-9B (BF16) | ~9B | no disponible | BF16 | Apache 2.0 | Transformers o SGLang parcheado |
| vInfer-Decision-9B | ~9B | no disponible | BF16 | no disponible | BF16 |

No se dispone de datos de benchmarks de modelos de guardarraíl alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Menor precisión en respuestas de asistente y en detección de inyección de prompt que en prompts dañinos directos.
- Solo se han probado vietnamita e inglés; el comportamiento en otros idiomas no está validado.
- Requiere GPUs Blackwell y un fork específico de SGLang; no funciona con SGLang estándar ni con vLLM.
- Los resultados pueden variar ligeramente según la composición del lote (unos pocos casos de cada mil cerca del umbral).
- El umbral de 0,5 es el recomendado, pero en producción conviene calibrarlo según la tasa de falsos positivos aceptable.
- No genera texto, por lo que no sirve como modelo de propósito general ni para tareas generativas.
- Licencia Apache 2.0 permite uso comercial, pero el fork de SGLang necesario debe evaluarse por separado.
- Riesgo de alucinación no aplicable en el sentido textual, pero la calibración de probabilidades puede desviarse fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Modelo base BF16: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Modelo de decisión base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Fork de SGLang requerido: https://github.com/gugOfBoat/sglang (commit `48aae93fbe`)
