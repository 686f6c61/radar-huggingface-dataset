# sorryhyun/paddleocr-vl-1.8-manga-ft

## Resumen

PaddleOCR-VL-1.8 manga crop reader es un ajuste fino del modelo PaddleOCR-VL-1.8 de PaddlePaddle, desarrollado por el usuario sorryhyun, especializado en la lectura de texto en viñetas de manga. El modelo resuelve el problema de leer recortes (crops) de imágenes de manga que contienen diálogo y efectos de sonido dispuestos de forma vertical u horizontal, en japonés (con furigana o ruby), coreano y chino, devolviendo un bloque multilínea con las lecturas correspondientes. Es relevante porque permite procesar recortes cuatro veces más pequeños que el modelo base, lo que se traduce en aproximadamente el doble de recortes por segundo, y porque incorpora un vocabulario ampliado de 742 tokens que reduce el coste de tokenización de caracteres asiáticos frecuentes.

El modelo se distribuye ya fusionado (merged), de modo que `transformers` lo carga directamente sin necesidad de descargar el modelo base ni aplicar adaptadores PEFT. La versión v1.1, publicada el 12 de diciembre de 2026, elimina el 20 % de las unidades de cada capa MLP, reduciendo el total de parámetros de 959 M a 818 M (torre de visión de 4.304 a 3.443 y decodificador de 3.072 a 2.458). Está pensado para integrarse en pipelines de traducción y digitalización de manga junto con un detector de texto, ya que el modelo lee recortes, no páginas completas.

La licencia Apache 2.0 y su tamaño contenido (5,3 GB de repositorio) lo hacen adecuado para despliegues en producción, aunque su ámbito de aplicación es deliberadamente estrecho: lectura de texto en recortes de manga, no OCR general ni comprensión de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión NaViT + proyector + decodificador ERNIE de 18 capas) |
| Parametros totales | 818 M (v1.1); 959 M (v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Japones, coreano, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo fusionado, sin PEFT) |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL-1.8 y se ajusta sobre su tarea `OCR:`. La arquitectura combina una torre de visión NaViT con un proyector y un decodificador ERNIE de 18 capas completamente ajustado. El ajuste fino incluyó una LoRA sobre la torre de visión y el proyector (r 64, α 128) y el entrenamiento completo del decodificador. El vocabulario se amplió en 741 tokens propios (742 en v1.1) cuyas filas de embedding y `lm_head` se alojan en las filas libres del modelo base, manteniendo las tablas en 103.424 filas. Entre los tokens añadidos figuran las etiquetas de ruby, símbolos como `♡` y `💢`, y 737 caracteres que el tokenizador base descompone en tokens de bytes UTF-8 (431 de hangul, 267 kanji, 34 kana y 5 otros).

La innovación principal es la reducción del suelo de píxeles del procesador (`min_pixels`, `size.shortest_edge`) a 28.224 px, un cuarto del valor del modelo base (112.896 px), que es el suelo con el que se entrenó. La mayoría de los recortes quedan por debajo y se reescalan a ese mínimo, lo que fija el coste de la torre en 192 tokens por recorte en las imágenes de test de Manga109, frente a los 634 del modelo base. La versión v1.1 añade además la poda del 20 % de las unidades MLP de cada capa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Lectura de diálogo principal en recortes de manga con el prompt `OCR:`, una línea por columna impresa (de derecha a izquierda) o por fila.
- Lectura de texto secundario (diálogo menor, efectos de sonido, anotaciones al margen) con el prompt `OCR2:`, un elemento por línea en orden de lectura; devuelve `""` cuando no hay texto.
- Escritura de furigana dentro de la lectura principal: cada lectura se coloca tras la secuencia de kanji a la que pertenece, entre etiquetas rt.
- Lectura de texto dispuesto vertical u horizontalmente.
- Soporte de japonés, coreano y chino, con vocabulario ampliado para hangul, kanji y kana frecuentes.
- Manejo de símbolos propios del manga: corazones, marcas de enfado, dakuten combinado y otros signos.
- Tokenización eficiente: por ejemplo, `ふざけるな！` pasa de 9 a 5 tokens, `괜찮겠지?` de 11 a 5 y `ㅋㅋㅋ` de 9 a 3.
- Salida multilínea con separador `\n` entre líneas.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalización y traducción de manga: el modelo lee cada recorte de diálogo y devuelve el texto con furigana, que puede alimentar un pipeline de traducción automática o de subtitulado preservando la lectura original de los kanji.
- Traducción de doujinshi y obras amateur: al soportar japonés, coreano y chino y manejar onomatopeyas y símbolos del manga, permite procesar obras con tipografía irregular y efectos de sonido dibujados a mano.
- Extracción de texto para bases de datos de manga: combinado con un detector de texto que produzca recortes, permite generar transcripciones alineadas por viñeta para archivos, índices de búsqueda o estudios académicos.
- Localización profesional: el formato de salida con etiquetas rt separa la lectura de los kanji, lo que facilita revisar y editar el furigana antes de componer el texto traducido en la página.
- Procesamiento por lotes de bajo coste: con 192 tokens de visión por recorte y 818 M de parámetros, es viable ejecutar lotes de 64 recortes en una sola GPU para digitalizar volúmenes completos con throughput alto.
- Análisis de onomatopeyas y expresiones: el prompt `OCR2:` aísla los efectos de sonido y el texto secundario, útil para estudios de estilo gráfico o para generar glosarios de onomatopeyas.
- Integración en herramientas de lectura asistida: un lector de manga puede enviar recortes al modelo bajo demanda para ofrecer traducción o lectura de furigana al vuelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta comparaciones internas de eficiencia: 192 tokens de visión por recorte frente a 634 del modelo base en las imágenes de test de Manga109, aproximadamente el doble de recortes por segundo y una reducción de parámetros de 959 M a 818 M entre v1 y v1.1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 818 M de parámetros en bfloat16, los pesos ocupan aproximadamente 1,6 GB, a lo que hay que sumar activaciones y caché según el tamaño de lote.
- El ejemplo de la model card usa `dtype=torch.bfloat16`, `attn_implementation="sdpa"` y ejecución en CUDA con lotes de 64 recortes.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe holgadamente en GPU de consumo como RTX 4090, RTX 3090 o superiores, y en GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (818 M de parámetros); no se detalla el mínimo de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma aproximadamente el doble de recortes por segundo que la versión anterior (v8 del modelo 1.6), sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| sorryhyun/paddleocr-vl-1.8-manga-ft (v1.1) | 818 M | No disponible | Ja, Ko, Zh | Apache 2.0 | Especializado en recortes de manga, salida con ruby, 192 tokens de visión por recorte |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | 959 M | No disponible | No disponible | No disponible | Modelo base; lee recortes 4× mayores (634 tokens de visión por recorte) |
| sorryhyun/paddleocr-vl-1.6-manga-lora (v8) | No disponible | No disponible | Ja, Ko, Zh | No disponible | Predecesor con LoRA sobre la base 1.6; misma tarea con más píxeles por recorte |

## Limitaciones y advertencias

- El modelo lee recortes, no páginas completas: requiere emparejarse con un detector de texto que genere los recortes de entrada.
- Ámbito restringido a texto de manga en japonés, coreano y chino; no está pensado como OCR general ni para comprensión de documentos.
- No se documentan sesgos conocidos, pero al entrenarse sobre manga puede reflejar los estereotipos y convenciones gráficas de ese corpus.
- Riesgo de alucinación en recortes con tipografía muy estilizada, texto parcialmente ocluido o efectos de sonido dibujados a mano; la model card no cuantifica la tasa de error.
- El furigana se emite solo donde está impreso; las lecturas se normalizan a kana pequeño estándar salvo cuando el diccionario no las escribiría así, en cuyo caso se respeta la impresión.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas con muchos recortes por lote.
- Licencia Apache 2.0, que permite uso comercial, pero no se detallan las condiciones de los datos de entrenamiento del modelo base.
- El repositorio tiene muy poca adopción (1 descarga y 2 likes en el momento de la consulta), por lo que la validación comunitaria es mínima.
- La poda del 20 % de las unidades MLP en v1.1 puede degradar la precisión en casos límite; la model card no publica una comparación de exactitud entre v1 y v1.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Modelo base PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Predecesor (LoRA sobre 1.6): https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
