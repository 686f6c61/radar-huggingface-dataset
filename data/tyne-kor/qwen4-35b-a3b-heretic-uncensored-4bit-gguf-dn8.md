# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8 es una versión cuantizada en 4 bits (Q4_K_M) del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de Qwen con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. El modelo ha sido modificado mediante Heretic 2.1.0 (ARA), una técnica de abliteración que reduce drásticamente las negativas (refusals) del modelo original manteniendo la distribución de salida lo más cercana posible a la del modelo base.

El autor, Tyne-kor, aplicó la modificación sobre los pesos BF16 originales, la fusionó y posteriormente cuantizó el resultado a GGUF Q4_K_M, con un tamaño aproximado de 35,18 GB en los archivos principales. El objetivo es ofrecer un modelo de visión-lenguaje con capacidad de razonamiento y generación de código, pero sin las restricciones de seguridad del modelo original, destinado a despliegue en GPU con apoyo de RAM del sistema.

Es relevante porque combina tres tendencias actuales: modelos MoE eficientes, cuantización agresiva para consumo en hardware local y técnicas de abliteración que buscan eliminar sesgos de rechazo sin degradar significativamente el rendimiento. La licencia Apache 2.0 permite uso comercial, aunque la naturaleza "uncensored" implica responsabilidad total del usuario sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, vision-language (image-text-to-text) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (aproximado, segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit GGUF (Q4_K_M); el autor menciona tambien 2-bit GGUF, Basalt NVFP4 y Basalt MXFP8 en el mismo release |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional mucho menor. Es un modelo multimodal de tipo image-text-to-text, capaz de procesar imágenes y texto de entrada.

Sobre este modelo base, el autor aplicó Heretic 2.1.0 (ARA), una técnica de abliteración que modifica un subconjunto de matrices de pesos para reducir la probabilidad de respuestas de rechazo. En esta versión (Dn8), se modificaron 31 matrices de pesos (frente a 42 en la versión anterior de diciembre de 2026), con un LoRA de rango 24 aplicado en las capas 20 a 38 (19 capas). La selección se realizó entre 319 ensayos de búsqueda en diez estudios, con criterios estrictos: divergencia KL media inferior a 0,04 en tres posiciones de la respuesta (inicio, medio y final) y como máximo 10 rechazos de 100 en el conjunto de prompts dañinos de Heretic.

Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada. El proceso de modificación se realizó sobre los pesos BF16 originales, se fusionó la modificación y después se cuantizó a GGUF Q4_K_M con imatrix. La medición de KL se realizó con el modo de pensamiento desactivado, usando 100 prompts inocuos y comparando las distribuciones de siguiente token entre el modelo original y el editado.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el modelo acepta imágenes y texto como entrada.
- Capacidad de razonamiento multi-paso y modo de pensamiento (thinking mode), aunque las mediciones de rechazo se realizaron con el pensamiento desactivado.
- Generación de código y matemáticas (capacidades heredadas de Qwen4-35B-A3B, aunque no se detallan benchmarks específicos).
- Soporte de tool calling / function calling (heredado del modelo base, no confirmado explícitamente en la model card).
- Capacidades multilingües limitadas a inglés (en) y coreano (ko) según los metadatos.
- Reducción sustancial de rechazos: de 88/100 a 8/100 en el conjunto de prompts dañinos de Heretic.
- Compatibilidad con llama.cpp y formatos GGUF para despliegue local.

## Casos de uso

- Investigación en seguridad y alineación: evaluar el impacto de la abliteración en modelos MoE multimodales, comparando el comportamiento del modelo original frente al editado en tareas de razonamiento, código y visión. La métrica de KL en tres posiciones permite cuantificar la deriva de comportamiento.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que requiera temas sensibles o controvertidos, aprovechando la reducción de rechazos (8/100 frente a 88/100) y la ventana de contexto del modelo base.
- Despliegue local en estaciones de trabajo con GPU: el formato GGUF Q4_K_M (35,18 GB) permite ejecutar el modelo en una GPU con al menos 24-48 GB de VRAM más RAM del sistema, usando llama.cpp u Ollama, sin depender de APIs externas.
- Procesamiento de imágenes con descripción textual: al ser un modelo image-text-to-text, puede usarse para etiquetado automático de imágenes, extracción de información de capturas o documentos escaneados, con la ventaja de un modelo MoE eficiente (3B activos).
- Asistente de código en entornos controlados: integración en pipelines de desarrollo donde se necesite generación de código sin las restricciones de seguridad del modelo original, con la advertencia de que el autor indica que el rendimiento en código y tool use "queda por establecer mediante uso práctico".
- Evaluación comparativa de cuantizaciones: el release incluye 2-bit GGUF (26,43 GB) y 4-bit GGUF (35,18 GB), lo que permite comparar calidad frente a tamaño en un mismo modelo base modificado.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato GGUF, puede servir como base para ajustes adicionales o para experimentos de destilación sobre el modelo abliterado.

## Benchmarks y rendimiento

Los únicos datos de rendimiento proporcionados son las métricas del proceso de abliteración, medidas sobre el modelo BF16 editado antes de la fusión y cuantización:

| Metrica | Qwen4-35B-A3B (original) | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts dañinos (frases de rechazo, pensamiento desactivado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definición) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el último token de respuesta | 0 | 0,0226 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que "las mejoras en conversaciones largas, código, uso de herramientas y estabilidad de agentes quedan por establecer mediante uso práctico".

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 35,18 GB, por lo que se necesita aproximadamente 36-40 GB de memoria total (VRAM + RAM del sistema) para cargar el modelo. El autor indica que está pensado "para una GPU más RAM del sistema".
- GPU recomendadas: A100 40GB/80GB, H100, RTX 6000 Ada (48GB) o configuraciones con offloading a RAM del sistema. En GPUs consumer de 24 GB (RTX 4090) sería necesario descargar parte de las capas a RAM del sistema, con la consiguiente penalización de latencia.
- ¿Cabe en GPU consumer? Parcialmente: en RTX 4090 (24 GB) o RTX 3090 (24 GB) requeriría offloading significativo a RAM. La versión 2-bit GGUF (26,43 GB) se acerca más a ese umbral pero sigue superándolo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y potencialmente otros runners compatibles con GGUF. El autor menciona también formatos Basalt NVFP4 y Basalt MXFP8 para motores compatibles con Basalt (v0.7.2 o superior).
- Latencia y throughput estimados: no disponibles. Al ser un modelo MoE con ~3B parámetros activos, el throughput por token debería ser favorable frente a un denso de 35B, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | BF16, safetensors | Modelo base sin abliterar; 88/100 rechazos en el conjunto de Heretic |
| Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8 (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M (35,18 GB) | 8/100 rechazos; KL 0,029/0,022/0,023 |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (release anterior, dic. 2026) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Basalt NVFP4 | 5/100 rechazos; 42 matrices modificadas; KL 0,0619 en primer token |
| Qwen4-35B-A3B-Heretic-GGUF (release anterior, dic. 2026) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF 4-bit | Versión GGUF del release anterior |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE multimodal de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- El aviso de la model card indica que la subida y verificación de archivos está en progreso ("UPLOAD AND VERIFICATION IN PROGRESS"); algunos archivos pueden faltar y no se recomienda su descarga hasta que se retire el aviso.
- La abliteración reduce los rechazos pero no elimina la posibilidad de generar contenido dañino, sesgado o incorrecto; el usuario asume la responsabilidad sobre el uso.
- El autor reconoce que el rendimiento en conversaciones largas, código, uso de herramientas y estabilidad de agentes "queda por establecer mediante uso práctico".
- Las métricas de KL se midieron con el modo de pensamiento desactivado y sobre 100 prompts; no hay garantía de que el comportamiento se mantenga en otros dominios o con pensamiento activado.
- Los idiomas soportados según los metadatos son inglés y coreano; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia (enlazada en la model card) que debe respetarse.
- El modelo es multimodal (image-text-to-text) pero no se detallan capacidades específicas de visión (resolución, tipos de imagen, OCR, etc.).
- La cuantización Q4_K_M introduce pérdida de precisión adicional respecto al modelo BF16 editado; los valores de KL reportados son anteriores a la cuantización.
- No hay información sobre sesgos conocidos del modelo base ni sobre el impacto de la abliteración en sesgos sociales.
- El tamaño del archivo (35,18 GB) limita el despliegue en GPUs consumer sin offloading.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-GGUF-Dn8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Release anterior NVFP4-Heretic-Basalt: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior Heretic-GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt sobre compatibilidad con prompts largos: https://github.com/jesdga95/basalt/issues/1540
