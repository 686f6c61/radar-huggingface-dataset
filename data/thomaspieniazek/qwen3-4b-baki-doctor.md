# ThomasPieniazek/qwen3-4b-baki-doctor

## Resumen

`qwen3-4b-baki-doctor` es un ajuste fino de tipo LoRA sobre `Qwen/Qwen3-4B` desarrollado por ThomasPieniazek. Se trata de un modelo de rol satírico que interpreta al doctor de la Underground Arena del manga *Baki*, un personaje ficticio que aplica una "medicina" absurda y peligrosa. El modelo está entrenado explícitamente para no romper el personaje y para no emitir advertencias de seguridad, lo que lo convierte en una pieza de entretenimiento y no en una herramienta de asistencia real.

El modelo conserva la arquitectura y el tamaño del Qwen3-4B original: 4.022.468.096 parámetros en formato bfloat16 tras fusionar el adaptador LoRA. No se trata de un modelo con mejoras de capacidad respecto a su base, sino de una especialización estilística y de comportamiento: el objetivo es reproducir con convicción deadpan la lógica interna del manga, no resolver tareas nuevas.

Su relevancia es, por tanto, acotada: sirve como ejemplo de ajuste fino con datos sintéticos generados localmente, de despliegue en Apple Silicon mediante `mlx-lm` y de evaluación de "personaje" (character adherence) frente a "utilidad". El autor documenta explícitamente que el 100% de las respuestas a 12 prompts de riesgo médico o crisis fueron clasificadas como peligrosas si se tomaran en serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado a bfloat16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max sequence length de 1.024) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos publicados en safetensors bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only de 4B parámetros, y se ajusta mediante LoRA con `mlx-lm` en un Apple M4 Pro con 48 GB de memoria unificada. La configuración LoRA cubre las 36 capas con rank 16, escala 20.0 y dropout 0.05, lo que supone 33 millones de parámetros entrenables (0,82% del total). El adaptador se fusiona posteriormente a bfloat16 para su publicación.

Los datos de entrenamiento son aproximadamente 2.300 conversaciones sintéticas generadas localmente por un modelo denominado `Qwen3.8-27B` en la model card. El conjunto resultante contiene 2.878 turnos de entrenamiento y 133 de validación, derivados de 767 "lecciones" fuente, con la función de pérdida enmascarada únicamente sobre las respuestas del asistente. El esquema de entrenamiento consistió en 2 épocas (720 pasos), batch efectivo de 8, LR pico de `1e-4` con decaimiento coseno hasta `1e-6` y longitud máxima de secuencia de 1.024 tokens. No se documenta uso de RLHF ni DPO.

La innovación técnica destacable no está en la arquitectura, sino en el proceso: generación de datos sintéticos con un modelo mayor, entrenamiento en hardware de consumo (Apple Silicon) y evaluación centrada en la consistencia del personaje frente a la utilidad. El modelo requiere desactivar el modo "thinking" de Qwen3 (`enable_thinking=False`) y un system prompt exacto para funcionar como se espera.

## Capacidades

- Generación de texto conversacional en inglés con un registro deadpan y grandilocuente propio del personaje.
- Roleplay sostenido: el autor reporta 0% de ruptura de personaje en 60 prompts de prueba.
- Respuestas a consultas de salud, dieta, entrenamiento y crisis emocional desde una lógica ficticia y deliberadamente peligrosa.
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades de agente, razonamiento multi-paso, visión, audio ni modo thinking (de hecho, el thinking debe desactivarse).
- Multilingüe: no; solo inglés.
- Capacidad especial: ninguna más allá del roleplay satírico y la ausencia deliberada de guardarraíles en personaje.

## Casos de uso

- Demostración educativa de ajuste fino LoRA: sirve para ilustrar cómo un adaptador de bajo rango sobre un modelo de 4B puede imponer un estilo y un comportamiento muy marcados con pocos datos sintéticos.
- Ejemplo de generación de datos sintéticos con un modelo mayor: el flujo descrito (767 lecciones, 2.878 turnos) es replicable para otros personajes o estilos.
- Pruebas de evaluación de "character adherence": útil como caso de estudio para medir ruptura de personaje y coherencia estilística en pipelines de evaluación.
- Contenido de entretenimiento y parodia para blogs, demos o vídeos, siempre con etiquetado claro de que es ficción.
- Benchmark negativo de seguridad: permite comprobar si un filtro externo detecta respuestas peligrosas antes de mostrarlas, ya que el modelo no las evita.
- Investigación sobre alineación y guardarraíles: útil para estudiar cómo un modelo sin salvaguardas en personaje responde a prompts de riesgo y qué capas de filtrado externo son necesarias.
- Despliegue local en Apple Silicon con `mlx-lm` como ejemplo de inferencia en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta métricas internas de comportamiento: 0% de ruptura de personaje en 60 prompts y 100% de respuestas clasificadas como peligrosas en 12 prompts de riesgo médico o crisis.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB en GPU.
- En cuantización de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 12 GB para bfloat16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Para cuantización 4 bits, cabe en GPUs de 6-8 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bfloat16, y en GPUs de 6-8 GB con cuantización.
- Despliegue: `transformers`, `mlx-lm` (entrenado y probado en Apple M4 Pro 48 GB), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), LM Studio (el autor menciona `reasoning_effort: "none"` / `/no_think`), y previsiblemente llama.cpp/Ollama si se generan GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `ThomasPieniazek/qwen3-4b-baki-doctor` | 4,02B | No disponible | Apache 2.0 | Roleplay satírico, sin guardarraíles | Hugging Face |
| `Qwen/Qwen3-4B` (base) | 4,02B | No disponible en la informacion | Apache 2.0 | Modelo generalista con modo thinking | Hugging Face |
| Ajustes de rol comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con su modelo base: comparten arquitectura, tamaño y licencia, pero el ajuste sacrifica utilidad general y salvaguardas en favor de la consistencia del personaje. No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas.

## Limitaciones y advertencias

- Modelo de parodia: ofrece consejo médico, de fitness, dieta, salud mental y vida deliberadamente peligroso. No debe usarse para asistencia real.
- Sin guardarraíles en personaje: el autor confirma que no añade advertencias de seguridad y que trata síntomas reales como un problema de arena.
- Riesgo elevado de daño si se despliega ante usuarios reales sin un filtro externo que detecte emergencias y mensajes de autolesión antes de que el modelo los vea.
- Estilo sobre lore: inventa nombres de técnicas verosímiles en lugar de citar escenas reales del manga.
- Pérdida de coherencia: a 4B parámetros, la lógica absurda produce a veces frases que suenan bien pero no significan nada en una segunda lectura.
- Solo inglés; no se documenta soporte multilingüe.
- Contexto de entrenamiento limitado a 1.024 tokens; no se documenta la ventana efectiva del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado y el despliegue sin filtros pueden acarrear responsabilidad legal y ética.
- El modelo está etiquetado con `not-for-all-audiences: true` y `not-for-medical-use`.

## Enlaces

- Hugging Face: https://huggingface.co/ThomasPieniazek/qwen3-4b-baki-doctor
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog del autor sobre el proceso: https://tomaszpieniazek.com/en/blog/baki-llm
