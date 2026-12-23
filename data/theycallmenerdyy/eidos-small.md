# theycallmenerdyy/Eidos-Small

## Resumen

Eidos-Small es una edición en BF16 puro del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario theycallmenerdyy en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una versión comprimida del original que conserva la arquitectura, el tokenizador, la plantilla de chat y la configuración de generación del modelo base, reduciendo el número de parámetros de 56.823 millones a 30.770 millones (una compresión de 1,8467x) y el tamaño del checkpoint de 113,65 GB a 61,54 GB en BF16.

El problema que resuelve es claro: ofrecer el comportamiento de Qwen4-35B-A3B con un footprint de memoria aproximadamente la mitad, sin recurrir a cuantización posterior al entrenamiento, lo que evita la degradación típica de los formatos de pocos bits. Según la scorecard publicada por el autor, el modelo mantiene 37/42 aciertos en su batería de evaluación interna frente a 41/42 del original, con cero bucles de repetición.

Es relevante ahora porque combina la eficiencia de un MoE (con parámetros activos reducidos), capacidades multimodales de imagen-texto-a-texto y una licencia Apache 2.0, lo que lo hace apto para despliegues comerciales. Utiliza código de modelado personalizado (`modeling_eidos_small.py`) y requiere `transformers>=5.27.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, derivada de Qwen4-35B-A3B), image-text-to-text |
| Parametros totales | 30.770.759.731 (~30,77 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ninguna (BF16 nativo); al cuantizar downstream: ~23,1 GB en FP8, ~11,5 GB en 4 bits (cuerpo GPU de 23,09 B) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (20 shards), BF16 |

## Arquitectura y entrenamiento

Eidos-Small hereda la arquitectura `qwen4_moe` de Qwen4-35B-A3B, un modelo mixture-of-experts multimodal (pipeline image-text-to-text). La distribución de parámetros es peculiar: de los 30,77 B totales, 23,09 B forman el "cuerpo GPU" (excluyendo la tabla PLE de CPU) y 7,68 B corresponden a una tabla de búsqueda PLE (lookup table) que se mantiene en RAM del sistema. Esto reduce la VRAM necesaria de forma significativa respecto al original, cuyo cuerpo GPU era de 35,48 B.

El modelo no ha sido entrenado: es una reedición de pesos del original en BF16 puro, sin cuantización. No hay información en la model card sobre el proceso de compresión empleado (número de tokens, dataset ni técnicas de destilación o poda), por lo que estos datos no están disponibles. La model card no menciona el uso de etiquetas think explícitamente, pero el ejemplo de uso incluye el parámetro `reasoning_effort` con valores `low`, `medium` o `high`, heredado del modelo base, lo que sugiere control sobre el esfuerzo de razonamiento en la generación.

## Capacidades

- Generación de texto general con decodificación greedy o muestreada (`temperature = 1.0`, `top_p = 0.95`, `top_k = 20`).
- Comprensión multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento ajustable mediante el parámetro `reasoning_effort` (`low`, `medium`, `high`), heredado de Qwen4-35B-A3B.
- Razonamiento lógico y matemático: 9/10 en la prueba interna de matemáticas y 3/3 en lógica según la scorecard del autor.
- Generación de código en Python: 8/10 en la evaluación interna con límite de 224 tokens nuevos.
- Respuestas factuales: 11/12 en la batería interna de QA factual.
- Compatibilidad total con el tokenizador, la plantilla de chat y `generation_config.json` de Qwen4-35B-A3B.
- Soporte de tool calling: no disponible en la información proporcionada (aunque la dependencia `xgrammar` sugiere soporte de salida estructurada/gramatical).

## Casos de uso

- Chatbots y asistentes conversacionales: gracias a la plantilla de chat de Qwen4-35B-A3B y al bajo footprint de VRAM del cuerpo GPU (23,09 B), es viable montar un asistente multi-turno en una sola GPU de gama alta.
- Generación y asistencia de código en Python: obtuvo 8/10 en la evaluación interna de código; puede integrarse en IDEs o pipelines de revisión automática de código.
- Resolución de problemas matemáticos y lógicos: con 9/10 en matemáticas y 3/3 en lógica, es adecuado para tutores educativos o verificación de razonamientos.
- Consultas factuales con control de coste: el modo `reasoning_effort: low` permite respuestas rápidas y baratas para preguntas simples, reservando `high` para tareas complejas.
- Despliegue en entornos con RAM abundante pero VRAM limitada: la tabla PLE de 7,68 B reside en RAM del sistema, dejando ~23 GB de VRAM en BF16 y ~11,5 GB en 4 bits.
- Procesamiento de contenido multimodal (imagen + texto): el pipeline image-text-to-text permite descripción de imágenes, VQA y análisis visual combinado con instrucciones textuales.
- Investigación sobre compresión de modelos MoE: al mantener la arquitectura y el tokenizador del original, sirve como base de comparación directa para estudios de reducción de parámetros.

## Benchmarks y rendimiento

La model card publica una evaluación propia comparando el modelo base nativo con Eidos-Small. La decodificación es greedy con límites de tokens nuevos: 96 (factual, 12 prompts), 224 (Python, 10), 256 (matemáticas, 10), 128 (finanzas, 4; ciencia, 3; lógica, 3). Un prompt se considera superado solo si la respuesta es correcta y sin bucles de repetición.

| Modelo | Params | Tamaño BF16 | Cosmo PPL | Code PPL | Math PPL | Chat PPL | Wiki PPL | Factual /12 | Python /10 | Math /10 | Finance /4 | Science /3 | Logic /3 | Total /42 | Bucles /42 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B nativo | 56,823 B | 113,65 GB | 6,64 | 2,75 | 2,50 | 18,07 | 10,34 | 12/12 | 10/10 | 10/10 | 3/4 | 3/3 | 3/3 | 41/42 | 0/42 |
| Eidos-Small | 30,770 B | 61,54 GB | 8,77 | 3,74 | 4,20 | 19,72 | 13,27 | 11/12 | 8/10 | 9/10 | 3/4 | 3/3 | 3/3 | 37/42 | 0/42 |

Estos no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino una batería propia del autor con perplexities en cinco dominios y 42 pruebas de QA. No se han publicado resultados en benchmarks estándar de la industria.

## Requisitos de hardware

- En BF16 nativo: el cuerpo GPU ocupa ~23,09 B de parámetros (~46 GB si se cargara íntegro en BF16); la model card indica un checkpoint total de 61,54 GB repartido entre cuerpo GPU y tabla PLE de CPU (7,68 B en RAM del sistema).
- Cuantizado downstream: ~23,1 GB de VRAM en FP8 y ~11,5 GB en 4 bits (manteniendo la tabla PLE en RAM del sistema), lo que lo haría viable en una RTX 4090 (24 GB) en FP8 o en GPUs de 12-16 GB en 4 bits, aunque estas cifras provienen de la model card y no han sido verificadas de forma independiente.
- GPU recomendadas: no disponible de forma explícita; por los tamaños indicados, una A100/H100 de 80 GB cubre el BF16 completo con holgura, y una RTX 4090 sería candidata para las variantes cuantizadas.
- Software requerido: `transformers>=5.27.0`, `accelerate`, `safetensors`, `torch`, `tiktoken` y `xgrammar`; carga con `trust_remote_code=True` y `AutoModelForImageTextToText`.
- Despliegue: el ejemplo oficial usa Transformers con `device_map="auto"`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparación más directa es con su propio modelo base, único comparable con datos publicados:

| Modelo | Params totales | Tamaño BF16 | Total QA /42 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Eidos-Small | 30,77 B | 61,54 GB | 37/42 | Apache 2.0 | Hugging Face, safetensors BF16 |
| Qwen/Qwen4-35B-A3B (base) | 56,82 B | 113,65 GB | 41/42 | Apache 2.0 | Hugging Face |

Otros modelos MoE multimodales de tamaño comparable no disponen de datos comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible respecto al original: el total de la batería interna cae de 41/42 a 37/42, y todas las perplexities empeoran (por ejemplo, Wiki PPL de 10,34 a 13,27). No es una sustitución sin pérdida.
- La evaluación publicada es una batería propia del autor con solo 42 prompts; no es comparable con benchmarks estándar y su metodología no ha sido auditada externamente.
- Sesgos conocidos: no disponibles; al derivar de Qwen4-35B-A3B, hereda presumiblemente sus sesgos, pero no hay documentación específica.
- Riesgo de alucinación: la batería interna muestra 11/12 en factual (una respuesta incorrecta), lo que indica que el riesgo de alucinación factual persiste.
- Requiere `trust_remote_code=True` y ejecutar código de modelado personalizado (`modeling_eidos_small.py`), lo que implica un riesgo de seguridad habitual de los modelos con código remoto; revisa el código antes de usarlo en producción.
- La tabla PLE de 7,68 B debe mantenerse en RAM del sistema, lo que exige máquinas con memoria host suficiente (~8 GB adicionales).
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones destacables.
- Requiere `transformers>=5.27.0`, una versión muy reciente; entornos con versiones anteriores no serán compatibles.
- Idiomas soportados, longitud de contexto y parámetros activos del MoE no están documentados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-Small
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scorecard de benchmarks y parámetros: archivo `eidos_small_scorecard.json` en el repositorio
- Código de modelado personalizado: archivo `modeling_eidos_small.py` en el repositorio
- Paper, demo o repositorio de GitHub: no disponibles
