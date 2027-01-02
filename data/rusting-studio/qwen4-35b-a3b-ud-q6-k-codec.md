# rusting-studio/Qwen4-35B-A3B-UD-Q6-K-codec

## Resumen

Qwen4-35B-A3B-UD-Q6-K-codec es un artefacto complementario publicado por rusting-studio: un codec de KV cache de 84 MiB (`.kvb`) diseñado específicamente para funcionar con los shards GGUF UD-Q6_K del modelo Qwen4-35B-A3B de Unsloth. No es un modelo de pesos completo, sino un añadido experimental que comprime el estado de atención histórico a 2 KiB por token en diez capas de atención, reduciendo la memoria de decodificación a 64K de contexto de 1282,5 MiB a 175 MiB, con un coste de velocidad medido de 30,1 a 28,8 tokens/s en una RTX 5060 Ti.

El componente se ejecuta en el servidor RustingStrata v1.9.6 (Linux y Windows x86-64, backends CUDA y Vulkan) y aplica ideas del artículo KVBits (arXiv:2612.40502). La precisión de predicción del siguiente token se mantiene prácticamente idéntica a F16 (2829/3456 frente a 2830/3456 en la evaluación extendida), con un aumento de perplejidad del 2,24%. La relevancia ahora: abre la puerta a inferencia con ventanas largas en GPU de gama consumidora sin recurrir a offloading agresivo.

El modelo subyacente Qwen4-35B-A3B es una arquitectura MoE de 35B parámetros totales y 3B activos, cuyos datos de arquitectura, entrenamiento e idiomas no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del modelo base A3B), transformer con atención por capas; se comprime la KV cache en 10 capas de atención |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 64K validado en mediciones del autor; el servidor soporta `--ctx` configurable (ejemplo documentado: 8192) |
| Tipos de cuantizacion | Pesos: UD-Q6_K (formato destinado); KV cache: Q8 (prefill por defecto), Q4, F16; codec propiamente dicho: códigos aprendidos de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para aportes originales de RustingStudio, con términos adicionales de KVBits (apache-2.0-with-kvbits-terms) |
| Formato de pesos | El codec se distribuye como `.kvb`; el modelo base como GGUF en dos shards (UD-Q6_K-00001-of-00002 y UD-Q6_K-00002-of-00002) |

## Arquitectura y entrenamiento

El codec es una implementación parcial del método KVBits (arXiv:2612.40502). Mantiene en F16 las primeras 4 y las últimas 128 posiciones de la secuencia de prompt, así como todos los tokens de respuesta. Los tokens históricos más antiguos se almacenan mediante un código aprendido de 4 bits compartido entre capas; las operaciones de atención de CUDA o Vulkan leen directamente esos códigos sin materializar una copia F16 intermedia. El encoder procesa el prompt en mosaicos (tiles) y es compatible con prefill en Q8, Q4 o F16. La compresión se limita a diez capas de atención y produce 2 KiB por token histórico.

El modelo base Qwen4-35B-A3B y su entrenamiento no están descritos en la información disponible (número de tokens, composición del dataset, RLHF/DPO, decodificación especulativa). El codec no es entrenado por el autor desde cero: se requiere emparejarlo con una cuantización exacta (UD-Q6_K de Unsloth, revisión `e1bd2361...`); variantes Q4 u otras Q6 necesitan sus propios codecs. Está etiquetado como experimental y soporta un único slot, un único GPU y texto plano.

## Capacidades

- Inferencia de texto con el modelo base Qwen4-35B-A3B vía servidor compatible con `/v1/chat/completions` (API estilo OpenAI).
- Reducción de memoria de KV cache a 2 KiB por token histórico en 10 capas de atención: de 1282,5 MiB a 175 MiB a 64K.
- Prefill seleccionable en F16, Q8 (por defecto) o Q4 mediante `--kv` para equilibrar memoria y fidelidad.
- Atención que consume códigos de 4 bits directamente en kernels CUDA y Vulkan.
- Soporte de `--kv-host` en CUDA durante el prefill (hospedaje en memoria del sistema).
- Offload de expertos a CPU para ejecución de MoE en memoria limitada.
- Ejecución en Windows y Linux x86-64 mediante binarios RustingStrata v1.9.6.
- Incompatibilidades explicitas: decodificación especulativa, LoRA y KV streaming deben permanecer desactivados. Un solo slot simultáneo.
- Tool calling, agentes, visión, audio, matemáticas, código o capacidades multilingües: no disponible en la información proporcionada (depende del modelo base y no se documentan aquí).

## Casos de uso

- Resumen de documentos largos en GPU consumidora: a 64K, la KV cache en decodificación baja de 1282,5 MiB a 175 MiB, permitiendo procesar prompts extensos en tarjetas con 8-16 GB sin recurrir a offloading del modelo.
- Servidores personales de chat con contexto de varias páginas: el ejemplo oficial pide pegar varias páginas y solicitar un resumen, validando el codec en despliegue local con `--ctx 8192` o superior.
- Despliegue en Windows de escritorio con una RTX 5060 Ti: el servidor nativo (binario único) y el rendimiento medido (28,8 tokens/s con codec frente a 30,1 sin él) lo hacen apto para asistentes locales interactivos.
- Investigación experimental sobre compresión de KV cache: el codec permite reproducir el número de tokens empaquetados (`KV codec:` en el log) y comparar fidelidad (perplejidad +2,24%) frente a F16 en pipelines de evaluación reproducibles.
- Pruebas en AMD con backend Vulkan: aunque el autor indica que la validación en AMD es todavía necesaria, la ruta Vulkan está habilitada para Q4, útil como base para pruebas de portabilidad.
- Ejecución en configuraciones con poca VRAM: el soporte de offload de expertos a CPU combinado con la cache comprimida permite levantar Qwen4-35B-A3B en equipos donde no cabría en memoria de GPU con KV cache F16.
- Evaluación de cuantización: comparar el impacte de prefill Q8/Q4/F16 (`--kv`) sobre calidad de respuesta en un corpus controlado antes de fijar parámetros en producción.

## Benchmarks y rendimiento

Datos publicados por el autor (Windows, CUDA, prefill F16 a 2K, 16K y 64K):

| Metrica | Codec Q6 | Referencia F16 | Diferencia |
|---|---|---|---|
| KV cache a 64K | 175 MiB | 1282,5 MiB | -86,3% |
| Velocidad de decodificación (RTX 5060 Ti) | 28,8 tok/s | 30,1 tok/s | -4,3% |
| Aciertos en predicción del siguiente token (3 pasajes, 384 predicciones) | 253/384 | 257/384 | -4 aciertos |
| Aciertos en evaluación extendida (3456 predicciones, ambas series) | 2829/3456 | 2830/3456 | -1 acierto |
| Perplejidad | +2,24% respecto a F16 | base | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible de forma explícita; pesos UD-Q6_K de un MoE 35B-A3B más 175 MiB de KV cache a 64K y 1282,5 MiB sin codec.
- GPU recomendadas: RTX 5060 Ti fue el hardware de medición del autor; también se mencionan pruebas con CUDA y Vulkan (Vulkan probado con Q4 sobre NVIDIA).
- ¿Cabe en GPU de consumo? Sí, al menos en RTX 5060 Ti con CUDA según los datos del README.
- Despliegue: servidor `rustingstrata` v1.9.6 (Linux x86-64 o Windows x86-64). No se mencionan vLLM, llama.cpp, Ollama o TGI como soportados.
- Parámetros de ejecución relevantes: `--kv q8|q4|f16`, `--kv-codec`, `--ctx`, `--backend vulkan`, `--kv-host` (CUDA prefill); un GPU, un slot, texto plano.
- Latencia y throughput: 28,8 tok/s en decodificación con codec a 64K (RTX 5060 Ti); throughput de prefill no disponible.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-UD-Q6-K-codec | UD-Q6_K sin codec (Unsloth) | KVBits (paper original) |
|---|---|---|---|
| Que es | Codec KV de 84 MiB para Qwen4-35B-A3B | Pesos GGUF UD-Q6_K en 2 shards | Método de compresión de KV cache |
| Parametros | Igual que el modelo base (35B/3B activos) | 35B/3B | No aplica |
| Contexto | Hasta 64K validado | Limitado por la cache F16 en VRAM | No disponible |
| Memoria KV a 64K | 175 MiB | 1282,5 MiB | No disponible |
| Rendimiento | 28,8 tok/s (-4,3%) | 30,1 tok/s | No disponible |
| Licencia | Apache-2.0 + términos KVBits | Licencia del modelo base | Consultar paper |
| Disponibilidad | Hugging Face, repo rusting-studio | Hugging Face, repo unsloth | arXiv:2612.40502 |

Otras alternativas de la misma categoría (otros codecs específicos de rusting-studio u otros servicios de compresión de KV) no están detalladas en la información disponible.

## Limitaciones y advertencias

- Etiquetado como `experimental`: no es un modelo autónomo, requiere emparejarlo con los shards exactos UD-Q6_K de Unsloth (revisión `e1bd2361...`); Q4 u otras Q6 necesitan sus propios codecs.
- Pérdida de fidelidad: perplejidad +2,24% frente a F16; la evaluación de siguiente token da 2829/3456 frente a 2830/3456, pero la compresión puede afectar tareas sensibles a la atención de largo alcance.
- Restricciones operativas explícitas: un solo GPU, un solo slot, entrada solo de texto; decodificación especulativa, LoRA y KV streaming deben quedar desactivados.
- Prompts cortos pueden costar más memoria con el codec; con `--kv-codec`, el servidor reprocesa la conversación en cada turno.
- Prefill por defecto a Q8 (no F16): para reproducir las mediciones originales hay que añadir `--kv f16`.
- Soporte Vulkan parcial: se probó con Q4 sobre NVIDIA; la validación en AMD está pendiente según el propio autor.
- Licencia híbrida: Apache-2.0 para aportes de RustingStudio más términos adicionales de KVBits que restringen derivados; revisar `LICENSE.md` antes de redistribuir o uso comercial derivado.
- Sesgos y riesgos de alucinación del modelo base Qwen4-35B-A3B: no disponible en la información proporcionada.
- Idiomas soportados no documentados en la ficha; asumir los del modelo base sin garantía.
- Repositorio de 0,1 GB y 0 descargas en el momento de redactar: ecosistema muy incipiente, sin comunidad que valide resultados de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q6-K-codec
- Repositorio RustingStrata: https://github.com/RustingStudio/RustingStrata
- Guía de serving QWEN4-KV-CODEC: https://github.com/RustingStudio/RustingStrata/blob/v1.9.6/docs/QWEN4-KV-CODEC.md
- Releases RustingStrata v1.9.6: https://github.com/RustingStudio/RustingStrata/releases/download/v1.9.6/rustingstrata-linux-x86_64 (Linux) y https://github.com/RustingStudio/RustingStrata/releases/download/v1.9.6/rustingstrata-windows-x86_64.exe (Windows)
- Colección de codecs específicos: https://huggingface.co/collections/rusting-studio/specific-codecs-6b380a3299d3dc65db53730f
- Codec .kvb: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q6-K-codec/resolve/main/qwen4-35b-a3b-ud-q6-k.kvb
- Shard 1 del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-Q6_K/Qwen4-35B-A3B-UD-Q6_K-00001-of-00002.gguf
- Shard 2 del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-Q6_K/Qwen4-35B-A3B-UD-Q6_K-00002-of-00002.gguf
- Paper KVBits: https://arxiv.org/abs/2612.40502
- Checksums: SHA256SUMS y GGUF-SHA256SUMS en el repositorio del codec
- Licencias y avisos: LICENSE.md, Apache-2.0.txt, KVBITS-LICENSE.txt
- Documentos de benchmark y figuras: benchmark.md, comparison.png, accuracy.png, prefill.png
