# pettine/old-manchu-ocr-r4

## Resumen

Old Manchu OCR r4 es un adaptador LoRA sobre el modelo multimodal Qwen3.5-9B, desarrollado por el usuario pettine, que transcribe páginas completas de manuscritos en manchú antiguo del siglo XVII (los *Manwen yuandang* o Archivos Manchus Antiguos, en el facsímil de Taipéi de 1969) a transliteración latina Möllendorff. El modelo resuelve un problema muy concreto de la paleografía manchú: la lectura de grafías cursivas pre-estandarizadas, con correcciones entintadas, inserciones interlineales y pegados, que la ortografía manchú moderna no representa.

El adaptador se aplica tanto a las capas lineales del modelo de lenguaje como a los bloques de visión del Qwen3.5-9B base, y se entrenó en cuatro rondas sucesivas sobre datos sintéticos, imágenes de palabras reales y finalmente 2.771 páginas de borrador genuinas con etiquetas derivadas de la recensión Qianlong. Su relevancia actual es doble: por un lado, demuestra que un LoRA de rango 16 puede especializar un modelo multimodal de 9.000 millones de parámetros en una tarea paleográfica de nicho con un error de carácter del 8,4 % en validación; por otro, publica el pipeline completo (recorte, limpieza, entrenamiento, conversión a GGUF) para que otros proyectos documentales puedan replicar el enfoque.

El checkpoint r4 es el que se usó para transcribir el libro publicado del proyecto 《满文原档》转写与白话直译 (v0.1). Existe una quinta ronda con mejor resultado (8,07 % en bf16) que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B multimodal (image-text-to-text) |
| Parametros totales | 9.000 millones (modelo base); adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3.5-9B base) |
| Tipos de cuantizacion | bf16 (entrenamiento e inferencia en transformers); GGUF Q8 (usado en LM Studio); otras cuantizaciones GGUF no verificadas |
| Idiomas soportados | mnc (manchú); salida en transliteración latina Möllendorff |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); convertible a GGUF mediante llama.cpp |

## Arquitectura y entrenamiento

El adaptador es un LoRA en bf16 con rango 16 y alpha 32, aplicado a las capas lineales tanto del modelo de lenguaje como de los bloques de visión del Qwen3.5-9B. Se entrenó con AdamW a una tasa de aprendizaje de 1e-4 en una única GPU de Colab, en cuatro rondas: (1) páginas sintéticas generadas a partir de la transliteración MANROTO de la recensión Qianlong del *Manwen laodang*, renderizadas con una fuente manchú, más unas 3.000 imágenes reales de palabras; (2) ajuste fino sobre 317 páginas reales con transcripciones humanas existentes; (3) las mismas páginas con distorsiones de imagen aleatorias; y (4) el checkpoint publicado, con 2.771 páginas genuinas de volúmenes de borrador etiquetadas a partir de la recensión Qianlong, más las 317 páginas repetidas tres veces, durante dos épocas (1.862 pasos).

Las etiquetas de las páginas de borrador se obtuvieron mediante un primer paso de OCR propio, corregido palabra por palabra contra MANROTO cuando ambas fuentes coincidían casi por completo; las palabras con divergencias sustanciales no se puntuaron. Las imágenes reales de palabras provienen de los conjuntos `mic7ch/manchu-2025-0033` (Apache-2.0), `mic7ch/cursive_v1` y `mic7ch/cursive_v2` (CC BY 4.0). El prompt de entrenamiento y de inferencia es fijo y muy específico: pide transcripción paleográfica estricta de arriba abajo y de izquierda a derecha, sin modernizar la ortografía, con marcas `[BLANK]`, `[DEL]`, `[PASTE]`, `[INSERT]` y `[UNCLEAR]`. La inferencia recomendada es decodificación voraz, sin modo thinking, con unos 1.200 tokens nuevos como máximo y `repeat_penalty: 1.1` en llama.cpp o LM Studio para evitar bucles de repetición. La generación en PyTorch es lenta para esta arquitectura salvo que se instalen los kernels rápidos de atención lineal.

## Capacidades

- Transcripción OCR de páginas completas de manuscritos en manchú antiguo del siglo XVII a transliteración latina Möllendorff.
- Reconocimiento de texto manuscrito histórico con grafías cursivas y ortografía pre-estandarizada.
- Detección y marcado inline de eliminaciones entintadas (`[DEL: …]`), correcciones pegadas (`[PASTE]`), adiciones interlineales (`[INSERT: …]`) y trazos ilegibles (`[UNCLEAR]`).
- Conservación de la ortografía original sin modernizar a manchú nuevo.
- Procesamiento de una página por inferencia (imagen en escala de grises, aproximadamente 616 × 1472 px, orientación vertical).
- Capacidades multimodales heredadas del Qwen3.5-9B base (visión y texto), aunque el adaptador está especializado exclusivamente en la tarea paleográfica.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico para este adaptador.

## Casos de uso

- Digitalización de los Archivos Manchus Antiguos: el modelo transcribe páginas completas del facsímil de Taipéi de 1969 a transliteración Möllendorff, lo que permite construir corpus consultables del *Jiu Manzhou dang* sin transcripción manual página a página.
- Edición académica asistida: el proyecto lo usó para generar el borrador de transcripción del libro 《满文原档》转写与白话直译 (v0.1); el investigador revisa y corrige la salida en lugar de teclear desde cero, con un ahorro de tiempo proporcional al 8,4 % de error de carácter en validación.
- Reconciliación con la recensión Qianlong: la salida del modelo se puede comparar con la recensión Qianlong mediante el flujo de dos pasadas del proyecto, que reduce el error de validación del 8,4 % al 7,9 % y permite identificar divergencias textuales entre el borrador y la copia posterior.
- Investigación lingüística sobre ortografía manchú antigua: al conservar las grafías originales y marcar eliminaciones e inserciones, el modelo sirve para estudiar variación ortográfica y prácticas de corrección en manuscritos del siglo XVII.
- Creación de conjuntos de datos de entrenamiento: las transcripciones generadas sobre las 230 páginas de borrador reservadas (sin verdad de referencia) pueden servir como etiquetas iniciales para futuras rondas de entrenamiento o para otros proyectos de OCR histórico.
- Despliegue en estación de trabajo local: la conversión a GGUF Q8 permite ejecutar el modelo en LM Studio o llama.cpp sobre hardware de consumo, lo que facilita la digitalización en instituciones sin clústeres de GPU.
- Docencia de paleografía manchú: la salida con marcas `[DEL]`, `[INSERT]` y `[UNCLEAR]` permite a estudiantes comparar su propia lectura con la del modelo y discutir las decisiones de transcripción.

## Benchmarks y rendimiento

| Conjunto de prueba | Metrica | Resultado |
|---|---|---|
| Validacion, 70 paginas (volumenes 荒字 / 昃字, copias mas limpias) | Tasa de error de caracter (CER), GGUF Q8 en LM Studio | 8,4 % |
| Validacion, 70 paginas, bf16 en transformers | CER | 8,7 % |
| Validacion tras reconciliacion en dos pasadas con la recension Qianlong | CER | 7,9 % |
| 230 paginas de borrador reservadas (sin verdad de referencia) | Similitud con la recension Qianlong | 73,5 % (ronda anterior: 61,4 %) |
| 230 paginas de borrador reservadas | Paginas atascadas en repeticion | 8 / 230 (ronda anterior: 23) |
| Validacion, eliminaciones entintadas | Aciertos | 166 / 222 |
| Validacion, inserciones interlineales | Aciertos | 9 / 33 |

El autor advierte que la tasa de error real en los volúmenes de borrador es superior a la de validación, porque las páginas de validación son más limpias que la media del archivo y las decisiones de entrenamiento se ajustaron observando ese conjunto. Una quinta ronda alcanzó el 8,07 % en bf16 pero no se ha publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,2 GB y se suma al Qwen3.5-9B base. En bf16, el modelo base de 9.000 millones de parámetros requiere del orden de 18 GB de VRAM solo para pesos, más memoria para activaciones y la imagen de entrada.
- GPU recomendadas: el entrenamiento se hizo en una única GPU de Colab (modelo no especificado). Para inferencia en bf16 se necesita una GPU con al menos 24 GB (RTX 4090, A100 40 GB, H100); para cuantización Q8 GGUF, una GPU de consumo con 12-16 GB puede ser suficiente.
- Cabe en GPU de consumo: sí, mediante GGUF Q8 en LM Studio o llama.cpp, que es precisamente el flujo que usó el autor para la validación.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), llama.cpp y LM Studio tras fusionar el adaptador y convertir a GGUF (scripts `02_train/merge_lora.py` y `02_train/to_lmstudio.sh`). Al convertir el modelo fusionado hay que añadir `--no-mtp` a la conversión del modelo de texto.
- Latencia y throughput: no disponibles. El autor indica que la generación en PyTorch es lenta para esta arquitectura salvo que se instalen los kernels rápidos de atención lineal, y que por eso el proyecto usó GGUF en LM Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pettine/old-manchu-ocr-r4 | 9.000 M (base) + LoRA r=16 | no disponible | OCR de manchú antiguo manuscrito | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9.000 M | no disponible | multimodal general (visión y texto) | no disponible en la informacion proporcionada | Hugging Face |
| Modelos OCR historicos genericos (p. ej. basados en TrOCR) | variable | variable | OCR de texto impreso o manuscrito moderno | variable | variable |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación se limita a parámetros, licencia y especialización. El adaptador no tiene competidores públicos documentados para OCR de manchú antiguo en el momento de redactar esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre este archivo, tal como se fotografió en el facsímil de Taipéi de 1969; otras fuentes manchúes, libros impresos y escaneos modernos no se han probado.
- No fue revisado por un especialista en manchú: la salida debe tratarse como borrador para verificar, no como edición.
- Las palabras ausentes de la recensión Qianlong nunca se corrigieron durante el entrenamiento, por lo que las palabras raras y los nombres propios son menos fiables; esto incluye el volumen 滿附三, que la recensión no cubre.
- Las eliminaciones entintadas y las inserciones interlineales se infrarreportan: solo se acertaron 166 de 222 eliminaciones y 9 de 33 inserciones en validación.
- Riesgo de bucles de repetición en la generación; el autor recomienda `repeat_penalty: 1.1` en llama.cpp y LM Studio y un máximo de unos 1.200 tokens nuevos.
- El prompt debe usarse literalmente como se especifica; desviarse de él puede degradar la calidad de la transcripción.
- Los datos de entrenamiento incluyen etiquetas derivadas de un libro de 1970-71 todavía bajo copyright (广禄、李学智《清太祖朝老满文原档》), cuyo texto no se distribuye pero del que el modelo aprendió; conviene revisar las implicaciones para uso comercial.
- La licencia del adaptador es Apache-2.0, pero el uso comercial debe considerar también la licencia del modelo base Qwen3.5-9B, no disponible en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso independiente fuera del proyecto del autor.

## Enlaces

- Hugging Face: https://huggingface.co/pettine/old-manchu-ocr-r4
- Repositorio del proyecto (libro, scripts y pipeline): https://github.com/pettinesssss/manwen-yuandang
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de imagenes de palabras: https://huggingface.co/datasets/mic7ch/manchu-2025-0033
- Dataset de escritura cursiva v1: https://huggingface.co/datasets/mic7ch/cursive_v1
- Dataset de escritura cursiva v2: https://huggingface.co/datasets/mic7ch/cursive_v2
