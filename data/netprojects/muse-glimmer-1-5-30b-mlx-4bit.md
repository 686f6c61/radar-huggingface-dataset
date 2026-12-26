# netprojects/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una conversión a formato MLX de 4 bits del modelo Meta Muse-Glimmer-1.5-30B-INT4, publicada por el usuario netprojects para su ejecución en Macs con Apple Silicon. No se trata de un modelo nuevo: es un reempaquetado de los pesos INT4 que Meta entrenó específicamente para uso en 4 bits (destilación con conciencia de cuantización), trasladados al formato nativo de MLX sin volver a redondear, con escalas almacenadas en bfloat16.

El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y trabajo con agentes, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millón de tokens. La versión MLX ocupa 16,5 GB en disco y conserva las capacidades de visión (entrada de imagen) y de llamada a herramientas (tool calling) del original.

Su relevancia radica en que permite ejecutar localmente un modelo de 30B en equipos Apple Silicon de gama alta (a partir de 32 GB de memoria unificada, aunque con builds alternativos puede bajar hasta 16 GB), con una degradación medible y documentada frente al modelo en BF16: KL de 0,133 sobre documentos y 194/200 en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (family muse_glimmer) |
| Parametros totales | 30B (según la model card del build; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4 bits (pesos INT4 nativos de Meta, reempaquetados en MLX; escalas en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros diseñado por Meta para tareas de código y agentes, con razonamiento de esfuerzo configurable (adjustable reasoning effort) y soporte multimodal de entrada de imagen junto con texto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles en la información proporcionada.

La innovación técnica de esta publicación concreta es el método de cuantización: en lugar de aplicar una cuantización post-entrenamiento convencional, se reutilizan los códigos de peso de 4 y 8 bits que Meta entrenó mediante destilación con conciencia de cuantización, reempaquetándolos al formato de MLX sin redondeos adicionales. Meta desaconseja recuantizar a grupos más pequeños porque el redondeo degrada la precisión, y este reempaquetado lo evita. El resultado (16,5 GB) es más pequeño que una conversión 4-bit estándar (19,5 GB) y ligeramente más fiel al modelo de precisión completa (KL 0,133 frente a 0,142).

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (modo de razonamiento configurable).
- Generación de código y matemáticas (GSM8K 194/200 en las pruebas del autor).
- Entrada de imagen junto con texto (pipeline image-text-to-text); requiere MLX-VLM para el procesamiento de imágenes.
- Llamada a herramientas y function calling, verificado en los builds.
- Flujos de trabajo con agentes y razonamiento multi-paso, orientación declarada del modelo base.
- Ventana de contexto de hasta 1 millón de tokens, adecuada para documentos extensos y repositorios de código.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: con 1M de tokens de contexto y soporte de tool calling, el modelo puede analizar repositorios completos, ejecutar llamadas a herramientas de edición y razonar sobre cambios multi-archivo sin salir del equipo.
- Atención al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta en la misma sesión.
- Automatización de agentes en pipelines de CI/CD: las llamadas a herramientas verificadas permiten integrar el modelo en flujos que consultan APIs, leen logs y proponen parches, ejecutándose íntegramente en local.
- Análisis de documentos con imágenes: la entrada multimodal permite procesar capturas de pantalla, diagramas o páginas escaneadas junto con texto, útil para extracción de información de informes técnicos.
- Resolución de problemas matemáticos y cuantitativos: el 194/200 en GSM8K con decodificación greedy y sin razonamiento privado indica fiabilidad en cálculo directo, aplicable a validación de facturas o cálculos financieros.
- Prototipado e investigación sin conexión: al ejecutarse en Apple Silicon con Apache 2.0, sirve para experimentar con modelos de 30B en entornos sin GPU NVIDIA ni acceso a la nube.
- Evaluación comparativa de cuantizaciones: los múltiples builds publicados (2 a 8 bits) permiten medir el impacto de la cuantización en tareas concretas antes de elegir uno para producción.

## Benchmarks y rendimiento

Datos publicados por el autor del build, medidos en un MacBook Pro M5 Max (128 GB) entre el 19 y el 21 de diciembre de 2026, comparando con la versión BF16 de Meta ejecutada en MLX:

| Metrica | Valor (este build, 4-bit INT4 de Meta) |
|---|---|
| Mismo siguiente token, respuestas propias (5.142 tokens) | 93,3 % |
| Mismo siguiente token, documentos (13.845 posiciones) | 84,4 % |
| KL en documentos (menor es mejor) | 0,133 |
| GSM8K (200 preguntas, greedy, sin razonamiento privado) | 194/200 |
| Memoria pico en las pruebas | 17,9 GB |

Comparación con otros builds del mismo autor:

| Build | Tamano | KL documentos | GSM8K | Memoria pico |
|---|---|---|---|---|
| 8-bit | 33,4 GB | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 0,021 | 193/200 | 25,6 GB |
| 4-bit LayerFit | 17,4 GB | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta (este) | 16,5 GB | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: este build ocupa 16,5 GB en disco y registró 17,9 GB de memoria pico en las pruebas del autor; requiere al menos 24 GB de memoria unificada, y la tabla del autor recomienda 32 GB o más para builds de 4 bits.
- Equipos: exclusivamente Apple Silicon (MLX). El autor midió en un MacBook Pro M5 Max de 128 GB; no hay datos de rendimiento en chips anteriores.
- Alternativas por memoria: 16 GB (build 2-bit text-only, 7,5 GB), 24 GB (3-bit LayerFit, 13,9 GB), 36 GB (5-bit LayerFit, 20,9 GB), 48 GB (6-bit LayerFit, 24,3 GB), 64 GB o más (8-bit, 33,4 GB).
- Despliegue: librería MLX; texto y tool calls mediante mlx-lm; imágenes mediante MLX-VLM (el add-on de visión de 1,7 GB se descarga al enviar la primera imagen). Existen ficheros GGUF para llama.cpp publicados por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (este) | 30B denso | 1M tokens | 4-bit INT4 nativo | Apache 2.0 | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso | 1M tokens | 4-bit LayerFit | Apache 2.0 | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M tokens | 8-bit | Apache 2.0 | Apple Silicon (MLX) |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso | 1M tokens | GGUF (varias) | Apache 2.0 | llama.cpp (multiplataforma) |

Frente al build LayerFit de 4 bits (17,4 GB, KL 0,086), este build es más pequeño pero algo menos fiel al modelo BF16; el LayerFit TCQ (16,2 GB, KL 0,061) es mejor en ambas dimensiones pero exige `--trust-remote-code`. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un reempaquetado de cuantización, no un modelo nuevo: hereda todas las limitaciones del modelo base de Meta, que no se detallan en la información disponible.
- La fidelidad al BF16 es menor que en los builds LayerFit: 84,4 % de coincidencia en el siguiente token sobre documentos y KL de 0,133, frente a 0,061 del build TCQ.
- Meta desaconseja recuantizar a grupos más pequeños; hacerlo sobre este build degradaría aún más la precisión.
- La entrada de imagen requiere MLX-VLM; los builds text-only no procesan imágenes sin el add-on de visión.
- Exclusivo para Apple Silicon: no es ejecutable en GPU NVIDIA ni en CPU convencional sin convertir a otro formato (existe GGUF para llama.cpp).
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben asumirse los típicos de un LLM de 30B en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El recuento de parámetros del repo está marcado como sin verificar; el tamaño de 30B proviene de la model card.
- Los datos de benchmarks proceden del propio autor del build, no de una evaluación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2.5-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
