# netprojects/Swift-Bonsai-2-27B-MLX-1.75bit

## Resumen

Swift-Bonsai-2-27B-MLX-1.75bit es un repack en formato MLX de 1,75 bits del modelo Swift Bonsai 2 27B de UkisAI, derivado a su vez del Ternary Bonsai 2 27B de Prism ML. El modelo original es un transformer ternario (pesos en {-1, 0, +1} con una escala compartida cada 128 pesos) afinado para razonamiento con cadenas de pensamiento más cortas que la versión base. El autor del repack, netprojects (Paris Michalas), lo distribuye para Macs con Apple Silicon.

La aportación del repack es exclusivamente de empaquetado: los pesos ternarios que el GGUF original guarda como códigos de 2 bits se almacenan aquí con 5 pesos por byte, lo que da 1,75 bits por peso incluyendo la escala. El resultado es que el modelo de texto ocupa 6,07 GB frente a los 7,21 GB del GGUF de 2 bits, sin re-cuantizar (comparación bit a bit con 0 diferencias). Además, el repo incluye la parte de visión (0,92 GB) que el GGUF no trae, por lo que admite entrada de imagen además de texto.

Es relevante para desarrolladores en Apple Silicon que quieran ejecutar un modelo de 27B con capacidad de razonamiento y visión en memoria unificada de 8-16 GB usando mlx-ternary-pack o mlx-lm, a costa de un ecosistema de despliegue restringido (solo MLX) y de un pipeline de inferencia mucho menos maduro que vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ternario; detalles de capas no disponibles) |
| Parametros totales | 27B (según el nombre; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria de 1,75 bits (5 pesos por byte + escala compartida cada 128 pesos); modos runtime small, fast y stock (2 bits de MLX) |
| Idiomas soportados | Inglés (en) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx), con runtime propio `mlx_ternary_pack_model.py` |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2 27B de Prism ML: un transformer con pesos ternarios (-1, 0, +1) multiplicados por una escala compartida por cada grupo de 128 pesos. UkisAI lo afinó para reducir el número de tokens de razonamiento ("pensamiento") manteniendo la precisión. En esta versión de netprojects no se ha entrenado ni re-cuantizado nada: cada capa empaquetada se comparó valor a valor con el tensor correspondiente de `Swift-Bonsai-2-PQ2_0.gguf` (revisión `cfe7caff` de `ukisai/Swift-Bonsai-2-GGUF`) con 0 diferencias, y la parte de visión y el tokenizador proceden sin cambios del build MLX de Prism ML.

En cuanto al empaquetado, el GGUF original almacena cada peso ternario como un código de 2 bits; este repack guarda 5 pesos en un byte, lo que con la escala da 1,75 bits por peso. En tiempo de ejecución hay tres modos: `small` (por defecto, pesos empaquetados en memoria, menor consumo), `fast` (desempaqueta a 2 bits al cargar y usa kernels propios, con memoria ~2 bits) y `stock` (capas de 2 bits nativas de MLX). `small` y `fast` suman en un orden distinto al de las capas de 2 bits de MLX, por lo que en respuestas largas pueden elegir otra palabra cuando dos están prácticamente empatadas. Los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento ("thinking"), con menos tokens de razonamiento que el modelo base según UkisAI.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con la parte de visión de Bonsai 2 (0,92 GB) incluida en el repo.
- Conversación multi-turno (etiqueta conversational).
- Razonamiento matemático y de tipo benchmark (la model card reporta resultados en GPQA-Diamond y AIME 2025 del modelo base).
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Soporte de agentes: no disponible (no se menciona).
- Servidor compatible con API OpenAI mediante `mlx-ternary-pack server`.
- Idiomas: inglés únicamente, según la model card.

## Casos de uso

- Razonamiento local en Mac con memoria limitada: ejecutar un modelo de 27B en 6,1 GB de memoria unificada mediante el modo `small`, útil en portátiles Apple de 16 GB que no podrían cargar un 27B en 8 o 16 bits.
- Análisis de imágenes acompañado de texto: usar `mlx-ternary-pack vlm-generate --image` para describir fotografías, extraer información de capturas o responder preguntas sobre diagramas, con la parte de visión de 0,92 GB.
- Servidor local compatible con OpenAI: `mlx-ternary-pack server --port 8080` permite conectar herramientas de desarrollo (clientes tipo OpenAI) a un endpoint local sin salida a internet.
- Evaluación de investigación sobre cuantización extrema: el repo incluye checksums por fichero y tensor y el comando `mlx-ternary-pack verify`, adecuado para reproducir experimentos de empaquetado ternario descritos en el informe técnico asociado.
- Procesamiento por lotes de Q&A y resúmenes en inglés sobre Mac Studio: con memoria unificada grande se pueden cargar los 6,07 GB del texto y los 0,92 GB de visión y procesar consultas concurrentes.
- Selección de modo de ejecución para producción: comparar `small`, `fast` y `stock` en el mismo hardware para buscar el equilibrio entre memoria y latencia, sabiendo que la variación de salida entre modos es mínima salvo en palabras casi empatadas.
- Prototipos de razonamiento matemático en local: el modelo base obtiene 93,33% en AIME 2025 y 84,34% en GPQA-Diamond (fecha del informe de UkisAI no disponible), por lo que sirve para pruebas offline sin GPU NVIDIA.

## Benchmarks y rendimiento

Resultados reportados por UkisAI para el modelo de razonamiento tuneado (no para este repack, que no re-cuantiza y por tanto hereda las cifras):

| Benchmark | Swift Bonsai 2 27B | Referencia (Ternary Bonsai 2 27B) |
|---|---|---|
| GPQA-Diamond | 84,34% (con 39,8% menos tokens de razonamiento en la mediana, 19,0% en media) | 84,18% |
| AIME 2025 | 93,33% (con algo más de tokens) | 92,00% |

Nota: los datos de GPQA-Diamond corresponden a una versión anterior del tune de UkisAI. Este repack de 1,75 bits mantiene los valores de los pesos (0 diferencias frente al GGUF de 2 bits), por lo que las cifras deberían coincidir con las de `ukisai/Swift-Bonsai-2-GGUF`.

## Requisitos de hardware

- Memoria estimada para el modelo de texto: 6,07 GB en disco y en torno a 6,1 GB en memoria en modo `small`; suma 0,92 GB si se carga la parte de visión. El modo `fast` consume en torno a lo que un build de 2 bits.
- Chip/GPU: orientado a Apple Silicon (etiqueta `apple-silicon`); no hay soporte CUDA, ROCm ni Vulkan indicado en la información disponible.
- Cabe en Mac con 16 GB de memoria unificada (texto) y con 24-32 GB si se usa también visión con margen; modelos comparables de 27B en 8 o 16 bits no cabrían en 16 GB.
- Despliegue: `mlx-ternary-pack` (CLI `generate`, `ike chat`, `ike server` compatible OpenAI, `vlm-generate`, `verify`) o `mlx-lm` 0.32.2+ con `--trust-remote-code`. No se menciona soporte para vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Temperatura recomendada por UkisAI: 1.0, top-p 0.95, top-k 20, sin penalización de repetición.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria texto | Vision | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Swift-Bonsai-2-27B-MLX-1.75bit (este) | 27B (sin verificar) | 1,75 bits ternaria | 6,07 GB | Sí (0,92 GB) | Apache 2.0 | MLX / Apple Silicon |
| ukisai/Swift-Bonsai-2-GGUF | 27B (sin verificar) | 2 bits ternaria (GGUF) | 7,21 GB | No incluida | Apache 2.0 | GGUF compatible con llama.cpp (no confirmado) |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27B (sin verificar) | 2 bits | no disponible | no disponible | no disponible | MLX / Apple Silicon |

Contexto exacto de estas alternativas: no disponible.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Plataforma: exclusivamente MLX y Apple Silicon; no se puede ejecutar en GPUs NVIDIA o en servidores Linux x86 convencionales sin portar el runtime.
- Variabilidad numérica: los modos `small` y `fast` suman en otro orden que las capas de 2 bits de MLX, por lo que en respuestas largas pueden elegir una palabra distinta cuando dos candidatas están casi empatadas.
- Razonamiento: la cuantización ternaria y el tune reducen los tokens de pensamiento, lo que puede degradar tareas largas de razonamiento que requieran cadenas extensas; no hay datos específicos de este repack sobre ese punto.
- Riesgo de alucinación: no se reportan tasas; el modelo es de 27B en 1,75 bits, y no hay evaluación de alucinación en la información disponible.
- Contexto: no se especifica la longitud de ventana; no asumir contextos largos.
- Licencia: Apache 2.0 permite uso comercial; la model card indica que el aviso y la licencia originales están incluidos, y que este repack no está afiliado a UkisAI ni a Prism ML.
- Verificación: el autor recomienda validar la descarga con checksums (`mlx-ternary-pack verify`) antes de producción.
- Producción: el proyecto está a pocas descargas (85) y 0 likes; ecosistema joven y con un solo mantenedor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Swift-Bonsai-2-27B-MLX-1.75bit
- Modelo base GGUF (UkisAI): https://huggingface.co/ukisai/Swift-Bonsai-2-GGUF
- Modelo original de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.25680871
- Colección 1.75-bit Ternary MLX: https://huggingface.co/collections/netprojects/175-bit-ternary-mlx-6b280f204ebe9eb3b7331397
- NetProjects: https://netprojects.com
