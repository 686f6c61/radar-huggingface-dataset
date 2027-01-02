# rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec

## Resumen

`rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec` no es un modelo de lenguaje independiente, sino un codec de memoria KV cache específico para la cuantización UD-Q5_K_M del modelo Qwen4-35B-A3B en formato GGUF de Unsloth. Lo publica el usuario rusting-studio dentro de su colección de codecs para RustingStrata, una librería de inferencia en Rust con backend CUDA. Su función es comprimir el KV cache histórico de las capas de atención para reducir drásticamente la memoria necesaria en decodificación con contextos largos.

El codec almacena los tokens históricos con un código aprendido de 4 bits compartido entre diez capas de atención, manteniendo en F16 las primeras cuatro posiciones, las 128 posiciones más recientes del prompt y todos los tokens nuevos de la respuesta. Según la model card, esto equivale a unos 2 KiB por token histórico; a 256K de contexto la caché de decodificación pasa de 5.122,5 MiB a 559 MiB, con una caída mínima de velocidad en una RTX 5060 Ti (de 29,33 a 28,70 tokens/s).

Es relevante porque ataca uno de los cuellos de botella principales de los modelos MoE grandes servidos en GGUF (memoria del KV cache), aunque se trata de un piloto experimental con restricciones importantes: solo funciona con un slot, texto, una GPU NVIDIA y la cuantización exacta UD-Q5_K_M. El repo pesa 0,1 GB y contiene únicamente el artefacto del codec (84 MiB) más sumas de comprobación, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al artefacto (codec de KV cache para un modelo base MoE transformer; el modelo base es Qwen4-35B-A3B, detalles no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible para el codec; el modelo base es de 35B (nombre), parametros exactos no disponibles |
| Parametros activos | No disponible para el codec; el modelo base es de 3B activos (nombre), detalles no disponibles |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card cita experimentos a 256K con el modelo base) |
| Tipos de cuantizacion | No aplica al codec; el codec esta asociado exclusivamente a la cuantizacion UD-Q5_K_M (GGUF) del modelo base |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (existe un aviso KVBITS-LICENSE.txt referenciado en la model card) |
| Formato de pesos | No aplica (el codec es un fichero `.kvb` de 84 MiB); el modelo base en GGUF (dos shards) |

## Arquitectura y entrenamiento

El artefacto es un codec de memoria KV cache para RustingStrata, que durante el prefill computa cada prompt en F16. En la decodificación, las primeras cuatro posiciones, las últimas 128 posiciones del prompt y todos los tokens de la respuesta se mantienen en F16; las posiciones más antiguas comparten un código aprendido de 4 bits entre capas. Las puntuaciones de atención CUDA operan directamente sobre esos códigos. El servidor reinicia la caché entre peticiones, por lo que reprocesa la conversación completa en cada turno.

El diseño adapta ideas del paper KVBits (arXiv:2612.40502) y es una implementación parcial del mismo. No hay información sobre el entrenamiento del codec en la información proporcionada (tamaño del conjunto de calibración, método de optimización, etc.). El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales y 3B activos según su nombre; su arquitectura, datos de entrenamiento y post-entrenamiento no se detallan en la información disponible.

## Capacidades

- Compresión del KV cache histórico a ~2 KiB por token en diez capas de atención.
- Reducción drástica de memoria en contextos largos: de 5.122,5 MiB a 559 MiB a 256K de contexto (datos del autor).
- Aceleración de la atención sobre los códigos de 4 bits directamente en CUDA (sin descompresión previa).
- Compatibilidad con offload de expertos a CPU.
- Mantenimiento de las posiciones recientes y del prompt actual en precisión F16 para preservar calidad en la ventana activa.
- Sumas de comprobación SHA-256 publicadas para el codec (`.kvb`) y para ambas shards GGUF.

## Casos de uso

- Resumen de documentos largos en local: cargar un modelo Qwen4-35B-A3B cuantizado a Q5_K_M y procesar prompts de hasta 256K tokens sin que el KV cache agote los 16 GB de VRAM. El codec rebaja la memoria de decodificación de ~5,1 GiB a ~0,56 GiB en ese escenario.
- Asistencia sobre e-mails o artículos extensos en una GPU de gama media-alta (RTX 5060 Ti): mantener la ventana activa en F16 y el resto comprimido, con una caída de velocidad de solo ~2 % (29,33 → 28,70 tok/s según la model card).
- Evaluación experimental de técnicas de compresión de KV cache: servir peticiones de decodificación con `--kv-codec` y comparar precisión de next-token frente a la referencia F16.
- Pruebas de calidad de codecs de cuantización: el benchmark adjunto (`. /benchmark.md`) permite reproducir la evaluación de 1.024 tokens de next-token (666/1.024 frente a 673/1.024 en F16).
- Servicios de chat single-user en local: con un slot, un solo usuario y GPU NVIDIA, el codec mantiene sesiones de decodificación con menor footprint.
- Integración en pipelines de prototipado de RustingStrata: usar el snippet de `rustingstrata serve` para validar cuántos tokens históricos se empaquetan en el log.

## Benchmarks y rendimiento

| Metrica | Codec UD-Q5_K_M (4 bits) | Referencia F16 | Fuente |
|---|---|---|---|
| Memoria KV cache a 256K | 559 MiB | 5.122,5 MiB | Model card |
| Velocidad de decode (RTX 5060 Ti) | 28,70 tok/s | 29,33 tok/s | Model card |
| Next-token accuracy (muestra de 1.024) | 666 aciertos | 673 aciertos | Model card |
| Bytes por token historico | ~2 KiB | — | Model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible, ni para el codec ni para el modelo base Qwen4-35B-A3B.

## Requisitos de hardware

- GPU NVIDIA con CUDA (único backend soportado por la model card); no se describen backends CPU, AMD o Apple.
- VRAM estimada: el codec añade ~84 MiB de artefacto y ~2 KiB por token histórico. El modelo base (Qwen4-35B-A3B en UD-Q5_K_M) requiere el resto; no se detalla el consumo total en la información disponible.
- GPU recomendadas por el autor: RTX 5060 Ti (donde probó 28,70 tok/s). No se mencionan A100, H100 ni RTX 4090.
- CABE en consumer GPU tipo RTX 5060 Ti (16 GB) siempre que se trabaje con el KV cache comprimido y las shards Q5_K_M; en otros modelos no hay datos.
- Opciones de despliegue: exclusivamente `rustingstrata serve --kv-codec ...` con RustingStrata compilado desde código. No se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Restricciones de despliegue: un solo slot, un solo usuario, entrada de texto, sin decodificación especulativa, LoRA, host KV, KV streaming ni otra cuantización KV paralela. Offload de expertos a CPU permitido.
- Prefill: sigue requiriendo la caché F16 completa (no se comprime durante el prefill), por lo que la memoria pico en esa fase es mayor.
- Latencia y throughput estimados: 29,33 → 28,70 tok/s en RTX 5060 Ti. No se publica latencia de prefill.

## Comparativa con modelos similares

| Aspecto | Este codec (rusting-studio) | KVBits (paper de referencia) | KV cache F16 estandar |
|---|---|---|---|
| Naturaleza | Codec 4 bits para UD-Q5_K_M en RustingStrata | Paper con metodologia general | Caché sin comprimir |
| Memoria a 256K | 559 MiB | No disponible | 5.122,5 MiB |
| Ancho de bits | 4 bits compartidos entre 10 capas | No disponible en la informacion proporcionada | 16 bits |
| Precisión next-token (1.024) | 666 (F16: 673) | No disponible | 673 |
| Throughput | 28,70 tok/s | No disponible | 29,33 tok/s |
| Licencia | No disponible | Aviso KVBITS-LICENSE.txt referenciado | No aplica |

No se dispone de otros codecs comparables publicados por terceros en la información proporcionada.

## Limitaciones y advertencias

- Implementación parcial de KVBits: solo comprime 10 capas de atención y no durante el prefill (la caché F16 se necesita completa en esa fase).
- Restricción a un solo slot y a un solo usuario; no apto para servidores multiusuario.
- Solo texto: sin soporte declarado de visión, audio ni multimodal.
- Incompatible con decodificación especulativa, LoRA, host KV, KV streaming, cuantizaciones KV adicionales y despliegue en varios slots en paralelo.
- Exclusivo de CUDA en GPU NVIDIA y de la cuantización UD-Q5_K_M exacta (dos shards con nombres originales); otros GGUF requieren codecs propios.
- Posible empeoramiento en prompts cortos por el overhead fijo del decodificador.
- Precisión de next-token medida en una muestra pequeña (1.024 tokens): el error (7 aciertos de diferencia) no permite conclusiones robustas.
- Estado experimental: descargas 0, solo 1 like, librería `rustingstrata` poco extendida y sin pipeline declarado.
- Licencia no disponible explícita en el repo: hay que consultar el `KVBITS-LICENSE.txt` del upstream antes de uso comercial.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible.
- El servidor reinicia la caché en cada petición, por lo que el coste de prefill se repite en conversaciones multi-turno.
- Todos los datos numéricos citados corresponden a la model card del autor y no han sido replicados independientemente.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec
- Colección de codecs: https://huggingface.co/collections/rusting-studio/specific-codecs-6b380a3299d3dc65db53730f
- Repositorio RustingStrata: https://github.com/RustingStudio/RustingStrata
- Guía de serving del codec: https://github.com/RustingStudio/RustingStrata/blob/eb1f8621daf150f189c3402dc114fd9e3d4f773f/docs/QWEN4-KV-CODEC.md
- Guía de desarrollo: https://github.com/RustingStudio/RustingStrata#development
- Paper KVBits: https://arxiv.org/abs/2612.40502
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard 1: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-Q5_K_M/Qwen4-35B-A3B-UD-Q5_K_M-00001-of-00002.gguf
- Shard 2: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-Q5_K_M/Qwen4-35B-A3B-UD-Q5_K_M-00002-of-00002.gguf
- Codec .kvb descargable: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec/resolve/main/qwen4-35b-a3b-ud-q5-k-m.kvb
- Sumas SHA-256 del codec: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec/blob/main/SHA256SUMS
- Sumas SHA-256 de los GGUF: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec/blob/main/GGUF-SHA256SUMS
- Aviso de licencia KVBits: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q5-K-M-codec/blob/main/KVBITS-LICENSE.txt
