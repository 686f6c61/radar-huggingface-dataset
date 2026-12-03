# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG MLX 5-bit es una cuantizacion en 5 bits del modelo baidu/Unlimited-SVG, publicada por Xylolabs para su ejecucion sobre MLX, el framework de computacion en silicio de Apple. El modelo resuelve una tarea muy concreta: recibe una imagen como entrada (diagramas, graficos, capturas, fotografias) y genera como salida un SVG editable, es decir, codigo vectorial en lugar de una imagen rasterizada. La arquitectura es un transformer de tipo mixture-of-experts (MoE) con un codificador de vision, y cuenta con 3.336.106.240 parametros totales segun los safetensors del repositorio.

La relevancia de esta ficha es doble. Por un lado, el modelo base de Baidu esta pensado para convertir imagenes en graficos vectoriales de calidad, una tarea con aplicaciones directas en diseno, CAD, documentacion tecnica y edicion de graficos. Por otro, esta version demuestra que es posible comprimir el modelo de 6,68 GB (BF16) a 3,02 GB (5 bits) manteniendo una calidad practicamente identica: una divergencia KL de 0,0106 y un 95,2% de coincidencia top-1 con la salida BF16, con 8 de 8 SVGs validos en el conjunto de evaluacion.

El modelo esta pensado para ejecutarse en equipos con Apple Silicon mediante mlx-vlm, no en GPUs NVIDIA. La licencia es MIT, heredada del modelo base, lo que facilita su uso comercial. La fecha de publicacion indicada en el repositorio es el 1 de diciembre de 2026, y el modelo acumula 44 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de vision (image-text-to-text) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (decodificacion de hasta 30.000 tokens en el script de ejemplo) |
| Tipos de cuantizacion | 5-bit affine grupo 64 en expertos enrutados; 8-bit affine grupo 64 en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador de vision, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un transformer de tipo mixture-of-experts con un codificador de vision acoplado mediante un proyector, disenado especificamente para la tarea image-to-SVG. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan publicados en la model card consultada. La etiqueta `deepseekocr` sugiere que el componente de vision y OCR deriva de la familia DeepSeek-OCR, aunque no se confirma en la documentacion.

La innovacion principal de esta publicacion de Xylolabs es la estrategia de cuantizacion selectiva. En lugar de aplicar un unico nivel de precision a todo el modelo, se usan 5 bits solo en los expertos enrutados (la mayor parte de los parametros), 8 bits en las capas mas sensibles (atencion, expertos compartidos, embeddings y cabeza de salida) y bfloat16 en el codificador de vision, el proyector, el router y las normas. Este reparto preserva la calidad de las partes criticas y comprime agresivamente las que toleran mas error, lo que explica que la version de 5 bits quede casi a la par del BF16.

El pipeline de inferencia del script incluido normaliza la imagen de entrada: aplana la transparencia sobre blanco, aplica la orientacion EXIF, redimensiona con bicubica y rellena hasta una vista unica de 2048x2048 sobre gris (127, 127, 127), sin tiles. El prompt es `<image> SVG:` y la decodificacion es greedy hasta 30.000 tokens. El codificador de vision y el proyector se ejecutan en float32.

## Capacidades

- Generacion de codigo SVG a partir de imagenes: convierte diagramas, graficos, esquemas, capturas de pantalla y fotografias en graficos vectoriales editables.
- Comprension de imagen (image-text-to-text): el modelo procesa la imagen en contexto y produce la representacion vectorial correspondiente.
- Generacion de codigo estructurado: la salida es XML/SVG valido, lo que permite su inspeccion y edicion programatica.
- Ajuste de temperatura por tipo de contenido: Baidu recomienda temperatura 0 a 0,3 para diagramas, graficos y CAD, y 0,5 a 0,8 para fotografias.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la tarea es principalmente visual y el SVG generado usa etiquetas estandar.
- No se documenta modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Vectorizacion de diagramas tecnicos: a partir de un esquema o diagrama de bloques en imagen, el modelo genera un SVG editable que se puede abrir en Inkscape o Illustrator y modificar sin perder calidad. Es adecuado porque la decodificacion greedy con temperatura baja (0 a 0,3) produce salidas deterministas y estructuradas.
- Conversion de graficos y charts a SVG: capturas de graficos de barras, lineas o tartas se transforman en vectores que se pueden reescalar y recolorear en publicaciones o informes, evitando el pixelado de las imagenes raster.
- Digitalizacion de planos y CAD: bocetos o planos escaneados se convierten en SVG que sirven como base para herramientas de diseno asistido, aprovechando la recomendacion de temperatura baja para contenido tecnico.
- Generacion de iconos y logotipos a partir de bocetos: un dibujo o captura se transforma en SVG limpio que se integra directamente en interfaces web o aplicaciones moviles, con la ventaja de que el resultado es codigo versionable.
- Edicion y rediseno de material grafico existente: dado un SVG rasterizado o una captura de un grafico, el modelo regenera una version vectorial que se puede retocar, util en flujos de trabajo de diseno grafico.
- Procesamiento local en Apple Silicon: al ejecutarse con mlx-vlm sobre MLX, el modelo permite vectorizar imagenes en un Mac sin enviar datos a la nube, lo que es relevante para material confidencial (planos, documentacion interna, disenos no publicados).
- Automatizacion de pipelines de documentacion: integrado en un script, puede convertir lotes de imagenes de manuales tecnicos en SVG para documentacion web, gracias a su tamano reducido (3,02 GB) y a la licencia MIT.

## Benchmarks y rendimiento

La model card incluye una evaluacion de fidelidad de la cuantizacion frente a la version MLX BF16, medida sobre los SVGs de ocho imagenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la fotografia se corta en sus primeros 4.000 tokens). Se reporta la divergencia KL media, la coincidencia top-1 y el numero de SVGs validos (que cierran y parsean como XML) en salidas greedy.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| MLX BF16 | 6,68 GB | no reportado | no reportado | 7/8 |
| MLX 8-bit | 3,93 GB | 0,0053 | 96,3% | 8/8 |
| MLX 5-bit | 3,02 GB | 0,0106 | 95,2% | 8/8 |
| MLX 4-bit | 2,72 GB | 0,0302 | 92,8% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores miden unicamente la fidelidad de la cuantizacion respecto al modelo BF16, no la calidad absoluta del modelo frente a otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de los pesos es de 3,02 GB en 5 bits, por lo que se necesita memoria unificada suficiente para pesos, activaciones y el codificador de vision en float32.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que requiere Apple Silicon (serie M1, M2, M3, M4 o posteriores). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente; el repositorio de 3,0 GB sugiere que un Mac con 8 GB o mas de memoria unificada podria ejecutarlo, aunque no se especifica el minimo oficial.
- Opciones de despliegue: mlx-vlm 0.8.1 junto con el script `unlimited_svg_mlx.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion greedy de hasta 30.000 tokens por imagen sugiere tiempos de generacion considerables en funcion del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-5bit | 3.336.106.240 | no disponible | safetensors MLX | MIT | Hugging Face |
| Xylolabs/Unlimited-SVG-MLX-8bit | no disponible | no disponible | safetensors MLX | MIT | Hugging Face |
| Xylolabs/Unlimited-SVG-MLX-4bit | no disponible | no disponible | safetensors MLX | MIT | Hugging Face |
| baidu/Unlimited-SVG (base) | 3.336.106.240 (misma familia) | no disponible | safetensors | MIT | Hugging Face |

Las alternativas mas directas son las otras cuantizaciones de la misma familia publicadas por Xylolabs (BF16, 8-bit y 4-bit), que comparten arquitectura y licencia y solo difieren en tamano y fidelidad. No se dispone de informacion sobre modelos comparables de otros autores para la tarea image-to-SVG en la documentacion consultada.

## Limitaciones y advertencias

- La evaluacion de calidad se limita a ocho imagenes y mide fidelidad frente al BF16, no calidad absoluta; no hay benchmarks estandar publicados.
- La version BF16 produce 7 de 8 SVGs validos en el conjunto de evaluacion, frente a 8 de 8 de las versiones cuantizadas; el resultado depende mucho de la imagen de entrada.
- Riesgo de alucinacion visual: el modelo puede inventar elementos, textos o formas que no estan en la imagen original, especialmente en fotografias con temperatura alta.
- La decodificacion puede alcanzar 30.000 tokens por imagen, lo que implica coste computacional y tiempos de espera elevados en hardware modesto.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en entornos CUDA sin conversion adicional.
- No se documentan los idiomas soportados; el texto dentro de los SVG generados puede presentar errores en idiomas distintos del ingles.
- La licencia MIT permite uso comercial, pero el aviso del repositorio indica que el archivo LICENSE es el del modelo base y que los cambios se listan en NOTICE; conviene revisar ambos antes de un despliegue en produccion.
- El modelo base se publico en 2026 y la cuantizacion tiene muy pocas descargas (44) y ningun like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Version MLX BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
