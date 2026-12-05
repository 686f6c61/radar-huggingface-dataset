# vanch007/SingVL-S1-27B-MLX-8bit

## Resumen

SingVL S1 27B es un modelo de decisión tipada (typed decision model) desarrollado por inclusionAI, no un modelo conversacional general. Resuelve un problema muy concreto: responder preguntas con nombre sobre texto o JSON y hasta cuatro imágenes, devolviendo distribuciones de probabilidad en lugar de texto libre. Su contrato de inferencia exige atención bidireccional completa sobre la entrada, Gated DeltaNet (GDN) causal, ausencia de KV cache, prompts exactos y los token IDs de candidatos con los que fue entrenado.

La arquitectura combina capas de atención bidireccional con Gated DeltaNet causal sobre una base de tipo Qwen3.5, con una torre de visión multimodal y una cabeza MTP que se descarta en la conversión. El modelo completo tiene 27 781 427 952 parámetros en BF16, aunque esta ficha describe la conversión MLX de 8 bits publicada por vanch007, que conserva la torre de visión en BF16 y cuantiza los pesos de lenguaje con cuantización afín por grupos de 64 sin calibración.

Esta conversión es relevante para quienes trabajan en Apple Silicon: permite ejecutar un modelo de 27B en un Mac con 128 GB de memoria unificada, con un tiempo de carga de 37,7 segundos y un pico de 27,90 GiB en peticiones con visión. No obstante, requiere un adaptador específico (`singvl_mlx.py`) y no funciona con el flujo estándar de `mlx_vlm.generate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención bidireccional y Gated DeltaNet (GDN) causal, base Qwen3.5, torre de visión multimodal |
| Parametros totales | 27 781 427 952 (BF16, modelo fuente); 27 356 728 560 (safetensors de esta conversión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX-VLM RTN afín, grupo de 64, sin calibración; pesos de lenguaje en 8 bits, torre de visión en BF16; 8,627 bits efectivos por peso |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 29 501 218 479 bytes / 27,48 GiB), librería MLX |

## Arquitectura y entrenamiento

El modelo fuente es un transformer híbrido que combina atención bidireccional completa sobre la entrada con capas de Gated DeltaNet causal. Esta combinación es inusual: la atención bidireccional permite que cada token vea el contexto completo (necesario para emitir decisiones calibradas sobre una pregunta concreta), mientras que GDN aporta un mecanismo recurrente eficiente. El contrato de inferencia prohíbe explícitamente el uso de KV cache, lo que implica que cada petición se procesa de forma completa e independiente.

La conversión a MLX aplica cuantización RTN afín de 8 bits con grupo de 64 sobre los pesos de lenguaje, dejando la torre de visión en BF16 (excluida por el predicado por defecto de MLX-VLM). La cabeza MTP se descarta mediante el sanitizador de qwen3_5 y no se usa para la inferencia de decisiones. Se aplicó un parche al `config.json`: los valores de RoPE del modelo original (`rope_theta: 10000000`, `mrope_section: [11, 11, 10]`, `partial_rotary_factor: 0.25`, `mrope_interleaved: true`) se movieron a `text_config.rope_parameters`, porque mlx-vlm 0.8.3 solo lee esa clave y, sin el parche, cargaría con `rope_theta: 100000` (100 veces menor). La conversión se realizó con mlx-vlm 0.8.3, mlx 0.32.5 y transformers 5.25.0 en un Apple M3 Max de 128 GB, con un tiempo de pared de 160,6 segundos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo fuente.

## Capacidades

- Emisión de decisiones tipadas en tres formatos: `choice` (una opción y su probabilidad por cada candidato), `noul` (probabilidad de que una proposición sí/no sea verdadera) y `score` (probabilidades sobre 2 a 10 niveles ordenados más el nivel esperado cero-indexado).
- Procesamiento conjunto de texto, JSON y hasta cuatro imágenes en una misma petición.
- Comprensión de orden de imágenes y comparación entre ellas (por ejemplo, qué imagen es roja).
- Preguntas de opción múltiple con candidatos predefinidos mediante token IDs entrenados.
- Evaluaciones de sentimiento y escalas ordinales (por ejemplo, grado de rojez en escala 0–2).
- Manejo de JSON estructurado como entrada.
- Soporte de texto en inglés y chino, incluidos caracteres Unicode como `café`.
- No es un modelo conversacional: no genera texto libre ni mantiene diálogos multi-turno.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Clasificación de imágenes con probabilidad calibrada: dado un conjunto de etiquetas candidatas, el modelo devuelve la probabilidad de cada una, lo que permite umbrales de confianza explícitos en lugar de parsear texto generado.
- Moderación de contenido con escala ordinal: usar el modo `score` para asignar un nivel de gravedad de 0 a N con distribución completa, facilitando la auditoría de decisiones.
- Verificación de afirmaciones (fact-checking binario): el modo `noul` responde con una probabilidad de verdad sobre una proposición, útil en pipelines que necesitan una señal numérica y no una respuesta en lenguaje natural.
- Enrutamiento de peticiones en sistemas multi-modelo: decidir a qué modelo o herramienta derivar una consulta según una elección entre candidatos nombrados.
- Control de calidad visual en líneas de producción: comparar pares de imágenes (por ejemplo, antes y después) y decidir cuál cumple un criterio, con probabilidad asociada.
- Evaluación de sentimiento en chino e inglés sobre reseñas o mensajes, usando el modo `score` para graduar la intensidad.
- Selección entre opciones en formularios o encuestas automatizadas, donde la salida estructurada evita post-procesamiento frágil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente validaciones de comportamiento en Apple M3 Max de 128 GB:

| Prueba | Resultado |
|---|---|
| Carga del modelo | 37,7 s, pico de 27,48 GiB |
| Ejemplo de texto oficial (182 tokens) | 5,32 s |
| Ejemplo de dos imágenes con marcadores implícitos (189 tokens) | 5,76 s |
| Ejemplo de dos imágenes con marcadores explícitos (189 tokens) | 3,23 s |
| Pico de memoria MLX en petición con visión | 27,90 GiB |
| Suite de 13 casos de comportamiento | Decisión esperada en los 13 casos |
| Peticiones de texto tras la carga (56–69 tokens) | 1,44–2,01 s |

Resultados del ejemplo de texto oficial (`The color is red.`): elección `red` con 0,99962 frente a `blue` con 0,00038; `noul` (¿el color nombrado es rojo?) 0,98594; puntuación de rojez 1,9896 en escala 0–2, con P(Clearly red) = 0,99278. En el ejemplo de dos imágenes (blue.png seguida de red.png, «Which image is red?»): elección `second` con P = 0,99830 frente a `first` con 0,00170; los marcadores `<image>` implícitos y explícitos produjeron las mismas probabilidades. El autor advierte que no se comparó contra el GGUF Q8_0/Q4_K_M oficial ni contra la referencia BF16 en PyTorch, y que estas cifras no deben interpretarse como equivalentes al Decision Index del publicador.

## Requisitos de hardware

- Memoria: el repositorio ocupa 27,49 GiB en disco y el pico de memoria MLX medido es de 27,90 GiB en peticiones con visión; se recomienda un equipo con al menos 32 GB de memoria unificada, y 128 GB para margen cómodo.
- GPU: validado en Apple M3 Max de 128 GB. No hay datos de ejecución en A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- GPU de consumo: cabe en Apple Silicon de gama alta (M3 Max y superiores); no aplica a GPUs NVIDIA por el formato MLX.
- Despliegue: exclusivamente mediante el adaptador `singvl_mlx.py` incluido, con mlx 0.32.5, mlx-vlm 0.8.3, transformers 5.25.0, torch 2.10.0 y torchvision 0.25.0. No usar `mlx_vlm.generate`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,44–2,01 s para peticiones de texto de 56–69 tokens; 3,23–5,76 s para peticiones con dos imágenes de 189 tokens. No se dispone de datos de throughput.
- Configuración de imagen: `image_max_pixels=1806336` para coincidir con el valor por defecto del publicador de 27B; no reutilizar el valor 1 638 400 del adaptador de 4B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SingVL S1 27B MLX 8-bit (esta ficha) | 27,8B (BF16 fuente) | No disponible | safetensors MLX | Apache-2.0 | Decisión tipada, requiere adaptador propio |
| SingVL S1 27B MLX 4-bit (vanch007) | 27,8B (BF16 fuente) | No disponible | safetensors MLX | Apache-2.0 | Hermano cuantizado a 4 bits, menor huella de memoria |
| SingVL S1 4B MLX 8-bit (lutrafs) | 4B | No disponible | safetensors MLX | Apache-2.0 | Mismo adaptador de decisión, menor tamaño; usa `image_max_pixels=1638400` |
| SingVL S1 27B (inclusionAI, fuente) | 27,8B | No disponible | BF16 PyTorch | Apache-2.0 | Referencia original, incluye GGUF Q8_0/Q4_K_M oficiales |

No se dispone de comparación de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: usar `mlx_vlm.generate` o un flujo conversacional estándar produce resultados incorrectos porque no implementa el contrato de inferencia (atención bidireccional, sin KV cache, prompts exactos, token IDs de candidatos).
- El adaptador `singvl_mlx.py` es obligatorio; el directorio `inference/` incluido corresponde a la referencia PyTorch del publicador y no es el runtime de estos pesos cuantizados.
- Solo soporta inglés y chino; no se documentan otros idiomas.
- La cuantización es RTN sin calibración, lo que puede degradar la calibración de las probabilidades frente al BF16 original; no se ha medido esa diferencia.
- La cabeza MTP se descarta, por lo que no está disponible ninguna capacidad asociada a ella.
- La torre de visión permanece en BF16, lo que limita el ahorro de memoria en peticiones con imágenes.
- Riesgo de alucinación: no evaluado en la información disponible; al emitir probabilidades, la calibración debe validarse en el dominio de uso antes de producción.
- Sesgos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo fuente y debe verificarse cualquier restricción adicional del publicador original.
- Las validaciones son pruebas de comportamiento pequeñas (13 casos), no un estudio de calibración ni una ejecución del Decision Index oficial.
- El parche de RoPE en `config.json` es necesario; cargar el `config.json` original con mlx-vlm 0.8.3 produce un `rope_theta` 100 veces menor y resultados incorrectos.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-8bit
- Conversión hermana de 4 bits: https://huggingface.co/vanch007/SingVL-S1-27B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Adaptador MLX de referencia (4B): https://huggingface.co/lutrafs/SingVL-S1-4B-MLX-8bit
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
