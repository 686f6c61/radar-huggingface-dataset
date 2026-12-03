# obitresearch/Obit-Mallard-1.0-27B

## Resumen

Obit Mallard 1.0-27B es un ajuste fino del modelo Qwen3.8-27B desarrollado por Obit Research, orientado a reducir el coste de memoria de la caché KV en inferencia de contexto largo. No se trata de un preentrenamiento nuevo, sino de una conversión que conserva bit a bit 48 de las 64 capas del modelo original (las Gated-DeltaNet, de estado recurrente fijo) y sustituye únicamente las 16 capas de atención completa por una variante con caché latente de baja dimensión (multi-head latent attention) y atención dispersa sobre los 4.096 tokens más relevantes.

El resultado es una caché KV de 12.656 bytes por token frente a los 65.536 del modelo base en f16, es decir, 5,2 veces más pequeña: 3,32 GB a 262.144 tokens frente a 17,18 GB. Esto permite ejecutar el contexto completo de 262k con pesos de 4 bits en aproximadamente 21 GB, una cifra que abre la ventana larga a GPU de consumo de gama alta. La contrapartida es una ligera pérdida en seguimiento estricto de instrucciones y en razonamiento matemático y científico difícil.

El modelo se publica con licencia Apache 2.0, pesos en safetensors bf16 y cuantizaciones GGUF para llama.cpp, e incluye especificación formal del formato y una implementación de referencia en PyTorch. Es relevante ahora porque demuestra que técnicas de compresión de caché procedentes de DeepSeek-V2 y DeepSeek-V3.2 pueden portarse a arquitecturas híbridas tipo Qwen3 con pérdida de calidad acotada y medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.8: 48 capas Gated-DeltaNet (estado recurrente, sin caché KV) + 16 capas de atención completa con MLA y atención dispersa |
| Parametros totales | 26.971.332.096 (26,97 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF: UD-Q2_K_XL (9,7 GB), UD-Q4_K_XL (17,4 GB), Q8_0 (28,7 GB), BF16 (54,0 GB); pesos bf16 en safetensors; caché KV en q4_1 (grupo 32) con claves rotatorias de 4 bits y escalas key-norm en fp32; índice de atención en FP8 E4M3 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 14 shards, 53,9 GB), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer híbrido de 64 capas en el que 48 capas son Gated-DeltaNet (atención lineal con estado recurrente de tamaño fijo por secuencia, sin caché KV creciente) y 16 capas son de atención completa (índices 3, 7, ..., 63), que concentran toda la caché. Mallard mantiene esas 48 capas idénticas y modifica solo las 16 de atención: la caché clave/valor se representa como un latente de rango 512-1.024 por token y capa (en lugar de 4 cabezas de clave y 4 de valor de 256 dimensiones), almacenado a 4 bits con grupo 32. Además, cada consulta lee únicamente los 4.096 tokens pasados más relevantes, seleccionados por un indexador ligero que puntúa cada token a partir de una clave de índice en FP8 E4M3; antes de la posición 4.096 se leen todos los tokens. La configuración del 27B usa 24 cabezas de consulta por cada 4 cabezas KV y rangos latentes por capa definidos en `mla_kv_ranks`.

El entrenamiento consistió en destilación on-policy: las capas convertidas se ajustaron para reproducir las salidas del modelo original sobre las propias generaciones del modelo convertido, sin preentrenamiento adicional ni cambios en tokenizador, plantilla de chat o configuración de generación. La especificación byte a byte del formato (tensores, matemática del forward, formatos de caché) está en `FORMAT.md`, y la implementación ejecutable de referencia en `modeling_mallard.py`, cargable con `trust_remote_code=True`. El repositorio incluye además matrices de importancia (imatrix) y divergencia KL medida de cada cuantización respecto a BF16.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat heredada de Qwen3.8-27B.
- Recuperación en contexto largo: RULER a 8k, 32k y 128k con puntuaciones de 99-100 en tareas de aguja, seguimiento de variables y frecuencia de palabras.
- Razonamiento matemático y científico con modo thinking activado y presupuesto de pensamiento largo (hasta 81.920 tokens en las evaluaciones).
- Generación de código: HumanEval+ pass@1 de 94,51 en la comparación publicada.
- Conocimiento general y experto: MMLU-Pro de 83,4.
- Seguimiento de instrucciones con formato: IFEval estricto 89,5 y laxo 95,4.
- Soporte de caché KV comprimida y atención dispersa como capacidades de infraestructura, no de cara al usuario.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 262.144 tokens de contexto y una caché de solo 3,32 GB, el modelo puede ingerir bases de código o manuales completos en una sola pasada sobre una GPU de 24 GB con cuantización UD-Q4_K_XL.
- Asistentes de investigación sobre corpus largos: la recuperación RULER de 99-100 a 128k permite localizar pasajes concretos en actas, informes o papers sin fragmentar el documento.
- Generación de código en pipelines internos: el pass@1 de 94,51 en HumanEval+ y la compatibilidad con llama.cpp facilitan su integración en flujos de revisión y autocompletado, siempre que el inglés sea el idioma de trabajo.
- Despliegue en estaciones de trabajo con GPU de consumo: la combinación de pesos de 4 bits y caché comprimida permite contexto completo en aproximadamente 21 GB, viable en tarjetas de 24 GB.
- Procesamiento por lotes de documentos largos: el menor tamaño de caché multiplica el número de secuencias simultáneas por GPU en comparación con el modelo base, reduciendo coste por token servido.
- Evaluación comparativa de técnicas de compresión de caché: el repositorio incluye imatrix, KL por cuantización y especificación formal, lo que lo convierte en banco de pruebas reproducible para investigar MLA y atención dispersa.
- Razonamiento científico con presupuesto de pensamiento amplio: útil en tareas de química o física donde se acepta latencia alta a cambio de precisión, con la cautela de la caída de 2 puntos en GPQA Diamond.

## Benchmarks y rendimiento

Comparación pareada publicada por el autor, mismas prompts y muestreo, sobre H100 80 GB, thinking activado.

| Área | Benchmark | Qwen3.8-27B | Mallard 1.0-27B |
|---|---|---|---|
| Recuperación en contexto largo | RULER a 8k / 32k / 128k (1.440 filas) | referencia | −1,38 / +8,06 / −0,07 |
| Conocimiento | MMLU-Pro (500) | 80,8 | 83,4 |
| Seguimiento de instrucciones | IFEval (200), estricto / laxo | 94,0 / 97,7 | 89,5 / 95,4 |
| Código | HumanEval+ (164), pass@1 | 91,46 | 94,51 |
| Razonamiento científico | GPQA Diamond (198), presupuesto ~80k | 89,90 | 87,88 |
| Razonamiento matemático | AIME 2025 + 2026 (120), tope 81.920 tokens | 98,33 | 96,67 |

Matices aportados por el autor: la ganancia de +8,06 en RULER a 32k procede en su mayoría de una tarea de extracción de palabras comunes, donde Mallard responde directamente mientras Qwen consume los 256 tokens de respuesta contando; sin esa tarea, los deltas agrupados son +0,71 a 8k y −0,24 a 32k. La pérdida de IFEval estricto (−4,5, 9 prompts netos) corresponde a respuestas completas que omiten una instrucción de formato, no a respuestas truncadas.

## Requisitos de hardware

- VRAM con contexto completo de 262k (pesos más caché, antes de buffers de runtime): ~20,7 GB con UD-Q4_K_XL, ~32,0 GB con Q8_0 y ~57,3 GB con BF16.
- El modelo base con la misma cuantización UD-Q4_K_XL y caché f16 requiere ~34,6 GB; con caché de 8 bits, ~26,5 GB.
- GPU recomendadas: H100 80 GB para las evaluaciones publicadas y BF16; A100 80 GB para Q8_0 con contexto completo; RTX 4090 (24 GB) para UD-Q4_K_XL con contexto completo.
- Cabe en GPU de consumo de 24 GB en cuantización de 4 bits con la ventana completa; en 16 GB encajarían pesos de 4 bits pero no el contexto máximo.
- Opciones de despliegue: transformers con `trust_remote_code=True` (implementación de referencia), llama.cpp y Ollama mediante los GGUF publicados. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Caché KV a 262k | Licencia | Observaciones |
|---|---|---|---|---|---|
| Obit Mallard 1.0-27B | 26,97 mil M | 262.144 | 3,32 GB | Apache 2.0 | Destilado de Qwen3.8-27B con MLA y atención dispersa |
| Qwen3.8-27B | no disponible | 262.144 | 17,18 GB (f16) / 9,13 GB (q8_0) / 4,83 GB (q4_0) | no disponible | Modelo base; mejor IFEval estricto y matemáticas |
| Obit Mallard 1.0-9B | no disponible | no disponible | no disponible | Apache 2.0 | Hermano menor con el mismo diseño, según el autor |

## Limitaciones y advertencias

- Solo inglés: no se declara soporte multilingüe, lo que limita su uso en castellano sin evaluación adicional.
- Seguimiento estricto de instrucciones inferior al base en 4,5 puntos (IFEval estricto), con fallos de formato en respuestas completas.
- Razonamiento matemático y científico difícil por debajo del original: −1,66 puntos en AIME 2025+2026 y −2,02 en GPQA Diamond, con necesidad de presupuestos de pensamiento largos.
- La atención dispersa limita cada consulta a los 4.096 tokens más relevantes; el comportamiento en tareas que requieran agregación global densa no está caracterizado más allá de RULER.
- Requiere `trust_remote_code=True` y un `model_type` propio (`mallard`), por lo que la compatibilidad con motores distintos de transformers y llama.cpp depende de portar `FORMAT.md`.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados no incluyen métricas de factualidad ni de sesgo.
- El repositorio ocupa 253,4 GB, lo que exige planificación de almacenamiento y descarga selectiva de shards o GGUF.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obitresearch/Obit-Mallard-1.0-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo hermano de 9B: https://huggingface.co/obitresearch/Obit-Mallard-1.0-9B
- Página de investigación de Obit Research: https://obitmc.com/research
- Especificación del formato: `FORMAT.md` en el repositorio
- Implementación de referencia: `modeling_mallard.py` en el repositorio
