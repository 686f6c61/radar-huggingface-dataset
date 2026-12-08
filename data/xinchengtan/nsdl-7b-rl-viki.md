# XinchengTan/nsdl-7b-rl-viki

## Resumen

NSDL 7B (VIKI-L2) es un checkpoint de investigación publicado por Xincheng Tan (con Ke Wang, Yining Di y Minfeng Zhu) como parte del artículo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). Se trata de un ajuste fino del modelo multimodal Qwen2.5-VL-7B-Instruct orientado específicamente a la planificación de tareas en entornos multi-robot, combinando una fase de supervisión (SFT) con una posterior de aprendizaje por refuerzo (RL). El checkpoint publicado corresponde al paso 30 del entrenamiento RL, inicializado desde el checkpoint SFT del mismo proyecto.

El modelo hereda la arquitectura transformer multimodal de Qwen2.5-VL-7B, con aproximadamente 8.290 millones de parámetros almacenados en bfloat16 (16,6 GB en cuatro shards de safetensors). Su función no es la conversación generalista, sino la generación de planes de tareas estructurados a partir de instrucciones en lenguaje natural e imágenes del entorno, dentro de un marco neuro-simbólico de reparto de trabajo entre robots.

Su relevancia es fundamentalmente académica: es un artefacto reproducible de una línea de investigación concreta sobre razonamiento agéntico y planificación multi-robot. No está pensado como modelo de producción generalista, sino como referencia para evaluar y replicar los resultados del artículo, y requiere el código del repositorio del autor para cargarse y ejecutarse correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen2.5-VL), ajuste fino SFT + RL |
| Parametros totales | 8.292.166.656 (≈8,29 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards), bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal capaz de procesar imagen y texto, y se ajusta en dos etapas: primero un fine-tuning supervisado (SFT) sobre el conjunto de datos VIKI-L2 del proyecto NSDL, y después un entrenamiento con aprendizaje por refuerzo (RL) cuyo paso 30 es el checkpoint publicado. El objetivo del ajuste es que el modelo genere planes de tareas para múltiples robots siguiendo el esquema neuro-simbólico de reparto de trabajo descrito en el artículo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset, ni los detalles del algoritmo de RL empleado (por ejemplo, si se usó RLHF, DPO o una variante de policy gradient). La model card indica únicamente los scripts de entrenamiento y evaluación del repositorio del autor (`scripts/rl_final_setting.sh` y `scripts/eval_lnsdl_agentic_viki_l2.py`), que son la referencia para reproducir el pipeline.

## Capacidades

- Generación de planes de tareas multi-robot a partir de instrucciones en lenguaje natural e imágenes del entorno (pipeline image-text-to-text).
- Razonamiento agéntico de varios pasos orientado a la descomposición y asignación de tareas entre robots.
- Procesamiento multimodal de entrada (imagen + texto), heredado de Qwen2.5-VL.
- Generación de texto conversacional, aunque no es su objetivo principal.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Planificación de tareas en flotas de robots: el modelo recibe la descripción del entorno y la misión global y genera un plan descompuesto con asignación por robot, que es exactamente el escenario para el que fue entrenado.
- Reproducción de resultados de investigación: sirve para replicar la fila "NSDL 7B (SFT + RL)" de la Tabla I del artículo usando el script de evaluación del repositorio del autor.
- Evaluación comparativa de planificadores neuro-simbólicos: como checkpoint de referencia frente a variantes SFT puras o a planificadores basados en LLM sin ajuste.
- Investigación en aprendizaje por refuerzo aplicado a planificación: el checkpoint del paso 30 permite estudiar la evolución del comportamiento durante el RL y comparar con el checkpoint SFT.
- Prototipado de asistentes de coordinación multi-agente: en entornos simulados, para generar borradores de planes que luego valida un planificador simbólico.
- Docencia y experimentación con modelos multimodales especializados: por su licencia Apache-2.0 y su tamaño moderado, es adecuado para laboratorios con recursos limitados que quieran estudiar ajuste fino de Qwen2.5-VL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla I del artículo (arXiv:2611.16671) para los resultados del checkpoint, pero no reproduce las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 17-18 GB solo para pesos, más memoria para el procesador de visión y el KV cache; se recomienda al menos 24 GB.
- En cuantización de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits, unos 5-6 GB, aunque el autor no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación sin restricciones; RTX 4090 (24 GB) viable en bfloat16 para secuencias cortas; RTX 3090 (24 GB) al límite.
- Cabe en GPU de consumo (RTX 4090, 3090) en bfloat16 con contexto moderado; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: el autor indica cargar con el código de su repositorio (`nsdl/` + `scripts/eval_lnsdl_agentic_viki_l2.py`); al ser un modelo transformers estándar, también podría servirse con vLLM o TGI, aunque no hay validación publicada de esos caminos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL 7B (VIKI-L2) | ≈8,29 B | No disponible | Planificación multi-robot (SFT + RL) | Apache-2.0 | Hugging Face (48 descargas) |
| Qwen2.5-VL-7B-Instruct | ≈8,3 B | No disponible en la informacion proporcionada | Multimodal generalista | Apache-2.0 | Hugging Face (modelo base) |
| Checkpoint NSDL 7B (SFT) | ≈8,29 B | No disponible | Planificación multi-robot (solo SFT) | Apache-2.0 | Referenciado en el artículo, no enlazado en la ficha |

La comparación con alternativas de la misma categoría (planificadores multi-robot basados en LLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: su uso previsto es la reproducción y evaluación del artículo, no el despliegue en producción generalista.
- Requiere el código del autor para cargarse y evaluarse correctamente; la model card no garantiza que funcione con pipelines estándar de transformers sin ese código.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen2.5-VL, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM; en planificación multi-robot, un plan inválido puede tener consecuencias físicas si se ejecuta sin validación simbólica.
- Limitaciones de contexto e idioma: no documentadas en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está entrenado para un dominio muy específico y su rendimiento fuera de él no está validado.
- El checkpoint corresponde al paso 30 del RL; no se documenta si es el mejor checkpoint de la ejecución ni su curva de aprendizaje.
- Fecha de creación en Hugging Face (2026-11-11) y referencia arXiv:2611.16671: verificar la disponibilidad real del artículo antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-7b-rl-viki
- Artículo: https://arxiv.org/abs/2611.16671
- Repositorio de código: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
