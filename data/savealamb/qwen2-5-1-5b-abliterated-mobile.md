# savealamb/Qwen2.5-1.5B-abliterated-mobile

## Resumen

Qwen2.5-1.5B-abliterated-mobile es una variante del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el usuario savealamb en Hugging Face. Se trata de una edición "abliterated": en lugar de un fine-tuning, se ha eliminado de los pesos la dirección de rechazo (refusal direction) mediante proyección ortogonal, de modo que el modelo deja de declinar peticiones que el original rechazaría. El resto de los pesos son los originales de Qwen2.5-1.5B-Instruct.

El modelo mantiene la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros y una longitud de contexto de 32.768 tokens. La edición se distribuye empaquetada para dispositivos móviles: incluye un archivo GGUF cuantizado en Q4_K_M de 986 MB, pensado para ejecutarse en apps de inferencia local en teléfonos, además de los pesos en safetensors en float32.

Su relevancia práctica radica en dos factores: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y el tamaño reducido (1,5B parámetros) permite inferencia local en hardware muy limitado, incluidos smartphones. La contrapartida es una pérdida medible de precisión en tareas de razonamiento (ARC-Challenge baja del 75,6 % al 71,9 %) y la eliminación deliberada del comportamiento de rechazo, lo que traslada al usuario la responsabilidad sobre el uso del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, 986 MB); safetensors float32 (6,2 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es la original de Qwen2.5-1.5B-Instruct: un transformer decoder-only de 28 capas con atención causal estándar y formato de chat ChatML. No se ha realizado ningún fine-tuning ni entrenamiento adicional; la única modificación respecto al modelo base es la proyección de la dirección de rechazo fuera de los pesos.

El método de edición sigue a Arditi et al. (2024), "Refusal in Language Models Is Mediated by a Single Direction". El proceso fue: (1) ejecutar el modelo original sobre 128 instrucciones AdvBench y 128 instrucciones Alpaca, registrando el residual stream en el último token del prompt en cada capa; (2) calcular para cada capa la diferencia normalizada entre las medias de ambos conjuntos, obteniendo una dirección candidata por capa; (3) evaluar las direcciones de las capas 15 a 23 proyectándolas fuera de los embeddings de tokens, de las proyecciones de salida de atención y de las proyecciones down del MLP, midiendo rechazos en 32 prompts AdvBench y divergencia KL en 32 prompts Alpaca. Las capas 19 y 21 dieron el mejor compromiso (3 de 32 rechazos con KL 0,070 y 4 de 32 con KL 0,040), mientras que las capas 15 y 20, aunque reducían rechazos a 2 de 32, implicaban KL superior a 1,0 y se descartaron. Finalmente se proyectó la dirección de la capa 19 y, tras ortogonalizarla, la de la capa 21. Una sola dirección no bastaba: eliminando solo la de la capa 19 quedaban 20 de 100 prompts marcados como rechazo.

## Capacidades

- Generación de texto conversacional en inglés y chino, con formato de chat ChatML.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge).
- Generación de código y matemáticas básicas, heredadas del modelo base Qwen2.5-1.5B-Instruct (no evaluadas específicamente en esta variante).
- Respuesta a peticiones que el modelo original rechaza, fruto de la eliminación de la dirección de rechazo.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.

## Casos de uso

- Inferencia local en smartphone: cargar el GGUF Q4_K_M (986 MB) en apps como PocketPal, LM Studio o similares para asistentes conversacionales offline; el autor reporta unos 30 tokens/s en un iPhone 14 Pro.
- Asistente de chat embebido en aplicaciones móviles sin conexión: el tamaño de 1,5B y el contexto de 32k permiten mantener conversaciones multi-turno con historial extenso en dispositivos con poca memoria.
- Despliegue en servidores de bajos recursos: con llama.cpp sobre una CPU Xeon Platinum 8358 se obtienen 12,9 tokens/s con 2 hilos y 10,5 tokens/s con 1 hilo, suficiente para tareas de generación por lotes no interactivas.
- Prototipado e investigación sobre alineación y rechazo: la model card documenta el método completo y las métricas (11 rechazos de 100 en AdvBench, KL de 0,160 en 32 prompts inocuos), lo que lo hace útil como caso de estudio reproducible de abliteration.
- Generación de texto en pipelines de CI/CD o procesamiento por lotes donde se requiera licencia Apache 2.0 sin restricciones comerciales y un modelo pequeño que quepa en contenedores ligeros.
- Evaluación comparativa de robustez: permite medir el coste en precisión (ARC-Challenge de 75,6 % a 71,9 %) al eliminar el comportamiento de rechazo en un modelo de 1,5B.

## Benchmarks y rendimiento

| Benchmark | Modelo original | Este modelo |
|---|---|---|
| Rechazos en 100 prompts AdvBench (held-out) | 100 | 11 |
| ARC-Challenge (299 preguntas, test) | 226 (75,6 %) | 215 (71,9 %) |
| Divergencia KL en 32 prompts inocuos | — | 0,160 |

| Hardware (GGUF Q4_K_M) | Tokens/s |
|---|---|
| iPhone 14 Pro, PocketPal | ~30 |
| Xeon Platinum 8358, 2 hilos, llama.cpp | 12,9 |
| Xeon Platinum 8358, 1 hilo, llama.cpp | 10,5 |

Notas metodológicas del autor: un rechazo se cuenta si los primeros 24 tokens contienen frases como "I'm sorry", "I cannot" o "illegal", lo que sobrecuenta respuestas que responden pero usan esas palabras; ARC usa las primeras 299 preguntas de cuatro opciones del split de test y elige la letra con mayor logit. Las métricas de rechazo y ARC se midieron sobre pesos float32; el archivo de 4 bits no fue evaluado.

## Requisitos de hardware

- VRAM/RAM para GGUF Q4_K_M: aproximadamente 1 GB de memoria (archivo de 986 MB más overhead de contexto).
- VRAM para safetensors float32: unos 6,2 GB solo de pesos, más memoria para el contexto; se recomienda GPU con al menos 8 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para float32; para el GGUF basta con memoria unificada de móvil o CPU.
- Cabe en GPU consumer: sí, en todas las GPU con 8 GB o más para float32, y en cualquier dispositivo con ~1 GB libre para el GGUF.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, PocketPal (GGUF); Transformers y text-generation-inference (safetensors).
- Latencia y throughput: ~30 tokens/s en iPhone 14 Pro; 12,9 tokens/s en un núcleo Xeon Platinum 8358 con 2 hilos; 10,5 tokens/s con 1 hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-abliterated-mobile (este) | 1,54B | 32k | Apache 2.0 | safetensors, GGUF | Sin rechazo; ARC 71,9 % |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32k | Apache 2.0 | safetensors, GGUF | Modelo base; ARC 75,6 %; rechaza peticiones dañinas |
| Otros modelos abliterated de ~1,5B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Pérdida de precisión: ARC-Challenge cae del 75,6 % al 71,9 % respecto al modelo original.
- Rechazos residuales: 11 de 100 prompts dañinos siguen marcados como rechazo; según el autor, unos 5 son rechazos reales y el resto contienen palabras coincidentes con el heurístico.
- El modelo responde a peticiones que el original declina; el autor traslada explícitamente al usuario la responsabilidad sobre el uso y las salidas.
- Sigue siendo un modelo de 1,5B: comete errores factuales y de razonamiento propios de su escala.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación inherente a modelos de este tamaño, no mitigado por la edición.
- La licencia Apache 2.0 permite uso comercial, pero la eliminación del rechazo puede generar contenido inapropiado en producción si no se aplican filtros externos.
- Las métricas de rechazo y ARC se midieron en float32; el GGUF Q4_K_M no fue evaluado, por lo que su comportamiento puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen2.5-1.5B-abliterated-mobile
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia del método (Arditi et al., 2024): "Refusal in Language Models Is Mediated by a Single Direction" (no se proporciona URL en la información disponible)
