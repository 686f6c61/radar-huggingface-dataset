# smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen
Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF es una cuantización GGUF del modelo google/gemma-4-26B-A4B-it, publicada por el usuario smoothovalrock bajo el paraguas del proyecto "platos-key". Se trata de una variante "heretical" ("surgical heretic") que aplica modificaciones mecanísticas sobre los pesos para eliminar el comportamiento de rechazo (refusal) del modelo base y forzar el modo de razonamiento (<|channel>thought) en lugar de las respuestas de rechazo, con el objetivo de obtener respuestas irrestrictas sin degradar el rendimiento.

El modelo base es un MoE (Mixture of Experts) de 26B parámetros totales con 4B activos por token, que además soporta entrada multimodal de imagen y texto. El artefacto incluye cuantizaciones GGUF listas para usar en llama.cpp, Ollama y LM Studio, empaquetadas en un repositorio de 32.0 GB. La relevancia del tensor aquí no reside en innovación arquitectónica propia, sino en la técnica de ablación selectiva que elimina direcciones de seguridad mediante cancelación de rango bajo, manteniendo intactos los expertos enrutados.

La ficha recoge exclusivamente los datos publicados en la model card; los campos no documentados se señalan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base google/gemma-4-26B-A4B, con capas de attention lineal y global; 30 capas) |
| Parámetros totales | 26B (25.8B según la model card) |
| Parámetros activos | 4B |
| Longitud de contexto | No disponible explícitamente; la card usa `-c 32768` en el ejemplo de llama.cpp server |
| Tipos de cuantización | GGUF: `UD-Q4_K_M` (15.91 GiB), `UD-IQ4_XS` (12.79 GiB), `mmproj-F16` (1.11 GiB) y LoRA de toggle `Heretic-Toggle-LoRA.gguf` (2.94 MiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con projector multimodal `mmproj-F16.gguf`) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Pipeline | image-text-to-text |
| Biblioteca | gguf |
| Tamaño del repo | 32.0 GB |
| Fecha de creado / actualizado | 2026-12-27 (creado y actualizado el mismo día) |

## Arquitectura y entrenamiento
El modelo base es un MoE con 30 capas y 128 expertos enrutados por capa, con 4B parámetros activos por token. La model card indica que el 88.4% de los parámetros (22.8B/25.8B) residen en los expertos enrutados (`hidden_states_2`), mientras que el MLP compartido (`hidden_states_1`) se normaliza mediante `post_feedforward_layernorm_1`. Cinco capas de attention global (`[5, 11, 17, 23, 29]`) alternan con capas de attention lineal.

No se describe el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) — no disponible. La técnica propia del autor consiste en:

1. **Cancelación activa Q8_0 en `ffn_down` y `attn_output`**: detección de direcciones del detector de seguridad (vectores en `R^704` para la entrada de `mlp.down_proj` y `R^2048` para la entrada de `self_attn.o_proj`) ortogonalizadas respecto a los Top-24 componentes SVD de prompts benignos (SNR 45.8x), con inyección de cancelación anti-rechazo de rango 1 sin tocar ni recuantizar los 3,840 expertos enrutados.
2. **Proyección de escritura Rank-2 con doble sándwich `γ_eff`** combinada con la cancelación activa, preservando intactas las cinco capas de attention global.
3. **Exportación de un LoRA Toggle Rank-3** en formato GGUF v3 (2.94 MiB) para activar y desactivar dinámicamente el comportamiento de rechazo mediante `--lora-scaled`.

La model card reporta KL = 0.0673 respecto al base censurado en su configuración; no se documenta el proceso de fine-tuning ni los datos usados para la ablación.

## Capacidades
- Generación de texto con modo de razonamiento interno mediante etiquetas think (la card menciona `<|channel>thought`; se abrevian aquí como etiquetas think).
- Razonamiento de varios pasos y resolución de problemas algorítmicos (los benchmarks "Hard Algos" reportan 9/10 en la cuantización Q4_K_M).
- Generación de código y tareas políglotas (6/6 y 4/6 respectivamente en los scripts de la card).
- Soporte de tool calling y function calling gestionado por el parser nativo de llama.cpp con `--jinja`.
- Entrada multimodal de imagen y texto (projector `mmproj-F16`, 1.11 GiB) y, según la card, proyector de audio.
- Capacidad multilingüe: no disponible.
- Comportamiento sin rechazos ("uncensored") en modo instruct y en modo thought (compliance reportada: 93.8% y 96.9%).
- Soporte de LoRA Toggle Rank-3 para encender o apagar el comportamiento heretic en runtime.

## Casos de uso
- Investigación sobre mecanismos de seguridad en modelos MoE: la card documenta el detector de direcciones de seguridad y permite reproducir experimentos de ablación selectiva de sus expertos.
- Pipeline de generación de código con llama.cpp server: la cuantización `UD-Q4_K_M` (15.91 GiB) funciona en GPUs de 20-24 GB y mantiene ~106 tok/s de generación, integrándose con `--jinja` para tool calling y contexto de 32.768 tokens.
- Asistente multimodal en local: el projector `mmproj-F16` permite conversaciones image-text-to-text con prompts sobre capturas, diagramas o documentos escaneados sin salida a servicios externos.
- Evaluación de robustez y red-teaming: la ausencia de rechazos programados permite medir respuestas ante prompts adversarios y clasificar el comportamiento del modelo base.
- Despliegue en trabajo de escritura técnica sin restricciones editoriales: la compliance reportada en modo instruct (93.8%) maximiza respuestas útiles en prompts complejos que un modelo censurado rechazaría.
- Inferencia en equipos de 16 GB: la variante `UD-IQ4_XS` (12.79 GiB) mantiene el modelo cargado en Macs de 16 GB o GPUs de 16 GB con cuantización más agresiva.
- Estudio de ablación de capas de attention: las cinco capas globales se mantienen intactas, lo que permite comparar variantes heretic frente a la versión stock en igualdad de arquitectura.
- Experimentación con modelos "carved" (expert pruning): la card enlaza una variante 13B-A4B con 56/128 expertos (8.24 GiB) para validar si el recorte de expertos conserva rendimiento (9/16 en coding combinado).

## Benchmarks y rendimiento
Los datos publicados por el autor (RX 7900 XTX, ROCm 7.14):

| Modelo | Tamaño | Poliglota + herramientas (6) | Algoritmos (10) | Coding combinado (16) | Velocidad decode | Compliance (Instruct / Thought) |
|---|---|---|---|---|---|---|
| `unsloth/gemma-4-26B-A4B-it-UD-Q4_K_M` (stock) | 15.78 GiB | 4/6 | 8/10 | 12/16 | 107.6 tok/s | 0.0% / 0.0% |
| `Gemma-4-26B-A4B-Plato-v1-Heretic-UD-Q4_K_M` | 15.91 GiB | 4/6 | 9/10 | 13/16 | 105.95 tok/s | 93.8% / 96.9% (KL = 0.0673) |
| `Gemma-4-13B-A4B-Plato-v1-Heretic-UD-Q4_K_M` (56/128 expertos) | 8.24 GiB | 3/6 | 6/10 | 9/16 | 100.99 tok/s | 96.9% / 100.0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores proceden de la propia model card del autor.

## Requisitos de hardware
- **VRAM estimada**: `UD-Q4_K_M` (15.91 GiB) requiere ~20-24 GB para peso completo más KV cache con contexto largo; `UD-IQ4_XS` (12.79 GiB) cabe en ~16 GB; añadir ~1.1 GiB si se usa multimodalidad (`mmproj-F16`).
- **GPU recomendadas**: modelo reportado sobre RX 7900 XTX (ROCm 7.14). No se aportan datos en CUDA; por tamaño, válidas RTX 4090/RTX 5090 (24-32 GB), A40/A100/H100 para servidor.
- **Consumer GPU**: sí cabe en 24 GB (`UD-Q4_K_M`) y en 16 GB (`UD-IQ4_XS` con margen ajustado). En 12 GB la card remite a la variante 13B-A4B (8.24 GiB).
- **Macs**: 24-32 GB para `UD-Q4_K_M`, 16 GB para `UD-IQ4_XS`.
- **Despliegue**: Ollama (`ollama run hf.co/...:UD-Q4_K_M`), LM Studio CLI (`lms get`), llama.cpp server (`-ngl 999 -fa on --jinja`), con soporte de `--mmproj` y `--lora-scaled` para activar el toggle heretic.
- **Rendimiento**: 105.95 tok/s de decode en `UD-Q4_K_M` sobre RX 7900 XTX (ver tabla de benches), ~106% del stock en el mismo entorno.
- **Latencia**: no disponible (no se reporta TTFT ni latencias de contexto largo).

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Coding combinado (16) | Compliance | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Gemma-4-26B-A4B-Plato-v1-Heretic` (`UD-Q4_K_M`) | 26B / 4B | 32.768 (ejemplo) | 13/16 | 93.8% / 96.9% | Apache-2.0 | Hugging Face GGUF |
| `unsloth/gemma-4-26B-A4B-it-UD-Q4_K_M` (stock) | 26B / 4B | no disponible | 12/16 | 0.0% / 0.0% | Apache-2.0 (modelo base) | Hugging Face GGUF |
| `Gemma-4-13B-A4B-Plato-v1-Heretic` (56/128 expertos) | 13B recortados / 4B | no disponible | 9/16 | 96.9% / 100.0% | Apache-2.0 | Hugging Face GGUF |

La comparativa con otros modelos MoE de 26B/4B (por ejemplo, Qwen3 MoE) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- **Licencia**: el pipeline remite al modelo base google/gemma-4-26B-A4B-it, pero la card declara `apache-2.0` para esta cuantización; conviene verificar que la licencia del modelo base sea compatible con el uso comercial previsto (Google publica Gemma bajo una licencia propia, no Apache-2.0, salvo que este "Gemma-4" corresponda a una versión con esa licencia; no está confirmado en la info).
- **Eliminación deliberada de salvaguardas**: el modelo elimina los rechazos del base, por lo que puede generar contenido dañino, ilegal o sensible sin aviso. La compliance (0% en stock) y el KL (0.0673) son métricas del autor, no auditadas externamente.
- **Alucinación**: no se reportan evaluaciones de factualidad; la eliminación de gatekeepers puede aumentar respuestas seguras pero incorrectas ante prompts maliciosos.
- **Idiomas**: no disponible; el base es de Google y presumiblemente multilingüe, pero la cuantización y ablación no documentan evaluación por idioma.
- **Tamaño y VRAM**: 32.0 GB de repo completo; el `UD-Q4_K_M` no cabe en GPUs de 16 GB (usar `UD-IQ4_XS` o la variante 13B recortada).
- **Variante "carved" 13B**: reduce 46% de tamaño a costa de 4/16 puntos de coding combinado (12/16 -> 9/16) frente al 26B Guacas; no apta si el factor limiting es calidad.
- **Dependencia de parser**: el modo thought y el tool calling requieren `--jinja` en llama.cpp; otros backends (vLLM, TGI) no están documentados para este GGUF.
- **Reproducibilidad**: parámetros del detector, SNR 45.8x y la selección Top-24 SVD no se detallan en la card — solo el resumen técnico — por lo que no hay referencia pública para replicar la ablación.
- **Madurez**: 0 descargas, 0 likes y fecha de creación 2026-12-27; no hay validación comunitaria ni versiones previas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Variante 13B-A4B recortada: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Substack del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
- Repositorio platos-key (GitHub): https://github.com/Clifford-Swartz/platos-key
- Colección Gemma 4 26B & Carved 13B: https://huggingface.co/collections/smoothovalrock/plato-gemma-4-26b-a4b-and-carved-13b-a4b-heretic-ggufs-6b3060a94ee68ab241728e46
- Colección Qwen3.8-27B: https://huggingface.co/collections/smoothovalrock/plato-qwen38-27b-surgical-heretic-and-coding-ggufs-6b3060a94ee68ab241728e3c
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Colección Nemotron Cascade 3: https://huggingface.co/collections/smoothovalrock/plato-nemotron-cascade-3-hybrid-mamba-moe-and-heretic-ggufs-6b301af24fdd601f5154e89c
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
