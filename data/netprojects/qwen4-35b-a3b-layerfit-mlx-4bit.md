# netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Group. Combina 35B parametros totales con 3B parametros activos por token, e incorpora una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Este repositorio concreto es una cuantizacion de 4 bits en formato MLX, empaquetada por NetProjects para su ejecucion en Apple Silicon.

La relevancia de esta ficha reside en que el build LayerFit 4-bit aplica una estrategia de cuantizacion selectiva: mantiene a 8 bits las rutas criticas (proyecciones de atencion, expertos compartidos, mezcladores de hiperconexion y tabla de embeddings), deja los expertos enrutados a 4 bits y la cabeza de salida a 6 bits. El resultado son 35,2 GB de pesos en 7 shards, con una fidelidad medida del 90,3% de acuerdo top-1 en texto y codigo y del 94,2% en respuestas de chat respecto al modelo BF16 original.

El modelo resuelve el problema de ejecutar un MoE vision-lenguaje de gran tamano en hardware Apple Silicon con memoria unificada, incluyendo opciones de offload de la tabla n-gram a SSD y de expertos a disco para equipos con menos RAM. Esta construido sobre la revision upstream `849378c8db0d4537b7c6731738147378729d8920` y actualizado el 8 de diciembre de 2026 con los nuevos pesos MTP publicados por Qwen el 7 de diciembre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida, hiperconexiones y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B en el modelo principal + 20B en la tabla n-gram |
| Parametros activos | 3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (LayerFit selectivo: 8 bits en rutas criticas, 4 bits en expertos enrutados, 6 bits en cabeza de salida, 4 bits affine grupo 32 en tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,2 GB; GGUF disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE vision-lenguaje con 35B parametros totales y 3B activos por token. La arquitectura incorpora atencion lineal hibrida, mezcladores de hiperconexion, expertos compartidos y una cabeza MTP (multi-token prediction) nativa que permite decodificacion especulativa. Ademas, integra una tabla de embeddings n-gram de 20B parametros (12,8 GB en cuantizacion 4-bit) que actua como memoria asociativa de secuencias. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.

Sobre el entrenamiento del modelo base no se dispone de detalles en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La cuantizacion LayerFit se realizo con oMLX 0.8.5 en modo `oq` con calibracion en streaming, usando 1.024 muestras de calibracion x 512 tokens recogidas sobre los pesos BF16 originales, capa a capa, y redondeo basado en matriz de importancia. Los pesos MTP se actualizaron el 8 de diciembre de 2026 a la revision `e45bb95` publicada por Qwen; los pesos principales no cambiaron.

## Capacidades

- Generacion de texto y codigo con fidelidad del 90,3% top-1 respecto al BF16 en ventanas de texto y codigo.
- Respuestas conversacionales multi-turno con fidelidad del 94,2% top-1 en prompts de chat.
- Comprension de imagenes (pipeline image-text-to-text); el paquete ha superado una prueba de pregunta sobre imagen.
- Tool calling / function calling estructurado; el paquete ha pasado una llamada a herramienta estructurada y el uso del resultado devuelto.
- Razonamiento multi-paso y uso de agentes, apoyado por la cabeza MTP para decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistencia conversacional en local para Mac: el modelo gestiona dialogos multi-turno con contexto conversacional y mantiene una fidelidad del 94,2% top-1 frente al BF16, adecuado para prototipos de atencion al cliente sin enviar datos a la nube.
- Preguntas sobre imagenes en escritorio: gracias al pipeline image-text-to-text, se puede usar para describir capturas, responder preguntas sobre diagramas o extraer informacion de documentos escaneados en local.
- Automatizacion con tool calling: integrable en flujos donde el modelo invoca funciones externas (APIs, busquedas, calculadoras) y consume el resultado, como asistentes de productividad en Apple Silicon.
- Generacion y revision de codigo en local: con fidelidad del 90,3% top-1 en texto y codigo, sirve para autocompletado, explicacion de fragmentos y generacion de tests en entornos de desarrollo sobre Mac.
- Investigacion y evaluacion de cuantizacion: util para estudiar el impacto de la cuantizacion selectiva LayerFit comparando este build 4-bit con los hermanos 2.5, 3, 5, 6 y 8 bits.
- Despliegue en Macs con memoria limitada: mediante offload de la tabla n-gram a SSD y de expertos a disco (`moe_expert_offload_resident_fraction: 0.25`), permite ejecutar el modelo en equipos con 10 GB de limite de memoria MLX, a costa de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad frente al BF16 original:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 90,3% | 0,046 |
| Respuestas de chat (12 prompts) | 451 | 94,2% | 0,076 |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 35,2 GB; se recomienda al menos 48 GB de memoria unificada para carga completa con margen.
- GPU: exclusivamente Apple Silicon (MLX); probado en M5 Max segun la model card.
- En consumer GPU (NVIDIA/AMD) no es directamente ejecutable en formato MLX; para esas plataformas existe el repo hermano GGUF para llama.cpp.
- Opciones de despliegue: runtime Qwen4 de oMLX 0.8.5 (via Homebrew), o el runner offline incluido `run_qwen4.py` (decodificacion greedy, una peticion a la vez). No hay soporte en `mlx-lm` / `mlx-vlm` estandar todavia.
- Offload para Macs pequenos: `qwen4_ple_ssd_offload: true` y `moe_expert_offload_enabled: true` con `moe_expert_offload_resident_fraction: 0.25`; medido en el hermano 3-bit con 6,8 GB de pico y calidad intacta (este 4-bit necesita algo mas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B LayerFit MLX 4-bit (este) | 35B totales / 3B activos | no disponible | MLX safetensors (35,2 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B LayerFit MLX 8-bit | 35B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen4-35B-A3B LayerFit MLX 2.5-bit | 35B totales / 3B activos | no disponible | MLX safetensors | Apache 2.0 | Hugging Face (repo hermano) |
| Qwen4-35B-A3B GGUF (IQ2_M a Q8_0) | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face (repo hermano) |

No se dispone de datos de rendimiento comparativo entre estos builds ni frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 es del 90,3% en texto/codigo y del 94,2% en chat; no es identico al BF16 original.
- Requiere el runtime Qwen4 de oMLX 0.8.5; no funciona con `mlx-lm` / `mlx-vlm` estandar, lo que limita la portabilidad.
- El runner offline incluido solo hace decodificacion greedy y una peticion a la vez; no es apto para servidores concurrentes.
- El offload a SSD reduce la velocidad de forma significativa, aunque mantiene la calidad.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados; verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group ni al equipo Qwen; conservar el aviso de atribucion y el fichero `LICENSE`.
- El modelo base puede tener sus propias limitaciones de contexto y seguridad no recogidas en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Build hermano 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build hermano 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build hermano 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build hermano 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build hermano 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio web de NetProjects: https://netprojects.com
