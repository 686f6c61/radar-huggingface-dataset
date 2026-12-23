# vanch007/SingVL-S1-27B-MLX-4bit

## Resumen

SingVL-S1-27B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo multimodal SingVL S1 27B, desarrollado por inclusionAI. No es un modelo de chat generalista: se trata de un "modelo de decisión tipada" (typed decision model) que responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo tres tipos de salida estructurada: `choice` (una opción con su probabilidad para cada candidato), `noul` (probabilidad de que una proposición sí/no sea cierta) y `score` (probabilidades sobre 2 a 10 niveles ordenados más el nivel esperado).

El modelo base tiene 27.781.427.952 parámetros en BF16 y combina atención bidireccional completa sobre la entrada con Gated DeltaNet (GDN) causal, sin caché KV. Esta conversión, publicada por vanch007, aplica cuantización afín RTN con tamaño de grupo 64 a los pesos de lenguaje (4 bits), mantiene la torre de visión en BF16 y descarta la cabeza MTP. El resultado ocupa unos 14,95 GiB en tres shards safetensors y está pensado para ejecutarse en Apple Silicon mediante un adaptador específico (`singvl_mlx.py`), no mediante `mlx_vlm.generate`.

Su relevancia radica en que ofrece una alternativa de inferencia local en Mac para un modelo de decisión multimodal de 27B, con un contrato de inferencia muy estricto (atención bidireccional, sin KV cache, prompts exactos y token IDs de candidatos entrenados) que lo diferencia de los LLM conversacionales habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional completa y Gated DeltaNet (GDN) causal; familia qwen3_5 |
| Parametros totales | 27.781.427.952 (BF16 en el modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX-VLM RTN afín, group size 64, sin calibración; pesos de lenguaje en 4 bits, torre de visión en BF16; bits efectivos por peso: 4,695 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (3 shards, 16.054.541.349 bytes / 14,95 GiB); librería mlx |

## Arquitectura y entrenamiento

El modelo base SingVL S1 27B emplea una arquitectura híbrida que combina atención bidireccional completa sobre la totalidad de la entrada con Gated DeltaNet (GDN) causal. El contrato de inferencia exige atención bidireccional, ausencia de caché KV, prompts exactos y los token IDs de candidatos con los que fue entrenado. La configuración RoPE usa `rope_theta` de 10.000.000, `mrope_section` [11, 11, 10], `partial_rotary_factor` 0,25 y `mrope_interleaved` true, lo que indica un esquema de RoPE multimodal (mRoPE) para integrar posición de texto e imagen.

Esta conversión concreta se generó con mlx-vlm 0.8.3, mlx 0.32.5 y transformers 5.25.0 sobre un Apple M3 Max de 128 GB, con un tiempo de conversión de 117,4 s. Se aplicó un parche al `config.json` para mover los valores de RoPE de `text_config.rope_scaling` y el `rope_theta` hermano a `text_config.rope_parameters`, ya que mlx-vlm 0.8.3 solo lee esa última clave y, sin el parche, cargaría con `rope_theta` 100.000 (100 veces menor). La cabeza MTP se descarta mediante el sanitizador de qwen3_5 y no se usa para la inferencia de decisión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión tipada sobre texto, JSON y hasta cuatro imágenes, con tres formatos de salida: `choice`, `noul` y `score`.
- Salida `choice`: una opción y su probabilidad para cada candidato proporcionado.
- Salida `noul`: probabilidad de que una proposición sí/no sea verdadera.
- Salida `score`: probabilidades sobre 2 a 10 niveles ordenados más el nivel esperado con base cero.
- Comprensión de imágenes: comparación de orden de imágenes, detección de color y otras tareas visuales de decisión.
- Procesamiento de texto en inglés y chino, incluyendo cadenas Unicode (por ejemplo, `café`).
- Manejo de entradas JSON estructuradas.
- No es un modelo de chat generalista ni de generación libre de texto; no soporta tool calling ni razonamiento multi-paso de agentes en el sentido habitual.
- No dispone de modo thinking, audio ni otras modalidades distintas de texto e imagen.

## Casos de uso

- Clasificación de documentos con probabilidad calibrada: el modelo devuelve `choice` con probabilidad por candidato, lo que permite umbralizar decisiones y derivar a revisión humana los casos con baja confianza.
- Verificación de proposiciones sí/no en pipelines de datos: la salida `noul` da una probabilidad directa para preguntas binarias sobre texto o JSON, útil en validación de extracciones.
- Evaluación ordenada de calidad o severidad: la salida `score` sobre 2 a 10 niveles permite puntuar reseñas, tickets o contenidos con un nivel esperado continuo, no solo una etiqueta discreta.
- Comparación y ordenación de imágenes: con hasta cuatro imágenes por petición, el modelo puede determinar qué imagen cumple una condición (por ejemplo, "¿cuál es roja?") con probabilidades por posición.
- Moderación y enrutado con umbral: al exponer probabilidades explícitas, se integra en sistemas de decisión donde el umbral se ajusta según el coste de falsos positivos y negativos.
- Procesamiento local en Apple Silicon: al estar en formato MLX 4 bits (14,95 GiB), permite ejecutar un modelo de 27B en un Mac con memoria unificada suficiente sin depender de la nube.
- Extracción estructurada sobre JSON: el modelo responde preguntas nombradas sobre campos JSON, adecuado para validación de esquemas o comprobaciones de consistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente validaciones de comportamiento y tiempos de ejecución medidos en un Apple M3 Max de 128 GB:

| Prueba | Resultado (4-bit) |
|---|---|
| Carga del modelo | 16,8 s, pico 14,95 GiB |
| Ejemplo de texto de la card oficial (182 tokens) | 2,54 s |
| Ejemplo de dos imágenes con marcadores implícitos (189 tokens) | 2,87 s |
| Ejemplo de dos imágenes con marcadores explícitos (189 tokens) | 2,26 s |
| Memoria MLX pico (petición con visión) | 15,38 GiB |
| Peticiones de texto tras carga (56–69 tokens) | 0,71–1,10 s |

Resultados del ejemplo de texto oficial (`The color is red.`): elección de color `red` 0,99962 / `blue` 0,00038; `noul` (¿es rojo el color nombrado?) 0,98594; puntuación de rojez 1,9898 sobre escala 0–2, con P(Clearly red) = 0,99262. En el ejemplo de dos imágenes (`blue.png` y luego `red.png`, "Which image is red?"): elección `second` con P(second) = 0,99782 y P(first) = 0,00218; los marcadores `<image>` implícitos y explícitos produjeron las mismas probabilidades. Una suite de 13 casos de comportamiento (colores en texto, sí/no, aritmética, estado de envío en chino, puntuación de sentimiento, JSON, Unicode `café`, orden de imágenes, puntuación de rojez) acertó la decisión esperada en todos los casos.

La propia card advierte de que estas son comprobaciones pequeñas de comportamiento, no una ejecución del Decision Index ni un estudio de calibración, y que no se comparó contra la release oficial GGUF Q8_0 / Q4_K_M ni contra la referencia BF16 en PyTorch.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 14,95 GiB; el pico de memoria MLX medido en una petición con visión fue de 15,38 GiB. Es necesario añadir margen para el runtime y los buffers de atención.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (la conversión y validación se hicieron en un Apple M3 Max de 128 GB). No se proporcionan datos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~16–24 GB de memoria unificada, según el margen que se quiera dejar al runtime; no hay datos de consumo en RTX 4090 u otras GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: exclusivamente MLX en Apple Silicon mediante el adaptador incluido `singvl_mlx.py`; no se debe usar `mlx_vlm.generate`. El directorio `inference/` de la card es el adaptador de referencia en PyTorch del upstream y no es el runtime de estos pesos cuantizados.
- Latencia y throughput: carga en 16,8 s; peticiones de texto de 56–69 tokens entre 0,71 y 1,10 s; ejemplos multimodales de ~189 tokens entre 2,26 y 2,87 s (medidos en M3 Max 128 GB).
- Dependencias fijadas: mlx 0.32.5, mlx-vlm 0.8.3, transformers 5.25.0, torch 2.10.0 y torchvision 0.25.0 (PyTorch y torchvision solo para el procesador de imágenes de Hugging Face).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vanch007/SingVL-S1-27B-MLX-4bit | 27,78B (base) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Esta ficha; pensado para Apple Silicon |
| vanch007/SingVL-S1-27B-MLX-8bit | 27,78B (base) | No disponible | MLX 8-bit safetensors | Apache-2.0 | Conversión hermana en 8 bits del mismo autor |
| inclusionAI/SingVL_S1_27B | 27,78B | No disponible | BF16 (upstream) | Apache-2.0 | Modelo base original |
| lutrafs/SingVL-S1-4B-MLX-8bit | ~4B | No disponible | MLX 8-bit safetensors | No disponible | Variante de 4B; su adaptador se reutilizó aquí, con `image_max_pixels` distinto (1.638.400 frente a 1.806.336) |

No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoría (modelos de decisión multimodal) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat generalista: el contrato de inferencia exige atención bidireccional completa, GDN causal, sin caché KV, prompts exactos y los token IDs de candidatos entrenados. Usar `mlx_vlm.generate` o una ruta de generación conversacional normal no implementa ese contrato.
- La salida es probabilística y requiere umbralización; no se ha realizado un estudio de calibración, por lo que las probabilidades no deben interpretarse como calibradas sin validación propia.
- Las validaciones publicadas son comprobaciones pequeñas de comportamiento (13 casos), no una ejecución del Decision Index.
- No se comparó contra la release oficial GGUF Q8_0 / Q4_K_M ni contra la referencia BF16 en PyTorch; los tiempos y resultados no deben leerse como equivalentes a los del editor.
- Idiomas limitados a inglés y chino; no hay información sobre otros idiomas.
- Longitud de contexto no disponible; el contrato sin caché KV implica que entradas muy largas pueden ser costosas en memoria y tiempo.
- La cuantización 4-bit con group size 64 sin calibración puede degradar ligeramente la precisión respecto al BF16; no se han publicado métricas de esa degradación.
- La torre de visión se mantiene en BF16, por lo que el ahorro de la cuantización se concentra en los pesos de lenguaje.
- La cabeza MTP se descarta en esta conversión y no se usa para la inferencia de decisión.
- Requiere Apple Silicon y el adaptador `singvl_mlx.py`; no es directamente desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar los términos del modelo upstream para uso comercial.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Conversión hermana 8-bit: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-8bit
- Adaptador MLX de referencia (4B): https://huggingface.co/lutrafs/SingVL-S1-4B-MLX-8bit
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Autor en X (Twitter): https://x.com/vanchYe
- Autor en Hugging Face: https://huggingface.co/vanch007
