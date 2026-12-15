# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn8 es una versión modificada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Tyne-kor. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (vision-language), al que se ha aplicado la técnica Heretic ARA para reducir drásticamente las negativas (refusals) del modelo original. El resultado se ha cuantizado a 4 bits en formato NVFP4 y empaquetado para el motor de inferencia Basalt.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de última generación con capacidades de visión, una edición selectiva de pesos que reduce las negativas de 88/100 a 8/100 manteniendo una divergencia KL baja respecto al original (0,029/0,022/0,023 en inicio, medio y final de respuesta), y una cuantización agresiva a 4 bits NVFP4 pensada para despliegue eficiente. El modelo está publicado bajo licencia Apache 2.0 y soporta inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, vision-language (image-text-to-text) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NVFP4 (Basalt); el autor menciona tambien 2-bit GGUF, 4-bit GGUF y Basalt MXFP8 en la release |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | NVFP4 (Basalt); GGUF en otras variantes de la release |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La modificación aplicada consiste en una edición selectiva de pesos mediante Heretic 2.1.0 (ARA) sobre los pesos BF16 originales. Según la model card, se cambiaron 31 matrices de pesos (un 26,2% menos que la release anterior de diciembre de 2026), con un adaptador LoRA de rango 24 aplicado en las capas 20 a 38 (19 capas). La búsqueda realizada comprendió 319 ensayos completados en diez estudios con configuraciones variables, de los cuales nueve cumplieron los criterios finales con el modo de razonamiento desactivado. Los criterios de selección exigían tres límites independientes de divergencia KL (inicio, medio y final de la respuesta) por debajo de 0,04, y como máximo 10 negativas de 100 en las pruebas de prompts dañinos. Tras la fusión del adaptador en los pesos BF16, el modelo se cuantizó a 4 bits NVFP4 para el motor Basalt.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen y texto de entrada, texto de salida).
- Procesamiento de visión: el pipeline es image-text-to-text, por lo que acepta imágenes como entrada.
- Reducción de negativas: la edición Heretic ARA reduce las negativas de 88/100 a 8/100 en el conjunto de 100 prompts dañinos de Heretic, con el modo de razonamiento desactivado.
- Soporte multilingüe limitado a inglés y coreano según los metadatos de la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso; el autor indica explícitamente que "las mejoras en conversaciones largas, programación, uso de herramientas y estabilidad de agentes quedan por establecer mediante uso práctico".
- Modo de razonamiento (thinking): la model card menciona que las mediciones se realizaron con el modo de razonamiento desactivado, lo que implica que el modelo base dispone de etiquetas think, pero no se detallan sus características.

## Casos de uso

- Generación de descripciones de imágenes: el pipeline image-text-to-text permite alimentar el modelo con una imagen y obtener texto descriptivo, útil en sistemas de accesibilidad o catalogación automática de contenido visual.
- Asistentes conversacionales sin restricciones de contenido: la reducción de negativas a 8/100 lo hace adecuado para aplicaciones donde el filtrado excesivo del modelo base resulta problemático, como investigación en seguridad de IA o generación creativa sin censura.
- Análisis de documentos con imágenes: al combinar visión y texto, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue en entornos con recursos limitados: la cuantización a 4 bits NVFP4 reduce el tamaño de los pesos, permitiendo inferencia en GPUs con menos VRAM que la versión BF16.
- Experimentación en investigación sobre alineación y seguridad: la model card documenta métricas de divergencia KL y tasas de negativas, lo que permite estudiar el impacto de la edición de pesos en el comportamiento del modelo.
- Aplicaciones en coreano e inglés: el soporte declarado de ambos idiomas permite su uso en sistemas bilingües para esas dos lenguas.
- Evaluación comparativa de técnicas de abliteración: la release incluye comparativas con la versión anterior (trial 78) y métricas detalladas, útil para investigadores que comparan métodos de reducción de negativas.

## Benchmarks y rendimiento

La model card solo proporciona métricas relacionadas con la edición Heretic, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Negativas en 100 prompts dañinos de Heretic (frases de negativa, thinking cerrado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definición) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el último token de respuesta | 0 | 0,0226 |

El autor indica explícitamente: "No other benchmarks have been run". No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales en 4 bits NVFP4, la estimación teórica de pesos es de aproximadamente 17,5 GB, más overhead de activaciones y KV cache; el autor indica que la versión 2-bit GGUF pesa 26,43 GB y la 4-bit GGUF 35,18 GB, pero no se detalla la VRAM necesaria en ejecución.
- GPU recomendadas: no disponible. El formato NVFP4 está orientado a GPUs con soporte de FP4 (arquitecturas Blackwell de NVIDIA), pero la model card no especifica modelos concretos.
- Cabe en consumer GPU: no disponible. No se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: motor Basalt (versión oficial v0.7.2 con verificación de integridad de ficheros); el autor menciona también formatos GGUF (2-bit y 4-bit) en la release, lo que permitiría su uso con motores compatibles con GGUF, aunque no se detallan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 88/100 negativas en prompts dañinos | Apache 2.0 | Hugging Face |
| Este modelo (Dn8) | 35B totales / 3B activos | no disponible | 8/100 negativas; KL 0,029/0,022/0,023 | Apache 2.0 | Hugging Face (verificación en curso) |
| Release anterior (trial 78, diciembre 2026) | 35B totales / 3B activos | no disponible | 5/100 negativas; KL 0,0619 (primer token) | Apache 2.0 | Hugging Face (Basalt NVFP4 y GGUF 4-bit) |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría; la comparativa se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- La model card incluye un aviso de "UPLOAD AND VERIFICATION IN PROGRESS": los ficheros del modelo se estaban subiendo y verificando en el momento de la publicación, y algunos podían faltar. No debe descargarse ni usarse hasta que se retire el aviso.
- La edición Heretic reduce las negativas pero no elimina los sesgos del modelo base; no se documentan análisis de sesgo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación; el modelo base es un LLM multimodal y conserva los riesgos habituales.
- Las mejoras en conversaciones largas, programación, uso de herramientas y estabilidad de agentes "quedan por establecer mediante uso práctico", según el autor.
- La longitud de contexto no está documentada en la información disponible.
- El soporte de idiomas se limita a inglés y coreano según los metadatos; el rendimiento en otros idiomas no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero la modificación de pesos puede afectar al comportamiento del modelo de formas no evaluadas; el autor no ofrece garantías sobre el rendimiento en producción.
- El formato NVFP4 requiere hardware y motores compatibles; la compatibilidad con GPUs de consumo no está confirmada.
- La model card indica que las mediciones de KL de esta release y de la anterior usan conjuntos de prompts y procedimientos de puntuación distintos, por lo que sus valores numéricos no permiten establecer una mejora porcentual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-NVFP4-Dn8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Release anterior Basalt: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Issue de Basalt sobre compatibilidad: https://github.com/jesdga95/basalt/issues/1540
