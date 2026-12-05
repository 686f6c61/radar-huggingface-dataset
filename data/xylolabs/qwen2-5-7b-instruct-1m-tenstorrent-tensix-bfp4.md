# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent. No es un modelo nuevo: es una conversión de pesos que aplica formatos de coma flotante por bloques (block floating point, BFP) sobre las matrices del transformer original, de modo que el modelo pueda ejecutarse de forma nativa en hardware Tenstorrent mediante las librerías tt-metal y ttnn.

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de 7.615.616.512 parámetros con una ventana de contexto extendida hasta 1 millón de tokens, orientado a generación de texto, razonamiento, código y conversación multi-turno. La versión de Xylolabs conserva esa arquitectura y ese contexto, pero reduce el peso en disco y en memoria al cuantizar las capas MLP y de atención con formatos bfloat4_b y bfloat8_b.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de despliegue de un LLM de 7B en aceleradores no-GPU (NPU Tensix); por otro, ofrece métricas de degradación (KL divergence respecto a BF16) que permiten evaluar el coste de la cuantización BFP4 frente a alternativas como Q4_K_M de llama.cpp. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado con block floating point para Tensix |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000.000 tokens (heredado del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (según la model card; el modelo base Qwen2.5 soporta multilingüismo, pero esta ficha declara solo inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / índice de shards para empaquetado en Tensix) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B-Instruct-1M original: un transformer decoder-only con atención multi-cabeza estándar, capas MLP con activación SwiGLU y normalización RMSNorm. El modelo base fue entrenado por el equipo Qwen con un corpus multilingüe y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO según la documentación de Qwen2.5), y la variante 1M extiende la longitud de contexto mediante entrenamiento adicional y técnicas de escalado de atención (RoPE con ajustes de frecuencia) para alcanzar 1 millón de tokens.

La contribución de Xylolabs no es de entrenamiento, sino de cuantización: aplica block floating point (BFP) sobre los pesos, agrupando valores en bloques que comparten un exponente y almacenando mantisas de 4 u 8 bits. La carpeta `bfp4/` deja la atención en bfloat8_b y las MLP en bfloat4_b, mientras que `bfp8/` usa bfloat8_b en atención y MLP. El resto de tensores permanece en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en formato TILE_LAYOUT de ttnn y verificar la ida y vuelta de los valores empaquetados.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones, heredado del ajuste Instruct de Qwen2.5.
- Generación de código y matemáticas (capacidades del modelo base Qwen2.5-7B-Instruct).
- Manejo de contextos muy largos (hasta 1M tokens) para resumen, recuperación y análisis de documentos extensos.
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5-Instruct).
- Capacidades multilingües del modelo base, aunque la model card de esta conversión declara únicamente inglés.
- Ejecución nativa en NPU Tensix mediante ttnn y tt-metal, con empaquetado de pesos en BFP4/BFP8.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está pensado para ejecutarse en NPU Tensix usando tt-metal/ttnn; se descargan los pesos de `bfp4/` o `bfp8/` y se empaquetan con `pack_tensix.py` para cargarlos en DRAM del dispositivo.
- Análisis de documentos largos: con 1M tokens de contexto, permite resumir contratos, informes o bases de código completas en una sola pasada, algo inviable con ventanas de 8k-32k.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso, aprovechando la ventana de 1M para mantener contexto de cliente sin truncar.
- Generación de código en pipelines internos: el modelo base soporta instrucciones y tool calling, por lo que puede integrarse en asistentes de código o revisión automatizada.
- Investigación en cuantización: las métricas de KL divergence (0.03451 para BFP4, 0.00154 para BFP8) permiten estudiar el impacto de BFP frente a Q4_K_M (0.03061) en tareas de generación.
- Prototipado en entornos sin GPU: al estar cuantizado para Tensix, sirve para validar cargas de trabajo LLM en aceleradores alternativos a NVIDIA/AMD.
- Evaluación comparativa de hardware: útil para benchmarks de throughput y latencia en NPU frente a GPU con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de fidelidad de cuantización:

| Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atención bfloat8_b) | 6,262 | 0,03451 |
| bfp8 (atención y MLP bfloat8_b) | 9,114 | 0,00154 |
| BF16 (Qwen2.5-7B-Instruct-1M) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,03061 |

La KL se calcula sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge). No está pensado para GPU convencional, aunque los pesos safetensors pueden cargarse en transformers con `dtype="bfloat16"` y `device_map="auto"`.
- VRAM/memoria: en BF16 el modelo ocupa unos 15,23 GB; en bfp4 empaquetado, 6,262 GB; en bfp8, 9,114 GB; Q4_K_M, 4,683 GB.
- GPU consumer: en BF16 requiere al menos 16 GB de VRAM (RTX 4090, RTX A6000); en bfp4 empaquetado cabría en GPUs de 8-12 GB si se convierte a un formato compatible, aunque el formato nativo es Tensix.
- Despliegue: transformers (carga directa), ttnn/tt-metal para Tensix, scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repo. No se documenta soporte para vLLM, llama.cpp u Ollama en esta conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4 | 7,6B | 1M | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (sin 1M) | 7,6B | 32k (ampliable) | BF16, GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128k | BF16, GGUF, AWQ | Llama 3.1 Community | Hugging Face |

La comparación directa más relevante es con el modelo base sin cuantizar: esta conversión sacrifica fidelidad (KL 0,03451 en BFP4) a cambio de reducir el peso a 6,26 GB y habilitar ejecución en Tensix. Frente a Q4_K_M de llama.cpp (KL 0,03061, 4,68 GB), BFP4 ofrece una fidelidad ligeramente inferior pero está optimizado para hardware Tenstorrent, no para CPU/GPU.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque el modelo base Qwen2.5 es multilingüe; el rendimiento en otros idiomas no está garantizado en esta conversión.
- La cuantización BFP4 introduce degradación medible (KL 0,03451 frente a BF16), superior a la de BFP8 (0,00154); para tareas sensibles a la precisión conviene usar bfp8 o BF16.
- El formato está diseñado para NPU Tensix; fuera de ese hardware, la carga en transformers funciona pero no aprovecha el empaquetado BFP nativo.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B, no mitigado por la cuantización.
- Sesgos heredados del corpus de entrenamiento de Qwen2.5; no se documentan evaluaciones de sesgo específicas para esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- No se han publicado benchmarks de tareas ni métricas de latencia/throughput, lo que limita la evaluación previa a producción.
- El repositorio ocupa 28,3 GB e incluye varias carpetas (bfp4, bfp8); conviene descargar solo la necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M Technical Report: https://arxiv.org/abs/2501.15383
