# TokenAI-zer/caveling-2-mini-oQ4-mtp

## Resumen

caveling-2-mini-oQ4-mtp es una cuantización no oficial en formato MLX del modelo Caveling-2-Mini, un fine-tune de razonamiento conciso desarrollado por caveman-so sobre Inkling 2 Mini de Thinking Machines. La ficha corresponde al repositorio publicado por TokenAI-zer, que empaqueta el modelo para su ejecución en Apple Silicon mediante la librería oMLX, incluyendo el codificador de visión y el borrador DSpark necesario para la decodificación especulativa. No se trata de un modelo nuevo, sino de una distribución cuantizada del checkpoint original.

El modelo subyacente es un transformer multimodal de mezcla de expertos (MoE) con 26,4 mil millones de parámetros totales y 3,4 mil millones activos, capaz de procesar entradas de texto e imagen y con una ventana de contexto configurada de hasta 1.048.576 tokens. Su arquitectura, denominada Inkling2LoopForConditionalGeneration, incorpora un mecanismo de bucle en el que las capas 6 a 17 se ejecutan tres veces por token, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros.

La relevancia de esta variante radica en su eficiencia de almacenamiento y despliegue: aplica una cuantización mixta que preserva los expertos NVFP4 originales de las capas 0 a 19 sin recodificar, requantiza los expertos MXFP8 de las capas 20 a 23 a 4 bits afines, y mantiene atención, embeddings y cabeza de vocabulario en 8 bits afines. El resultado ocupa 15,71 GiB en disco con un promedio de 4,915 bits por peso, lo que permite ejecutar un modelo multimodal de 26B en hardware de consumo Apple con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (transformer MoE con bucle de capas) |
| Parametros totales | 26.388.646.400 (26,39B) |
| Parametros activos | 3,4B |
| Longitud de contexto | 1.048.576 tokens (límite en config; el contexto usable depende de la memoria disponible) |
| Tipos de cuantizacion | oQ4 mixta: NVFP4 grupo 16 (capas 0-19), affine 4-bit grupo 64 (capas 20-23), affine 8-bit grupo 64 (atención, embeddings, cabeza), BF16 (visión y borrador DSpark), FP32 (router y controladores de bucle) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 archivos de pesos más `mtp.safetensors` |
| Bits efectivos por peso | 4,915 (LM y visión); 5,047 incluyendo el borrador DSpark |
| Tamano del repositorio | 16,9 GB (directorio del modelo: 15,71 GiB / 16,87 GB) |
| Capas | 24 (capas 6 a 17 se ejecutan 3 veces por token) |
| Hidden size | 2304 |
| Expertos | 128 enrutados, top-8 |
| Borrador DSpark (MTP) | 3 capas, 54 tensores, BF16, copiado byte a byte del original |
| Libreria requerida | oMLX 0.8.1 o superior (build realizada con 0.8.4) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con 24 capas, tamaño oculto de 2304 y 128 expertos enrutados con activación top-8. Su innovación estructural es el bucle de capas: las capas 6 a 17 se ejecutan tres veces por token, de modo que la profundidad computacional efectiva supera la del recuento nominal de capas sin incrementar el número de parámetros. El modelo es multimodal, con un codificador de visión de 0,318B parámetros que procesa imágenes junto al texto.

Los expertos enrutados del checkpoint original ya vienen cuantizados de fábrica: NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23. Caveling-2-Mini, el fine-tune de caveman-so, conserva esos expertos byte a byte y entrena únicamente las 168 proyecciones de atención en BF16, orientadas a reducir la autoverificación repetitiva y los callejones sin salida en el razonamiento. Esta cuantización oQ4 no recodifica los expertos NVFP4 en ningún nivel, por lo que no añade error de cuantización a esos pesos; sin embargo, las 56 matrices de atención fusionadas que contienen los pesos ajustados por caveman-so sí se almacenan en 8 bits afines con grupo 64, lo que introduce un redondeo pequeño pero no sin pérdida respecto al BF16 del fine-tune original.

El repositorio incluye además el borrador DSpark (`mtp.safetensors`), un modelo auxiliar de 3 capas y 0,318B parámetros en BF16 que oMLX Lightning MTP utiliza para decodificación especulativa con profundidad adaptativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort`, incluyendo nivel `low`).
- Comprensión de imágenes junto a texto (pipeline image-text-to-text), gracias al codificador de visión integrado.
- Razonamiento conciso: el fine-tune de caveman-so reduce la autoverificación repetitiva y los bucles de razonamiento sin salida.
- Decodificación especulativa mediante el borrador DSpark incluido, con profundidad adaptativa.
- Procesamiento de contexto largo, con hasta 1.048.576 tokens configurados (sujeto a memoria disponible).
- Capacidades multilingües limitadas al inglés según la model card.
- No se especifica en la información disponible soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Asistente de razonamiento en local para Apple Silicon: el modelo puede ejecutarse íntegramente en un Mac con memoria unificada suficiente, sin depender de servicios en la nube, gracias a sus 15,71 GiB en disco y su formato MLX optimizado.
- Análisis de documentos largos: con una ventana configurada de hasta 1M tokens, puede procesar contratos, informes o bases de código extensas en una sola pasada, siempre que la memoria del equipo lo permita.
- Descripción y respuesta sobre imágenes: el codificador de visión permite construir flujos de pregunta-respuesta sobre capturas, diagramas o fotografías integrados en aplicaciones de escritorio para macOS.
- Prototipado de agentes de razonamiento eficiente: el modo de razonamiento conciso y el esfuerzo configurable a nivel bajo lo hacen adecuado para tareas donde se busca reducir tokens de salida y latencia, como clasificación con justificación o extracción estructurada.
- Generación de código asistida en entornos de desarrollo para macOS: con un rendimiento medido de 119,3 tok/s en un M5 Max con prompts de código cortos, puede integrarse en editores o scripts de generación local.
- Evaluación e investigación de técnicas de cuantización: al preservar los expertos NVFP4 originales y documentar la distribución de bits, sirve como referencia para estudiar el impacto de la cuantización mixta en modelos MoE multimodales.
- Despliegue de bajo consumo en estaciones de trabajo Apple: para equipos con 32-64 GB de memoria unificada, ofrece un modelo de 26B con visión y contexto largo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que estas variantes cuantizadas no tienen resultados de benchmarks posteriores a la cuantización.

El único dato de rendimiento disponible es una prueba de humo de decodificación, no un benchmark:

| Metrica | oQ4-mtp | oQ8-mtp |
|---|---|---|
| Velocidad de decodificacion | 119,3 tok/s | 110,2 tok/s |
| Hardware | Apple M5 Max (128 GB), oMLX 0.8.4 | Apple M5 Max (128 GB), oMLX 0.8.4 |
| Condiciones | Lightning MTP activo, prompt de codigo de 49 tokens, 757-1.222 tokens generados, `reasoning_effort: low`, 80-93% de tokens borrador aceptados | Mismas condiciones |

Estos valores corresponden a la media de 3 ejecuciones en contexto corto; la velocidad disminuye a medida que crece el contexto y varía según el prompt y la tasa de aceptación del borrador.

## Requisitos de hardware

- Memoria: el directorio del modelo ocupa 15,71 GiB (16,87 GB), por lo que se recomienda un equipo Apple Silicon con al menos 24-32 GB de memoria unificada para inferencia con contexto moderado; el contexto largo requiere mucha más memoria.
- GPU: exclusivamente Apple Silicon (M-series) mediante MLX; no es compatible con CUDA ni con GPUs NVIDIA o AMD.
- GPU de consumo: cabe en equipos Apple con memoria unificada de 32 GB o superior; el rendimiento medido se obtuvo en un M5 Max de 128 GB.
- Despliegue: requiere oMLX 0.8.1 o superior (build con 0.8.4). No es compatible con llama.cpp, Ollama ni TGI en este formato; para esos entornos existe la versión GGUF oficial de caveman-so.
- Latencia y throughput: 119,3 tok/s en decodificación con contexto corto en M5 Max y decodificación especulativa activa; sin datos para contextos largos ni para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| caveling-2-mini-oQ4-mtp (esta ficha) | 26,39B totales / 3,4B activos | 1.048.576 | MLX safetensors, 4,915 bits/peso | Apache 2.0 | Cuantizacion oQ4, incluye borrador DSpark, solo Apple Silicon |
| caveling-2-mini-oQ8-mtp | 26,39B totales / 3,4B activos | 1.048.576 | MLX safetensors, 5,494 bits/peso | Apache 2.0 | Expertos de capas 20-23 en MXFP8 sin tocar; 17,49 GiB; 110,2 tok/s |
| caveling-2-mini (checkpoint original) | 26,39B totales / 3,4B activos | 1.048.576 | safetensors (NVFP4/MXFP8/BF16) | Apache 2.0 | Fuente del fine-tune; atencion en BF16 |
| caveling-2-mini-GGUF | 26,39B totales / 3,4B activos | 1.048.576 | GGUF | Apache 2.0 | Cuantizaciones oficiales con atencion BF16 para llama.cpp, LM Studio y Ollama |
| Inkling-2-Mini-oQ4e-mtp (mlx-community) | 26,4B totales / 3,4B activos | 1.048.576 | MLX safetensors | No disponible en la informacion | Modelo original sin el fine-tune de razonamiento conciso |

## Limitaciones y advertencias

- Cuantización con pérdida: las 56 matrices de atención que contienen los pesos del fine-tune se almacenan en 8 bits afines, no en BF16 como en el GGUF oficial de caveman-so; hay un redondeo pequeño pero no sin pérdida.
- Sin benchmarks posteriores a la cuantización: no hay datos publicados que midan la degradación de calidad respecto al checkpoint original.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto efectivo: aunque la configuración permite 1.048.576 tokens, el contexto usable depende de la memoria disponible; no se han publicado mediciones de rendimiento en contextos largos.
- Plataforma: requiere Apple Silicon y oMLX 0.8.1 o superior; no es utilizable en CUDA, llama.cpp, Ollama ni TGI en este formato.
- Repositorio no oficial: el autor de la cuantización (TokenAI-zer) no está afiliado a Thinking Machines ni a caveman-so; los derechos del modelo y del fine-tune pertenecen a sus autores.
- Velocidad de referencia limitada: el dato de 119,3 tok/s proviene de una prueba de humo corta en un solo chip (M5 Max), no de un benchmark reproducible.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son inherentes al modelo base y al fine-tune.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint original y del fine-tune en sus respectivos repositorios.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ4-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ8-mtp
- Checkpoint original de caveling-2-mini: https://huggingface.co/caveman-so/caveling-2-mini
- Cuantizaciones GGUF oficiales: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling 2 Mini en formato oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Perfil del autor del fine-tune: https://huggingface.co/caveman-so
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
