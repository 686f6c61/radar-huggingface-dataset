# skostiss/siglip2-onnx

## Resumen

SigLIP 2 (base, patch 16, 224) en formato ONNX es una exportación del modelo original de Google `google/siglip2-base-patch16-224`, preparada por el usuario skostiss para su uso con transformers.js en el navegador y en entornos de inferencia en dispositivo. SigLIP 2 es la segunda generación de la familia SigLIP (Sigmoid Loss for Language-Image Pre-training), un modelo de visión-lenguaje que sustituye la pérdida contrastiva softmax por una pérdida sigmoidea por pares, lo que permite entrenar con lotes más pequeños y mejorar la calidad de los embeddings imagen-texto. Este repositorio concreto no contiene los pesos originales en safetensors, sino dos grafos ONNX separados: un codificador visual y un codificador de texto convertido a float16.

El modelo resuelve tareas de clasificación de imágenes zero-shot y búsqueda multimodal, es decir, emparejar imágenes con descripciones textuales sin entrenamiento específico. Su relevancia práctica radica en que elimina la dependencia de PyTorch en el cliente: los dos grafos ONNX pueden ejecutarse con ONNX Runtime Web (WASM o WebGPU) dentro de un navegador, lo que habilita búsqueda de imágenes local y privada sin enviar datos a un servidor. El autor lo publica como parte de la infraestructura de KraftCut.

El tamaño del repositorio es de aproximadamente 1,0 GB, correspondiente a los dos grafos ONNX más los ficheros de configuración y tokenizador originales. La arquitectura es un transformer de dos torres (ViT para imagen, transformer de texto para el prompt), con parches de 16x16 y resolución de entrada de 224x224. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (ViT + encoder de texto), preentrenamiento SigLIP 2 con pérdida sigmoidea |
| Parametros totales | no disponible (modelo base "base", sin cifra publicada en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto generativo; el texto se rellena a 64 tokens (`padding: max_length, max_length: 64`) |
| Tipos de cuantizacion | ONNX: visión en fp32, texto en fp16 (entradas y salidas en fp32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el tokenizador original es multilingüe, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17): `onnx/vision_model.onnx` y `onnx/text_model_fp16.onnx` |
| Resolucion de imagen | 224x224, parches de 16x16 |
| Libreria de inferencia | transformers.js (`@huggingface/transformers`) |
| Salidas | `last_hidden_state` y `pooler_output` en ambos codificadores |
| Version de exportacion | PyTorch 2.6, transformers 4.51.3, onnxconverter-common |

## Arquitectura y entrenamiento

El modelo base es SigLIP 2, una evolución del SigLIP original de Google. La innovación central de la familia es la función de pérdida: en lugar del contraste InfoNCE con softmax sobre el lote completo, se usa una pérdida sigmoidea independiente por cada par imagen-texto, lo que desacopla el tamaño de lote de la calidad del entrenamiento y permite escalar con lotes más pequeños. SigLIP 2 añade sobre esa base objetivos de entrenamiento adicionales orientados a localización y a representaciones densas, aunque la model card de esta exportación no detalla la composición del dataset ni el número de tokens de entrenamiento.

La arquitectura concreta es un transformer de dos torres: un Vision Transformer que divide la imagen de 224x224 en parches de 16x16 y un encoder de texto que procesa el prompt. Ambos producen embeddings en un espacio compartido, de modo que la similitud coseno entre la representación de la imagen y la del texto sirve como puntuación de clasificación zero-shot. En esta exportación los dos codificadores se han separado en grafos ONNX independientes, lo que permite cargar solo el que se necesite y ejecutar cada uno con su propio tipo de dato. El codificador de texto se convirtió a float16 con `onnxconverter-common`, manteniendo entradas y salidas en float32 para evitar problemas de compatibilidad en el runtime.

La validación reportada por el autor es una comparación numérica contra el modelo PyTorch original: similitud coseno de 1,0 entre embeddings y un error absoluto máximo de 1,6e-5 en el codificador visual. No se documenta ningún entrenamiento adicional ni ajuste fino; es una conversión de formato pura con verificación de equivalencia.

## Capacidades

- Clasificación de imágenes zero-shot: asignar etiquetas textuales arbitrarias a una imagen sin entrenamiento previo, puntuando cada candidata por similitud embedding imagen-texto.
- Búsqueda de imágenes por texto (text-to-image retrieval): indexar embeddings visuales y recuperar las imágenes más cercanas a una consulta en lenguaje natural.
- Búsqueda inversa imagen-a-imagen: comparar el embedding visual de una consulta con un índice de embeddings precalculados.
- Filtrado y moderación de contenido visual: clasificar imágenes contra un conjunto de categorías definidas en tiempo de inferencia.
- Ejecución en navegador: los grafos ONNX son compatibles con ONNX Runtime Web vía transformers.js, sin backend Python.
- Inferencia en dispositivo: adecuado para escenarios donde los datos no pueden salir del cliente.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni agentes: es un modelo de representación, no un modelo generativo.
- No se documentan capacidades de visión densa (detección, segmentación) ni de vídeo en esta exportación.

## Casos de uso

- Búsqueda de imágenes local en el navegador: cargar el codificador visual en fp32 y el de texto en fp16 con transformers.js, indexar los embeddings de la biblioteca del usuario y resolver consultas en lenguaje natural sin enviar imágenes a ningún servidor. Es el caso para el que el autor lo publicó (KraftCut).
- Organización automática de fototecas: clasificar cada imagen contra un conjunto de etiquetas del usuario (por ejemplo, "paisaje", "retrato", "documento") y agrupar por similitud de embedding, todo en el cliente.
- Moderación de contenido en aplicaciones web: puntuar imágenes subidas por el usuario contra categorías de riesgo definidas como texto, con la ventaja de que el contenido no abandona el dispositivo.
- Etiquetado asistido en herramientas de edición: sugerir etiquetas o palabras clave para una imagen recién importada, usando el codificador visual una sola vez y comparando contra un vocabulario precalculado.
- Filtrado previo en pipelines de datos: descartar o priorizar imágenes de un corpus según su similitud con descripciones textuales antes de pasarlas a un modelo más caro, reduciendo coste de anotación.
- Prototipado rápido de aplicaciones multimodales: al ser ONNX y funcionar con transformers.js, permite validar una idea de producto en una demo web sin infraestructura de GPU ni servidor de inferencia.
- Accesibilidad: generar descripciones o etiquetas aproximadas de imágenes para lectores de pantalla comparando contra un vocabulario controlado, con latencia aceptable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificación de equivalencia numérica frente al modelo PyTorch original (similitud coseno 1,0 y error absoluto máximo de 1,6e-5 en el codificador visual), que mide fidelidad de la conversión, no calidad de la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada. El repositorio completo ocupa 1,0 GB; el codificador visual en fp32 y el de texto en fp16 son los dos componentes principales, pero la model card no publica el tamaño individual de cada grafo.
- GPU recomendadas: no especificadas por el autor. Al ser un modelo "base" con entrada de 224x224, es ligero en términos relativos y no requiere GPU de centro de datos.
- GPU de consumo: previsiblemente cabe en GPU de consumo modernas y en CPU, aunque no se aportan cifras de VRAM ni de latencia. La orientación del repositorio es la inferencia en navegador con ONNX Runtime Web (WASM o WebGPU), no el despliegue en servidor.
- Opciones de despliegue: transformers.js con `SiglipVisionModel` y `SiglipTextModel`; ONNX Runtime (Web, Node o nativo) cargando los dos grafos directamente. No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del backend (WASM frente a WebGPU) y del hardware del cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| skostiss/siglip2-onnx (esta ficha) | no disponible (base) | imagen 224x224, texto 64 tokens | Clasificación zero-shot y retrieval | Apache 2.0 | ONNX (fp32 + fp16) |
| google/siglip2-base-patch16-224 | no disponible (base) | imagen 224x224, texto 64 tokens | Clasificación zero-shot y retrieval | Apache 2.0 | safetensors (PyTorch) |
| CLIP ViT-B/32 (OpenAI) | ~151 M | imagen 224x224, texto 77 tokens | Clasificación zero-shot y retrieval | MIT (pesos) | safetensors, ONNX |
| SigLIP original (base, patch 16) | ~203 M (referencia de la familia) | imagen 224x224, texto 64 tokens | Clasificación zero-shot y retrieval | Apache 2.0 | safetensors |

La comparación relevante es contra el modelo base en PyTorch: esta exportación ofrece la misma funcionalidad con la ventaja de no requerir PyTorch en el cliente, a cambio de perder flexibilidad para ajuste fino. Frente a CLIP, SigLIP 2 emplea pérdida sigmoidea y suele reportar mejores resultados en retrieval zero-shot, aunque no se dispone de cifras en la información proporcionada. Los datos de parámetros de CLIP y de la familia SigLIP son referencias de conocimiento general y no proceden de la model card.

## Limitaciones y advertencias

- Es un modelo de representación, no generativo: no produce texto libre, no razona y no soporta tool calling ni agentes. No debe evaluarse como un LLM.
- Sesgos: al derivar del modelo base de Google, hereda los sesgos de su dataset de entrenamiento, no documentados en esta model card. La clasificación zero-shot puede reflejar estereotipos en las etiquetas elegidas por el usuario.
- Alucinación en sentido estricto no aplica, pero sí falsos positivos: la similitud embedding puede asignar puntuaciones altas a etiquetas semánticamente próximas pero incorrectas, especialmente con vocabularios ambiguos.
- Limitación de idioma: la model card no declara idiomas soportados. El tokenizador original es multilingüe, pero el rendimiento en castellano no está verificado en esta exportación.
- Límite de entrada de texto: el prompt se rellena a 64 tokens; descripciones más largas se truncan, lo que puede degradar la calidad de la clasificación.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar el aviso de licencia y declarar los cambios, como hace el propio autor en la sección 4b de la model card.
- Fidelidad de la conversión: el codificador de texto está en fp16, lo que introduce una pérdida de precisión pequeña pero no nula frente al original en fp32. El autor solo verifica numéricamente el codificador visual.
- Madurez: el repositorio tiene 29 descargas y 0 likes en el momento de la consulta; es una exportación de un particular, no un artefacto oficial de Google. Para producción conviene validar los embeddings contra el modelo base.
- Sin garantías de soporte ni mantenimiento por parte del autor más allá de la fecha de actualización registrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skostiss/siglip2-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Librería transformers.js: https://github.com/huggingface/transformers.js
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Papel de SigLIP (pérdida sigmoidea): https://arxiv.org/abs/2303.15343
- Papel de SigLIP 2: https://arxiv.org/abs/2502.14786
