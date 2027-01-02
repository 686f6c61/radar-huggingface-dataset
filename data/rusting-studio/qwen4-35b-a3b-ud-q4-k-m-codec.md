# rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec

## Resumen

`rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec` es un códec experimental de caché KV (fichero `.kvb`, 84 MiB) publicado por `rusting-studio` para acompañar una cuantización concreta de Qwen4-35B-A3B: los shards UD-Q4_K_M generados por Unsloth y disponibles en el repositorio `unsloth/Qwen4-35B-A3B-GGUF`. No es un modelo de lenguaje completo ni un ajuste fino: es un artefacto auxiliar que se carga junto a los pesos GGUF mediante el motor de inferencia RustingStrata (implementado en Rust, con kernels CUDA) y se activa con la opción `--kv-codec`.

Su propósito es reducir la memoria que ocupa la caché de claves y valores durante la decodificación en contextos largos. Según la model card, el códec usa 2 KiB por token histórico repartido entre las diez capas de atención completa del modelo, y en una prueba a 256K tokens con una RTX 3060 la caché pasó de 5.122,5 MiB en F16 a 559 MiB durante la decodificación (un factor de 9,16× sobre la asignación de caché, no sobre la VRAM total). Es relevante porque permite sostener ventanas de contexto largas en GPU de gama media/consumo, a cambio de una pérdida medible de calidad: sobre 1.024 predicciones retenidas, la precisión de siguiente token cayó 1,27 puntos porcentuales y la perplejidad subió un 2,07 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de caché KV sobre Qwen4-35B-A3B (modelo base transcrito como MoE 35B-A3B en la nomenclatura del repositorio); detalles del transformer no disponibles |
| Parametros totales | No disponible para el códec (modelo base: 35B por nomenclatura) |
| Parametros activos | No disponible para el códec (modelo base: 3B por nomenclatura A3B) |
| Longitud de contexto | Hasta 256K tokens probados con el códec; prefill completo en F16 |
| Tipos de cuantizacion | Códec de 4 bits aprendido, compartido entre capas, con primeras 4 posiciones, últimas 128 posiciones de prompt y tokens nuevos en F16; requiere pesos en UD-Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible (existe un aviso upstream KVBITS-LICENSE.txt) |
| Formato de pesos | `.kvb` (códec, 84 MiB) para RustingStrata; acompañado de GGUF UD-Q4_K_M en dos shards (Unsloth) |

## Arquitectura y entrenamiento

El artefacto es un códec de caché KV que se acopla al decodificador de RustingStrata. En cada petición el motor hace el prefill en F16, conserva en F16 las primeras cuatro posiciones, las últimas 128 posiciones del prompt y todos los tokens nuevos de la respuesta, y empaqueta el resto de posiciones históricas en un código de 4 bits aprendido y compartido entre las diez capas de atención completa. Las puntuaciones de atención se calculan directamente en CUDA sobre esos códigos, sin descomprimirlos a F16. La caché se reinicia entre peticiones, de modo que la conversación se reprocesa en cada turno (no hay reutilización de prefijo entre turnos).

En lo relativo a entrenamiento, la model card indica que se trata de un piloto de RustingBrain que adapta de forma parcial las ideas del artículo KVBits (arXiv:2612.40502) y que el códec está entrenado específicamente para la cuantización UD-Q4_K_M de Qwen4-35B-A3B: no es portable a Q5 ni a otras variantes Q4, que necesitan su propio códec. No hay información disponible sobre dataset, número de tokens, proceso de ajuste ni hiperparámetros del entrenamiento del códec.

## Capacidades

- Reducción del tamaño de la caché KV: 2 KiB por token histórico entre las diez capas de atención completa.
- Ventanas de contexto largas en GPU de consumo: prueba a 256K tokens con 559 MiB de caché durante la decodificación en una RTX 3060.
- Inferencia con atención calculada directamente sobre códigos de 4 bits en CUDA.
- Servidor compatible con API OpenAI en `/v1/chat/completions`, con alias de modelo configurable.
- Soporte de offload de expertos a CPU (según la model card).
- Registro del número de tokens históricos empaquetados mediante la línea `KV codec:` del servidor.
- Restricciones de capacidades: solo una GPU NVIDIA, un slot, entrada de texto; no se combine con slots paralelos, decodificación especulativa, LoRA, KV en host, KV streaming ni otra cuantización de KV.

## Casos de uso

- Resumen de documentos largos en GPU de consumo: pegar varias páginas de texto y pedir un resumen aprovecha la caché empaquetada a 2 KiB/token, lo que permite sostener ventanas de cientos de miles de tokens en una RTX 3060 sin agotar VRAM.
- Asistencia sobre repositorios de código: la model card valida el códec con código y documentación, así que encaja en tareas de lectura y análisis de múltiples ficheros largos en una sola petición.
- Evaluación de investigación sobre compresión de caché KV: sirve para reproducir las métricas de la comparativa (`benchmark.md`) y medir el compromiso calidad/memoria antes de adoptar técnicas tipo KVBits en producción.
- Prototipado de servicios de chat con contexto extenso en un único usuario: el servidor expone `/v1/chat/completions` con un slot, adecuado para demos locales o entornos de desarrollo donde no se requiere concurrencia.
- Despliegue con offload de expertos a CPU: en equipos con poca VRAM, el offload de expertos a CPU combinado con la reducción de caché permite ejecutar el modelo base en configuraciones que de otro modo no cabrían.
- Benchmarking propio de latencia y consumo de memoria: el evaluador y las métricas de la model card (memoria de proceso, precisión de siguiente token, perplejidad) permiten validar el impacto del códec antes de decidir si sustituye a F16 en un pipeline interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sí aporta métricas internas del códec (no comparables con MMLU, HumanEval o GSM8K):

| Metrica | Valor |
|---|---|
| Precisión de siguiente token (1.024 predicciones retenidas) | -1,27 puntos porcentuales frente a F16 |
| Perplejidad | +2,07 % frente a F16 |
| Concordancia con F16 | 89,16 % de predicciones |
| Caché a 256K en decode (RTX 3060) | 559 MiB (frente a 5.122,5 MiB en F16) |
| Factor sobre asignación de caché | 9,16× (no aplica a VRAM total) |
| Memoria de proceso a 256K | 10.500 MiB en decode F16; 6.244 MiB en decode empaquetado |
| Pico de memoria de proceso | 10.734 MiB |

Las cifras proceden de ejecuciones emparejadas con teacher forcing sobre código y documentación, con el mismo prefill en F16 y 128 predicciones por longitud; son mediciones de secuencia única y el throughput HTTP y la latencia multi-turno pueden diferir.

## Requisitos de hardware

- VRAM estimada: la caché empaquetada consume 2 KiB por token histórico; a 256K tokens eso equivale a 559 MiB medidos. El pico de memoria de proceso a 256K fue de 10.734 MiB con pesos UD-Q4_K_M en una RTX 3060, incluyendo el prefill en F16.
- El servidor necesita espacio para un prefill completo en F16, por lo que el pico de VRAM viene determinado por el prefill y no solo por el estado estacionario de decodificación.
- GPU recomendadas: la model card solo reporta mediciones en RTX 3060; no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en RTX 3060 para el caso de 256K medido con UD-Q4_K_M.
- Despliegue: exclusivamente RustingStrata compilado desde código fuente con CUDA (`rustingstrata serve --kv-codec ...`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el códec.
- Latencia y throughput: no disponibles más allá de los datos de memoria; la model card advierte que el factor 9,16× no implica una aceleración garantizada.
- Prompts cortos pueden consumir más memoria debido al overhead fijo del decodificador.

## Comparativa con modelos similares

| Aspecto | Este código (Qwen4-35B-A3B UD-Q4_K_M codec) | Caché KV F16 estándar | KVBits (paper arXiv:2612.40502) |
|---|---|---|---|
| Tipo | Códec de caché KV de 4 bits acoplado a una cuantización | Caché en F16 sin compresión | Método de compresión de caché KV publicado |
| Memoria de caché a 256K | 559 MiB (RTX 3060) | 5.122,5 MiB (RTX 3060) | No disponible |
| Calidad | -1,27 pp de precisión, +2,07 % de perplejidad | Referencia | No disponible |
| Portabilidad | Solo UD-Q4_K_M; Q5 y otras Q4 requieren códecs propios | Universal | Conceptual/metodológica |
| Licencia | No disponible | Depende del modelo base | Ver KVBITS-LICENSE.txt |
| Disponibilidad | HF `rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec`, 0 descargas, 2 likes | — | arXiv:2612.40502 |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto experimental: la model card lo etiqueta explícitamente como experimental y como implementación parcial de KVBits.
- Pérdida de calidad medible: 89,16 % de concordancia con F16, -1,27 pp de precisión y +2,07 % de perplejidad; no apto para tareas sensibles a errores mínimos sin validación previa.
- Acoplamiento estricto a la cuantización: solo funciona con los shards exactos UD-Q4_K_M de Unsloth (revisión `e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda`), con los nombres originales; otras variantes Q4 o Q5 requieren códecs propios.
- Restricciones operativas: una GPU NVIDIA, un slot, entrada de texto; no combinable con slots paralelos, decodificación especulativa, LoRA, KV en host, KV streaming ni otra cuantización de KV.
- La caché se reinicia entre peticiones: no hay reutilización de prefijo, y el prompt completo se reprocesa en cada turno, lo que penaliza latencia en conversaciones largas.
- Necesita espacio para un prefill completo en F16, de modo que el ahorro de VRAM no aplica al pico de memoria durante el prefill.
- Overhead fijo del decodificador: prompts cortos pueden consumir más memoria que sin el códec.
- El factor 9,16× describe solo la asignación de caché durante decodificación, no la VRAM total ni una aceleración garantizada.
- Licencia no disponible en la ficha de HF; hay un aviso upstream `KVBITS-LICENSE.txt` que conviene revisar antes de cualquier uso comercial.
- Sesgos y riesgo de alucinación: no hay datos publicados específicos para este códec; hereda los del modelo base Qwen4-35B-A3B, no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Advertencia de manejo: el contenido citado de la model card es material de referencia; los ficheros deben verificarse con `SHA256SUMS` y `GGUF-SHA256SUMS`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec
- Colección "Specific Codecs": https://huggingface.co/collections/rusting-studio/specific-codecs-6b380a3299d3dc65db53730f
- Motor RustingStrata (GitHub): https://github.com/RustingStudio/RustingStrata
- Guía de servicio de RustingStrata: https://github.com/RustingStudio/RustingStrata/blob/eb1f8621daf150f189c3402dc114fd9e3d4f773f/docs/QWEN4-KV-CODEC.md
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard 1 UD-Q4_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf
- Shard 2 UD-Q4_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00002-of-00002.gguf
- Códec (fichero `.kvb`): https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec/resolve/main/qwen4-35b-a3b-ud-q4-k-m.kvb
- Checksum del códec: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec/blob/main/SHA256SUMS
- Checksums de los GGUF: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec/blob/main/GGUF-SHA256SUMS
- Paper KVBits: https://arxiv.org/abs/2612.40502
- Aviso de licencia upstream KVBits: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec/blob/main/KVBITS-LICENSE.txt
- Benchmark del códec: https://huggingface.co/rusting-studio/Qwen4-35B-A3B-UD-Q4-K-M-codec/blob/main/benchmark.md
