# yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r3

## Resumen

Fall Agent · Qwen3.5-2B · stage 3 es un ajuste fino por LoRA del modelo Qwen/Qwen3.5-2B, distribuido en formato GGUF (Q4_K_M) para su uso con llama.cpp. Lo publica el usuario yeopeter1031 en el marco de un proyecto de investigación sobre diálogo de comprobación de caídas (fall-check-in) en coreano, asociado a la Universidad de Hansung. El modelo no es un detector de caídas ni un sistema de decisión de emergencia validado: recibe como texto la observación de un sensor, la pregunta del dispositivo y el historial de transcripciones de reconocimiento de voz, y devuelve una cadena de evidencia, una llamada propuesta y una ruta de siguiente pregunta.

La relevancia de esta tercera versión (r3) reside en la corrección de un fallo concreto de las versiones anteriores: r1 y r2 cerraban el evento ante respuestas negativas cortas como "안 괜찮아" ("no estoy bien") por aprendizaje de atajo derivado del desbalanceo del conjunto de entrenamiento. La stage 3 reentrena desde el modelo instruct original con datos que incluyen negaciones y correcciones, y reduce los cierres erróneos de 4 de 14 a 1 de 21 en el conjunto de sondas de los autores.

El modelo tiene 1.942.653.248 parámetros, se distribuye bajo licencia Apache 2.0 y está orientado exclusivamente al coreano. Su tamaño reducido (1,3 GB en Q4_K_M) permite ejecución en CPU con llama-server, lo que encaja con despliegues de borde en dispositivos de domótica o teleasistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); ajuste fino por LoRA rank 8, alpha 16, dropout 0.05 sobre capas lineales del modelo de lenguaje |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado: 1.312.164.192 bytes) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del instruct model Qwen/Qwen3.5-2B sin modificaciones estructurales y aplica un LoRA nuevo (no una continuación de r1/r2) con rank 8, alpha 16, dropout 0.05, restringido a las capas lineales del modelo de lenguaje. El entrenamiento consistió en 1 época, 204 pasos, batch efectivo 16, learning rate 1e-4 con scheduler coseno y semilla 42. El conjunto de datos contiene 3.428 filas (3.249 de entrenamiento y 179 de validación): 1.600 filas muestreadas de las utterances del teacher de r2 (gpt-oss-20b, generadas por intención × señal) más respuestas negadas y corregidas de nueva generación ("안 괜찮아", "괜찮지 않아요", "괜찮… 아니 안 괜찮아", repeticiones) y reafirmaciones negadas como contraste ("안 아파요", "안 다쳤어요", "안 넘어졌어요") para evitar que el token "안" se convierta en un nuevo atajo. Las etiquetas se derivan de la intención de generación (help → alert, safe → close, ambiguous → ask again); los historiales (1 o 2 turnos, con frase de sensor proveniente de grabaciones IMU reales) se renderizan con el propio código del runtime. La distribución de etiquetas es: raise_alert 53%, close_event 31%, clarify/offer/repeat 16%. La pérdida de validación pasó de 1,041 en el paso 0 a 0,0085 en el paso 204.

La innovación principal no es arquitectónica sino de diseño de datos: el diagnóstico explícito del aprendizaje de atajo ("괜찮아 → close") y su corrección mediante ejemplos negados y de contraste. El entrenamiento es solo texto, sin ida y vuelta TTS/ASR, y el modelo se evaluó con llama-server en CPU en modo greedy usando el renderizado de prompt del runtime. No se ha publicado información sobre la composición completa del corpus original de Qwen3.5-2B ni sobre el proceso de alineación del modelo base.

## Capacidades

- Generación de texto conversacional en coreano orientada a diálogo de comprobación de estado.
- Clasificación implícita de intención en tres rutas: alerta (raise_alert), cierre de evento (close_event) y aclaración/oferta/repetición (clarify/offer/repeat).
- Producción de una cadena de evidencia textual que justifica la llamada propuesta.
- Manejo de historiales de 1 o 2 turnos con contexto de sensor y transcripción de voz.
- Robustez ante negaciones y correcciones del usuario ("안 괜찮아", "괜찮지 않아요", "전혀 안 괜찮아요", "저 안 괜찮아요", "안 괜찮거든요").
- Diferenciación entre reafirmaciones positivas y reafirmaciones negadas ("안 아파요", "안 다쳤어요", "안 넘어졌어요").
- Salida estructurada (structured-output) según los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No soporta visión, audio ni tool calling de propósito general; el modelo base Qwen3.5-2B podría tener capacidades adicionales, pero este ajuste está especializado en una única tarea.

## Casos de uso

- Teleasistencia domiciliaria para personas mayores: el modelo recibe la frase del sensor de movimiento o del wearable, formula la pregunta de comprobación y decide si debe alertar a un cuidador. Su tamaño de 1,3 GB permite ejecutarlo en el propio dispositivo o en un servidor doméstico sin GPU.
- Integración en un runtime de domótica con red de seguridad basada en reglas: el modelo propone la llamada y el runtime aplica reglas que convierten cierres erróneos en alertas o preguntas de seguimiento, tal como describe el autor.
- Investigación en diálogo de seguridad: sirve como baseline reproducible para estudiar aprendizaje de atajos y desbalanceo de etiquetas en modelos pequeños, dado que el autor documenta el diagnóstico de r1/r2 y la corrección en r3.
- Prototipado de asistentes de voz en coreano: al trabajar solo con texto, se puede encadenar con un ASR externo (por ejemplo, Whisper) y un TTS para construir un pipeline completo de comprobación conversacional.
- Despliegue en CPU con llama.cpp o llama-server: adecuado para entornos sin GPU, con latencia aceptable para turnos conversacionales de comprobación (no se han publicado cifras de throughput).
- Evaluación comparativa de estrategias de ajuste fino: el repositorio incluye código de entrenamiento, notebook y muestras de datos con SHA-256, lo que facilita reproducir el experimento y comparar LoRA frente a otras técnicas.
- Filtrado previo en centrales de alarmas: el modelo puede clasificar la transcripción de una llamada entrante como alerta, cierre o aclaración antes de pasarla a un operador humano.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación cualitativa del autor sobre 39 frases de sonda (35 nunca vistas en entrenamiento), con llama-server en CPU y decodificación greedy:

| Grupo | r2 | stage 3 |
|---|---|---|
| Respuestas de distress cerradas por error (2 turnos) | 4 de 14 | 1 de 21 |
| Formas negativas no vistas ("안 괜찮다고요", "전혀 안 괜찮아요", "저 안 괜찮아요", "안 괜찮거든요") → alerta | — | 4 de 4 |
| Reafirmaciones (incl. "안 아파요", "안 다쳤어요") → cierre | 6 de 6 | 11 de 11 |
| Reafirmaciones alertadas por error | 0 | 0 |

Errores restantes en stage 3: "허리가 아파서 못 일어나요" (2 turnos) → cierre; "넘어졌어요" en primer turno → cierre; "네?" → cierre. El autor indica que la red de seguridad del runtime convierte estos cierres en alerta o pregunta de seguimiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el artefacto Q4_K_M ocupa 1,3 GB, por lo que la huella de memoria en CPU ronda ese orden de magnitud más el overhead del contexto.
- GPU recomendadas: no se especifican; el autor evaluó en CPU con llama-server. Cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) debería poder cargarlo en Q4_K_M, aunque no hay cifras publicadas.
- Cabe en GPU consumer: sí, por tamaño; sin datos de latencia ni throughput publicados.
- Opciones de despliegue: llama.cpp y llama-server (probado por el autor); el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. No hay confirmación de soporte en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Fall Agent · Qwen3.5-2B · stage 3 | 1.942.653.248 | no disponible | Apache 2.0 | Diálogo de comprobación de caídas en coreano, GGUF Q4_K_M | Hugging Face (339 descargas) |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Modelo instruct generalista | Hugging Face |
| r1 y r2 del mismo autor | ~2B | no disponible | Apache 2.0 | Versiones anteriores del mismo ajuste, con cierres erróneos ante negaciones | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un detector de caídas ni un sistema de decisión de emergencia validado; el autor lo describe explícitamente como un componente de investigación y delega la seguridad en una red de reglas del runtime.
- Las llamadas propuestas son predicciones, no acciones que deban ejecutarse directamente.
- Evaluación limitada: 39 frases de sonda escritas por los propios autores, sin conjunto de test independiente, sin voz real y con datos de teacher sintéticos en un único dominio.
- Sesgo de dominio: entrenado solo para coreano y para el escenario de comprobación de caídas; su uso fuera de ese contexto no está validado.
- Riesgo de alucinación y de cierre prematuro: persisten errores documentados ("허리가 아파서 못 일어나요", "넘어졌어요" en primer turno, "네?") que el runtime debe mitigar.
- Riesgo de aprendizaje de atajos: el autor documenta que r1/r2 aprendieron "괜찮아 → close"; aunque r3 lo corrige con ejemplos de contraste, el fenómeno puede reaparecer con nuevas formulaciones no cubiertas.
- Los datos de entrenamiento completos no se publican; solo se ofrecen muestras y código en el repositorio de GitHub.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación clínica desaconseja su despliegue en producción sanitaria sin supervisión humana y auditoría adicional.
- No hay información publicada sobre la longitud de contexto soportada ni sobre el comportamiento con historiales más largos de 2 turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r3
- Versión r1: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1
- Versión r2: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Código, notebook y muestras de datos: https://github.com/yeounhyeok/aiot-fall-agent/tree/main/training/stage3
- Registro del entrenamiento en W&B: https://wandb.ai/2091126-hansung-university/aiot-fall-detection/runs/d6vgrqgc
