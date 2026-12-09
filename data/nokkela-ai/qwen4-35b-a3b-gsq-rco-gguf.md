# nokkela-ai/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un transformer híbrido de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen y cuantizado aquí por nokkela-ai con los métodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) del Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria. El modelo base tiene 35B parámetros totales con 3B activos por token, 256 expertos enrutados por capa (8 activos más un experto compartido) y una ventana de contexto de 1M tokens.

El problema que resuelve esta publicación es el despliegue de un MoE multimodal de gran tamaño en hardware modesto: las cuatro variantes disponibles (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) ocupan entre 11,88 y 15,11 GB en GPU, lo que permite ejecutar un modelo de 35B en tarjetas de consumo de gama alta. Frente a la cuantización uniforme, cada tensor recibe un tipo de cuantización distinto, asignado mediante búsqueda basada en gradientes según la sensibilidad por tensor y sujeto a un presupuesto total de tamaño.

La relevancia actual es doble: por un lado, demuestra que es posible bajar a 2,75-3,5 bits por peso manteniendo un rendimiento cercano al modelo original en tareas de razonamiento (AIME25, GPQA-Diamond, LiveCodeBench v6); por otro, introduce un diseño poco habitual con una tabla de n-gramas de 20B parámetros que se lee desde SSD y no consume VRAM. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, es decir, el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaNet y Qwen Sparse Attention (patrón 3+1) |
| Parametros totales | 35B (20.480.458.752 en safetensors del checkpoint; 34,53B de pesos medidos para el bit-width) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); token embedding en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multipart, 00001-of-00002 + tabla n-gram separada) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B consta de 40 capas que alternan dos mecanismos de atención: 30 capas usan Gated DeltaNet (atención lineal) y 10 usan Qwen Sparse Attention, en un patrón repetido de tres capas lineales seguidas de una sparse. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B de pesos sobre los que se mide el bit-width, por lo que dominan el presupuesto de tamaño. El modelo incorpora además un embedding n-gram de 20B parámetros y una capa MTP (multi-token prediction).

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO): no disponible. La innovación técnica documentada corresponde al proceso de cuantización. GSQ realiza cuantización escalar post-entrenamiento aprendiendo conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño, reformulando la restricción como una variedad riemanniana suave en el espacio de logits que permite optimización por gradientes directamente sobre la pérdida de la tarea, imponiendo el presupuesto de forma exacta sin hiperparámetros específicos de la restricción. La asignación se hace por capa (no por experto, que GGUF no puede expresar), por separado para las proyecciones gate/up y down.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento extendido (etiquetas think) según el modelo base.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text declarado).
- Generación de código, evaluada en el modelo base con LiveCodeBench v6.
- Razonamiento matemático y científico, evaluado con AIME25 y GPQA-Diamond.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y conversaciones extensas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Predicción multi-token (capa MTP) en el modelo base, no contabilizada en el bit-width.

## Casos de uso

- Despliegue local de un MoE de 35B en GPU de consumo: con IQ2_S el modelo ocupa 11,88 GB en VRAM con `-ngl 99`, por lo que cabe en una RTX 4090 (24 GB) o en una RTX 4080 (16 GB) con margen para el contexto; útil para prototipado e investigación sin clúster.
- Razonamiento matemático y científico asistido: el modelo base se evalúa en AIME25 y GPQA-Diamond, y las variantes cuantizadas preservan buena parte de ese rendimiento, lo que permite usarlo como asistente de resolución de problemas en un portátil con GPU.
- Generación y revisión de código en local: LiveCodeBench v6 forma parte de la evaluación del modelo base; la variante IQ3_S (15,11 GB) es la opción recomendada cuando se busca máxima calidad dentro de las cuatro disponibles.
- Procesamiento de documentos largos: la ventana de 1M tokens permite ingerir libros, expedientes o bases de código completas en una sola pasada, con la salvedad de que el coste de atención crece con la longitud.
- Análisis de imágenes y texto combinados: el pipeline image-text-to-text del modelo base habilita tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes, siempre que el runtime GGUF soporte las entradas multimodales.
- Investigación en cuantización: el repositorio sirve como referencia reproducible para comparar GSQ-RCO frente a cuantizaciones uniformes a igual presupuesto de bits, con los papers y el código de DASLab enlazados.
- Servicio de inferencia con presupuesto de VRAM ajustado: al mantener el token embedding en memoria del sistema y leer la tabla n-gram desde SSD, se libera VRAM para el contexto y el KV cache, lo que facilita servir el modelo en una sola GPU.

## Benchmarks y rendimiento

La model card incluye una gráfica comparativa (base frente a GSQ-RCO) sobre AIME25, GPQA-Diamond y LiveCodeBench v6, pero no se proporcionan los valores numéricos en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada (con `-ngl 99`, según la model card): IQ2_S 11,88 GB; Q2_K_XL 12,96 GB; IQ3_XXS 14,03 GB; IQ3_S 15,11 GB. El token embedding (1,02 GB) se mantiene en memoria del sistema y la tabla n-gram se lee desde SSD, por lo que ninguno de los dos consume VRAM.
- Tamaño total en disco: 13,39 GB (IQ2_S), 14,46 GB (Q2_K_XL), 15,54 GB (IQ3_XXS), 16,61 GB (IQ3_S), más la tabla n-gram de 40,96 GB en BF16 o 21,76 GB en Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para las cuatro variantes con contexto amplio; RTX 4080 o 4070 Ti Super (16 GB) para IQ2_S y Q2_K_XL con contexto moderado; A100 40/80 GB y H100 para servicio concurrente con contexto largo.
- Cabe en GPU de consumo: sí, en las cuatro variantes con 16 GB o más de VRAM; IQ3_S requiere al menos 16 GB y deja poco margen para KV cache en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp es el runtime de referencia (el layout de los dos ficheros sigue su soporte de Qwen4); no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. Como referencia estructural, al activar solo 3B de 35B parámetros por token, el coste de cómputo por token es propio de un modelo de 3B, aunque la lectura de pesos desde VRAM y de la tabla n-gram desde SSD condiciona la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | Hugging Face, pesos completos |
| Qwen4-35B-A3B-GSQ-RCO (esta ficha) | 35B | 3B | 1M | Apache 2.0 | Hugging Face, GGUF 2,75-3,5 bpw |
| Otras cuantizaciones GGUF uniformes del mismo base | 35B | 3B | 1M | Apache 2.0 | no disponible en la información proporcionada |

No se dispone de datos de rendimiento numéricos para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2,75-3,5 bits introduce degradación respecto al modelo base; la propia model card indica que IQ3_XXS iguala a IQ3_S dentro del ruido, lo que sugiere que las diferencias entre variantes cercanas son pequeñas pero no nulas.
- La asignación de precisión es por capa y no por experto, una restricción impuesta por el formato GGUF que limita la granularidad de la optimización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- El modelo base es multimodal, pero no se documenta en la información disponible si el runtime GGUF conserva las capacidades de imagen; conviene verificarlo antes de usarlo en producción con entradas visuales.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento adecuado en castellano sin evaluación previa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta publicación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La tabla n-gram requiere 21,76 GB (Q8_0) o 40,96 GB (BF16) adicionales en disco y su lectura desde SSD puede penalizar la latencia si el almacenamiento es lento.
- El nombre del repositorio indica 35B, pero el recuento de safetensors del checkpoint es de 20.480.458.752 parámetros; la cifra de 35B corresponde al total incluyendo la tabla n-gram y la capa MTP, no contabilizados en el bit-width.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab: https://github.com/IST-DASLab
