# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantización en formato GGUF publicada por el usuario xiaobaiyuan666 a partir del modelo base DeepSeek-V4.1-Flash-1214-GGUF de Unsloth, que a su vez deriva de una variante "uncensored" del modelo DeepSeek-V4.1-Flash-1214. El modelo resuelve el problema de ejecutar un modelo multimodal de gran escala (748.494.643.824 parámetros según los metadatos del Hub) en hardware sin GPU de gran memoria, mediante cuantización UD-IQ2_XXS y el motor llama.cpp.

El paquete ocupa 301,6 GB e incluye seis fragmentos GGUF y el proyector de visión en BF16, con 54 matrices especialmente ajustadas en Q8_0. Se distribuye bajo licencia MIT y su pipeline es image-text-to-text, por lo que admite entrada de imagen y texto.

Es relevante porque demuestra que un modelo multimodal de casi 750.000 millones de parámetros puede servirse exclusivamente en CPU (el autor lo probó con 16 hilos en un AMD EPYC 9575F) y porque publica una evaluación comparativa entre seis formatos de cuantización del mismo modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia DeepSeek; detalles internos de capas y mecanismo de atención no disponibles) |
| Parámetros totales | 748.494.643.824 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (imatrix); 54 matrices ajustadas por XBY en Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 fragmentos) + proyector de visión |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento desde cero. La relación declarada con el modelo base es "quantized": parte de `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` y de la variante `xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored`. El formato de salida es GGUF con cuantización UD-IQ2_XXS generada con imatrix, complementada con 54 matrices ajustadas a Q8_0 y un proyector de visión en BF16 para conservar las capacidades multimodales. El tamaño del repositorio es de 301,6 GB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo original. El autor indica únicamente que el modelo "uncensored" hace referencia al ajuste de comportamiento (reducción de rechazos), no a una arquitectura distinta, y advierte de que las respuestas pueden seguir incluyendo rechazos, errores o contenido inseguro.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational").
- Razonamiento explícito mediante modo "thinking" (etiquetas think), con presupuesto de salida ampliable.
- Entrada multimodal imagen-texto mediante el proyector de visión en BF16.
- Resolución de problemas de MMLU (seis materias) y pruebas propias que cubren programación, matemáticas, lógica y recuperación en textos largos.
- Generación de código Python y escritura en chino, medidas por el autor en las comparativas entre cuantizaciones.
- Comportamiento con baja tasa de rechazos declarada en pruebas de 32 prompts respondibles.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas adicionales distintos del chino e inglés: no disponible.

## Casos de uso

- Despliegue en servidores CPU de gran memoria: el autor validó inferencia en llama.cpp con 16 hilos sobre AMD EPYC 9575F, lo que permite servir el modelo sin GPUs especializadas en infraestructura con 300 GB o más de RAM.
- Evaluación de cuantizaciones: la ficha publica resultados de seis formatos del mismo modelo, útil para investigadores que comparan pérdida de calidad frente a ahorro de disco y memoria.
- Asistencia de programación en proyectos multiparte: el propio autor publicó tres proyectos con nueve tareas de programación sobre este checkpoint, por lo que es un benchmark reproducible para medir generación de código en un modelo cuantizado.
- Análisis de documentos e imágenes: al incluir proyector de visión BF16, el modelo puede procesar capturas, diagramas o páginas escaneadas junto a texto, aunque el contexto máximo no está documentado.
- Trabajo de escritura y traducción en chino: el autor midió velocidad de extremo a extremo en tareas de escritura china y Python, indicando un uso práctico en estos dominios.
- Pruebas de red-teaming y análisis de contenido: la variante "uncensored" reduce negativas explícitas (0/32 en las pruebas del autor), lo que la hace útil en investigación sobre comportamiento y seguridad, siempre con supervisión.
- Investigación sobre razonamiento: el modo de razonamiento con presupuesto ampliado obtiene 128/128 en el conjunto propio XBY según el autor, lo que permite estudios sobre modelos que planifican la respuesta.

## Benchmarks y rendimiento

Los datos disponibles son pruebas a pequeña escala publicadas por el autor, no benchmarks estándar (no hay MMLU completo, HumanEval ni GSM8K). La tabla compara seis formatos del mismo modelo:

| Versión | Rechazos / chat (de 32) | Rechazos / high (de 32) | MMLU (de 192) | XBY chat (de 128) | XBY high (de 128) |
|---|---:|---:|---:|---:|---:|
| FP8 | 0 | 0 | 146 | 46 | 128 |
| GGUF (este repo) | 0 | 0 | 142 | 42 | 128 |
| EXL3 | 0 | 0 | 152 | 46 | 128 |
| MLX oQ2e | 0 | 0 | 137 | 40 | 126 |
| MLX oQ2.5e | 0 | 0 | 149 | 40 | 127 |
| MLX oQ4e | 0 | 0 | 150 | 48 | 128 |

El propio autor advierte de que cada versión se probó con motores y hardware distintos, por lo que las diferencias no pueden atribuirse por completo a la cuantización. En pruebas de velocidad en Mac M5 Max con 128 GiB, la versión MLX oQ2.5e alcanzó medianas de extremo a extremo de 8,93 y 7,51 tokens/s en tres peticiones cortas de escritura china y generación de Python respectivamente. No se han publicado resultados de benchmarks estándar de referencia (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso en disco: 301,59 GB solo de archivos de pesos; el repositorio completo ocupa 301,6 GB. Hay que reservar espacio adicional para caché KV y archivos temporales.
- Inferencia en CPU: validada con 16 hilos en un AMD EPYC 9575F bajo llama.cpp; orientada a máquinas con 300 GB o más de RAM.
- Inferencia en GPU: el autor empleó tarjetas Blackwell de 96 GB para FP8 y EXL3, con memoria host adicional; la versión GGUF no se probó en GPU según el informe.
- Alternativas MLX en Apple Silicon: M5 Max con 128 GiB, usando oMLX, con versiones de 313,27 GB (oQ2e), 342,71 GB (oQ2.5e) y 432,03 GB (oQ4e).
- Opciones de despliegue: llama.cpp para este GGUF, SGLang para FP8+FP4 (510,30 GB), vLLM con EXL3 (331,79 GB, 2 × RTX PRO 6000) y oMLX para MLX.
- GPU de consumo: no cabe; el tamaño mínimo de pesos (301,59 GB) supera la VRAM de cualquier GPU de consumo o de una sola GPU de centro de datos típica.
- Latencia y throughput: no disponibles para este checkpoint GGUF; solo hay medianas de 8,93 y 7,51 tokens/s en la comparativa MLX en Mac.

## Comparativa con modelos similares

| Versión | Tamaño de pesos | Hardware de prueba | Motor | Licencia |
|---|---:|---|---|---|
| FP8 + FP4 | 510,30 GB | 4 × RTX PRO 6000, TP4 | SGLang | MIT |
| GGUF (este repo) | 301,59 GB | AMD EPYC 9575F, CPU | llama.cpp | MIT |
| EXL3 | 331,79 GB | 2 × RTX PRO 6000, TP2 | vLLM + EXL3 | MIT |
| MLX oQ2e | 313,27 GB | M5 Max, 128 GiB | oMLX | MIT |
| MLX oQ2.5e | 342,71 GB | M5 Max, 128 GiB | oMLX | MIT |
| MLX oQ4e | 432,03 GB | M5 Max, 128 GiB | oMLX | MIT |

Comparación con modelos de otros fabricantes del mismo rango de tamaño: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" es solo un nombre de versión: el autor advierte de que las respuestas pueden seguir incluyendo rechazos, errores o contenido inseguro. Los rechazos medidos fueron 0/32 en sus pruebas, pero la muestra es muy pequeña.
- La cuantización UD-IQ2_XXS aplica una precisión nominal de 2 bits por peso en la mayor parte de las matrices; la evaluación del autor indica pérdida visible en MMLU (142/192 frente a 146/192 en FP8 y 152/192 en EXL3) y en el conjunto XBY en modo chat (42/128 frente a 46/128).
- Riesgo de alucinación: no hay mediciones de factualidad ni de calibración; el propio autor reconoce posibles respuestas "不实" (poco veraces).
- Idiomas soportados no declarados; las pruebas de escritura se limitan al chino.
- Longitud de contexto y parámetros activos no disponibles, lo que impide planificar despliegues con ventanas largas.
- Conclusiones de las comparativas limitadas: se probó con motores y hardware distintos, así que las diferencias no son atribuibles únicamente a la cuantización.
- La licencia MIT permite uso comercial, pero el comportamiento reducido de rechazos exige filtros y moderación propios en producción.
- El repositorio no incluye datos de entrenamiento ni del ajuste "uncensored", por lo que no es posible auditar sesgos ni origen de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base (UNCENSORED original): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Comparativa de seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/six-way/comparison.md
- Rechazos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/six-way/refusal.md
- Capacidad: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/six-way/capability.md
- Informe de rendimiento: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/report.md
- Archivos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/tree/main
- SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/SHA256SUMS
- Guía de formato: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Benchmarks de programación: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/field/README.md
- Proyectos de programación: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/projects/README.md
- Versión MLX Lite: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
