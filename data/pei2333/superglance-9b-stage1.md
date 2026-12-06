# pei2333/SuperGlance-9B-Stage1

## Resumen

SuperGlance-9B-Stage1 es un modelo multimodal de tipo image-text-to-text obtenido al fusionar un adaptador LoRA de primera etapa sobre Qwen/Qwen3.5-9B. Lo publica el autor pei2333 (repositorio GuobaPei/SuperGlance) como punto de partida del modelo de segunda etapa SuperGlance-9B-Stage2. Resuelve el problema de dotar a un modelo de lenguaje y vision base de capacidades afinadas para responder preguntas de opcion multiple sobre imagenes, graficos, diagramas y texto, con un enfasis claro en tareas de razonamiento visual de tipo benchmark.

La arquitectura subyacente es la del modelo base Qwen3.5-9B (tag `qwen3_5` en Hugging Face), un transformer multimodal con aproximadamente 9.653 millones de parametros totales en bf16, segun los pesos safetensors publicados. El repositorio ocupa 19,3 GB y se distribuye en cuatro ficheros safetensors con su indice, configuracion, tokenizer y processor. La fusion se realiza como W′ = round_bf16(W + 2.0 · B·A), de modo que el resto de tensores permanece identico al modelo base y se carga con `AutoModelForImageTextToText`.

Su relevancia actual es doble: por un lado, documenta una receta de ajuste multimodal sobre un modelo Qwen de nueva generacion; por otro, su licencia esta pendiente de decision (`superglance-pending`), lo que condiciona cualquier uso en produccion. El modelo tiene 75 descargas y 0 likes en el momento de la consulta, y su model card remite a un paper en arXiv (2611.19138), una pagina de proyecto y un repositorio de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-9B, tag `qwen3_5`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | `superglance-pending` (terminos de publicacion pendientes); el modelo base Qwen3.5-9B es Apache-2.0 y se conserva su fichero LICENSE-Qwen3.5-9B |
| Formato de pesos | safetensors (bf16, 4 shards), con config.json, tokenizer y processor |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre el se entrena una LoRA de primera etapa que despues se fusiona en los pesos base mediante W′ = round_bf16(W + 2.0 · B·A), con un factor de escala de 2.0. Todos los demas tensores quedan sin cambios, por lo que la interfaz de carga es identica a la del modelo base (`AutoModelForImageTextToText`). No se detalla en la informacion disponible la arquitectura interna del bloque visual ni el mecanismo de proyeccion imagen-texto.

El entrenamiento de la etapa 1 utiliza 500.000 preguntas extraidas de un pool de 1.158.150 preguntas de opcion multiple. Las fuentes son SAT, GQA, TallyQA, ChartQA, AI2D y TextVQA; OpenImages en la variante de eleccion de caja (box choice) y SpatialSense; y 13 conjuntos de QA textual. Cada pregunta extraida se presenta en el orden de opciones almacenado y en una version desplazada (shifted), una tecnica de aumento de datos orientada a evitar que el modelo aprenda sesgos posicionales respecto a la opcion correcta. No se especifica el numero total de tokens de entrenamiento, la composicion exacta por fuente ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple sobre imagenes, graficos, diagramas cientificos y texto en imagen.
- Razonamiento visual sobre documentos y figuras (ChartQA, AI2D, TextVQA) y sobre escenas y conteo de objetos (GQA, TallyQA).
- Razonamiento espacial y eleccion de regiones delimitadas por caja (OpenImages box choice, SpatialSense).
- QA textual puro, gracias a los 13 conjuntos de QA de texto incluidos en el pool de entrenamiento.
- Entrada multimodal imagen-texto con salida de texto, segun el pipeline `image-text-to-text`.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos de vision-lenguaje: el modelo sirve como punto de control intermedio para medir el efecto de la etapa 1 antes del ajuste de etapa 2, comparando respuestas sobre los mismos conjuntos de opcion multiple.
- Investigacion sobre sesgo posicional en opcion multiple: el entrenamiento con orden de opciones original y desplazado permite estudiar si el modelo aprende a ignorar la posicion de la respuesta correcta.
- Analisis de graficos y tablas en entornos de documentacion tecnica: con datos tipo ChartQA, puede responder preguntas sobre tendencias y valores en figuras, util para asistentes de informes.
- Comprension de diagramas cientificos y material educativo: con AI2D y SAT, encaja en tutoria automatizada que responde preguntas de test sobre figuras de libros de texto.
- Lectura de texto en imagen (TextVQA): extraccion y razonamiento sobre rotulos, senalizacion y capturas, aplicable a digitalizacion de formularios o revision de documentos escaneados.
- Razonamiento espacial y localizacion: con SpatialSense y OpenImages box choice, puede apoyar tareas de descripcion de relaciones entre objetos o seleccion de regiones en imagenes.
- Base para destilacion o ajuste posterior: al ser el modelo de arranque de la etapa 2, es el punto de partida para experimentos de fine-tuning multimodal propios, siempre que la licencia se resuelva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto corto y bastante mas para contextos largos.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors bf16. En 8 bits los pesos bajarrian a unos 10 GB y en 4 bits a unos 5-6 GB, pero son estimaciones no verificadas con este modelo.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para produccion en bf16; una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado y contexto limitado.
- GPU de consumo: posible en RTX 4090 y en tarjetas de 24 GB; en 16 GB o menos seria necesario cuantizar, con el coste de calidad asociado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` es la via documentada; vLLM, TGI, llama.cpp u Ollama no se mencionan para este modelo y su compatibilidad no esta verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SuperGlance-9B-Stage1 | 9,65 B | no disponible | `superglance-pending` | Hugging Face, safetensors bf16 |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Apache-2.0 | Hugging Face |
| SuperGlance-9B-Stage2 | no disponible | no disponible | no disponible | Referenciado en la model card, sin datos publicados |

La comparacion con alternativas de la misma categoria (por ejemplo, otros modelos image-text-to-text de 7-10 B) no puede completarse con la informacion disponible, ya que no se aportan resultados de rendimiento ni especificaciones de contexto del modelo base.

## Limitaciones y advertencias

- Licencia pendiente: la licencia `superglance-pending` no autoriza explicitamente ningun uso, incluido el comercial, hasta que el autor publique los terminos definitivos. El modelo base es Apache-2.0, pero los pesos fusionados con la LoRA quedan sujetos a la decision del autor.
- Los terminos de los datos de entrenamiento se listan por fuente en SuperGlance-QA; algunas fuentes pueden imponer restricciones adicionales que afecten a la redistribucion o al uso comercial.
- Es un modelo de etapa 1, no el modelo final: la model card lo describe como punto de partida de la etapa 2, por lo que su rendimiento no representa el del sistema completo.
- Riesgo de alucinacion en preguntas visuales y de opcion multiple, especialmente fuera de las distribuciones de los conjuntos de entrenamiento (SAT, GQA, ChartQA, AI2D, TextVQA, etc.).
- Posible sobreajuste al formato de opcion multiple: el entrenamiento se centra en preguntas con opciones, lo que puede degradar el rendimiento en generacion abierta.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del ingles de los conjuntos de entrenamiento.
- Longitud de contexto no disponible; no se puede planificar el uso con documentos o imagenes multiples de forma fiable.
- Sin datos de benchmarks publicados en la informacion disponible, no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pei2333/SuperGlance-9B-Stage1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.19138
- PDF del paper: https://guobapei.github.io/SuperGlance/SuperGlance.pdf
- Pagina del proyecto: https://guobapei.github.io/SuperGlance/
- Codigo: https://github.com/GuobaPei/SuperGlance
