# netprojects/Arete-27B-MTP-MLX-8bit

## Resumen

Arete-27B-MTP-MLX-8bit es una conversion al framework MLX de Apple Silicon del modelo NousResearch/Arete-27B, un ajuste fino supervisado (SFT) completo de Qwen3.8-27B orientado a respuestas factuales y directas sobre temas politicamente sensibles en siete areas, conservando capacidades generales y agenticas. La publica el usuario netprojects, no Nous Research, y la revision de pesos de origen es `108f0afb`. El modelo combina un transformer multimodal (texto e imagen) de unos 27.800 millones de parametros con una torre de vision congelada.

La particularidad de esta build es la cuantizacion afina a 8 bits (grupo 64) del modelo de lenguaje, manteniendo la torre de vision en bfloat16, lo que da un tamano de repositorio de unos 30 GB. Ademas incluye una cabeza MTP (multi-token prediction) tomada de Qwen/Qwen3.8-27B que actua como modelo borrador para decodificacion especulativa, acelerando la generacion aproximadamente 1,9x en codigo y 1,5x en prosa segun las mediciones del autor (sobre la build de 4 bits).

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo multimodal de ~27B con tool calling, modo thinking y capacidades de agente, sin salir del ecosistema MLX. La licencia Apache 2.0 y la fidelidad respecto a bf16 (99,1% de mismo siguiente token, KL 0,0005) lo hacen adecuado para entornos de produccion local, aunque la cabeza MTP proviene del modelo base y no del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivado de Qwen3.8-27B; incluye cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines, grupo 64 (modelo de lenguaje); torre de vision en bfloat16; existen builds de 6, 4, 3 y 2,5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), biblioteca mlx |

## Arquitectura y entrenamiento

El modelo base Arete-27B es un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research. Los datos de entrenamiento son exclusivamente de texto y el codificador de vision se mantuvo congelado durante el ajuste. El objetivo del entrenamiento es mejorar la factualidad y reducir la propaganda en respuestas sobre temas politicamente sensibles en siete areas, conservando las habilidades generales y agenticas del modelo original. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO.

Esta build concreta aplica cuantizacion afina de 8 bits (grupo 64) al modelo de lenguaje y deja la torre de vision en bfloat16. Incorpora una cabeza MTP (`model-mtp.safetensors`) que es la cabeza original de Qwen/Qwen3.8-27B (revision `37561816`), cuantizada al ancho de bits de la build. Como el `config.json` original de Arete-27B fija `mtp_num_hidden_layers` a 0, esta build lo pone a 1 para que los cargadores recojan la cabeza. La cabeza se entreno contra el modelo base, no contra Arete-27B, por lo que actua como borrador de un modelo distinto al ajustado. El tokenizador y la plantilla de chat son los ficheros originales de Nous Research, sin cambios.

## Capacidades

- Generacion de texto y razonamiento, heredados de Qwen3.8-27B.
- Comprension de imagenes (pipeline image-text-to-text) mediante la torre de vision.
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm devuelve como `tool_calls` de OpenAI.
- Capacidades agenticas y razonamiento multi-paso, con soporte de Terminal-Bench segun las cifras de Nous Research.
- Modo thinking activable mediante plantilla de chat (`enable_thinking`); por defecto mlx-vlm lo deja desactivado.
- Decodificacion acelerada mediante cabeza MTP como modelo borrador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Respuestas factuales y directas sobre temas politicamente sensibles en siete areas (objetivo declarado del ajuste fino).

## Casos de uso

- Asistencia en desarrollo sobre Mac: usar mlx-lm o mlx-vlm para generar codigo y revisar errores en terminales a partir de capturas, aprovechando la entrada de imagen y el tool calling en formato Qwen.
- Atencion al cliente automatizada: desplegar el modelo en local con mlx-lm server y aprovechar el tool calling para consultar APIs internas, manteniendo los datos en la maquina.
- Analisis de documentos y capturas: pasar imagenes de pantallas, diagramas o formularios al modelo via mlx-vlm para extraer texto y responder preguntas sobre el contenido.
- Agentes de automatizacion de terminal: integrar el modelo en flujos multi-paso que ejecutan comandos y verifican resultados, apoyandose en las cifras de Terminal-Bench-2.1 reportadas por Nous Research (70 frente a 67 del base).
- Generacion de codigo en produccion local: usar la cabeza MTP como borrador para acelerar la decodificacion (~1,9x en codigo segun el autor) en pipelines de CI o asistentes de IDE sobre Apple Silicon.
- Moderacion y respuestas sobre temas sensibles: emplear el ajuste fino para reducir propaganda (0,9% frente a 22% del base en 803 prompts con thinking off, segun Nous Research) en aplicaciones de divulgacion o analisis politico.
- Prototipado de asistentes multimodales en estaciones de trabajo Mac: la build de 8 bits ofrece la mayor fidelidad respecto a bf16 (99,1% mismo siguiente token) para evaluaciones que requieren precision.

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales de Arete-27B frente a Qwen3.8-27B (no son mediciones de esta build):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Metricas de fidelidad de las builds de netprojects (esta build en negrita):

| Build | Tamano | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Tool call / coding / thinking / vision |
|---|---:|---:|---:|---:|---:|---|
| 6-bit | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 | pass / 3/3 / 2/2 / pass |
| **8-bit** | **29,9 GB** | **8,63** | **99,1%** | **0,0005** | **no disponible** | **pass / 3/3 / 2/2 / pass** |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 | pass / 3/3 / 2/2 / pass |
| 3-bit | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 | pass / 3/3 / 2/2 / pass |
| 2,5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 | pass / 2/3 / 2/2 / text-only |

Rendimiento de decodificacion medido por el autor (Mac en silencio, greedy, thinking off):

| Build | Modo | tok/s sin MTP | tok/s con MTP | Aceleracion | Aceptacion de borradores |
|---|---|---:|---:|---:|---:|
| 4-bit | codigo (8 prompts, 384 tokens) | 32,1 | 62,2 | 1,94x | 84% |
| 4-bit | prosa (8 prompts, 384 tokens) | 32,6 | 47,7 | 1,47x | 55% |
| 4-bit | mixto (5 prompts, 256 tokens) | 20,5 | 39,8 | 1,95x | 75% |
| 8-bit | mixto (5 prompts, 256 tokens) | 13,1 | 28,6 | 2,18x | 77% |

La build de 8 bits no fue cronometrada en la prueba de codigo y prosa. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: el repositorio ocupa 29,9 GB; en la tabla del autor la build de 8 bits no tiene fila de memoria pico medida, pero la de 3 bits reporta 14,6 GB de pico con prompt de 8K tokens y la de 2,5 bits 13,8 GB. La de 8 bits requerira bastante mas.
- GPU/SoC recomendados: Apple Silicon (MLX). La build de 8 bits no tiene Mac recomendado explicitado en la tabla; por tamano, requiere equipos con memoria unificada holgada (la tabla solo asigna "24 GB+" a las builds de 3 y 2,5 bits).
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; no aplica a GPU NVIDIA/AMD por ser MLX.
- Despliegue: mlx-lm >= 0.32.2 (texto), mlx-vlm >= 0.7.11 (imagenes), servidor de mlx-lm con salida compatible OpenAI, LM Studio (tag declarado).
- Latencia y throughput: 13,1 tok/s sin MTP y 28,6 tok/s con MTP en la prueba mixta de 256 tokens (8 bits, Mac en silencio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-8bit (esta build) | ~27,8B | no disponible | Apache 2.0 | Hugging Face (MLX) | Cuantizacion 8 bits, MTP incluido, multimodal |
| NousResearch/Arete-27B | ~27,8B | no disponible | Apache 2.0 | Hugging Face (bf16) | Modelo base del ajuste fino; sin cabeza MTP |
| Qwen/Qwen3.8-27B | ~27,8B | no disponible | no disponible en la informacion | Hugging Face | Modelo base original; origen de la cabeza MTP |
| Builds de 6, 4, 3 y 2,5 bits de netprojects | ~27,8B | no disponible | Apache 2.0 | Hugging Face (MLX) | Alternativas de menor tamano con menor fidelidad |

## Limitaciones y advertencias

- La cabeza MTP proviene de Qwen3.8-27B, no de Arete-27B; sus borradores coinciden mas en codigo que en prosa libre, por lo que la aceleracion varia segun el prompt.
- Con decodificacion greedy, el texto puede divergir ligeramente del decoding plano en empates cercanos por el redondeo del chequeo por lotes.
- Los datos de entrenamiento del ajuste fino son solo de texto y la torre de vision esta congelada: las capacidades visuales no se han afinado.
- La build de 8 bits no tiene medicion publicada de memoria pico ni de GSM8K en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de ~27B; el ajuste fino busca mejorar factualidad pero no lo garantiza.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el ajuste fino se centra en temas politicamente sensibles y podria introducir sesgos propios.
- Idiomas soportados no especificados; verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base.
- Requiere hardware Apple Silicon; no es desplegable en GPU NVIDIA/AMD sin conversion a otro formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
