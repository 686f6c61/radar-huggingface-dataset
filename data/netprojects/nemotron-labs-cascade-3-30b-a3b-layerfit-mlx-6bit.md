# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, desarrollada por netprojects para ejecución en Macs con Apple Silicon mediante la librería mlx-lm. El modelo original es un mixture-of-experts de 30B parámetros totales (unos 3B activos por token) creado por NVIDIA para coding agéntico, uso de herramientas y razonamiento, con una ventana de contexto de 1M tokens.

La relevancia de esta build radica en el método de cuantización LayerFit v3 de NetProjects: en lugar de redondear cada grupo de pesos de forma aislada, busca el rango de redondeo óptimo ponderando la importancia de cada entrada sobre texto de calibración, y en las capas de expertos (128 expertos en cada una de las 23 capas de expertos) aplica ese redondeo sobre el texto que realmente se enruta a cada experto. El resultado es un artefacto de 26,2 GB (26,3 GB de tamaño de repo) que, a igual tamaño que una cuantización de 6 bits estándar, reduce la divergencia KL de 0,009 a 0,006 en respuestas propias del modelo y de 0,025 a 0,019 en documentos, manteniendo el soporte de tool calling y ejecutándose con mlx-lm sin modificaciones.

Se trata de una build de cuantización, no de un modelo nuevo: la arquitectura, los idiomas y el entrenamiento subyacentes son los del modelo base de NVIDIA, y el valor añadido está exclusivamente en la receta de cuantización y en la disponibilidad de pesos aptos para Apple Silicon en un rango de memoria de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con capas de atención y Mamba (tipo nemotron_h), 23 capas de expertos con 128 expertos cada una |
| Parametros totales | 30B (según el nombre del modelo y la model card del base) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6 bits en los expertos; 8 bits en atención, Mamba, expertos compartidos, embeddings y capa de salida; routers y normas en BF16 (receta LayerFit v3) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiqueta license: other, con enlace a https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors (formato MLX, librería mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 30B parámetros con unos 3B activos por token, identificado en los tags con la arquitectura nemotron_h y con componentes de tipo Mamba además de atención. La model card de esta build indica que Cascade 3 se diseñó para coding agéntico, uso de herramientas y razonamiento, con un límite de contexto de 1M tokens. La build cuantizada conserva 128 expertos en cada una de sus 23 capas de expertos.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en el material proporcionado. En cuanto a la innovación técnica de esta build, LayerFit v3 se describe como un procedimiento que explora el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de calibración; el texto de muestra mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluyendo el conjunto de calibración de oMLX (Apache-2.0). Los expertos se redondean sobre el texto que realmente se les enruta y se elige el redondeo más cercano al original en texto reservado para validación. Los expertos quedan en 6 bits, mientras que atención, Mamba y expertos compartidos, embeddings y capa de salida se mantienen en 8 bits, y routers y normas en BF16. La receta está disponible en el archivo `layerfit-recipe.json` del repositorio.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolución de problemas, incluyendo aritmética de varios pasos (la build reporta 47/50 en GSM8K con 50 preguntas).
- Uso de herramientas y function calling: la model card afirma explícitamente que los tool calls funcionan en esta build.
- Flujos agénticos y coding agéntico, que son el objetivo declarado del modelo base según NVIDIA.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Capacidades multilingües: el texto de calibración incluye varios idiomas, pero no se listan los idiomas soportados por el modelo.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Asistente de coding en local en Mac: el modelo puede generar y revisar código en el editor o en un chat local aprovechando sus 3B parámetros activos por token, lo que reduce el coste por token frente a un denso de 30B y permite iterar sin conexión.
- Automatización de tareas con tool calling: dado que la build confirma que los tool calls funcionan, puede integrarse en un bucle agéntico que consulte APIs, ejecute comandos o gestione archivos desde un Mac de desarrollo sin depender de la nube.
- Análisis de repositorios y documentos extensos: la ventana de 1M tokens permite cargar ficheros completos, logs largos o documentación de varios cientos de páginas en una sola pasada para extracción, resumen o búsqueda semántica.
- Atención al cliente o asistencia interna con historial largo: conversaciones multi-turno con memoria de hasta 1M tokens, adecuadas para casos donde el historial completo del cliente debe permanecer en contexto.
- Prototipado de agentes de razonamiento en investigación: investigadores que necesitan un MoE con razonamiento y tool calling en hardware de escritorio pueden usar esta build de 26,2 GB para experimentar con pipelines multi-paso antes de escalar a GPU.
- Enseñanza y demostraciones de cuantización: el repositorio incluye la receta LayerFit y comparativas frente a cuantizaciones estándar (KL, coincidencia de siguiente token, GSM8K), lo que lo convierte en material útil para estudiar el efecto de la cuantización en redes MoE.
- Despliegue en portátiles de 48 GB: un MacBook Pro de 48 GB puede ejecutar el modelo con mlx-lm en el pico de memoria medido de 28,2 GB, dejando margen para el resto del sistema.

## Benchmarks y rendimiento

La model card incluye comparativas cuantitativas entre builds de la misma familia. Las filas de la tabla corresponden a la cuantización LayerFit 6-bit (esta build) y a builds de referencia de igual tamaño; no se proporcionan resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base.

| Build | Tamano | Coincidencia siguiente token, respuestas propias | Coincidencia siguiente token, documentos | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 6-bit (esta build) | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| Plain 6-bit, mismo tamano | 26,2 GB | 97,0% | 93,7% | 0,009 | 0,025 | 48/50 | 28,2 GB |
| oQ6e (build pública de dsif2012) | 26,2 GB | 97,8% | 94,8% | 0,006 | 0,019 | – | – |
| LayerFit 8-bit (referencia) | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 4-bit (referencia) | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |

Según la model card, a igual tamaño LayerFit reduce la KL de 0,009 a 0,006 en respuestas propias y de 0,025 a 0,019 en documentos frente a simple redondeo individual de pesos. No hay datos de latencia ni de throughput.

## Requisitos de hardware

- Memoria: el repositorio ocupa 26,3 GB y la model card describe la descarga como 26,2 GB; la memoria pico medida es de 28,2 GB, por lo que el equipo debe disponer de al menos 32 GB de memoria unificada para esta build con contexto reducido, y 48 GB es la recomendación de la propia model card para la variante 6-bit.
- GPUs/SoCs recomendados: Apple Silicon con memoria unificada de 48 GB (recomendada para esta build), 64 GB o más (para la variante LayerFit 8-bit de 33,6 GB). No está pensada para GPU dedicada de NVIDIA o AMD, ya que el formato es MLX.
- Cabe en hardware de consumidor: sí, en Macs de 48 GB (y en 32 GB con contexto limitado); la model card ofrece alternativas de 4, 3, 2,5, 2 bits y TCQ para equipos de 24, 18 y 16 GB.
- Opciones de despliegue: mlx-lm (versión estándar, sin necesidad de código remoto para esta build 6-bit); los ficheros GGUF para llama.cpp están publicados en un repositorio separado (Nemotron-Labs-Cascade-3-30B-A3B-GGUF). Para las variantes TCQ se indica `--trust-remote-code`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables dentro de la misma categoría (MoE de unos 30B con contexto de 1M en formato MLX) en el material proporcionado. La información sí permite comparar la build frente a cuantizaciones de referencia del mismo modelo base y del mismo tamaño, tal como se detalla en la sección de benchmarks.

| Aspecto | LayerFit 6-bit (esta build) | Plain 6-bit, 26,2 GB | oQ6e, 26,2 GB |
|---|---|---|---|
| Parametros totales | 30B (base) | 30B (base) | 30B (base) |
| Contexto | 1M tokens | 1M tokens | 1M tokens |
| Licencia | openmdw-1.1 | openmdw-1.1 | openmdw-1.1 (asumida del mismo base) |
| Coincidencia siguiente token (respuestas propias) | 97,8% | 97,0% | 97,8% |
| Coincidencia siguiente token (documentos) | 94,5% | 93,7% | 94,8% |
| KL respuestas propias / documentos | 0,006 / 0,019 | 0,009 / 0,025 | 0,006 / 0,019 |
| GSM8K (50 preguntas) | 47/50 | 48/50 | – |

## Limitaciones y advertencias

- Es una cuantización de 6 bits: aunque la coincidencia de siguiente token se mantiene cerca del 97% en respuestas propias y del 94,5% en documentos, existe degradación medible frente a los pesos originales en BF16; la memòria pico en las pruebas es de 28,2 GB.
- En las pruebas proporcionadas, GSM8K muestra 47/50 aciertos frente a 48/50 de la cuantización de 6 bits simple y 48/50 de la de 8 bits simple; no hay datos que expliquen esa variación de una pregunta puntual.
- El rendimiento se ha medido con conjuntos reducidos (50 preguntas en GSM8K); no sustituye a una evaluación exhaustiva.
- No se publica la lista de idiomas soportados; la model card solo indica que la calibración incluyó varios idiomas, por lo que la calidad multilingüe no está documentada de forma cuantitativa.
- Licencia openmdw-1.1 con etiqueta `license: other`: es necesario revisar la texto del enlace antes de uso comercial, ya que la model card no aclara condiciones adicionales.
- La build 6-bit funciona en mlx-lm estándar, pero las variantes TCQ requieren `--trust-remote-code`, lo que implica ejecutar el código del repositorio con revisión previa.
- El modelo base pertenece al linaje NVIDIA Nemotron-Labs y, como cualquier LLM, puede producir alucinaciones; no hay datos propios de esta build sobre tasas de alucinación.
- No se dispone de información sobre sesgos conocidos, composición del entrenamiento del base ni datos de RLHF, por lo que no es posible valorar riesgos de sesgo con evidencia.

## Enlaces

- Repositorio Hugging Face (esta build): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- LayerFit 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- LayerFit TCQ 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- LayerFit TCQ 1.75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build pública oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build pública oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build pública oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build pública oQ3.5e: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Listado de builds de NetProjects: https://huggingface.co/netprojects
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
