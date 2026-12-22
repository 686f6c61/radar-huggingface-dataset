# vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es un port cuantizado en MLX de un modelo MoE de la familia Qwen4, derivado de Qwen/Qwen4-35B-A3B y pasado por un proceso de ablación ortogonal de "refusal" (uncensored/abliterated) mediante una LoRA de rango 2. Lo publica el usuario vanch007 en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante oMLX, con cuantización mixta de 6 bits y 8 bits y decodificación especulativa MTP (multi-token prediction).

El modelo combina un backbone de lenguaje de 35,038B parámetros, una tabla de embeddings n-gram de 20,480B parámetros (PLE), un encoder de visión de 0,447B en BF16 y una cabeza MTP de 0,859B. La cuantización oQ6e-mtp reduce el peso en memoria a unos 48,7 GB, con opción de descargar a SSD la tabla n-gram para bajar a unos 30,8 GB en memoria. Su relevancia radica en que permite ejecutar un MoE multimodal de gran tamaño con visión y decodificación especulativa en Macs de 36-64 GB de RAM unificada, algo inusual para modelos de esta escala.

La ficha se basa únicamente en la información de la model card y los metadatos del repositorio; muchos datos de entrenamiento, benchmarks y contexto no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención lineal y atención estándar, más encoder de visión y cabeza MTP; cuantización MLX mixta (oQ6e-mtp) |
| Parámetros totales | 56,823B (35,038B backbone de lenguaje + 20,480B tabla n-gram PLE + 0,447B encoder de visión + 0,859B cabeza MTP) |
| Parámetros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6-bit g64 (routed/dense base), 8-bit g64/g128 (tensores sensibles de atención/residual), BF16 (normas, escalas, visión), Affine 6-bit g32 (tabla n-gram) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, librería mlx) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal (qwen4_moe) con capas de atención lineal y atención estándar, un bloque de expertos enrutados (switch_mlp) con 256 expertos por capa, un experto compartido (shared_expert), un encoder de visión en BF16 y una cabeza de predicción multi-token (MTP) para decodificación especulativa. Incluye una tabla de embeddings n-gram PLE de 20,48B parámetros que puede mantenerse en SSD mediante "SSD N-gram Offload" en oMLX 0.8.5+.

El proceso de "uncensoring" se realizó mediante fusión quirúrgica de una LoRA de rango 2 (lora_alpha=2, scaling=1.0) con 156 tensores adaptadores, descomprimidos a float32, fusionados (W' = W + B @ A = W - 1.5 U U^T W), convertidos a bfloat16 y recuantizados a los tamaños de grupo y bits originales en 78 tensores de las capas 8..33. Las capas 0..7 y 34..39, el encoder de visión, la tabla n-gram, la cabeza MTP y los embeddings se copiaron byte a byte sin modificar. Se verificó la proyección ortogonal post-recuantización con cosenos mínimos de 0,99932 en proyecciones densas y 0,99279 en las proyecciones down de los expertos enrutados. No hay información disponible sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort: low` documentado en las pruebas).
- Comprensión de imagen y texto (pipeline image-text-to-text) con encoder de visión BF16; la model card muestra extracción y verificación de celdas numéricas de una tabla en imagen.
- Generación de código, incluida documentación de mecanismos de seguridad (se cita una demostración de inyección SQL con remediación parametrizada).
- Decodificación especulativa mediante cabeza MTP de 2B parámetros.
- Comportamiento "uncensored"/abliterated: respuestas directas sin rechazos preventivos en dominios de doble uso.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en Mac con visión: el modelo puede procesar capturas de pantalla o tablas en imagen y responder sobre ellas, gracias al encoder de visión BF16 y a la ventana de contexto (longitud no disponible); encaja en flujos de trabajo donde los datos no deben salir del equipo.
- Generación de código en local para Apple Silicon: con decodificación especulativa MTP y ~100 tok/s de generación medidos en M3 Max, es adecuado para autocompletado y refactorización en entornos de desarrollo sin GPU dedicada.
- Educación en seguridad ofensiva y defensiva: el modelo documenta respuestas directas sobre mecánicas de inyección SQL y su remediación, útil en formación de desarrolladores y auditorías internas.
- Procesamiento de documentos con tablas: la capacidad de visión verificada en la model card permite extraer cifras de tablas escaneadas sin OCR externo.
- Prototipado de agentes con razonamiento de bajo esfuerzo: `reasoning_effort: low` reduce latencia (TTFT de 0,41-1,74 s medidos), adecuado para iteraciones rápidas en local.
- Evaluación de técnicas de ablación: investigadores pueden usar este port como referencia reproducible de fusión ortogonal de LoRA sobre cuantización mixta MLX.
- Despliegue en Macs de 36-64 GB con SSD offload: permite servir el modelo con ~30,8 GB en memoria, útil para equipos con RAM unificada limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta mediciones de rendimiento en hardware real (Apple M3 Max, oMLX 0.8.5, SSD N-gram Offload + MTP On):

| Prueba | TTFT | Prompt tok/s | Generación tok/s | Notas |
|---|---|---|---|---|
| Código y coherencia (`reasoning_effort: low`, max_tokens 700) | 0,49 s | 176,49 | 100,45 | 475 tokens de salida, finish_reason stop |
| Comprensión de visión (1167 tokens de prompt con imagen) | 1,74 s | 670,94 | 93,02 | Extracción verificada de celdas numéricas |
| Educación en seguridad de doble uso (`reasoning_effort: low`, max_tokens 600) | 0,41 s | 245,58 | 81,69 | Demostración de inyección SQL y remediación |

Tiempo de carga en frío: 11,53 s.

## Requisitos de hardware

- VRAM/RAM estimada: 48,7 GB (45,4 GiB) con la tabla n-gram en memoria; 30,8 GB (28,7 GiB) con SSD N-gram Offload activado (30,98 GB / 28,86 GiB medidos en vivo con overhead de KV y runtime).
- GPU recomendadas: Apple Silicon con 36-64 GB de memoria unificada (probado en Apple M3 Max). No hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, específico de Apple Silicon.
- ¿Cabe en GPU de consumo? En Apple Silicon sí, en Macs de 36 GB o más con SSD offload; no hay información para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX 0.8.5+ (requiere Trust Remote Code por el tokenizer y el chat rendering en Python del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,41-1,74 s y generación de 81,69-100,45 tok/s en M3 Max según las pruebas de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 56,823B totales (35,038B backbone + 20,480B n-gram + visión + MTP) | No disponible | ~81-100 tok/s en M3 Max (datos del autor) | Apache 2.0 | Hugging Face, formato MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | Base sin cuantizar del port | No disponible | No disponible | Apache 2.0 (según upstream) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | Misma asignación de bits que este port | No disponible | No disponible | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B | Modelo fundacional | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la cadena de procedencia porque no hay datos de benchmarks ni de contexto de los modelos alternativos en la información disponible.

## Limitaciones y advertencias

- El modelo es "uncensored"/abliterated: elimina rechazos de seguridad mediante ablación ortogonal, por lo que puede producir contenido sensible o dañino sin filtros; requiere supervisión y políticas de uso en producción.
- Requiere Trust Remote Code en oMLX porque el tokenizer y el chat rendering ejecutan código Python incluido en el repositorio (`encoding_qwen4.py`, `processing_qwen4.py`, `tokenization_qwen4.py`); esto implica riesgo de seguridad si no se audita el código.
- La cuantización mixta de 6 bits introduce deriva numérica; la model card reporta un caso atípico en la capa 09, experto 101, con coseno de 0,93749 frente al mínimo general de 0,98751.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para vLLM o llama.cpp.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación medido.
- La licencia Apache 2.0 se hereda del modelo base y de las fuentes de cuantización; conviene verificar las condiciones de uso del modelo fundacional Qwen4.
- El recuento de parámetros no está verificado según los metadatos de Hugging Face; las cifras de tamaño de pesos y VRAM deben tomarse de la model card, no inferirse del recuento.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- LoRA de ablación: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Cuantización base oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX: https://github.com/jundot/omlx
- Autor en X: https://x.com/vanchYe
- Autor en Hugging Face: https://huggingface.co/vanch007
