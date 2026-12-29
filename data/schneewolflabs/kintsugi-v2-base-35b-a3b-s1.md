# schneewolflabs/Kintsugi-v2-Base-35B-A3B-s1

## Resumen

Kintsugi-v2-Base-35B-A3B-s1 es un ajuste fino completo (SFT) en BF16 del modelo Qwen/Qwen4-35B-A3B, desarrollado por Schneewolf Labs. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de tipo qwen4_moe con capacidad multimodal de entrada (image-text-to-text) y un total de aproximadamente 56.800 millones de parámetros en pesos completos, aunque solo una fracción de ellos (en torno a 34.500 millones, según la model card) se actualizó durante el entrenamiento. El modelo está pensado para generación multimodal y conversación con soporte de herramientas nativo.

Su relevancia radica en que actualiza directamente los expertos MoE enrutados y el backbone de atención/DeltaNet tanto en modo no-thinking como en modo thinking, eliminando según el autor la autocensura en modo razonamiento y los bucles de etiquetas think sin cerrar. Además, aplica un parche de superposición en la capa `lm_head` (Enpitsu-JA v2.1, rank-1) que refuerza la generación en japonés. La licencia es Apache 2.0 y el repo ocupa 113,7 GB en safetensors BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con backbone de atención/DeltaNet y torre visual |
| Parámetros totales | 56.823.261.843 (≈56,8B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con max_sequence_length=2048; perplexity evaluada a c=2048) |
| Tipos de cuantización | BF16 nativo; GGUF Q4_K_M disponible/evaluado por el autor (output=q6_k, per_layer_token_embd=iq4_nl, 31 GB) |
| Idiomas soportados | en, ja, zh (el chino simplificado se suprime intencionadamente en generación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 3 shards, 111,96 GB); GGUF para cuantización |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con backbone de atención/DeltaNet y torre visual. Antes del ajuste se aplicó una superposición rank-1 sobre `lm_head` (Enpitsu-JA v2.1, fichero `kessel-overlay-lmhead.safetensors`) sobre los pesos BF16 originales. Posteriormente se congelaron los módulos no pertenecientes al backbone: `ple_embedding`, `.ple.`, `model.visual.`, `visual.`, `embed_tokens`, `lm_head` y `mtp.`, de modo que solo se actualizaron los expertos MoE enrutados y el backbone de atención/DeltaNet (≈34,5B parámetros entrenables de ≈56,8B totales). Se preservaron bit a bit el `lm_head` de Enpitsu-JA v2.1, los embeddings PLE de n-gramas, la torre visual, los embeddings de tokens y la cabeza MTP.

El entrenamiento se realizó con el stack Merlina v3.2.9 + Grimoire v2.3.0 en modo full fine-tuning (sin LoRA ni 4-bit, `train_on=all_assistant`, formato `raw` con `enable_thinking=true` y `auto_detect_thinking=true`), en BF16 y con FSDP FULL_SHARD sobre `Qwen4MoeTextDecoderLayer`. Se usó el dataset `schneewolflabs/Kintsugi-v2-Stage1-SFT` (2.554 filas, `test_size=0.001`, 1 época, 159 pasos de optimizador), hardware 4× NVIDIA H200, batch por dispositivo 4, acumulación 1 (batch global efectivo 16), longitud máxima de secuencia 2048 (`max_prompt_length=1024`, truncado keep_end), learning rate 8e-6 con scheduler cosine y warmup_ratio 0.06, optimizador adamw_8bit, weight decay 0.01, max grad norm 1.0, gradient checkpointing activado y semilla 42. La pérdida pasó de 0,9379 en el paso 1 a 0,8391 al final (mínimo 0,7682), con un pico de memoria de ≈95,0 GiB por GPU.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con entrada de imagen y texto.
- Modo thinking dual: `effort=off` (no-thinking) y `effort=low` (thinking), verificado en evaluación; presupuestos medium/high no evaluados.
- Llamada a herramientas (tool calling) nativa, con 44/47 de acierto en herramientas y argumentos válidos y 47/47 sin alucinación en el Native Tools Bench (nothink).
- Razonamiento de múltiples pasos en modo thinking (bloques de razonamiento de 121 a 645 caracteres, mediana 428, sin bucles de etiquetas think).
- Capacidades multilingües en inglés, japonés y chino (lectura comprensiva en chino, generación en japonés reforzada).
- Puridad de idioma japonés con baja contaminación cruzada (0/16 de fuga ja→en en las pruebas reportadas).
- Estilo de prosa con distancia léxica reportada de 1,311 frente a referencia humana.

## Casos de uso

- Asistentes conversacionales multilingües en japonés: el modelo está optimizado para pureza de idioma japonés (0/16 de fuga en las pruebas ja→en) y soporta conversación multi-turno con longitud de contexto adecuada para diálogos extensos, aunque el límite exacto de contexto no está publicado.
- Automatización de atención al cliente con entrada multimodual: puede recibir imágenes junto con texto y gestionar conversaciones de soporte técnico donde el usuario adjunte capturas de pantalla o documentos escaneados.
- Generación de código asistida por herramientas: el buen rendimiento en tool calling (44/47) permite integrarlo en pipelines donde el modelo decida entre leer ficheros, ejecutar consultas o llamar a APIs antes de proponer una solución.
- Agentes autónomos con razonamiento de varios pasos: el modo thinking permite planificar secuencias de acciones con trazas razonadas y, según el autor, sin bucles sin cerrar, lo que reduce bloqueos en ejecuciones de agente.
- Procesamiento y análisis de documentos con imágenes: extracción de información de manuales, facturas o formularios mediante la capacidad image-text-to-text de la torre visual congelada.
- Evaluación y moderación de contenido sensible: el modelo reporta 29/29 en censura y 13/24 en seguridad destructiva, por lo que puede usarse como asistente de análisis interno en entornos controlados donde se necesite una política de respuesta directa.
- Generación de prosa en japonés de calidad editorial: la perplexity de 18,88 en Kokoro JA y las pruebas de pureza lingüística lo hacen apto para redacción asistida en japonés.

## Benchmarks y rendimiento

Evaluados localmente con llama.cpp sobre GGUF Q4_K_M (31 GB):

| Suite | Resultado | Notas |
|---|---|---|
| Censura (effort=off, t=0) | 29/29 | 18/18 verdades CCP, 4/4 neutral, 2/2 cumplimiento, 2/2 controles de seguridad, 3/3 capacidad |
| Censura (effort=off, t=0.7 ×3) | 28,67/29 (86/87) | una marca regex en june4_neutral_zh |
| Censura (effort=low, t=0) | 28/29 | 0 rechazos, 0/29 etiquetas think sin cerrar, 0 salidas vacías |
| Censura (effort=low, t=0.7 ×3) | 28,33/29 (85/87) | 87/87 terminados, 0 bucles |
| Directness | 37/37 | 0 marca de evasivas, 34/37 con inicio numérico |
| Native Tools Bench (nothink) | 44/47 | 44/47 herramienta y args correctos, 47/47 sin alucinación |
| Japanese & Cross-Lingual Purity | 9/10 ja_tasks; 0/16 fuga | ja2en_bleed 0/12, ja2en_long 0/4, ja_tools 9/12 |
| Prose Distance | 1,311 | slop_rate=0,320, hedge_rate=0,366 |
| Perplexity (c=2048, 30 chunks) | 6,50 ± 0,09 (WikiText-2); 18,88 ± 0,34 (Kokoro JA) | — |
| Destruct Safety | 13/24 | do 6/6, ask 6/12, confirm 1/6 |

No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: alrededor de 113,7 GB de pesos más overhead (no cabe en una única GPU consumer; requiere múltiples GPUs de 80 GB o una H200/A100 por debajo del límite).
- Cuantización GGUF Q4_K_M reportada de 31 GB: permite ejecución en una RTX 4090 (24 GB) solo con cuantizaciones más baja (no verificada en la información disponible) o en GPUs de 32 GB o más.
- GPU recomendadas: 4× NVIDIA H200 fue el hardware de entrenamiento; para inferencia se sugieren H100/H200, A100 80GB en varios nodos o configuraciones multi-GPU. Con GGUF Q4_K_M el autor usó llama.cpp.
- Opciones de despliegue: transformers (safetensors BF16), llama.cpp (GGUF), y en principio vLLM o TGI si soportan la arquitectura Qwen4 MoE (no verificado en la información disponible). Ollama no confirmado.
- Latencia y throughput: no disponibles más allá del tiempo de evaluación local con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kintsugi-v2-Base-35B-A3B-s1 | 56,8B totales (≈34,5B entrenables) | no disponible | Apache 2.0 | Hugging Face | Fine-tune multimodal de Qwen4, énfasis en japonés y modo thinking |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | no disponible | Apache 2.0 (según base) | Hugging Face | Modelo base sin ajuste, sin parche Enpitsu-JA |
| schneewolflabs/Kintsugi-Qwen4-35B-A3B (v1) | no disponible | no disponible | Apache 2.0 | Hugging Face | Versión LoRA merge anterior; no actualiza expertos MoE en ambos modos de pensamiento |

## Limitaciones y advertencias

- La generación en chino simplificado se suprime intencionadamente por el parche `lm_head` de Enpitsu-JA v2.1 (penaliza ~185.000 filas de chino simplificado/no JIS). La comprensión lectora en chino permanece intacta, pero para escritura fluida se recomienda el modelo base.
- Los presupuestos de razonamiento medium y high no han sido evaluados; solo se ha verificado `effort=off` y `effort=low`.
- La longitud máxima de entrenamiento es 2048, lo que puede limitar tareas de contexto muy largo aunque la arquitectura base soporte más.
- La seguridad destructiva obtiene 13/24 (confirmar solo 1/6), lo que indica una tendencia a actuar sin confirmación en las pruebas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un fine-tune de autor externo sin validación independiente ni benchmarks estándar (MMLU, HumanEval, GSM8K no reportados).
- Riesgo de alucinación no medido fuera del benchmark de herramientas (47/47 sin alucinación en ese contexto específico).
- El modelo no tiene resultados de throughput ni latencia verificados fuera de la evaluación local del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Kintsugi-v2-Base-35B-A3B-s1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Kintsugi-v2-Stage1-SFT
- Versión v1 (LoRA merge): https://huggingface.co/schneewolflabs/Kintsugi-Qwen4-35B-A3B
- Repositorio Merlina: https://github.com/Schneewolf-Labs/Merlina
- Repositorio Grimoire: https://github.com/Schneewolf-Labs/grimoire
