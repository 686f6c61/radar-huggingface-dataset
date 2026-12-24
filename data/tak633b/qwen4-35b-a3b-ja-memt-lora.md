# tak633b/qwen4-35b-a3b-ja-memt-lora

## Resumen
Qwen4-35B-A3B-JA-MemT-LoRA es un adaptador LoRA experimental en formato PEFT (BF16, 22,7 MB, 380 tensores) desarrollado por el usuario tak633b sobre el modelo base Qwen/Qwen4-35B-A3B. Se ha entrenado mediante MLX QLoRA (cuantización de 4 bits) en Apple Silicon, destilando datos de maestros de precisión completa DeepSeek-V4.1-Flash e Inkling-2-Mini, y está orientado a japonés limpio, programación práctica, recuperación de memoria jerárquica, compresión de memoria tipo Sleep y defensa frente a inyección de prompts.

El adaptador se aplica en tiempo de ejecución mediante `Splash --lora` sobre el GGUF de 30 GB del modelo base, sin necesidad de reempaquetar o recuantizar los pesos. Su innovación principal es el Hybrid Thinking seleccionable por petición a través de `reasoning_effort` ( `none`, `low`, `high`, `xhigh`), entrenado con una mezcla exacta 50:50 de ejemplos con etiquetas think activadas y desactivadas, además de un filtrado estricto para eliminar caracteres CJK no CP932 (es decir, ideogramas simplificados chinos) en las respuestas y trazas de razonamiento en japonés.

Es relevante ahora porque permite añadir capacidades específicas de idioma y de memoria de agente a un modelo MoE multimodal grande distribuyendo solo 22,7 MB de delta, lo que reduce drásticamente el coste de personalización y de despliegue en estaciones Apple Silicon. Se trata de un artefacto experimental, con 62 descargas y sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer MoE multimodal Qwen/Qwen4-35B-A3B (adaptador de 380 tensores, rank 16, alpha 32, dropout 0,05) |
| Parametros totales | No disponible en el adaptador; el modelo base se identifica como Qwen4-35B-A3B (35 B en el nombre, sin desglose publicado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en el adaptador; el entrenamiento usó max_seq_len=1024 |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base se usa en MLX 4-bit QLoRA durante el entrenamiento y en GGUF UD-IQ4_XS o mlx-community 4-bit-text en inferencia |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (PEFT/LoRA, librería `peft`), compatible con aplicación en runtime sobre GGUF vía Splash |
| Tamano del adaptador | 22,7 MB (380 tensores) |
| Capas adaptadas | 40 capas: `self_attn.{q,k,v,o}_proj`, `linear_attn.out_proj`, `mlp.shared_expert.{gate,up,down}_proj` |
| Pipeline | image-text-to-text |
| Tag adicionales | vision, multimodal, coding, memory, sleep-consolidation, hybrid-thinking, mlx, experimental |

## Arquitectura y entrenamiento
El adaptador modifica únicamente la torre de lenguaje del modelo base (la torre de visión, `vision_tower`, permanece intacta), por lo que las entradas de imagen siguen funcionando cuando no se activa `--language-only` y se acompaña del `--mmproj` en el caso de GGUF. Se inyectan rangos LoRA en todas las 40 capas, cubriendo las proyecciones de autoatención (q, k, v, o), la proyección de salida de atención lineal (`linear_attn.out_proj`) y las tres proyecciones del experto compartido (`mlp.shared_expert.{gate,up,down}_proj`), lo cual es coherente con una arquitectura híbrida que combina atención estándar y atención lineal dentro de un bloque MoE.

El entrenamiento se realizó en una máquina Apple M5 Max con Splash 1.9.1 usando MLX QLoRA sobre el modelo base cuantizado a 4 bits. El conjunto de datos v2 cuenta con 1200 filas de entrenamiento (50 % con etiquetas think activadas y 50 % desactivadas) y 80 filas de validación, todas ellas filtradas para no contener ideogramas CJK fuera de CP932. Las 640 filas con razonamiento provienen de DeepSeek-V4.1-Flash y cubren programación, recuperación de memoria jerárquica, compresión Sleep y seguridad frente a inyección; las 640 filas sin razonamiento provienen de DeepSeek-V4.1-Flash e Inkling-2-Mini. La configuración fue r=16, alpha=32, dropout=0,05, 240 pasos, LR 2,0e-5, max_seq_len=1024 y enmascarado del prompt. La pérdida de validación bajó de 1,634 a 0,895 con train_loss final de 0,849. No se documentan fases de RLHF o DPO.

Como complemento se incluye el script `vam_sleep_memory.py`, implementación en Python de biblioteca estándar sin dependencias que reproduce la valoración de memoria VAM/VRA descrita en arXiv:2612.29081 y una consolidación Sleep de tres niveles (L0 episódico, L1 resúmenes comprimidos, L2 núcleo fijado) pensada para reutilizar la caché de prefijo en RAM de Splash. La memoria persistente y el cálculo de puntuaciones VAM/VRA residen en ese script y no en los pesos del LoRA.

## Capacidades
- Generación de texto y razonamiento en japonés e inglés, con trazas de razonamiento controlables mediante `reasoning_effort` (`none`, `low`, `high`, `xhigh`).
- Modo de razonamiento híbrido seleccionable por petición a través de la API compatible con OpenAI (`/v1/chat/completions`), con `reasoning_tokens = 0` cuando se solicita `none`.
- Programación práctica en japonés, orientada a tareas de código destiladas de DeepSeek-V4.1-Flash.
- Recuperación de memoria jerárquica y compresión de memoria tipo Sleep en tres niveles.
- Defensa frente a inyección de prompts y cumplimiento de reglas de comportamiento, según el conjunto de destilación.
- Capacidad multimodal de entrada de imagen heredada del modelo base, siempre que no se use `--language-only`.
- Compatibilidad con decodificación especulativa DFlash2 y caché KV en formato NVFP4 en Splash.
- Filtrado estricto de ideogramas simplificados chinos en japonés (verificación con 0 caracteres no CP932 en las pruebas del autor).

## Casos de uso
- Atención al cliente en japonés con respuestas directas: configurando `reasoning_effort` en `none` se obtiene una respuesta inmediata (0,12 s y 20 tokens totales en la verificación del autor), adecuada para turnos rápidos en chats de soporte.
- Asistente de programación en japonés con razonamiento opcional: con `high` se activan trazas de hasta 253 tokens de razonamiento (1,92 s y 450 tokens totales en la prueba), útil para explicar decisiones de diseño o depurar código paso a paso.
- Agentes con memoria jerárquica: combinando el LoRA con `vam_sleep_memory.py` se pueden almacenar episodios L0, comprimirlos en resúmenes L1 y fijar un núcleo L2 reutilizable como prefijo en la caché de Splash.
- Defensa frente a inyección de prompts en flujos de agentes: el adaptador está entrenado explícitamente con ejemplos de seguridad e inyección, lo que permite usarlo como capa de refuerzo en asistentes que procesan contenido no confiable.
- Compresión periódica de memoria de sesión: los procesos tipo Sleep permiten condensar conversaciones largas en resúmenes con coste controlado, aprovechando el bajo tamaño del adaptador y su aplicación en runtime.
- Asistentes multimodales ligeros en Apple Silicon: manteniendo la torre de visión intacta, el adaptador puede acompañar a consultas sobre imágenes en japonés sin necesidad de reentrenar el modelo base.
- Prototipado rápido de personalizaciones idiomáticas y de memoria con presupuesto de almacenamiento mínimo (22,7 MB frente a los 30 GB del GGUF base).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica una verificación de inferencia en directo con Splash 1.9.1 sobre M5 Max, `mlx-community/Qwen4-35B-A3B-4bit-text` + `--lora`, temperatura 0,0:

| `reasoning_effort` | Latencia | Tokens totales | Tokens de razonamiento | CJK no CP932 | Resultado |
|---|---:|---:|---:|---:|---|
| `none` | 0,12 s | 20 | 0 | 0 | Respuesta directa japonesa instantánea |
| `low` | 0,31 s | 82 | 20 | 0 | Razonamiento ligero y respuesta precisa |
| `high` | 1,92 s | 450 | 253 | 0 | Razonamiento completo con tabla MemT estructurada |

Además, la pérdida de validación pasó de 1,634 a 0,895 durante el entrenamiento (train_loss 0,849, sin sobreajuste declarado).

## Requisitos de hardware
- VRAM/unified memory: depende principalmente del modelo base, no del adaptador. El autor lo probó en Macs Apple Silicon de 16 GB a 128 GB con el GGUF cuantizado UD-IQ4_XS (base descrita como ~30 GB en el texto de la model card) o con la versión MLX 4-bit-text.
- GPU recomendadas: el adaptador se ha validado en Apple M5 Max; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: viable en Apple Silicon de 16 GB en adelante según el autor; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: Splash (`splash serve`) con `--lora`, `--kv-format nvfp4`, `--state-format bf16`, `--ple-memory 64M`, `--expert-memory auto`, `--max-cache-disk 0`; compatible con DFlash2 y, en general, con servidores que soporten adaptadores PEFT/LoRA, sin documentación específica para vLLM, llama.cpp, Ollama o TGI.
- Latencia observada: 0,12 s (`none`), 0,31 s (`low`) y 1,92 s (`high`) por respuesta en el entorno del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JA-MemT-LoRA (este) | Adaptador LoRA PEFT sobre Qwen4-35B-A3B | Adaptador de 22,7 MB; base 35 B (según nomenclatura) | No disponible | Apache-2.0 | Hugging Face, 62 descargas |
| Qwen/Qwen4-35B-A3B (base) | Modelo multimodal MoE | 35 B (nombre) | No disponible | Apache-2.0 | Hugging Face (referenciado como base) |
| Qwen4-35B-A3B-GGUF (unsloth, UD-IQ4_XS) | Cuantización GGUF del base | 35 B, cuantizaciones IQ | No disponible | Apache-2.0 | Hugging Face |
| DeepSeek-V4.1-Flash | Modelo maestro de destilación | No disponible | No disponible | No disponible | Usado como fuente de datos de entrenamiento |
| Inkling-2-Mini | Modelo maestro de destilación | No disponible | No disponible | No disponible | Usado como fuente de datos de entrenamiento |

No hay comparativas de rendimiento publicadas frente a adaptadores japoneses equivalentes.

## Limitaciones y advertencias
- Adaptador experimental: el propio autor advierte que las alucinaciones sobre detalles ausentes de memoria no son garantizadamente cero, y recomienda verificar hechos críticos contra los documentos fuente.
- Sin benchmarks públicos: no hay MMLU, HumanEval, GSM8K ni evaluaciones independientes; solo las métricas de validación y la prueba de latencia del autor.
- Dependencia estrecha del modelo base: el adaptador está acoplado a Qwen/Qwen4-35B-A3B y a la configuración de Splash (capas, expertos compartidos, esquema `reasoning_effort`); su uso fuera de ese entorno no está documentado.
- La memoria persistente, la puntuación VAM/VRA y la consolidación Sleep no residen en los pesos, sino en el script `vam_sleep_memory.py`, por lo que su comportamiento depende de la integración externa.
- Contexto efectivo no verificado más allá de la ventana de entrenamiento (1024) y la del modelo base; no se publican pruebas de recuperación en secuencias largas.
- Licencia Apache-2.0 con los avisos heredados de Qwen/Qwen4-35B-A3B; conviene revisar los términos del base antes de uso comercial.
- Idiomas limitados a japonés e inglés; el filtrado anti-chino simplificado es una propiedad entrenada, no una barrera formal.
- La verificación de calidad se realizó exclusivamente en Apple Silicon con temperatura 0,0; no hay validación en GPUs NVIDIA ni con otras cuantizaciones del base.

## Enlaces
- Página de Hugging Face: https://huggingface.co/tak633b/qwen4-35b-a3b-ja-memt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia usado en quickstart: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Versión MLX 4-bit-text usada en verificación: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Paper VAM/VRA: https://arxiv.org/abs/2612.29081
- Splash (herramienta de despliegue): `brew install incoai/tap/splash` (no se proporciona URL directa en la información disponible)
