# pupa-880/punctuation-restoration-small-ascend310b1

## Resumen

`pupa-880/punctuation-restoration-small-ascend310b1` es un paquete de despliegue precompilado que porta el modelo de restauración de puntuación `Horizon-Labs/punctuation-restoration-small` al acelerador Ascend 310B1 (OrangePi AIpro 20T) mediante inferencia de grafo estático con la API `pyacl` y CANN 8.5.0. No es un modelo nuevo: es una conversión de ingeniería del checkpoint original, que a su vez deriva de `jhu-clsp/mmBERT-small` con arquitectura `ModernBertForTokenClassification` y 140M parámetros totales. El paquete incluye el grafo `.om` compilado, los embeddings prenormalizados en FP16 y el tokenizer, pero no los pesos originales de PyTorch.

El problema que resuelve es práctico: ejecutar un modelo de restauración de puntuación multilingüe en hardware de borde Ascend sin depender de `torch` ni de `transformers` en tiempo de ejecución. El autor separa el embedding (98,3M de parámetros, 256k entradas × 384 dimensiones) al CPU mediante `mmap` en FP16, y deja en la NPU solo el tronco ModernBERT de 22 capas más la cabeza de clasificación (~42M de parámetros). Esto reduce la huella del grafo a 86 MB en disco y permite una ventana estática de 512 tokens.

Es relevante para quienes despliegan pipelines de ASR en placas Ascend de bajo consumo, ya que ofrece un artefacto reproducible con sumas SHA256, verificación de determinismo bit a bit y un modo específico para añadir puntuación a listas de palabras con marcas de tiempo sin alterarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT para clasificación de tokens (encoder transformer, atención alterna global/local) |
| Parametros totales | 140M (98,3M embedding + ~42M tronco y cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana estática; en texto se aplica ventana deslizante con `chunk_tokens=400` y `overlap_tokens=50` |
| Tipos de cuantizacion | FP16 (`force_fp16`) en NPU; embeddings prenormalizados en FP16 en CPU |
| Idiomas soportados | 88 idiomas según el modelo upstream (mmBERT); validación en placa limitada a chino, inglés, japonés y mixto zh-en |
| Licencia | Apache 2.0 |
| Formato de pesos | OM (Ascend) + `embed_tokens_fp16.npy`; no incluye safetensors ni GGUF |
| Tamaño del repositorio | 0,3 GB |
| Ventana de atención local | 128 (`|i - j| <= 64`), capa global cada 3 capas |
| Vocabulario | 256.000 tokens, dimensión de embedding 384 |
| Etiquetas de salida | 5 clases de puntuación (`.`, `,`, `?`, `:`, `-`), mapeadas a `。，？：——` en CJK |

## Arquitectura y entrenamiento

El modelo upstream es un `ModernBertForTokenClassification` construido sobre `jhu-clsp/mmBERT-small`. ModernBERT combina capas de atención global con capas de atención deslizante local (ventana de 128 posiciones, es decir, `|i - j| <= 64`), lo que reduce el coste cuadrático en secuencias largas. En esta conversión, ambas modalidades se expresan mediante máscaras aditivas estáticas (`0 / -10000`) dentro del grafo, de modo que no hay que pasar una máscara de 512 × 512 desde el host. La cabeza de clasificación emite una etiqueta por token entre las cinco clases de puntuación soportadas.

La innovación técnica principal del port es de estabilidad numérica. Las activaciones del flujo residual en las capas 11 a 21 alcanzan picos de 2427 a 3031, y un `LayerNorm` nativo en FP16 desbordaría al elevar al cuadrado (3031² ≈ 9,19 × 10⁶, muy por encima de 65504). El autor sustituye todos los `LayerNorm` por un `ScaledLayerNorm` invariante a escala que normaliza primero por el máximo por canal, logrando cero `NaN` en FP16 puro y coincidencia token a token con una referencia FP32 independiente. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; la model card remite al NOTICE del modelo upstream para la procedencia de los datos, que incluye una declaración MIT de mmBERT.

## Capacidades

- Restauración de puntuación en texto sin puntuar: inserta puntos, comas, interrogaciones, dos puntos y guiones.
- Clasificación de tokens por token con etiquetas de puntuación; no genera texto libre.
- Procesamiento multilingüe: 88 idiomas según el modelo base, con mapeo automático de puntuación de ancho completo en chino y japonés.
- Modo de ventana deslizante para textos largos con solapamiento configurable.
- `punctuate_words()`: añade puntuación a listas de palabras con marcas de tiempo de ASR respetando los desplazamientos de caracteres y sin modificar `start`/`end` ni el número de entradas.
- Modo `--only-unpunctuated`: aplica puntuación solo a segmentos largos sin puntuar, útil como red de seguridad en subtítulos.
- No soporta tool calling, function calling, agentes, visión ni audio: es un modelo de clasificación de tokens puro.
- No restaura exclamaciones, comillas ni paréntesis.

## Casos de uso

- Subtitulado automático de ASR: el modo `punctuate_words()` recibe el JSON de palabras con marcas de tiempo y añade puntuación sin tocar los tiempos; en la prueba real con un vídeo chino de 7,5 minutos y 2091 palabras el proceso completo tardó 0,343 s y pasó de 99 a 138 palabras puntuadas.
- Postprocesado de transcripciones largas: con ventana deslizante de 400 tokens y solapamiento de 50 se puede puntuar un documento completo en fragmentos de 512 tokens, adecuado para actas, entrevistas o podcasts.
- Preprocesado para segmentación semántica: la puntuación restaurada sirve como entrada a reglas de división de frases antes de alimentar un LLM o un motor de búsqueda.
- Despliegue en borde con restricciones térmicas y de consumo: la placa OrangePi AIpro 20T con Ascend 310B1 consume 820,97 MB de memoria NPU y carga el modelo en 4,81 s, lo que encaja en dispositivos sin GPU dedicada.
- Pipelines de accesibilidad: generación de subtítulos legibles para vídeos en chino, inglés y japonés en tiempo casi real, dado que una ventana de 512 tokens se resuelve en 156,6 a 158,1 ms.
- Normalización de corpus para entrenamiento: limpieza y puntuación de grandes volúmenes de texto extraído de OCR o de foros antes de indexarlo o fine-tunear otro modelo.
- Integración en sistemas de dictado médico o legal: la determinación bit a bit y la repetibilidad del 100% en tres ejecuciones facilitan auditorías y pruebas de regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de validación en placa son los siguientes:

| Metrica | Valor |
|---|---|
| Coincidencia token a token con referencia FP32 | 698/698 (100,00%) en 6 muestras |
| Determinismo | 100% bit a bit en 3 repeticiones por muestra |
| Latencia por ventana de 512 tokens | 156,6–158,1 ms |
| Latencia en doble ventana (431 tokens) | 316,2 ms |
| Memoria NPU total | 820,97 MB (0,80 GiB) |
| Peso del grafo `.om` | 81,41 MB |
| Embeddings FP16 en CPU | 187,5 MB |
| Carga del modelo | 4,81 s |
| Prueba ASR real (7,5 min, 2091 palabras) | 0,343 s |

Cabe advertir que la coincidencia 698/698 mide equivalencia con la implementación FP32 de referencia, no precisión frente a anotación humana, y que las 6 muestras no equivalen a una evaluación completa de los 88 idiomas.

## Requisitos de hardware

- Acelerador: Ascend 310B1 (OrangePi AIpro 20T) con CANN 8.5.0; otros modelos Ascend requieren recompilar el `.om`.
- Memoria NPU: 820,97 MB con `--disable_reuse_memory=1` (81,41 MB de pesos y 739,57 MB de workspace).
- CPU: aloja el embedding FP16 de 187,5 MB vía `mmap`; se recomienda al menos 512 MB de RAM libre adicional.
- No cabe en GPU de consumo convencional porque el artefacto es un grafo OM específico de Ascend; no hay versión GGUF ni safetensors en este repositorio.
- Despliegue: runtime `pyacl` propio (`acl_punctuate.py`) que solo requiere `acl` del sistema, `numpy` y `tokenizers`; gestión de dependencias con `uv` y Python 3.10 del sistema.
- No compatible con vLLM, llama.cpp, Ollama ni TGI, al no publicarse pesos en formatos estándar.
- Latencia estimada: 156,6–158,1 ms por ventana de 512 tokens; el rendimiento agregado depende del solapamiento y del tamaño de fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| pupa-880/punctuation-restoration-small-ascend310b1 | 140M | 512 tokens por ventana | 88 (validado en 3) | Apache 2.0 | OM para Ascend 310B1 |
| Horizon-Labs/punctuation-restoration-small | 140M | 512 tokens | 88 | Apache 2.0 | PyTorch / Transformers |
| jhu-clsp/mmBERT-small | ~140M | 8192 tokens (modelo base) | 1830+ según mmBERT | no disponible en la información | PyTorch / Transformers |

La comparación con alternativas de restauración de puntuación de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo predice cinco clases de puntuación; no restaura exclamaciones, comillas ni paréntesis.
- No corrige palabras omitidas por el ASR ni realinea marcas de tiempo desincronizadas; esas tareas requieren VAD y re-reconocimiento.
- La validación en placa cubre 6 muestras y un JSON de ASR real; no se ha ejecutado la evaluación completa de 88 idiomas (FLORES/FLEURS) sobre el hardware.
- Riesgo de alucinación bajo en sentido generativo, pero la puntuación insertada puede no coincidir con la segmentación semántica esperada por un humano.
- El código y la documentación del port fueron generados en gran parte por modelos Gemini y ChatGPT con revisión humana limitada, según advierte el propio autor; conviene auditar antes de producción.
- El artefacto `.om` está atado a Ascend 310B1 y CANN 8.5.0; no es portable a otras versiones sin recompilación.
- El paquete no incluye los pesos PyTorch originales, por lo que no se puede recargar con `AutoModel` ni reexportar sin descargar el checkpoint upstream.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE del modelo upstream.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/pupa-880/punctuation-restoration-small-ascend310b1
- Modelo upstream: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Revisión fijada del upstream: https://huggingface.co/Horizon-Labs/punctuation-restoration-small/blob/23399c0377ed6202a3b8a79265087db6f92bafc8/README.md
- Código fuente (commit fijado): https://github.com/pupa880/orangepi-ascend310b-asr/tree/e00696879abf1008d56692f129e6add79d1333f0/punctuation-restoration-small
- Notas sobre漏字 y marcas de tiempo: https://github.com/pupa880/orangepi-ascend310b-asr/blob/e00696879abf1008d56692f129e6add79d1333f0/cohere-transcribe-2/README.md
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-small
