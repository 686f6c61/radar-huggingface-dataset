# rui232/openskydive-omni-3b-lora-v2

## Resumen

OpenSkydive Omni-3B LoRA (v2) es un adaptador LoRA de PEFT desarrollado por el usuario rui232 que convierte el modelo base Qwen2.5-Omni-3B en una política de "computer use" para el agente de escritorio OpenSkydive, un agente de escritorio en tiempo real de código abierto inspirado en OpenAI Skydive. El adaptador se aplica exclusivamente sobre las proyecciones de atención y MLP del "thinker" (el módulo de lenguaje del modelo multimodal), manteniendo congeladas las torres de audio y visión.

El modelo recibe como entrada una captura de pantalla de escritorio de 1280×800, opcionalmente la captura anterior (contexto temporal), una instrucción hablada en WAV (en inglés o chino) e historial de pasos previos, y produce exactamente un objeto JSON con una acción de interfaz gráfica (`click`, `type`, `scroll`, `drag`, `done`, etc.) o un bloque de dos acciones encadenadas. Es relevante porque demuestra que un adaptador de apenas 29,9 millones de parámetros entrenables (0,63% del total de 4,74 B) puede transformar un modelo multimodal de 3B en un agente de escritorio funcional con un 87,5% de éxito en bucle cerrado en su conjunto de evaluación sintético, todo entrenado en una única GPU de consumo (RTX 5060 Ti de 16 GB) en menos de 17 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-Omni-3B (transformer multimodal con thinker LM + torres de audio y visión) |
| Parametros totales | 4,74 B (modelo base); adaptador LoRA: 29,9 M entrenables (0,63%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento y la evaluación usan bf16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Qwen Research License (solo investigación y evaluación no comercial) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base Qwen/Qwen2.5-Omni-3B |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango r=16, alpha=32 y dropout 0,05 aplicado a todas las proyecciones de atención y MLP del thinker LM (`q`, `k`, `v`, `o`, `gate`, `up`, `down`). Las torres de audio y visión del modelo base permanecen congeladas. El entrenamiento se realizó sobre el dataset sintético OpenSkydive virtual-desktop v2: 227 registros de entrenamiento (131 acciones simples y 96 bloques de dos acciones; 157 con imagen previa; 90 con instrucciones de audio sintetizadas en inglés y chino) generados de forma determinista sobre un escritorio virtual renderizado de 1280×800 con cuatro aplicaciones (Notes, Files, Messages, Photos) y 48 tareas guionizadas. El split de evaluación tiene 85 registros y 13 tareas con identificadores disjuntos.

Los hiperparámetros fueron 2 épocas, acumulación de gradiente 8, learning rate 1e-4 con decaimiento coseno, 56 pasos de optimizador, bf16, gradient checkpointing, enmascaramiento de pérdida solo en la respuesta y `--image-max-pixels 262144`. El entrenamiento completo consumió 993 segundos en una RTX 5060 Ti de 16 GB con un pico de 13,44 GB de VRAM, y la pérdida bajó de 1,224 a 0,068 (media 0,331).

## Capacidades

- Generación de acciones de interfaz gráfica en formato JSON estricto: `click`, `double_click`, `right_click`, `move`, `drag`, `scroll`, `type`, `key`, `wait`, `annotate`, `ask` y `done`.
- Comprensión de capturas de pantalla de escritorio (1280×800) y, opcionalmente, de la captura previa como contexto temporal.
- Comprensión de instrucciones habladas en inglés y chino (entrada WAV).
- Razonamiento de un paso con campo `thought` y campo `message` opcionales en la salida JSON.
- Bloques de dos acciones encadenadas (`actions`) para patrones deterministas de dos pasos.
- Capacidad de mantener historial corto de pasos previos y la tarea actual en el prompt.
- No dispone de tool calling genérico, ni de modo de razonamiento extendido, ni de capacidades de visión más allá de la interpretación de capturas de escritorio para la política de acciones.

## Casos de uso

- Automatización de tareas de escritorio en entornos controlados: el modelo puede ejecutar secuencias de clics, escritura y navegación sobre un escritorio virtual de 1280×800 con cuatro aplicaciones, integrándose en el agente OpenSkydive para tareas repetitivas de gestión de notas, archivos y mensajes.
- Investigación en agentes de computer use: sirve como referencia reproducible de bajo coste (entrenamiento en una sola GPU de consumo) para estudiar cómo un LoRA pequeño modifica el comportamiento de un modelo multimodal de 3B en tareas de control de interfaz.
- Evaluación de pipelines de agentes multimodales: el adaptador y su script `training/evaluate_omni.py` permiten medir exactitud de siguiente acción, tasa de JSON parseable y éxito en bucle cerrado con rollouts de 6 pasos, útil para comparar estrategias de prompting o de agregación de historial.
- Prototipado de asistentes por voz para escritorio: al aceptar instrucciones de audio en inglés y chino junto con capturas de pantalla, el modelo puede demostrar flujos de "dictado y ejecución" en aplicaciones de notas o mensajería dentro del escritorio virtual.
- Generación de datos sintéticos de acciones: las salidas JSON estructuradas del modelo pueden usarse para etiquetar o filtrar trayectorias en entornos simulados antes de entrenar políticas mayores.
- Educación y divulgación técnica: el repositorio incluye dataset, código de entrenamiento (Apache-2.0) y resultados JSON completos, lo que lo convierte en un caso de estudio práctico sobre ajuste fino con LoRA de modelos multimodales para agentes.
- Integración en pipelines de evaluación de seguridad de agentes: aunque el modelo no tiene entrenamiento de seguridad, puede usarse como política "raw" contra la que validar clasificadores deterministas de nivel 1 y monitores de nivel 2 del agente OpenSkydive.

## Benchmarks y rendimiento

Evaluación on-device con decodificación greedy en una NVIDIA RTX 5060 Ti de 16 GB, bf16, `--image-max-pixels 262144`, sobre las primeras 8 de las 13 tareas retenidas del dataset v2 (24 registros de evaluación de acción simple; rollout con `--rollout-steps 6 --max-tasks 8 --audio-rollout --prev-frame`):

| Modelo | Siguiente acción exacta | JSON parseado | Latencia media | Éxito en bucle cerrado |
|---|---|---|---|---|
| Qwen2.5-Omni-3B base | 2/24 (8,3%) | 12/24 (50%) | 4,39 s | 0/8 (0%) |
| + adaptador LoRA v2 | 23/24 (95,8%) | 24/24 (100%) | 8,52 s | 7/8 (87,5%) |

El único fallo en bucle cerrado (t009, instrucción de audio) escribió "Meet the team at 9:30 in the morning." en lugar de "nine thirty" y terminó con `done`. La latencia corresponde a generación on-device sin servidor de inferencia y no constituye una afirmación de tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 13,44 GB en bf16 con gradient checkpointing; la inferencia en bf16 del modelo base de 3B más el adaptador debería situarse por debajo de ese pico, aunque no se ha publicado una medición específica de VRAM de inferencia.
- GPU recomendadas: RTX 5060 Ti de 16 GB (usada tanto para entrenamiento como para evaluación); GPUs de 16 GB o más en bf16; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en una RTX 5060 Ti de 16 GB según la evaluación publicada; no hay datos para GPUs de 8 GB o 12 GB.
- Opciones de despliegue: PEFT + Transformers con `Qwen2_5OmniThinkerForConditionalGeneration` y `PeftModel` (bf16, `attn_implementation="sdpa"`, `low_cpu_mem_usage=True`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 8,52 s por paso en generación greedy no batcheada on-device con el adaptador (frente a 4,39 s del modelo base); no se ha publicado throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Omni-3B base | 4,74 B | No disponible | 8,3% siguiente acción exacta; 0% éxito en bucle cerrado | Qwen Research License | Hugging Face |
| OpenSkydive Omni-3B LoRA v2 (este) | 4,74 B + 29,9 M LoRA | No disponible | 95,8% siguiente acción exacta; 87,5% éxito en bucle cerrado | Qwen Research License | Hugging Face |
| Otros modelos de computer use de frontera | No disponible | No disponible | No evaluados en este conjunto | No disponible | No disponible |

No se han publicado comparativas con modelos de computer use de frontera ni con otros adaptadores de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo sobre el escritorio virtual sintético de OpenSkydive (cuatro aplicaciones, 1280×800, diseño fijo) con 48 tareas guionizadas; no es un modelo de computer use de propósito general y no se ha evaluado en OSWorld ni en escritorios reales.
- Artefacto de investigación pequeño: base de 3B más adaptador LoRA; no hay afirmación de paridad con modelos de computer use de frontera.
- Sin entrenamiento de seguridad: la seguridad en OpenSkydive depende del clasificador determinista de nivel 1 y del monitor opcional de nivel 2 del agente, no del modelo; no desplegar la política en bruto sin barreras equivalentes.
- Los bloques de dos acciones solo se entrenaron para patrones deterministas de dos pasos y no están garantizados para acciones arbitrarias.
- Licencia no comercial: Qwen Research License Agreement, solo para investigación o evaluación; el uso comercial requiere una licencia separada de Alibaba.
- Riesgo de alucinación en la generación de acciones y en el texto de las mismas; el fallo documentado en t009 muestra errores de transcripción de instrucciones de audio.
- Idiomas limitados a inglés y chino; no hay datos sobre otros idiomas.
- La latencia de 8,52 s por paso en hardware de consumo no es compatible con control en tiempo real sin optimizaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rui232/openskydive-omni-3b-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Repositorio de código y datos: https://github.com/wr-web/openskydive
- Formato de prompt: https://github.com/wr-web/openskydive/blob/main/training/omni_common.py
- Resultados de entrenamiento: results/v2_lora_train_summary.json (en el repositorio de Hugging Face)
- Resultados de evaluación: results/ (en el repositorio de Hugging Face)
