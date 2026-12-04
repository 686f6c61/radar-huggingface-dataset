# TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp

## Resumen

Qwen4-35B-A3B-oQ4-mtp es una cuantización no oficial del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba), realizada por el usuario TokenAI-zer y publicada el 4 de diciembre de 2026. Se trata de una conversión al formato oMLX oQ4, pensada específicamente para ejecución en Apple Silicon mediante la librería MLX, que preserva tanto el codificador de visión como la cabeza MTP (multi-token prediction) empleada por oMLX Lightning para decodificación especulativa. El modelo base es un transformer MoE multimodal de tipo image-text-to-text con 40 capas y 256 expertos enrutados (top-8 más un experto compartido).

El checkpoint ocupa 32,80 GiB (35,22 GB) distribuidos en 7 archivos safetensors, con un presupuesto efectivo de 4,958 bits por peso en el conjunto del modelo (4,80 en el modelo de lenguaje y 5,00 en la tabla de embeddings n-gram). La arquitectura combina Gated DeltaNet y Qwen Sparse Attention en una proporción 3:1, con un tamaño oculto de 2048 y una longitud de contexto configurada de 1.048.576 tokens, aunque el contexto realmente utilizable depende de la memoria unificada disponible en el equipo.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de Apple con velocidades de decodificación de entre 176 y 192 tokens por segundo en un M5 Max, gracias a la combinación de cuantización agresiva y decodificación especulativa con la cabeza MTP. Al ser una cuantización de un modelo base con licencia Apache 2.0, hereda esa licencia, pero conviene tener en cuenta que no se han publicado resultados de benchmarks posteriores a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas (Gated DeltaNet y Qwen Sparse Attention, 3:1), hidden size 2048, 256 expertos enrutados top-8 mas un experto compartido, embeddings n-gram en la capa 2 |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | top-8 de 256 expertos mas un experto compartido (el numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens en config; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ4 (Affine 4-bit grupo 64, 4-bit grupo 32, 8-bit grupo 64, 6-bit grupo 64, 8-bit grupo 128) y vision encoder en BF16; 4,958 bits/peso efectivos en el conjunto |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (7 shards, 32,80 GiB), no GGUF ni PyTorch |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que alterna Gated DeltaNet y Qwen Sparse Attention en una proporción 3:1, con un tamaño oculto de 2048. El componente MoE cuenta con 256 expertos enrutados de los que se activan los top-8 en cada token, más un experto compartido siempre activo. Incluye además una tabla de embeddings n-gram en la capa 2 (20,48B de pesos lógicos) y un codificador de visión de 0,447B de parámetros en BF16. La cabeza MTP consta de una capa adicional de 0,859B de pesos lógicos, cuantizada a 4,75 bits/peso efectivos, que oMLX Lightning utiliza para decodificación especulativa.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización oQ4 se construyó a partir de la release BF16 (revisión 849378c) con tamaño de grupo 64 por defecto. La innovación técnica destacable de esta variante es la preservación de la cabeza MTP mediante la opción preserve-MTP de oQ, que permite decodificación especulativa con una tasa de borradores aceptados del 73 al 88 % en las pruebas realizadas. La tabla de embeddings n-gram recibe un ancho de bits propio (5,00 bits/peso, grupo 32) separado del resto del modelo, al tratarse de una tabla de búsqueda menos sensible que el decodificador.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, con codificador de visión en BF16 que permite procesar imágenes junto a texto.
- Razonamiento con modo thinking: la model card menciona reasoning_effort y tokens de razonamiento en las pruebas de velocidad, lo que indica soporte de etiquetas think y control del esfuerzo de razonamiento.
- Generación de código: las pruebas de velocidad usan un prompt de programación en Python (fusión de intervalos con type hints, docstring y tests de pytest), lo que confirma capacidad de código.
- Decodificación especulativa: la cabeza MTP preservada permite acelerar la generación mediante borradores aceptados por oMLX Lightning.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de contexto largo: hasta 1.048.576 tokens configurados, sujeto a memoria.
- No se dispone de información sobre tool calling, function calling ni soporte de agentes en la documentación proporcionada.

## Casos de uso

- Asistencia de programación en local sobre Mac: el modelo puede generar funciones con type hints, docstrings y tests, como demuestra el prompt de las pruebas de velocidad, integrándose en editores o flujos de trabajo de desarrollo en Apple Silicon sin depender de la nube.
- Análisis de imágenes y documentos con texto: al ser image-text-to-text, permite describir capturas, extraer información de diagramas o responder preguntas sobre imágenes combinadas con instrucciones textuales.
- Procesamiento de documentos largos: con hasta 1.048.576 tokens de contexto configurado, es adecuado para resumir o consultar repositorios de documentación extensos, siempre que la memoria unificada del equipo lo permita.
- Generación de código en pipelines de desarrollo: puede emplearse para tareas de refactorización o generación de tests dentro de flujos locales, aprovechando la velocidad de decodificación de 176 a 192 tok/s medida en M5 Max.
- Prototipado de asistentes conversacionales bilingües inglés-chino: el modelo soporta ambos idiomas, lo que lo hace útil para demos de atención al cliente en esos mercados.
- Investigación en eficiencia de inferencia: la variante resulta útil para estudiar el impacto de la cuantización oQ4 y la decodificación especulativa MTP en la calidad y velocidad de un MoE de 56,8B en hardware de consumo.
- Evaluación comparativa de cuantizaciones: junto con las variantes oQ6 y oQ8 del mismo autor, permite analizar el compromiso entre tamaño, velocidad y fidelidad al modelo BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que estas variantes no tienen resultados de benchmarks posteriores a la cuantización. Los únicos datos de rendimiento disponibles son las pruebas de velocidad de decodificación:

| Variante | Directorio del modelo | Bits/peso efectivos | Velocidad media de decodificación (3 ejecuciones) |
|---|---|---|---|
| oQ4-mtp | 32,80 GiB (35,22 GB) | 4,958 | 185,1 tok/s (rango 177-192) |
| oQ6-mtp | 45,38 GiB (48,72 GB) | 6,859 | 186,1 tok/s (rango 165-216) |
| oQ8-mtp | 57,80 GiB (62,06 GB) | 8,736 | 157,8 tok/s (rango 136-183) |

Las pruebas se realizaron en un Apple M5 Max (CPU de 18 núcleos, GPU de 40 núcleos, 128 GB de memoria unificada) con macOS 27.2.1 y oMLX 0.8.5, con reasoning_effort low, temperatura 1.0, top_p 0.95, top_k 20, max_tokens 4096, una petición a la vez y Lightning MTP activado con profundidad adaptativa por defecto. La tasa de borradores MTP aceptados en oQ4 osciló entre el 77,3 y el 80,8 %.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el directorio completo ocupa 32,80 GiB (35,22 GB) en oQ4; se necesita memoria unificada suficiente para cargar los pesos más el contexto y las activaciones, por lo que un equipo de 64 GB es el mínimo razonable y 128 GB ofrece margen holgado.
- GPU recomendadas: Apple Silicon con memoria unificada; las pruebas se hicieron en un M5 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090, ya que el formato es MLX y no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta (M-series con memoria unificada de 64 GB o más), no en GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: oMLX 0.8.5 o posterior con Trust Remote Code activado; requiere tiktoken, que oMLX incluye. No es compatible con vLLM, llama.cpp, Ollama ni TGI al ser un repositorio MLX safetensors.
- Latencia y throughput: 185,1 tok/s de media en decodificación para oQ4 en M5 Max con MTP activo; la velocidad disminuye a medida que crece el contexto y depende de la longitud de la respuesta y de los borradores aceptados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4-mtp (esta ficha) | 56,823B totales | 1.048.576 | MLX safetensors oQ4 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-oQ6-mtp | 56,823B totales | 1.048.576 | MLX safetensors oQ6 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ8-mtp | 56,823B totales | 1.048.576 | MLX safetensors oQ8 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base BF16) | 56,823B totales | 1.048.576 | safetensors BF16 | apache-2.0 | Hugging Face |

Las tres variantes oQ comparten arquitectura y contexto con el modelo base; difieren en tamaño (32,80, 45,38 y 57,80 GiB), bits/peso efectivos (4,958, 6,859 y 8,736) y velocidad de decodificación (185,1, 186,1 y 157,8 tok/s respectivamente). No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de las variantes entre sí ni con el modelo BF16.

## Limitaciones y advertencias

- La cuantización es con pérdida y no se han publicado resultados de benchmarks posteriores a la cuantización, por lo que se desconoce la degradación exacta de calidad respecto al BF16.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (tokenization_qwen4.py, encoding_qwen4.py), lo que implica riesgos de seguridad si no se confía en el autor.
- Dependencia de oMLX 0.8.5 o posterior y del soporte de Qwen4 MoE; no funciona en otros runtimes de inferencia.
- Idiomas limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- El contexto usable real depende de la memoria unificada del equipo, muy por debajo del límite configurado de 1.048.576 tokens en la práctica.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluaciones publicadas de esta cuantización.
- Posibles sesgos del modelo base, no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Qwen ni a Alibaba; conviene verificar la licencia del modelo base en su repositorio original.
- Modelo sin descargas ni likes en el momento de la ficha (0 y 0), sin validación comunitaria.
- Las velocidades reportadas corresponden a ejecuciones cortas de una sola petición, no a una suite de benchmarks; el rendimiento cae con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ4-mtp
- Variante oQ6-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ6-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-oQ8-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
