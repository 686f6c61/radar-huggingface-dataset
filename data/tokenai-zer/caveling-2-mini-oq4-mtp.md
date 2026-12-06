# TokenAI-zer/caveling-2-mini-oQ4-mtp

## Resumen

caveling-2-mini-oQ4-mtp es una cuantización no oficial en formato oMLX oQ4 del modelo Caveling-2-Mini, un fine-tune de razonamiento conciso desarrollado por caveman-so sobre Inkling 2 Mini de Thinking Machines. El paquete lo publica TokenAI-zer y está pensado específicamente para Apple Silicon, ya que utiliza la librería MLX en lugar de GGUF o PyTorch. Incluye el codificador visual y el borrador DSpark (mtp.safetensors) que oMLX Lightning MTP emplea para decodificación especulativa.

El modelo base es un MoE multimodal con 26,4 mil millones de parámetros totales y 3,4 mil millones activos, capaz de procesar texto e imágenes con una ventana de contexto de hasta 1.048.576 tokens. La arquitectura Inkling2LoopForConditionalGeneration consta de 24 capas, con las capas 6 a 17 ejecutándose tres veces por token (looping), tamaño oculto de 2304 y 128 expertos enrutados con top-8.

La relevancia de esta variante radica en que comprime el checkpoint original (que ya trae expertos NVFP4 en las capas 0-19 y MXFP8 en las 20-23) a 4,915 bits efectivos por peso, ocupando 15,71 GiB en disco, manteniendo intactos los expertos NVFP4 y preservando el borrador de decodificación especulativa. Requiere oMLX 0.8.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (MoE con capas en bucle) |
| Parametros totales | 26.388.646.400 (26,39B) |
| Parametros activos | 3,4B |
| Longitud de contexto | 1.048.576 tokens en config (el contexto usable depende de la memoria disponible) |
| Tipos de cuantizacion | oQ4: expertos de capas 20-23 en affine 4-bit (grupo 64), expertos de capas 0-19 en NVFP4 sin cambios, atención/embedding/cabeza de vocabulario en affine 8-bit (grupo 64); 4,915 bits efectivos por peso |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards de pesos + mtp.safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer MoE multimodal con 24 capas y una innovación estructural clave: las capas 6 a 17 se ejecutan tres veces por token (looping), lo que incrementa la profundidad efectiva de cómputo sin aumentar el número de parámetros. Dispone de 128 expertos enrutados con activación top-8, tamaño oculto de 2304 y soporte de entrada texto-imagen. Los expertos enrutados ya vienen cuantizados en origen (NVFP4 en capas 0-19, MXFP8 en capas 20-23); el fine-tune de caveman-so entrenó únicamente los 168 tensores BF16 de proyección de atención, que MLX fusiona en 56 matrices almacenadas aquí como affine 8-bit con grupo 64.

La cuantización oQ nunca re-codifica los expertos NVFP4, por lo que no añade error a esos pesos. El codificador visual y el borrador DSpark se mantienen en BF16, y los controladores de router y de bucle en FP32. El borrador DSpark (MTP) consta de 3 capas y 54 tensores en BF16, copiado byte a byte del origen, y habilita decodificación especulativa con profundidad adaptativa. El fine-tune de caveman-so busca reducir la auto-verificación repetitiva y los callejones sin salida del razonamiento, orientándose a eficiencia de razonamiento. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`reasoning_effort: low`).
- Procesamiento de imágenes (pipeline image-text-to-text) gracias al codificador visual incluido.
- Razonamiento multi-paso y agentes, con arquitectura de bucle que reutiliza capas internas.
- Decodificación especulativa mediante el borrador DSpark (MTP) con profundidad adaptativa.
- Generación de código (validado en pruebas de humo con prompts de programación).
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no confirmado en la información disponible.

## Casos de uso

- Asistente de razonamiento en local sobre Apple Silicon: el modelo cabe en 15,71 GiB y se ejecuta con oMLX 0.8.4 en equipos como un M5 Max de 128 GB, permitiendo un asistente privado sin conexión.
- Generación de código asistida en el escritorio: con decodificación especulativa alcanza 119,3 tok/s en pruebas cortas, adecuado para autocompletado y refactorización interactiva en un IDE.
- Análisis de documentos e imágenes: al aceptar entrada texto-imagen, sirve para extraer información de capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Procesamiento de contexto largo en local: la ventana de 1.048.576 tokens permite resumir o consultar corpus extensos, siempre que la memoria unificada del equipo lo permita.
- Prototipado de agentes con razonamiento eficiente: el fine-tune reduce la auto-verificación repetitiva, lo que abarata bucles agénticos de varios pasos en máquinas de sobremesa.
- Investigación sobre cuantización y decodificación especulativa: al incluir el borrador DSpark y distintos formatos por capa, es útil para estudiar el impacto de oQ4 frente a oQ8 en velocidad y calidad.
- Evaluación de modelos MoE con capas en bucle: permite experimentar con arquitecturas looping en hardware de consumo sin depender de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una prueba de humo de velocidad de decodificación:

| Metrica | oQ4-mtp | oQ8-mtp |
|---|---|---|
| Velocidad de decodificacion (tok/s) | 119,3 | 110,2 |
| Tamano del directorio | 15,71 GiB (16,87 GB) | 17,49 GiB (18,78 GB) |
| Bits efectivos por peso (LM + vision) | 4,915 | 5,494 |

La prueba se realizó en un Apple M5 Max (128 GB) con oMLX 0.8.4, Lightning MTP activado, un prompt de código de 49 tokens y entre 757 y 1.222 tokens generados con `reasoning_effort: low`, con un 80-93% de tokens borrador aceptados. Son ejecuciones de contexto corto, no un benchmark: la velocidad cae a medida que crece el contexto.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 16,87 GB de directorio más overhead de inferencia; en la práctica se recomienda 32 GB o más de memoria unificada para contexto moderado, y 64-128 GB para aprovechar contextos largos.
- GPU recomendadas: Apple Silicon de gama alta (M-series Max/Ultra). El modelo es MLX, por lo que no está orientado a GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (probado en M5 Max de 128 GB).
- Opciones de despliegue: oMLX 0.8.1 o superior (construido con 0.8.4). Para llama.cpp, LM Studio u Ollama debe usarse la variante GGUF oficial de caveman-so.
- Latencia y throughput: 119,3 tok/s en decodificación de contexto corto con MTP activado en M5 Max; el rendimiento disminuye con el contexto y varía según la tasa de aceptación del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| caveling-2-mini-oQ4-mtp (este) | 26,39B (3,4B activos) | 1.048.576 | MLX safetensors | apache-2.0 | Cuantizacion oQ4, incluye borrador DSpark |
| caveling-2-mini-oQ8-mtp | 26,39B (3,4B activos) | 1.048.576 | MLX safetensors | apache-2.0 | Mayor fidelidad al origen, 110,2 tok/s |
| caveling-2-mini (origen) | 26,39B (3,4B activos) | 1.048.576 | safetensors (NVFP4/MXFP8/BF16) | apache-2.0 | Checkpoint fuente, atención en BF16 |
| caveling-2-mini-GGUF | 26,39B (3,4B activos) | 1.048.576 | GGUF | apache-2.0 | Para llama.cpp, LM Studio y Ollama, atención BF16 |
| Inkling-2-Mini-oQ4e-mtp | 26,4B (3,4B activos) | 1.048.576 | MLX safetensors | apache-2.0 | Modelo original sin el fine-tune de caveman-so |

## Limitaciones y advertencias

- La cuantización es con pérdida: no hay resultados de benchmarks posteriores a la cuantización publicados.
- Las proyecciones de atención afinadas por caveman-so se almacenan aquí en affine 8-bit, mientras que el GGUF oficial las mantiene en BF16; el redondeo es pequeño pero no sin pérdida.
- Solo soporta inglés según la model card.
- El contexto usable real depende de la memoria disponible, no de los 1.048.576 tokens teóricos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Requiere oMLX 0.8.1 o superior; no es compatible con llama.cpp, Ollama o LM Studio (para esos entornos existe la variante GGUF).
- Es una cuantización no oficial: el autor no está afiliado a Thinking Machines ni a caveman-so.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la atribución y las condiciones del modelo base.
- Las cifras de velocidad proceden de una única prueba de humo de contexto corto y no deben tomarse como rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ4-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/caveling-2-mini-oQ8-mtp
- Modelo base (checkpoint fuente): https://huggingface.co/caveman-so/caveling-2-mini
- GGUF oficial: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Inkling 2 Mini original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling 2 Mini en oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
