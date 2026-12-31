# sumanthmandavalli/port-logistics-gpt-28m

## Resumen

Port & logistics GPT (28M) es un modelo de lenguaje de tipo Transformer decoder-only desarrollado por el usuario sumanthmandavalli y entrenado desde cero (from scratch) para responder preguntas sobre puertos, transporte marítimo y logística. Cuenta con aproximadamente 28 millones de parámetros, 8 capas, 8 cabezas de atención y 512 dimensiones de embedding, con una longitud de contexto muy reducida de 256 tokens. Se distribuye como checkpoints de PyTorch independientes, no como un modelo de `transformers`.

El modelo se entrenó exclusivamente sobre el dataset sintético `sumanthmandavalli/port-logistics-qa`, una base de conocimiento de unos 200 términos del dominio logístico-portuario. Está pensado para responder definiciones, siglas y hechos breves en inglés. El repositorio incluye dos versiones (v1 y v2) y, para la v2, checkpoints de preentrenamiento y de ajuste por instrucciones.

Su relevancia es limitada y de carácter educativo: sirve como demostración de un pipeline completo de entrenamiento, ajuste y evaluación de un LM pequeño de dominio específico. No está pensado para uso en producción general ni para tareas fuera del dominio logístico cubierto por su base de conocimiento. El repositorio ocupa 0,4 GB y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 8 capas, 8 cabezas, 512 dimensiones |
| Parametros totales | ~28M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); tokenizer Byte-level BPE en `tokenizer.json` (4,6k tokens) |

## Arquitectura y entrenamiento

El modelo es un GPT compacto con 8 capas, 8 cabezas de atención y 512 dimensiones de modelo, lo que da lugar a unos 28M de parámetros. Usa un tokenizador Byte-level BPE de aproximadamente 4.600 tokens con tokens de chat especiales (`<|user|>`, `<|assistant|>`, `<|end|>`). La ventana de contexto es de 256 tokens, suficiente para preguntas y respuestas cortas del tipo que contiene el dataset de entrenamiento.

El entrenamiento se realizó desde cero sobre el dataset sintético `sumanthmandavalli/port-logistics-qa`, que cubre unas 200 entradas de terminología portuaria y logística. La versión v2 incorpora mejoras respecto a v1: más plantillas de frase y formulaciones de preguntas, dropout de 0,2, respuestas breves colocadas al principio de los hechos y reproducción del 50 % del texto de preentrenamiento durante el ajuste fino, lo que evitó el olvido de conocimiento previo. El autor no documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO; los datos disponibles indican únicamente preentrenamiento y ajuste por instrucciones supervisado.

## Capacidades

- Generación de texto en inglés para preguntas y respuestas del dominio portuario y logístico.
- Definiciones de términos y siglas del sector (por ejemplo, demurrage, FOB, VGM).
- Respuestas a hechos breves del dominio cubierto por su base de conocimiento de ~200 términos.
- Formato de conversación con tokens de chat específicos (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Decodificación greedy por defecto y muestreo opcional mediante `--temperature`.
- No ofrece: razonamiento multi-paso, matemáticas avanzadas, generación de código, visión ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Consulta de glosario logístico en herramientas internas: el modelo responde definiciones y siglas (demurrage, FOB, VGM) en inglés con respuestas cortas, adecuado como base de un asistente de consulta rápida en la intranet de una empresa de transporte.
- Prototipo educativo de entrenamiento de LMs: el repositorio incluye código de modelo, entrenamiento, evaluación y script de inferencia, lo que lo convierte en una referencia práctica para experimentar con arquitecturas GPT pequeñas desde cero.
- Evaluación de pipelines de ajuste por instrucciones: las métricas publicadas (bits/char, precisión en preguntas de opción múltiple y generación) permiten comparar técnicas como el replay de datos frente al olvido catastrófico.
- Asistente de consulta por línea de comandos: `inference.py` permite lanzar preguntas puntuales o un modo interactivo, útil para entornos de pruebas locales.
- Componente de demostración en investigaciones sobre dominio cerrado: sirve para ilustrar cómo funciona un modelo que solo "conoce" una base de conocimiento sintética y cómo se degrada fuera de ella.
- Benchmark de referencia para modelos de dominio específico: por su tamaño y licencia Apache 2.0, puede usarse como línea base en experimentos con modelos del mismo orden de magnitud.

Ninguno de estos casos debe entenderse como uso en producción para atención al cliente real, regulación portuaria o toma de decisiones logísticas críticas, dado que el conocimiento del modelo está limitado a 200 términos y su contexto es de 256 tokens.

## Benchmarks y rendimiento

El autor publica métricas comparativas entre las versiones v1 y v2:

| Modelo | Bits/char (↓) | MC all | MC unseen | Fact acc seen | Fact acc unseen | Gen pass all |
|---|---|---|---|---|---|---|
| v1 finetuned | 0,774 | 85,1 % | 78,9 % | 36,8 % | 18,2 % | 82,5 % |
| v2 finetuned | 0,624 | 90,8 % | 85,9 % | 67,8 % | 54,5 % | 90,4 % |

Las métricas son de dominio propio (evaluación sobre el dataset `port-logistics-qa`), no comparables con benchmarks generales como MMLU, HumanEval o GSM8K. No se han publicado resultados en benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: alrededor de 100-200 MB en precisión completa (FP32) para 28M de parámetros; el repositorio ocupa 0,4 GB pero incluye varios checkpoints.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM sirve; no requiere GPU de datacenter. Funciona también en CPU.
- Cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en Raspberry Pi o entorno similar.
- Despliegue: el script `inference.py` del repositorio es la vía principal. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser checkpoints PyTorch sin versión GGUF, no son directamente compatibles con `llama.cpp` u Ollama.
- Latencia y throughput: no disponible; por el tamaño del modelo, la inferencia en CPU o GPU consumer es de milisegundos por token, aunque el autor no publica cifras medidas.

## Comparativa con modelos similares

No disponible en la información proporcionada. El autor no incluye comparativas con otros modelos de la misma categoría ni con GPT pequeños de dominio específico.

## Limitaciones y advertencias

- Modelo diminuto entrenado sobre texto sintético de una sola base de conocimiento: conoce los ~200 términos incluidos en el dataset y poco más.
- Riesgo alto de alucinación fuera de las preguntas de definición, siglas y hechos breves.
- Ventana de contexto de 256 tokens: no es adecuado para conversaciones multi-turno largas ni documentos extensos.
- Solo inglés; no se ha documentado calidad en otros idiomas.
- Requiere que las preguntas se parezcan al estilo del dataset de entrenamiento.
- Los checkpoints son PyTorch y no un modelo de `transformers`: el uso estándar con `transformers` o `pipeline` no es directo.
- Licencia Apache 2.0: permite uso comercial con atribución y según sus términos, pero el rendimiento y cobertura del modelo hacen inadecuado cualquier uso en producción real.
- No se documentan sesgos; la ausencia de datos al respecto no implica ausencia de sesgos.
- Repositorio con 0 descargas y 0 likes en el momento de consulta: sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumanthmandavalli/port-logistics-gpt-28m
- Dataset de entrenamiento: https://huggingface.co/datasets/sumanthmandavalli/port-logistics-qa
- Repositorio del modelo (incluye `inference.py` y `slm/`): https://huggingface.co/sumanthmandavalli/port-logistics-gpt-28m/tree/main
