# turboderp/Qwen4-35B-A3B-exl3

## Resumen

Qwen4-35B-A3B-exl3 es una cuantización EXL3 del modelo Qwen4-35B-A3B, desarrollada por turboderp (autor de ExLlamaV2/V3). El modelo base, Qwen4-35B-A3B, es un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (indicado por el sufijo A3B, que apunta a unos 3.000 millones de parámetros activos sobre un total de 35.000 millones). La cuantización permite ejecutar un modelo de este tamaño en hardware con VRAM limitada reduciendo el peso por parámetro hasta 2,17 bits.

El repositorio ofrece siete variantes de cuantización autocalibrada (self-calibrated) que van desde 2,17 hasta 6,08 bits por peso, con distintos niveles de granularidad (H3 a H6) y group size NG8. El tamaño total del repo es de 153,2 GB, lo que refleja la suma de todas las variantes. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta ficha reside en que permite desplegar un modelo multimodal MoE de 35B en GPUs de consumo mediante EXL3, un formato de cuantización de ExLlamaV3 que busca preservar la calidad del modelo original a tasas de bits muy bajas. La información disponible sobre el modelo base es limitada en esta ficha, por lo que varios datos técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer (inferido del sufijo A3B y del pipeline image-text-to-text) |
| Parametros totales | 35.000 millones (35B, segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (A3B, inferido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 autocalibrada: 2,17 bpw (H3, NG8), 2,65 bpw (H4, NG8), 3,17 bpw (H4, NG8), 3,65 bpw (H5, NG8), 4,17 bpw (H5, NG8), 5,13 bpw (H6, NG8), 6,08 bpw (H6, NG8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.0 o rama dev) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y alrededor de 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. El pipeline image-text-to-text indica que el modelo procesa tanto imágenes como texto, por lo que incorpora un codificador visual ademas del tronco de lenguaje. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La contribución específica de este repositorio es la cuantización EXL3 autocalibrada. El autor indica que las variantes emplean distintos niveles de granularidad (H3, H4, H5, H6) y un group size NG8, y que los pesos se calibran automáticamente para minimizar la pérdida de calidad. La model card menciona que se publicarán más versiones, benchmarks y comparativas de cuantización en el futuro, pero en el momento de la consulta no se incluyen resultados numéricos.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes y texto conjuntamente (pipeline image-text-to-text), lo que habilita tareas de visión-lenguaje como descripción de imágenes, VQA o extracción de información de documentos.
- Razonamiento y matemáticas: capacidades típicas de la familia Qwen4, aunque no se detallan resultados concretos en la información disponible.
- Generación de código: presumible en un modelo Qwen4, si bien no se confirma explícitamente en la model card.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; el campo de idiomas no está relleno en el repositorio.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local: desplegar la variante de 2,17 bpw en una GPU de consumo para tareas de descripción de imágenes y conversación, aprovechando que el modelo base procesa image-text-to-text y que la cuantización reduce el peso a poco más de 2 bits por parámetro.
- Análisis de documentos con imágenes: usar la variante de 4,17 o 5,13 bpw para extraer información de capturas, formularios o gráficos en un pipeline de procesamiento por lotes, donde la calidad de la cuantización es mayor.
- Prototipado de aplicaciones de visión-lenguaje: emplear las variantes H4/H5 en entornos de desarrollo con ExLlamaV3 para validar casos de uso antes de migrar a una infraestructura mayor.
- Investigación en cuantización: comparar las siete variantes publicadas (de 2,17 a 6,08 bpw) para estudiar el compromiso entre tamaño, VRAM y calidad en un MoE multimodal, usando las gráficas de KLD y perplejidad incluidas en la model card.
- Despliegue en estaciones de trabajo con una sola GPU: la variante de 3,65 o 4,17 bpw permite servir un modelo de 35B MoE en GPUs profesionales de 24-48 GB, algo inviable con los pesos en precisión completa.
- Servicio de inferencia de bajo coste: al reducir el peso por parámetro, se disminuye la huella de memoria y se puede aumentar el número de instancias por GPU en un servidor de inferencia con ExLlamaV3.
- Evaluación comparativa de modelos Qwen4: utilizar las cuantizaciones como referencia para medir la degradación de un MoE multimodal bajo compresión agresiva frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye dos gráficas (KLD y perplejidad frente a VRAM) pero no se proporcionan los valores numéricos en el texto.

## Requisitos de hardware

- VRAM estimada: depende de la variante. A 2,17 bpw, un modelo de 35B ocupa aproximadamente 9,5 GB solo en pesos; a 4,17 bpw, unos 18,2 GB; a 6,08 bpw, unos 26,6 GB. Hay que sumar la memoria del codificador visual, la caché KV y el overhead de ExLlamaV3, por lo que la VRAM real será superior.
- GPU recomendadas: RTX 4090 (24 GB) para variantes de 2,17 a 4,17 bpw; RTX 3090 (24 GB) en el mismo rango; A100 40/80 GB y H100 para variantes de 5,13 y 6,08 bpw o para contextos largos.
- Cabe en GPU de consumo: sí, las variantes de 2,17 y 2,65 bpw caben en GPUs de 12-16 GB; las de 3,17 a 4,17 bpw requieren 24 GB; las de 5,13 y 6,08 bpw requieren GPUs profesionales o múltiples GPUs.
- Opciones de despliegue: ExLlamaV3 v1.7.0 o rama dev (requisito explícito del autor). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-exl3 (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | EXL3 | Cuantización de turboderp, 7 variantes de 2,17 a 6,08 bpw |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original multimodal |
| Otras cuantizaciones de Qwen4-35B-A3B (GGUF, AWQ, etc.) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, AWQ, etc. | No se dispone de enlaces concretos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Requiere ExLlamaV3 v1.7.0 o la rama dev; no funciona con versiones anteriores ni con otros motores de inferencia sin conversión.
- La cuantización a 2,17 bpw puede degradar la calidad del modelo, especialmente en tareas de razonamiento y visión; el autor no publica aún métricas de degradación en el texto de la model card.
- El modelo base es un MoE multimodal; los sesgos del modelo original (idioma, visión, sesgos sociales) se heredan y pueden amplificarse con la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas soportados no documentados en el repositorio; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar las condiciones del modelo base Qwen4-35B-A3B y de ExLlamaV3.
- El tamaño del repo (153,2 GB) incluye todas las variantes; descargar solo la rama necesaria para evitar consumo innecesario de disco.
- No se documentan límites de contexto ni requisitos de memoria para contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2,17 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- Variante 2,65 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.65bpw_h4_ng8
- Variante 3,17 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.17bpw_h4_ng8
- Variante 3,65 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.65bpw_h5_ng8
- Variante 4,17 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4.17bpw_h5_ng8
- Variante 5,13 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/5.13bpw_h6_ng8
- Variante 6,08 bpw: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/6.08bpw_h6_ng8
- Perfil del autor: https://huggingface.co/turboderp
