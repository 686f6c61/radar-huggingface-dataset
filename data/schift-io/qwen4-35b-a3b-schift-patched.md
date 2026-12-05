# schift-io/Qwen4-35B-A3B-schift-patched

## Resumen

Qwen4-35B-A3B-schift-patched es una compilación optimizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por schift-io. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es un checkpoint con parches de solo pesos sobre la capa de salida (`lm_head`), manteniendo intacta la arquitectura y el resto de parámetros del modelo base. Se distribuye en dos formatos de cuantización (NVFP4 en la raíz del repositorio y FP8 en la subcarpeta `fp8/`), orientados a GPUs Blackwell y Ada/Hopper respectivamente.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de razonamiento y procesamiento de imagen y texto (`image-text-to-text`), especializado en coreano e inglés. El repositorio declara 56.823.261.843 parámetros reales en safetensors, pese a que el nombre comercial aluda a 35B, lo que sugiere que la cifra del nombre corresponde a los parámetros activos por token y no al total. La ventana de contexto, el número exacto de expertos y la composición del dataset de entrenamiento no se detallan en la información disponible.

La relevancia de esta compilación reside en dos correcciones concretas sobre el comportamiento del modelo base: la supresión de filtraciones de caracteres chinos simplificados al responder en coreano y otras lenguas, y la corrección del bucle de razonamiento que impedía cerrar el bloque de pensamiento, provocando agotamiento del límite de tokens. Según la model card, estos parches reducen aproximadamente a la mitad los tokens de razonamiento en KMMLU manteniendo la precisión en torno a 0,62.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, sin desglose oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (raíz), FP8 (subcarpeta `fp8/`), pesos `lm_head` en BF16 |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería Model Optimizer / modelopt) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto, heredado íntegramente de Qwen/Qwen4-35B-A3B. No se ha realizado entrenamiento adicional: todos los pesos son idénticos al checkpoint base salvo la fila correspondiente a la etiqueta de cierre de razonamiento y los ajustes de la capa `lm_head` para control de idioma. El repositorio no especifica el número de tokens de entrenamiento, la composición del corpus, ni si el modelo base empleó RLHF o DPO.

La innovación técnica de esta compilación es el parcheo selectivo de `lm_head` en BF16. Por un lado, se suprime la emisión de hanzi (chino simplificado) y fugas entre sistemas de escritura al generar en coreano. Por otro, la fila de `lm_head` asociada a la etiqueta de cierre de razonamiento se reajusta sobre las diferencias de log-probabilidad medidas en posiciones de fallo, con la restricción de preservar el token top-1 en 7.015 posiciones de razonamiento normal. El resultado es que el modelo cierra su bloque de pensamiento en lugar de iterar hasta el límite de tokens. La cuantización NVFP4 y FP8 se genera con Model Optimizer (modelopt), con el mismo pipeline de servicio que los checkpoints base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento explícito (etiquetas think).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento en coreano e inglés, con supresión de fugas de caracteres chinos al responder en coreano.
- Cierre controlado del bloque de razonamiento, evitando bucles hasta el límite de tokens.
- Respuesta a preguntas de conocimiento en coreano (evaluado en KMMLU).
- Compatibilidad con el parser de razonamiento `qwen4` de vLLM para separar el bloque de pensamiento de la respuesta final.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia en coreano con razonamiento controlado: el parche de `lm_head` evita que el modelo derive a caracteres chinos y que alargue indefinidamente el bloque de pensamiento, lo que lo hace adecuado para atención al usuario en coreano donde se requiere latencia y coste de tokens predecibles.
- Evaluación de conocimiento en coreano: útil como modelo de referencia en benchmarks tipo KMMLU con presupuesto de tokens acotado, ya que la model card reporta un 1 % de casos sin respuesta por límite de tokens frente a comportamientos previos de bucle.
- Razonamiento sobre documentos con imágenes: al ser un modelo `image-text-to-text`, puede extraer información de capturas, diagramas o formularios y razonar sobre ella en inglés o coreano.
- Despliegue en GPUs Blackwell con NVFP4: la build de la raíz permite servir el modelo en RTX 50xx, RTX PRO 6000 o B200 con cuantización de 4 bits, reduciendo el coste de memoria frente a BF16.
- Despliegue en infraestructura Ada/Hopper con FP8: la subcarpeta `fp8/` permite servir el modelo en GPUs sin soporte NVFP4 manteniendo precisión de 8 bits.
- Integración en pipelines vLLM con parser de razonamiento: el flag `--reasoning-parser qwen4` separa el bloque de pensamiento de la respuesta, lo que facilita el post-procesado y la exposición de respuestas limpias en APIs.
- Investigación sobre parcheo de capas de salida: el repositorio documenta la metodología de reajuste de filas de `lm_head`, útil como referencia para corregir comportamientos de generación sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | schift-patched |
|---|---|
| KMMLU (thinking on, 450 preguntas, max_tokens 16.384) | ~0,62 de precisión |
| KMMLU: casos que agotan el límite sin respuesta | ~1 % (5/450) |
| KMMLU: tokens de finalización por pregunta | ~1.360 |

La model card indica que el modelo parcheado consume aproximadamente la mitad de tokens de razonamiento que el modelo sin parchear con la misma precisión. La medición se realizó el 2026-12-05/06 en una única RTX PRO 6000 con vLLM, únicamente sobre la build NVFP4 y solo con KMMLU. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 107,1 GB e incluye ambas builds (NVFP4 y FP8) más el `lm_head` en BF16. La build NVFP4 requiere sustancialmente menos memoria que la FP8, pero no se publican cifras por build.
- GPU recomendadas: Blackwell (RTX 50xx, RTX PRO 6000, B200) para la build NVFP4; Ada, Hopper o Blackwell para la build FP8.
- GPU de consumo: la build NVFP4 está pensada para RTX 50xx, por lo que cabe en GPUs de consumo de esa generación; el tamaño exacto de VRAM necesaria no se detalla.
- Opciones de despliegue: vLLM con `--trust-remote-code --reasoning-parser qwen4`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta ~1.360 tokens de finalización por pregunta en KMMLU con razonamiento activado, medido en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-schift-patched | 56,8B totales (MoE) | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | Apache-2.0 | Hugging Face |
| Otras variantes Qwen4 MoE | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada: no se detallan otros modelos MoE multimodales comparables ni sus cifras de rendimiento. La única comparación documentada es frente al modelo base, donde el parche reduce a la mitad los tokens de razonamiento en KMMLU con precisión equivalente (~0,62).

## Limitaciones y advertencias

- El parche de `lm_head` es una modificación de pesos sin entrenamiento; no se ha validado su efecto fuera de KMMLU ni en tareas distintas al razonamiento en coreano.
- Solo se evaluó KMMLU (450 preguntas, 10 por asignatura) sobre la build NVFP4 en una única GPU; no hay validación de la build FP8 ni de otras capacidades.
- El ajuste de la fila de cierre de razonamiento podría alterar el comportamiento en dominios donde el modelo base cerraba el bloque de forma distinta; no se documentan análisis de regresión.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo de razonamiento y generación, por lo que persiste el riesgo habitual.
- Idiomas: la model card solo declara coreano e inglés; el rendimiento en castellano u otras lenguas no está evaluado y la supresión de hanzi podría afectar a la generación en contextos multilingües mixtos.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con documentos largos.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-05; es una publicación muy reciente y sin validación comunitaria.
- El nombre del modelo (35B) no coincide con el recuento real de parámetros en safetensors (56,8B); conviene no asumir que 35B sea el total.
- No se documentan sesgos conocidos del modelo base ni del parche.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/Qwen4-35B-A3B-schift-patched
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización del autor: https://huggingface.co/schift-io
