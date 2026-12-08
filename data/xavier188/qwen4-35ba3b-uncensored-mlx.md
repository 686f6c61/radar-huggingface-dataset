# xavier188/Qwen4-35BA3B-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-Uncensored-MLX es una compilación en 4 bits para MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, con el comportamiento de rechazo (refusal) eliminado mediante ablación de pesos. Lo publica el usuario xavier188 en Hugging Face como espejo byte a byte de un artefacto original alojado en ModelScope (zonqio/Qwen4-35B-A3B-Uncen-MLX). Está pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm, con soporte tanto de entrada de texto como de imagen.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token (de ahí el sufijo A3B), e incluye una torre de visión de 27 capas. La compilación cuantiza los pesos a 4 bits afines con grupo de 64 (media de 4,594 bits por peso), mantiene la torre de visión en bfloat16 y conserva en 8 bits las compuertas de enrutamiento de expertos. El resultado ocupa 29,9 GiB en siete ficheros safetensors.

Su relevancia es doble: por un lado, permite ejecutar un MoE multimodal de 35B en equipos Apple con memoria unificada de 32 a 128 GB; por otro, al eliminar la alineación de seguridad, sirve como caso de estudio de los riesgos de distribuir pesos sin moderación. La licencia es Apache 2.0, pero el autor advierte explícitamente de que no debe exponerse al público sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención lineal y atención completa, mezcladores de hiperconexión y torre de visión de 27 capas |
| Parametros totales | 35 000 millones (aproximado, según denominación del modelo base) |
| Parametros activos | Aproximadamente 3000 millones por token (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afines (affine), grupo de 64, con excepciones en 8 bits para `mlp.gate` y `shared_expert_gate`; torre de visión en bfloat16; media de 4,594 bits por peso |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7 ficheros, 29,9 GiB, 3263 tensores) para MLX; existe una versión GGUF complementaria para llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token. La compilación MLX conserva la estructura completa: expertos enrutados, experto compartido, proyecciones de atención lineal y completa, mezcladores de hiperconexión, embeddings, cabeza de salida y tablas de embeddings n-gram PLE. Estas últimas son especialmente voluminosas (38,2 GiB en el checkpoint original) y siguen siendo el grueso del artefacto tras la cuantización. La torre de visión, de 27 capas, se mantiene en bfloat16 porque el predicado de cuantización de mlx-vlm omite por defecto los módulos multimodales; solo pesa 0,8 GiB.

La cuantización se realizó con `mlx_vlm.convert` (mlx-vlm 0.8.4 / mlx 0.32.5). Se aplicó 4 bits afines con grupo de 64 a todos los módulos lineales y de embedding, con la excepción de las compuertas de enrutamiento (`mlp.gate` y `shared_expert_gate`), que quedan en 8 bits para preservar la calidad del enrutamiento. La cabeza MTP (multi-token prediction) del checkpoint original se ha descartado porque la ruta de inferencia `qwen4_moe` de MLX no la carga; quien necesite decodificación especulativa debe usar las compilaciones de transformers o vLLM. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las fases de RLHF o DPO del modelo base. El proceso de "uncensoring" consistió en una ablación de pesos para eliminar el comportamiento de rechazo, no en un reentrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imágenes: la torre de visión está integrada en los mismos pesos, sin necesidad de fichero mmproj separado.
- Razonamiento y respuesta directa a peticiones que el modelo base rechazaría, fruto de la ablación de refusal.
- Entrada multimodal image-text-to-text mediante el pipeline de mlx-vlm.
- Servidor compatible con la API de OpenAI a través de `mlx_vlm.server`.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documentan capacidades de audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la ablación de refusal, comparando sus respuestas (4 rechazos de 104 prompts) con las del modelo base y otras cuantizaciones de la familia (GGUF: 3-6 de 104; W8A8 int8: 5 de 104).
- Prototipado local en Apple Silicon: desarrolladores con Mac de 32-64 GB de memoria unificada pueden cargar un MoE multimodal de 35B sin infraestructura de GPU, usando `mlx_vlm.generate` o `mlx_vlm.chat`.
- Evaluación de cuantizaciones: sirve como referencia para medir la degradación de calidad de un esquema 4 bits afín con grupo de 64 frente al checkpoint bfloat16 original en tareas de texto e imagen.
- Análisis de imágenes en flujos internos: con la torre de visión en bf16 y el resto cuantizado, puede describir o extraer información de imágenes en entornos controlados, siempre con moderación propia.
- Servicio interno con API compatible OpenAI: `mlx_vlm.server` permite levantar un endpoint en una máquina Apple para pruebas de integración, nunca expuesto a internet sin controles.
- Estudio de tokenizadores y artefactos MLX: el repositorio documenta una discrepancia entre el tokenizador lento y el rápido que provoca un fallo en `generate()` al llamar a `load()` directamente; es un caso útil para quienes depuran pipelines de mlx-vlm.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---:|
| Rechazos del modelo fuente (104 prompts) | 4 / 104 |
| Consistencia de tokenizador | Idéntico token a token con el fuente (5 pruebas mixtas chino/inglés); tokenizador rápido y lento también idénticos |
| Número de tensores de pesos | 3263 (el fuente tiene 1466; la cuantización divide cada peso en peso/escalas/sesgos) |
| Módulos cuantizados tras la carga | 645 QuantizedLinear + 120 QuantizedSwitchLinear + 129 QuantizedEmbedding |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras de la tabla miden el comportamiento de rechazo y la integridad del artefacto, no la calidad cognitiva del modelo.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 29,9 GiB; hay que sumar caché KV y activaciones.
- 32 GB de memoria unificada: funciona, pero conviene limitar la longitud de contexto.
- 48-64 GB: uso cómodo, contextos largos sin problemas.
- 128 GB o más: sin restricciones prácticas.
- GPU: el artefacto está diseñado para Apple Silicon (MLX); no es directamente ejecutable en GPU NVIDIA sin reconvertir. Para CUDA existen las compilaciones de transformers o vLLM del modelo base, y la versión GGUF para llama.cpp.
- Cabe en equipos consumer Apple (Mac con chip M-series de 32 GB en adelante); no cabe en GPUs consumer de 24 GB en este formato.
- Despliegue: `mlx_vlm.generate`, `mlx_vlm.chat`, `mlx_vlm.server` (API compatible OpenAI) y carga vía API Python con `trust_remote_code=False`. Para llama.cpp, usar el GGUF complementario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX (este) | 35B totales / ~3B activos | No disponible | MLX 4 bits safetensors | Apache 2.0 | Solo Apple Silicon; refusal eliminado |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | bfloat16 original | Apache 2.0 | Con alineación de seguridad; requiere conversión para MLX |
| Qwen4-35B-A3B-Uncensored (GGUF) | 35B totales / ~3B activos | No disponible | GGUF Q4_K_M (33,6 GiB) | Apache 2.0 | Para llama.cpp; refusal eliminado; 3-6 rechazos de 104 |
| Qwen4-35B-A3B W8A8 int8 | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | 5 rechazos de 104 |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sin alineación de seguridad: los pesos han sido ablacionados para eliminar el rechazo; el modelo responderá con normalidad a peticiones ilegales, peligrosas o explícitas sin advertir de riesgos.
- No exponerlo públicamente: el autor prohíbe implícitamente su uso como API pública, bot de atención al cliente o producto dirigido a menores sin moderación de entrada y salida y controles de acceso.
- Menos rechazos no implica más inteligencia: la calidad factual no está garantizada y el riesgo de alucinación persiste; hay que verificar las respuestas.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está evaluado.
- Longitud de contexto: no documentada; en máquinas de 32 GB conviene mantenerla moderada por el consumo de caché KV.
- Fallo conocido del tokenizador: al llamar a `load()` directamente, mlx-vlm fuerza `trust_remote_code=True`, obtiene el tokenizador lento y `generate()` falla con `Qwen4Tokenizer has no attribute stopping_criteria`. Las entradas CLI (`generate`, `chat`, `server`) pasan `trust_remote_code=False` y no se ven afectadas.
- Sin decodificación especulativa: la cabeza MTP se descartó en esta compilación; para decodificación especulativa hay que usar transformers o vLLM.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal del despliegue de un modelo sin alineación recae íntegramente en quien lo opera.
- Repositorio sin descargas ni likes en el momento de la consulta; es un espejo de terceros, no una publicación oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored-MLX
- Versión GGUF complementaria: https://huggingface.co/xavier188/Qwen4-35BA3B-Uncensored
- Repositorio original en ModelScope: https://modelscope.cn/models/zonqio/Qwen4-35B-A3B-Uncen-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
