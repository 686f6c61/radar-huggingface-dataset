# tattrongvu/Jeffan-26B-A4B-2511-NVFP4

## Resumen

Jeffan-26B-A4B-2511-NVFP4 es una cuantización en NVFP4 del modelo Jeffan-26B-A4B-2511, desarrollado por el usuario tattrongvu y construido a su vez sobre google/gemma-4-26B-A4B-it. No es un modelo generativo al uso: está especializado en toma de decisiones estructurada, es decir, recibe un estado (texto) y un conjunto de preguntas tipificadas (elección múltiple, sí/no y puntuación) y devuelve, en un único forward pass, una distribución de probabilidad sobre cada opción, sin generar texto.

La relevancia de esta variante concreta es la cuantización: los 128 expertos enrutados de cada una de las 30 capas (unos 22,84B de los 25,81B de parámetros) se almacenan en FP4 (formato NVFP4 W4A4), lo que reduce los pesos de 51,6 GB a 18,8 GB y acelera la inferencia en las tensor cores FP4 de las GPU NVIDIA Blackwell, manteniendo según el autor la misma precisión que el modelo en bf16 sobre 4.000 preguntas de validación.

Arquitectura Mixture-of-Experts derivada de Gemma 4, con licencia Apache 2.0 y soporte exclusivo de vLLM (el checkpoint está en formato ModelOpt NVFP4 y transformers no lo ejecuta). El repositorio tiene 40 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Gemma 4), 30 capas con 128 expertos enrutados por capa |
| Parámetros totales | 14.386.941.232 (según safetensors); la model card cita 25,81B para el modelo base |
| Parámetros activos | "A4B" en el nombre sugiere ~4B activos (no confirmado en la información disponible) |
| Longitud de contexto | 98.312 tokens (valor de `--max-model-len` en el ejemplo de despliegue) |
| Tipos de cuantización | NVFP4 W4A4: valores FP4 E2M1 en bloques de 16 con escalas de bloque FP8 E4M3 y escala global FP32 por tensor; attention, MLP densa, router, embeddings, normas y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato ModelOpt NVFP4 (solo vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de tipo Gemma 4 con 30 capas, cada una con 128 expertos enrutados. La cuantización se aplicó con NVIDIA Model Optimizer 0.48.0 con batch size 1, afectando únicamente a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados (unos 22,84B de parámetros). Se mantienen en BF16 las proyecciones de atención (`q/k/v/o_proj`), la MLP densa, el router, los embeddings (atados a la capa de salida, de donde se leen las respuestas), las normas y la torre de visión. La calibración se realizó con 512 prompts de decisión en el formato propio del modelo, y los expertos de una misma capa comparten una única escala de entrada.

El modelo no genera texto: lee las probabilidades de los códigos de opción (`A`, `B`, … hasta 255 opciones) directamente de la capa de salida en un solo forward pass, y las renormaliza sobre los códigos de opción. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Toma de decisiones estructurada: responde preguntas de elección múltiple devolviendo una probabilidad por opción.
- Preguntas de sí/no (`noul`) con probabilidad asociada.
- Preguntas de puntuación (`score`) sobre una escala de criterios.
- Lectura de probabilidades en un único forward pass, sin generación de tokens.
- Soporte de hasta 255 opciones por pregunta mediante códigos alfabéticos.
- Conserva la torre de visión del modelo base en BF16, aunque el ejemplo de despliegue la desactiva (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`).
- Multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica un ticket (estado) en equipos como facturación, daños en envío o soporte técnico, con probabilidades calibradas que permiten umbrales de derivación automática, tal como muestra el ejemplo de la model card.
- Enrutamiento de decisiones en pipelines de agentes: dado un estado y un conjunto de acciones posibles, el modelo devuelve la distribución sobre acciones, apto como política de selección en un sistema multi-agente.
- Moderación y clasificación de contenido: preguntas de elección múltiple sobre categorías de riesgo, aprovechando la salida probabilística para decidir cuándo escalar a revisión humana.
- Encuestas y anotación asistida: puntuación automática de textos sobre escalas de criterios (`score`), útil para preetiquetar datasets.
- Verificación de condiciones en flujos de negocio: preguntas de sí/no (`noul`) sobre estados de un proceso, con probabilidad asociada para auditar decisiones.
- Despliegue de alta concurrencia en GPU Blackwell: al reducir pesos a 18,8 GB y latencia a 12,9 ms de mediana (p95 de 49,0 ms) en una B200, encaja en servicios con requisitos de latencia estrictos y presupuesto de memoria ajustado.
- Clasificación con contexto largo: la ventana de 98.312 tokens permite pasar documentos extensos como estado de la decisión.

## Benchmarks y rendimiento

Resultados publicados por el autor (no son resultados oficiales de leaderboard; ambos modelos medidos en una NVIDIA B200 con las mismas configuraciones de servidor vLLM):

| Modelo | Kit sample index (4.150 peticiones, HLE excluido) | Precisión top-1 en 4.000 preguntas de validación | Misma respuesta top-1 que bf16 | Latencia mediana / p95 (una petición a la vez) |
|---|---:|---:|---:|---:|
| Jeffan-26B-A4B-2511 (bf16) | 68,83 | 75,72% | – | 18,5 / 79,1 ms |
| Jeffan-26B-A4B-2511-NVFP4 | 69,18 | 75,72% | 95,4% | 12,9 / 49,0 ms |

La diferencia de +0,35 en kit sample está dentro del ruido de la muestra (aproximadamente ±1,5 puntos). La latencia se midió sobre 700 peticiones construidas como el conjunto de latencia del leaderboard, tras 10 peticiones de calentamiento, con prefix caching activado. En la suite pública completa el modelo bf16 obtiene 67,02; la versión NVFP4 no se evaluó en la suite completa.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,8 GB de pesos en NVFP4; con overhead de KV cache y activaciones, el ejemplo oficial usa `--gpu-memory-utilization 0.85`.
- GPU obligatorias: tensor cores FP4 de NVIDIA Blackwell (medido en una NVIDIA B200). No funciona en arquitecturas anteriores.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por requisito de FP4; no disponible información sobre otras GPU Blackwell de consumo.
- Despliegue: exclusivamente vLLM (versión 0.34.0rc1.dev1205 o superior desde el wheel indicado), con el plugin `jeffan_vdec` en `PYTHONPATH` y `JEFFAN_VDEC=1`. transformers no ejecuta este checkpoint.
- Endpoints: `POST /v1/systemone` y `POST /v1/decisions` (compatible con el SDK `openai` mediante `client.decisions.create`).
- Latencia: 12,9 ms de mediana y 49,0 ms de p95 con una petición a la vez en una B200; throughput con batching no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Jeffan-26B-A4B-2511-NVFP4 | 14,39B (safetensors); 25,81B según model card del base | 98.312 | Apache 2.0 | safetensors NVFP4, solo vLLM | Cuantizado, 18,8 GB, requiere Blackwell |
| Jeffan-26B-A4B-2511 (bf16) | 25,81B | no disponible | Apache 2.0 | bf16, vLLM | Modelo base sin cuantizar, 51,6 GB, 18,5 ms de mediana |
| google/gemma-4-26B-A4B-it | no disponible | no disponible | no disponible | no disponible | Modelo original sobre el que se construye Jeffan |

No se dispone de información sobre otros modelos comparables de la misma categoría (decisión estructurada) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo funciona en GPU NVIDIA Blackwell con tensor cores FP4; no es desplegable en hardware anterior.
- Requiere vLLM y el plugin `jeffan_vdec`; no es compatible con transformers ni con llama.cpp/Ollama.
- No es un modelo generativo: no produce texto libre, solo probabilidades sobre opciones predefinidas.
- Los benchmarks son del autor, no oficiales, y la comparación en la suite completa solo existe para la versión bf16.
- El 4,6% de las preguntas de validación obtienen una respuesta top-1 distinta a la del modelo bf16, lo que implica cierta divergencia tras la cuantización.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de calibración (512 prompts de decisión).
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Gemma 4, cuyos términos no se detallan en la información disponible.
- El repositorio tiene muy poca tracción (40 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tattrongvu/Jeffan-26B-A4B-2511-NVFP4
- Modelo base: https://huggingface.co/tattrongvu/Jeffan-26B-A4B-2511
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Wheel de vLLM usado en el ejemplo: https://wheels.vllm.ai/8d5e012ab97fb267da35b23941538f8a523b7fc2/vllm-0.34.0rc1.dev1205%2Bg8d5e012ab-cp38-abi3-manylinux_2_28_x86_64.whl
