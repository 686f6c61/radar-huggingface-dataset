# ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20

## Resumen

E2K cd82 (`clean73-gamenull-e90-p20`) es un modelo derivado de Qwen/Qwen3.8-27B, publicado por el usuario ziyan98, que sirve como checkpoint inicial de RL para el proyecto E2K (experience-to-knowledge). Se construye plegando directamente (direct fold) un LoRA de conocimiento protegido en el espacio nulo (null-space) sobre pesos completos en BF16 safetensors, de modo que el conocimiento inyectado (73 afirmaciones de nivel 0 autoextraidas en 20 pasadas) no degrade las capacidades previas del modelo base en matemáticas y juego.

El modelo tiene 27.356.728.560 parámetros, un tamaño de repositorio de 54,7 GB y pipeline image-text-to-text, lo que indica que hereda capacidades multimodales del modelo base Qwen3.8-27B. La relevancia actual reside en su metodología: el plegado en subespacio nulo con energía 0,90 y fuga máxima de 6,49e-6 demuestra que es posible internalizar conocimiento nuevo con daño mínimo en tareas no relacionadas (NLL de matemáticas held-out pasa de 0,3078 a 0,3081, +0,0003; daño en NLL de gameplay no-list de +0,0041).

La licencia es Apache 2.0 y el formato de pesos es safetensors, cargable con transformers, sglang o miles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; tag `qwen3_5` en el Hub) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checksums en `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y aplica un LoRA de conocimiento protegido en subespacio nulo (game+math null-space protected knowledge LoRA), plegado directamente en los pesos completos en BF16. La fuente de conocimiento son 73 afirmaciones de nivel 0 limpias, autoextraidas en 20 pasadas. El subespacio de protección se define con respuestas no-list de juego (72 spans) y soluciones MATH (100 filas), con `energy=0.90`.

El plegado directo usa `kept_share = 1.0`, `max_null_leak = 6.49e-6` y `seed = 0`. Los métricas de puerta verificadas indican que la recitación NLL baja de 3,34 a 0,08, mientras que el NLL de matemáticas held-out (think) apenas cambia (0,3078 a 0,3081), el daño en NLL de gameplay no-list es de +0,0041, `plain_gap_closed` alcanza 5,97 % y `matched_nll_gap_closed` 6,59 %. En ejecuciones en vivo, `start22` (40 actos) registra 0/22 runaways y `cuteval72` logra 3/72 clears (4,17 %, frente a 0/72 en el modelo base).

## Capacidades

- Generación de texto conversacional (pipeline image-text-to-text, capacidades multimodales heredadas del base).
- Razonamiento con modo think: el `chat_template.jinja` conserva las etiquetas think entre turnos por defecto (`preserve_thinking = true`).
- Internalización de conocimiento específico: 73 afirmaciones de nivel 0 inyectadas mediante plegado en subespacio nulo.
- Resolución de problemas de matemáticas (evaluado con MATH, NLL held-out).
- Tareas de juego/ARC-AGI-3: el modelo está orientado a experiencia-a-conocimiento y resolución de niveles (evaluado con `cuteval72` y `start22`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el contexto E2K sugiere uso en bucles de RL y agentes de juego.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en internalización de conocimiento: usar el modelo como checkpoint inicial de RL para estudiar cómo el plegado en subespacio nulo preserva capacidades previas mientras se inyecta conocimiento nuevo, comparando NLL antes y después.
- Evaluación de agentes en ARC-AGI-3: emplear el modelo en entornos de juego con bucles de 40 actos (`start22`) para medir runaways y clears, aprovechando su entrenamiento orientado a experiencia-a-conocimiento.
- Resolución de problemas matemáticos con modo think: usar el template con `preserve_thinking = true` para mantener el razonamiento entre turnos en tareas MATH, donde el modelo conserva su NLL held-out.
- Fine-tuning posterior (RL/SFT): partir de este checkpoint BF16 safetensors como base de RL, ya que está diseñado explícitamente como "active RL starting checkpoint".
- Despliegue conversacional multimodal: cargar con transformers o sglang para pipelines image-text-to-text, aprovechando las capacidades heredadas del base Qwen3.8-27B.
- Validación de metodología de plegado: reproducir el direct fold con `kept_share = 1.0` y `max_null_leak = 6.49e-6` para verificar que el conocimiento inyectado no degrada tareas no relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son las métricas de puerta del autor:

| Metrica | Valor |
|---|---|
| Recitation NLL (antes -> despues) | 3,34 -> 0,08 |
| Held-out MATH think NLL (raw 0,3078) | 0,3081 (+0,0003) |
| No-list gameplay NLL damage | +0,0041 |
| `plain_gap_closed` (offline no-list) | 5,97 % |
| `matched_nll_gap_closed` | 6,59 % |
| Live `start22` (40 acts) runaways | 0 / 22 |
| Live `cuteval72` clears (raw 0 / 72) | 3 / 72 (4,17 %) |
| `max_null_leak` | 6,49e-6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 27.356.728.560 parámetros en BF16, el peso completo ocupa aproximadamente 54,7 GB, lo que exige al menos esa cantidad de VRAM para cargar en BF16 sin cuantizar.
- GPU recomendadas: no disponible explícitamente; por tamaño, se requiere hardware de clase A100/H100 (80 GB) para BF16 completo.
- Cabe en consumer GPU: no disponible; en BF16 no cabe en GPUs de consumo estándar (24 GB o menos) sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: transformers, sglang y miles (según la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E2K cd82 (`clean73-gamenull-e90-p20`) | 27.356.728.560 | no disponible | Métricas de puerta propias (ver arriba); sin benchmarks estándar | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LoRA asociado (`...-lora`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo inyecta conocimiento específico (73 afirmaciones) y su recitación NLL baja a 0,08, pero no se documenta comportamiento fuera de ese dominio.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se debe asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia no detallada aquí; conviene verificar la del base antes de producción.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, está creado en 2026-12-18 y es un checkpoint de investigación de RL, no un modelo validado en producción. Las métricas de puerta son del autor y no están verificadas de forma independiente.
- El tamaño del repositorio (54,7 GB) y el requisito de BF16 completo implican costes de hardware elevados; no se documentan cuantizaciones GGUF para despliegue en consumer GPU.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades de visión concretas ni su evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20
- LoRA asociado: https://huggingface.co/ziyan98/E2K-cd82-Qwen3.8-27B-clean73-gamenull-e90-p20-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
