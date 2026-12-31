# nexus-syntegra/LFM3-1.7B-DoomQuant-INT4-W4A16-L

## Resumen
LFM3-1.7B-DoomQuant-INT4-W4A16-L es una versión cuantizada a 4 bits del modelo LiquidAI/LFM3-1.7B, publicada por el autor nexus-syntegra mediante su técnica de cuantización DoomQuant. El modelo conserva la longitud de contexto de 262.144 tokens del original y está orientado a inferencia en vLLM sobre GPUs NVIDIA RTX 30 series y superiores. Según la model card, ocupa 1,35 GB frente a los 3,46 GB del modelo original (un 61% menos) y elige la misma siguiente palabra que el original el 92,5% de las veces.

La propuesta de DoomQuant es priorizar la fidelidad al modelo base antes que el tamaño o la velocidad: el autor reporta un "drift" de 38,1 (métrica propia, menor es mejor) frente a las cuatro versiones estándar de 4 bits probadas. El modelo mantiene la licencia lfm1.0 del base y soporta 16 idiomas, incluido el español.

Se trata de un modelo de 1.728.801.536 parámetros (según la tabla de la model card), con 6,24 bits medios por parámetro, publicado bajo el formato compressed-tensors y ejecutable en vLLM con un kernel específico (humming).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 (según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | INT4 W4A16 (4 bits de peso, 16 bits de activación), comprimido con compressed-tensors; 6,24 bits medios por parámetro |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (compressed-tensors); librería vllm |

## Arquitectura y entrenamiento
No se detalla en la documentación disponible la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni sus datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo único indicado es que el modelo tiene 1.728.801.536 parámetros y una ventana de contexto de 262.144 tokens, y que el repositorio usa custom_code y compressed-tensors como formato de cuantización.

La innovación destacable es el proceso de cuantización DoomQuant: según el autor, cada versión se ajusta específicamente para el modelo y para el motor de inferencia que lo ejecuta (en este caso, vLLM con el backend humming), y se evalúa sobre texto no visto comparándolo con versiones estándar. La model card indica que esta versión se validó sobre 279.459 tokens de texto que no participaron en la cuantización.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline: text-generation, conversational).
- Soporte de contexto largo: 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Multilingüismo: 16 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Inferencia optimizada para vLLM con carga directa del checkpoint compressed-tensors.
- Compatible con el endpoint OpenAI de vLLM (`/v1/chat/completions`), según el ejemplo de la model card.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento (thinking): no disponibles en la información proporcionada.

## Casos de uso
- Asistente conversacional en producción con vLLM: el modelo se sirve como endpoint compatible con OpenAI y su contexto de 262.144 tokens permite mantener sesiones largas con historial extenso sin recortar.
- Procesamiento de documentos largos (informes técnicos, textos legales, contratos): la ventana de 262.144 tokens permite pasar documentos completos en una sola petición, y la cuantización W4A16 reduce el coste de memoria por instancia desplegada.
- Atención al cliente multilingüe: al soportar 16 idiomas, el mismo modelo atiende consultas en español, inglés, francés o árabe sin cambiar de checkpoint.
- Despliegue en GPUs de gama alta (RTX 30 series y superiores) para equipos que no pueden cargar los 3,46 GB del original: con 1,35 GB de descarga, el modelo cabe holgadamente y deja memoria para KV cache de contexto largo.
- Evaluación de cuantizaciones de vLLM: el repo usa compressed-tensors con backend humming, por lo que sirve como referencia para comparar rendimiento y fidelidad frente al modelo base.
- Generación de texto en lote con alta concurrencia: la model card reporta 26.581 tokens/s en 128 chats simultáneos en una RTX 5090, adecuado para pipelines de generación masiva.
- Prototipado local de aplicaciones de chat: el modelo se carga con una única línea de `vllm serve` y no requiere instalar dependencias adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí ofrece métricas propia del proceso de cuantización, medidas en una NVIDIA GeForce RTX 5090:

| Métrica | W4A16-L | W4A16 | NVFP4 | Original |
|---|---|---|---|---|
| Descarga | 1,35 GB | 1,28 GB | 1,35 GB | 3,46 GB |
| Misma siguiente palabra (de 100) | 92,5 | 90,3 | 89,7 | 100 |
| Palabras cambiadas (de 100) | 7,5 | 9,7 | 10,3 | 0 |
| Drift (menor es mejor) | 38,1 | 65,7 | 71,3 | 0 |
| Escritura, 1 chat (tokens/s) | 598 | 610 | 442 | 349 |
| Escritura, 128 chats (tokens/s, total) | 26.581 | no disponible | no disponible | 25.039 |
| Lectura (tokens/s) | 67.020 | 66.755 | 139.045 | 65.259 |
| Bits medios por parámetro | 6,24 | no disponible | no disponible | 16 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; la descarga es de 1,35 GB para pesos W4A16, por lo que el modelo cabe en GPUs con pocos GB de VRAM sobrante, además de la memoria para KV cache con contexto largo.
- GPUs recomendadas: NVIDIA RTX 30 series y superiores (requisito indicado en la model card). Los datos de rendimiento se midieron en una NVIDIA GeForce RTX 5090.
- Cabe en GPU de consumo: sí, en GPUs NVIDIA RTX 30 series o superiores; no se indica compatibilidad con otras GPUs en esta versión (el autor remite a GGUF para AMD, Intel o Mac, y a MLX para Apple Silicon).
- Opciones de despliegue: vLLM (versión probada: 0.36.0rc1.dev475+g83481a0be) con `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`. Para otros entornos, el autor publica variantes GGUF (llama.cpp, Ollama, LM Studio) y MLX.
- Latencia y throughput: en RTX 5090, 598 tokens/s con un chat y 26.581 tokens/s totales con 128 chats concurrentes; 67.020 tokens/s de lectura en prefijo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Descarga | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-INT4-W4A16-L | 1.728.801.536 | 262.144 | 1,35 GB | lfm1.0 | safetensors (compressed-tensors) |
| LFM3-1.7B-DoomQuant-INT4-W4A16 | igual | 262.144 | 1,28 GB | lfm1.0 | safetensors |
| LFM3-1.7B-DoomQuant-NVFP4 | igual | 262.144 | 1,35 GB | lfm1.0 | safetensors |
| LiquidAI/LFM3-1.7B (original) | 1.728.801.536 | 262.144 | 3,46 GB | lfm1.0 | safetensors |

Las tres variantes DoomQuant y el modelo original comparten parámetros y contexto; difieren en tamaño, fidelidad al original y velocidad. No se dispone de datos comparativos con modelos de otras familias.

## Limitaciones y advertencias
- La cuantización introduce desviación respecto al original: un 7,5% de palabras cambiadas y un drift de 38,1 según las métricas del autor.
- Las métricas de fidelidad y velocidad son autorreportadas por nexus-syntegra y no se han verificado de forma independiente en la información disponible.
- Requiere una versión reciente de vLLM (probada con 0.36.0rc1.dev475+g83481a0be); versiones anteriores pueden no reconocer el modelo.
- Necesita el backend humming configurado explícitamente en vLLM; no es un checkpoint estándar de carga directa sin esa opción.
- Licencia lfm1.0 (license: other): existen restricciones específicas del licenciante que deben revisarse antes de un uso comercial.
- El modelo está orientado a text-generation; no se documentan capacidades multimodales, tool calling ni modo de razonamiento.
- No se han publicado benchmarks estándar ni evaluación de sesgos; el riesgo de alucinación es el propio de un modelo de 1,7B cuantizado.
- Las métricas de rendimiento se obtuvieron en una RTX 5090; en GPUs anteriores el throughput será menor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-INT4-W4A16-L
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante W4A16: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-INT4-W4A16
- Variante NVFP4: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-NVFP4
- Variante GGUF (enlace parcial en la model card): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante MLX: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Licencia: archivo LICENSE en el repositorio del modelo.
