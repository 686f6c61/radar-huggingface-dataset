# vanch007/SingVL-S1-27B-MLX-4bit

## Resumen

SingVL S1 27B MLX 4-bit es una conversión cuantizada del modelo multimodal `inclusionAI/SingVL_S1_27B`, publicada por el usuario `vanch007` para su ejecución en Apple Silicon mediante la librería MLX. No es un modelo de chat general, sino un modelo de decisión tipada ("typed decision model"): responde preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, y devuelve distribuciones de probabilidad en lugar de texto libre. Desarrollado originalmente por inclusionAI bajo licencia Apache-2.0, esta versión lo adapta al ecosistema MLX con cuantización afín de 4 bits.

El modelo parte de 27.781.427.952 parámetros en BF16 y se reduce a 27.356.728.560 parámetros efectivos tras la conversión, con pesos de lenguaje en 4 bits (4,695 bits por peso según el informe de mlx-vlm) y la torre de visión mantenida en BF16. El repositorio ocupa 16,1 GB distribuidos en tres shards de safetensors. Su contrato de inferencia es estricto: requiere atención bidireccional completa sobre toda la entrada, Gated DeltaNet causal, ausencia de caché KV, prompts exactos y los identificadores de token de candidatos con los que fue entrenado.

Su relevancia actual reside en que permite ejecutar un modelo de 27B con capacidades multimodales y de decisión estructurada en hardware de consumo Apple (validado en un M3 Max de 128 GB), algo que con pesos BF16 requeriría aproximadamente 56 GB solo para los pesos. La conversión incluye un parche de configuración para corregir el `rope_theta` (de 100.000 por defecto a 10.000.000) y un adaptador de inferencia propio (`singvl_mlx.py`) que implementa el contrato del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional completa, Gated DeltaNet (GDN) causal y torre de visión; familia qwen3_5 |
| Parámetros totales | 27.356.728.560 (pesos cuantizados); 27.781.427.952 en BF16 original |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX affine RTN 4-bit, group size 64, sin calibración; torre de visión en BF16; 4,695 bits/peso efectivos |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 16.054.541.349 bytes / 14,95 GiB) |

## Arquitectura y entrenamiento

La arquitectura combina atención bidireccional completa sobre la secuencia de entrada con Gated DeltaNet causal y una torre de visión que procesa hasta cuatro imágenes por petición. El modelo emplea RoPE con `rope_theta` de 10.000.000, `mrope_section` de [11, 11, 10], `partial_rotary_factor` de 0,25 y `mrope_interleaved` activado. La conversión a MLX requirió un parche en `config.json` porque mlx-vlm 0.8.3 lee `text_config.rope_parameters` en lugar de `text_config.rope_scaling`, lo que sin corrección habría cargado el modelo con un `rope_theta` 100 veces menor del entrenado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que la cabeza MTP (multi-token prediction) fue descartada por el sanitizador de qwen3_5 y no se usa para la inferencia de decisión. La conversión se realizó con mlx-vlm 0.8.3, mlx 0.32.5 y transformers 5.25.0 sobre un Apple M3 Max de 128 GB, con un tiempo de conversión de 117,4 segundos.

## Capacidades

- Decisión tipada con tres modos de salida: `choice` (opción y probabilidad por candidato), `noul` (probabilidad de que una proposición sí/no sea verdadera) y `score` (probabilidades sobre 2-10 niveles ordenados más el nivel esperado).
- Procesamiento multimodal de texto, JSON y hasta cuatro imágenes por petición.
- Razonamiento sobre orden de imágenes y atributos visuales (por ejemplo, identificar qué imagen es roja entre dos).
- Respuesta a preguntas con nombre sobre candidatos predefinidos, devolviendo distribuciones calibradas en lugar de texto generativo.
- Soporte de marcadores de imagen implícitos y explícitos, con resultados de probabilidad equivalentes según la validación del autor.
- Capacidades multilingües limitadas a inglés y chino.
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No es un modelo de agentes ni de razonamiento multi-paso en el sentido conversacional; su contrato es de decisión puntual.

## Casos de uso

- Moderación de contenido con umbrales probabilísticos: el modo `noul` permite obtener la probabilidad de que un texto viole una política concreta y fijar un umbral de decisión ajustable, en lugar de depender de una generación de texto binaria.
- Clasificación de imágenes en pipelines de control de calidad: el modo `choice` sobre hasta cuatro imágenes permite determinar qué imagen de un lote cumple un criterio visual, con probabilidad asociada para auditar la confianza.
- Puntuación ordinal de sentimiento o severidad: el modo `score` devuelve probabilidades sobre 2-10 niveles ordenados y el nivel esperado, útil para sistemas de triaje que necesitan una magnitud además de una etiqueta.
- Validación de extracciones JSON: el modelo responde preguntas con nombre sobre un JSON de entrada, lo que permite verificar campos concretos (por ejemplo, estado de un envío) con una probabilidad asociada.
- Enrutamiento de peticiones con incertidumbre: al devolver distribuciones por candidato, un orquestador puede derivar a revisión humana las peticiones con probabilidad baja, usando el modelo como clasificador de primera línea.
- Investigación en calibración de modelos multimodales: la salida probabilística explícita y el contrato determinista (sin caché KV, atención bidireccional completa) facilitan estudios de calibración y reproducibilidad en entornos Apple Silicon.
- Evaluación de atributos visuales en documentación: preguntas sí/no sobre imágenes (por ejemplo, si un diagrama contiene un elemento concreto) con probabilidad de verdadero para umbralizar decisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente validaciones de comportamiento del autor sobre esta conversión concreta:

| Prueba | Resultado |
|---|---|
| Carga del modelo (M3 Max 128 GB) | 16,8 s, pico de 14,95 GiB |
| Ejemplo de texto de la card oficial (182 tokens) | 2,54 s |
| Ejemplo de dos imágenes con marcadores implícitos (189 tokens) | 2,87 s |
| Ejemplo de dos imágenes con marcadores explícitos (189 tokens) | 2,26 s |
| Pico de memoria MLX en petición con visión | 15,38 GiB |
| Ejemplo de color (texto): choice `red` | 0,99962 / `blue` 0,00038 |
| Ejemplo de color (texto): noul (¿es rojo?) | 0,98594 |
| Ejemplo de color (texto): score de rojez | 1,9898 sobre escala 0-2; P(Clearly red) = 0,99262 |
| Ejemplo de dos imágenes ("Which image is red?") | choice `second` con P = 0,99782 |
| Suite de 13 casos de comportamiento | decisión esperada en los 13 casos |
| Peticiones de texto tras carga | 0,71-1,10 s (56-69 tokens) |

El autor advierte explícitamente de que estas son comprobaciones de comportamiento pequeñas, no una ejecución del Decision Index ni un estudio de calibración, y que no se comparó contra la release oficial GGUF Q8_0/Q4_K_M ni contra la referencia BF16 en PyTorch.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 15 GiB para cargar el modelo y atender peticiones con visión (pico medido de 15,38 GiB en MLX).
- Hardware validado: Apple M3 Max con 128 GB de memoria unificada.
- Requiere Apple Silicon; no es ejecutable en GPU NVIDIA ni en CPU x86 con esta conversión MLX.
- El tamaño del repositorio es de 16,1 GB, por lo que se necesita al menos ese espacio en disco.
- Despliegue mediante el adaptador incluido `singvl_mlx.py` con mlx 0.32.5, mlx-vlm 0.8.3, transformers 5.25.0, torch 2.10.0 y torchvision 0.25.0 (PyTorch solo para el procesador de imágenes de Hugging Face).
- No usar `mlx_vlm.generate`: no implementa el contrato de inferencia requerido (atención bidireccional completa, sin caché KV, tokens de candidatos entrenados).
- Latencia observada: 0,71-1,10 s para peticiones de texto de 56-69 tokens; 2,26-2,87 s para peticiones con dos imágenes de 189 tokens.
- Alternativa de cuantización: existe una conversión hermana de 8 bits en `vanch007/SingVL-S1-27B-MLX-8bit`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SingVL S1 27B MLX 4-bit (esta ficha) | 27,36B (4-bit) | no disponible | Texto, JSON, hasta 4 imágenes | Apache-2.0 | Hugging Face, MLX |
| inclusionAI/SingVL_S1_27B (BF16 original) | 27,78B | no disponible | Texto, JSON, hasta 4 imágenes | Apache-2.0 | Hugging Face |
| vanch007/SingVL-S1-27B-MLX-8bit | no disponible | no disponible | Texto, JSON, hasta 4 imágenes | Apache-2.0 | Hugging Face, MLX |
| lutrafs/SingVL-S1-4B-MLX-8bit | 4B (aproximado) | no disponible | Texto, JSON, hasta 4 imágenes | no disponible | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, modalidad, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de chat general: usarlo con `mlx_vlm.generate` o con un pipeline conversacional estándar produce resultados incorrectos porque no se respeta el contrato de inferencia.
- Requiere prompts exactos y los identificadores de token de candidatos con los que fue entrenado; desviarse de ellos invalida las probabilidades devueltas.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- No se han publicado benchmarks estándar ni estudios de calibración; las validaciones del autor son comprobaciones de comportamiento de 13 casos.
- No se comparó contra la referencia BF16 ni contra las releases GGUF oficiales, por lo que no se puede garantizar equivalencia numérica con el modelo original.
- La cabeza MTP fue descartada en la conversión; no está disponible para inferencia.
- La torre de visión se mantiene en BF16, lo que limita el ahorro de memoria en peticiones multimodales.
- Riesgo de alucinación en las probabilidades: al ser un modelo de decisión, una probabilidad alta no garantiza corrección factual; se recomienda umbralizar y auditar en producción.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base, cabe esperar los sesgos de sus datos de entrenamiento, no documentados aquí.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse la atribución a inclusionAI y respetarse los términos de las dependencias (mlx-vlm, transformers).
- El parche de `config.json` es necesario para el correcto funcionamiento; cargar el `config.json` original con mlx-vlm 0.8.3 daría un `rope_theta` erróneo.
- El adaptador de inferencia procede de la conversión de 4B de lutrafs; el valor `image_max_pixels` correcto para 27B es 1.806.336, no 1.638.400.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Conversión hermana de 8 bits: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-8bit
- Adaptador MLX de referencia (4B): https://huggingface.co/lutrafs/SingVL-S1-4B-MLX-8bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
