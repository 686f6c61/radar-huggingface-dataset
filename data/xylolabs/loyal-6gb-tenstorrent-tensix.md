# Xylolabs/loyal-6gb-Tenstorrent-Tensix

## Resumen

Loyal 6GB es un modelo de 27B parámetros con pesos ternarios (-1, 0, +1) desarrollado por Loyal AI, pensado para ejecutar un asistente personal en local. Su rasgo diferencial es que el checkpoint completo cabe en unos 6,16 GB, aproximadamente 8,7 veces menos que la misma arquitectura en 16 bits (53,8 GB), manteniendo una ventana de contexto de 262K tokens y capacidades de razonamiento y llamada a herramientas.

La ficha que nos ocupa, **Xylolabs/loyal-6gb-Tenstorrent-Tensix**, no es el modelo original sino un reempaquetado de terceros: una exportación en formato ternario adaptada a los NPU Tenstorrent Blackhole (Tensix). Se parte de `LoyalAI/loyal-6gb`, que a su vez se construye sobre la arquitectura híbrida Gated DeltaNet + GQA de Qwen3.8-27B: las 400 proyecciones lineales ternarias `TQ1_0` se repackean a tensores `tq2`/`bfp2c` de 2 bits con grupo de tamaño 256, y la rotación de entrada compartida por bloque de 1024 se aplica en tiempo de ejecución.

Es relevante ahora porque demuestra la viabilidad de servir modelos ternarios de gran tamaño en aceleradores no-GPU, con paridad verificada frente a `loyal-6gb.gguf` en llama.cpp y una licencia Apache 2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + GQA (heredada de Qwen3.8-27B) |
| Parámetros totales | 26,90B (modelo base Loyal 6GB); parámetros activos no disponibles |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantización | Ternaria: 400 proyecciones lineales en `tq2`/`bfp2c` (bfp2, 2 bits, grupo G=256); embeddings y LM head en int8 agrupado (G=256); normas y estado GDN en BF16/FP32 |
| Idiomas soportados | No disponibles oficialmente; los tests de verificación cubren inglés, coreano y prompts de aritmética, código, ciencia, lógica e historia |
| Licencia | Apache 2.0 (matching upstream; repackaging detallado en `NOTICE`) |
| Formato de pesos | Safetensors (carpeta `ternary-bfp2c/`), destino Tenstorrent Tensix mediante `tt-metal`/`ttnn`; upstream disponible en GGUF |

Otros datos del repositorio: tamaño del repo 8,9 GB (carpeta `ternary-bfp2c/` de 8,915 GB), librería `transformers`, pipeline `text-generation`, compatibilidad con endpoints, base de Qwen3.8-27B y de LoyalAI/loyal-6gb.

## Arquitectura y entrenamiento

El modelo original es un híbrido Gated DeltaNet + GQA procedente de Qwen3.8-27B, con todos los pesos mayoritariamente ternarios. La exportación de Xylolabs repackea las 400 proyecciones lineales ternarias del formato `TQ1_0` a tensores `tq2`/`bfp2c` (2 bits, grupo 256), con los vectores de signo de "explicit-post" plegados offline en los trits y una rotación de entrada compartida por bloque de 1024 aplicada en ejecución; las normas, el head y el estado GDN permanecen en BF16/FP32.

No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO o métodos de alineación. La model card original indica que es el primer checkpoint de Loyal 6GB y que el entrenamiento continúa. En cuanto a verificación numérica, la exportación declara paridad character-exact con `loyal-6gb.gguf` en `llama.cpp` en 9/9 prompts de prueba (raw y con plantilla de chat), token a token entre modos `hifi2` traced, `hifi4` traced y `hifi4` eager.

## Capacidades

- Generación de texto con razonamiento previo a la respuesta (modo "thinking").
- Llamada a herramientas (tool calling) en el formato de Loyal, con benchmarks específicos (BFCL v3/v4, τ²-bench, τ³-bench).
- Ejecución de tareas multi-paso y gestión de memoria persistente en el contexto de conversación.
- Seguimiento de instrucciones, incluido seguimiento de reglas nuevas (IFBench).
- Resolución de problemas de usuario con interacción (τ²-bench, τ³-bench).
- Capacidades multilingües: la verificación incluye inglés y coreano; el resto de idiomas no está formalmente documentado.
- Contexto largo de 262K tokens, adecuado para documentos extensos y conversaciones persistentes.
- Despliegue sobre NPU Tenstorrent Blackhole mediante `tensix-runner` y kernels `tensix-kernels`; también ejecutable en GGUF con llama.cpp como referencia.

## Casos de uso

- **Asistente personal en portátil:** con 6,16 GB en GGUF (y 8,9 GB en formato Tenstix), el modelo cabe en un equipo local junto al resto de aplicaciones, permitiendo que las consultas del usuario no salgan del dispositivo. Adecuado para privacidad y baja dependencia de red.
- **Atención al cliente con herramientas:** soporta tool calling con BFCL v4 de 75,0 y puede gestionar conversaciones multi-turno con contexto de 262K tokens, útil para agentes que consultan CRM, pagos o tickets en un mismo hilo sin perder estado.
- **Automatización de tareas empresariales (τ³-bench 84,2):** encaja en flujos que requieren completar una tarea end-to-end, como tramitar incidencias, actualizar registros o coordinar varias herramientas en secuencia.
- **Generación y revisión de código integrada en pipelines:**
  los tests de verificación incluyen prompts de código y el soporte de tool calling permite integrarlo con editores o CI/CD como asistente de revisión o de parches.
- **Procesado de documentos largos:** la ventana de 262K tokens permite resumir, extraer información o responder preguntas sobre manuales, contratos o repositorios completos en una sola pasada.
- **Experimentos de inferencia en NPU Tenstorrent:** el reempaquetado sirve para validar kernels ternarios en silicio Tensix (Blackhole p300c), medir throughput (pp32 122,01 tok/s, tg128 14,21 tok/s en `hifi2` traced) y comparar `hifi2` frente a `hifi4` en relación rendimiento/precisión.
- **Prototipado educativo e investigación:** punto de partida para estudiar cuantización ternaria, rotaciones de entrada y optimización de inferencia sobre hardware alternativo a GPU.

## Benchmarks y rendimiento

Datos publicados por Loyal AI para el modelo base Loyal 6GB frente a Bonsai 2.5 27B (otro ternario 27B) y Qwen 3.8 27B en 16 bits:

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas de usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completar tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose BFCL v4 de Loyal 6GB: Non-live AST 84,4; Live 78,2; Irrelevance detection 77,9; Multi-turn 53,0; Memory 69,3.

Rendimiento de la exportación Tensix en 1 chip Blackhole p300c (32 GiB DRAM, 19,49 GiB libres con max_seq=4352, greedy, temp=0):

| Fidelidad | Modo | pp32 (tok/s) | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) |
|---|---|---:|---:|---:|---:|
| hifi2 (por defecto) | traced | 122,01 | 152,76 | 14,21 | 14,01 |
| hifi4 | traced | 100,62 | 131,75 | 10,31 | 10,20 |
| hifi4 | eager | 102,10 | 131,77 | 5,67 | 5,20 |

Uso de DRAM: 12,25 GiB de 31,74 GiB en `hifi2` traced; hasta 31,87 GiB en `hifi4` eager.

## Requisitos de hardware

- **VRAM/dispositivo para inferencia:** el GGUF de 6,16 GB cabe en consumer GPU de gama media con cuantización ternaria; la carpeta `ternary-bfp2c/` ocupa 8,915 GB y requiere un NPU Tenstorrent (Blackhole con 32 GiB DRAM o superior según parámetros de ejecución; medido en p300c, 1 chip).
- **GPU recomendadas:** no disponible para la versión Tensix (es para NPU Tenstorrent Blackhole/Wormhole con soporte `tt-metal`). Para GGUF se puede ejecutar en RTX 3060/4060/4090 o Apple Silicon, aunque no se han publicado cifras concretas de latencia en esas plataformas.
- **¿Cabe en consumer GPU?** Sí en formato GGUF con VRAM de al menos ~7-8 GiB considerando overhead de contexto; en GPU de 24 GiB (RTX 4090) hay margen para contextos largos. La exportación Tensix está destinada a NPU, no a GPU consumer.
- **Despliegue:** `tensix-runner` + `tensix-kernels` v0.4.0 para Tenstorrent; `otensix run loyal:6gb`; llama.cpp para GGUF de referencia. vLLM, Ollama y TGI no están documentados para esta exportación.
- **Latencia y throughput:** medidos en Blackhole p300c con `hifi2` traced: ~14,2 tok/s en generación con d0 (14,01 con d4096) y ~122-153 tok/s de prefill. Con `hifi4` traced desciende a ~10,3 tok/s; modo eager `hifi4` llega a 5,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Loyal 6GB (original) | 26,90B | 262K | Ternaria (GGUF 6,16 GB) | IFEval 91,8; BFCL v3 76,2; τ³-bench 84,2 | Apache 2.0 | Hugging Face (LoyalAI) |
| Xylolabs/loyal-6gb-Tenstorrent-Tensix | 26,90B | 262K | Ternaria `tq2`/`bfp2c`, G=256 | Paridad character-exact con GGUF; 14,2 tok/s en 1 chip Blackhole | Apache 2.0 | Hugging Face (Xylolabs) |
| Bonsai 2.5 27B | ~27B | No disponible | Ternaria | IFEval 90,8; BFCL v3 72,6 | No disponible | No disponible |
| Qwen 3.8 27B (16 bits) | ~27B | No disponible en la ficha | BF16/FP16 (53,8 GB) | IFEval 91,3; BFCL v3 71,2 | No disponible | No disponible |

La ventaja clave de la exportación Tensix es el despliegue en NPU Tenstorrent sin pérdida medible de calidad frente al GGUF de referencia.

## Limitaciones y advertencias

- Es el **primer checkpoint** de Loyal 6GB; el propio autor indica que el entrenamiento continúa y los resultados pueden variar entre versiones.
- La ficha Tensix **no publica información sobre sesgos**, composición del dataset de entrenamiento ni evaluaciones de alucinación. Como todo modelo generativo, existe riesgo de alucinación, especialmente en dominios especializados.
- La verificación de idiomas se limita a inglés y coreano; conviene validar el rendimiento en castellano antes de usarlo en producción, ya que no está documentado como idioma soportado oficialmente.
- La exportación está acoplada a la API `tt-metal`/`ttnn` y a versiones concretas de `tensix-kernels` (v0.4.0, commit `fafffbe`) y `tensix-runner` (2026-12-21); los cambios de versión pueden romper la reproducción de los resultados.
- El modo `hifi4` reduce throughput (~10,3 tok/s frente a 14,2) sin mejora observada en los tests de paridad; usar `hifi2` por defecto salvo necesidad justificada.
- El uso de DRAM en `hifi4` eager alcanza 31,87 GiB de 32 GiB en p300c; planificar despliegues con margen o reducir `max_seq`.
- Licencia Apache 2.0 permisible para uso comercial, pero requiere mantener el `NOTICE` con detalles de repackaging y respetar las marcas registradas de Tenstorrent; el proyecto se declara independiente y no afiliado a Tenstorrent Inc.
- No hay información sobre el comportamiento en conversaciones largas más allá de la ventana de 262K ni sobre mitigaciones de prompt injection en tool calling; en entornos de agentes conviene añadir capas de validación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Modelo base Loyal 6GB: https://huggingface.co/LoyalAI/loyal-6gb
- GGUF de referencia: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Modelo base arquitectónico: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo / guía de ejecución: https://modelzoo.xylolabs.com/m/loyal-6gb-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de Loyal AI: https://loyal.ai/ y https://loyal.ai/6gb
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
