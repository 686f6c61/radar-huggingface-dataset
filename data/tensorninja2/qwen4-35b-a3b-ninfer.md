# tensorninja2/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) híbrido y multimodal desarrollado por el equipo Qwen (Alibaba), distribuido originalmente en Hugging Face bajo licencia Apache 2.0. La variante aquí documentada, `tensorninja2/Qwen4-35B-A3B-NInfer`, no es un checkpoint estándar sino un artefacto en formato nativo `.ninfer` generado por el motor de inferencia NInfer-4090, un runtime en C++/CUDA optimizado para ejecutar el modelo completo en una única NVIDIA RTX 4090.

El modelo combina 40 capas con 10 capas de atención dispersa (sparse attention guiada por un indexer) y 30 capas de Gated DeltaNet, enrutando cada token a 8 de 256 expertos más un experto compartido, con aproximadamente 3.000 millones de parámetros activos por token sobre un total de 35.000 millones. Incorpora además un flujo residual de cuatro vías (hyper-connections), una tabla de embeddings de n-gramas y una capa MTP (multi-token prediction) para decodificación especulativa.

La relevancia de esta ficha reside en que demuestra la viabilidad de servir un modelo MoE multimodal de 35B con contexto de 262.144 tokens en hardware de consumo, mediante cuantización mixta (4/5/8 bits) y un motor especializado. El artefacto ocupa 31,34 GiB y mantiene una calidad de cuantización comparable a las variantes GGUF de Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (10 capas de sparse attention + 30 capas Gated DeltaNet), con hyper-connections de 4 vías y capa MTP |
| Parámetros totales | ~35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B por token (8 de 256 expertos + experto compartido) |
| Longitud de contexto | 262.144 tokens (configurado en `--max-context`) |
| Tipos de cuantización | Mixta: expertos enrutados gate/up en 4 bits (`NL4B256_F16S`), down en 5 bits (`Q5G64_F16S`), proyecciones densas en 8 bits (`W8G32_F16S`), tabla n-gram en 4 bits (`Q4G64_F16S`), Vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto nativo de NInfer-4090; no es safetensors ni GGUF) |
| Tamaño del artefacto | 33.646.850.304 bytes (31,34 GiB) |
| Contenedor / versión | versión 2 |
| Objetos almacenados | 1.166 (1.161 tensores y 5 recursos) |
| SHA-256 | `59994802452fc867cce4a16d17f1c350609e6c744a1eee953f69fa100765cc01` |
| Receta de conversión | `qwen4_35b_a3b-v4` |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido de 40 capas. Diez de ellas emplean atención dispersa: en lugar de atender a todo el contexto, un indexer selecciona las claves relevantes, lo que reduce drásticamente el coste de decodificación en contextos largos. Las otras 30 capas usan Gated DeltaNet, un mecanismo de estado recurrente con compuertas que aporta eficiencia lineal en secuencia. Cada capa enruta a 8 de 256 expertos más un experto compartido, con ~3B parámetros activos. El flujo residual se organiza en cuatro hyper-connection streams y se añade una tabla de embeddings de n-gramas que inyecta una señal por token (10,13 GiB que residen en memoria host pinned).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que la model card del artefacto no lo detalla. La innovación destacable del artefacto es la cuantización con importancia ponderada (importance-weighted quantization) aplicada sobre el checkpoint BF16, junto con la capa MTP que habilita decodificación especulativa con 1 a 3 draft tokens. El motor NInfer ejecuta además KV cache en formato `rk4v4` y soporta Vision dinámico, que mantiene los pesos del encoder en RAM host y toma prestadas páginas KV solo durante la codificación de imagen o vídeo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y matemáticas (capacidad heredada del modelo base Qwen4-35B-A3B; no cuantificada en la información disponible).
- Generación de código: los benchmarks de prefill incluyen ventanas de 131.059 y 258.026 tokens de código fuente.
- Procesamiento multimodal image-text-to-text: entrada de imágenes y vídeo mediante el encoder Vision (BF16).
- Decodificación especulativa vía capa MTP con 1-3 draft tokens (2 es la configuración más rápida).
- Concurrencia de hasta 8 streams compartiendo un único pool KV.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el contexto largo y la concurrencia lo permiten, pero no se documenta.

## Casos de uso

- Análisis de repositorios completos: con 262.144 tokens de contexto y prefill de ~8.500 tok/s sobre código, el modelo puede ingerir bases de código extensas para revisión, refactorización o generación de documentación técnica.
- Asistente de atención al cliente multi-turno: los 8 streams concurrentes sobre un pool KV compartido permiten atender a varios usuarios simultáneamente en una sola RTX 4090, con contexto suficiente para historiales largos.
- Procesamiento de documentos largos con imágenes: el pipeline image-text-to-text y el Vision dinámico permiten analizar informes, contratos o artículos con figuras sin mantener el encoder permanentemente en GPU.
- Generación de código en pipelines de CI/CD: el artefacto se sirve como endpoint HTTP (`ninfer-serve`) compatible con despliegue en Docker, lo que facilita integrarlo en flujos automatizados de revisión y parcheo.
- Investigación sobre cuantización extrema: la model card publica métricas KL y top-1 frente al checkpoint BF16, lo que convierte este artefacto en referencia para estudiar el impacto de cuantización 4/5/8 bits en MoE.
- Prototipado de agentes con contexto masivo: la decodificación a 258K de profundidad mantiene 301,4 tok/s con MTP2 (88% de la velocidad superficial), adecuado para tareas de razonamiento largo encadenado.
- Evaluación de motores de inferencia: útil para comparar NInfer-4090 frente a llama.cpp o vLLM en cuanto a throughput y fidelidad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de velocidad y de fidelidad de cuantización.

Velocidad en una RTX 4090 a 480 W, KV `rk4v4`, CUDA Graphs activado, chunks de prefill de 1.024 tokens y Vision desactivado:

| Carga de trabajo | Resultado |
|---|---:|
| Prefill, 4.094 tokens de palabras de diccionario | 12.214 tok/s |
| Prefill, 32.767 tokens de palabras de diccionario | 10.908 tok/s |
| Prefill, 131.070 tokens de palabras de diccionario | 10.051 tok/s |
| Prefill, 131.059 tokens de código fuente | 8.878 tok/s |
| Prefill, 258.026 tokens de código fuente | 8.492 tok/s |
| Decode, un stream, sin drafter | 193,6 tok/s |
| Decode, un stream, MTP con 2 draft tokens | 303,8 tok/s (70,2% de aceptación) |
| Decode, 8 streams, sin drafter / MTP2 | 814,4 / 905,6 tok/s |
| Decode a 258K de profundidad, greedy, sin drafter / MTP2 | 169,7 / 301,4 tok/s |

Calidad de cuantización (referencia: forward FP32 del checkpoint BF16 sobre 48 ventanas retenidas, 70.641 posiciones de turnos de asistente):

| Fila | KLD | Top-1 |
|---|---:|---:|
| Checkpoint BF16 en aritmética BF16 | 0,01279 | 96,39% |
| Pesos del artefacto en aritmética FP32 | 0,01999 | 95,55% |
| Unsloth UD-IQ4_NL (comparación) | 0,02008 | 95,53% |
| Unsloth UD-Q4_K_M (comparación) | 0,01651 | 95,90% |
| NInfer vs pesos del artefacto en FP32, KV BF16 | 0,00781 | 97,16% |
| NInfer vs pesos del artefacto en FP32, KV `rk4v4` | 0,01441 | 96,14% |
| NInfer extremo a extremo vs checkpoint, KV BF16 | 0,02050 | 95,56% |
| NInfer extremo a extremo vs checkpoint, KV `rk4v4` | 0,02420 | 94,98% |

## Requisitos de hardware

- GPU: NVIDIA GeForce RTX 4090 (`sm_89`) exclusivamente; el motor NInfer-4090 está compilado para esa arquitectura.
- VRAM: el artefacto pesa 31,34 GiB; con KV `rk4v4` y 262.144 tokens de contexto cabe en los 24 GB de la RTX 4090 gracias a la cuantización mixta y al Vision dinámico.
- RAM host: ~11 GiB libres, ya que la tabla de n-gramas (10,13 GiB) reside en memoria pinned y la GPU la lee directamente.
- Sistema operativo: Linux de 64 bits.
- CUDA Toolkit 12.8 o superior.
- Despliegue: `ninfer-serve` (binario compilado desde fuente) o imagen Docker `ghcr.io/tensorninja/ninfer-4090:latest`, montando el artefacto y usando `ninfer-serve` como comando. La imagen por defecto descarga Qwen3.8-27B, por lo que hay que fijar `NINFER_FETCH=0`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `.ninfer` solo funciona con NInfer.
- Latencia y throughput: ver tabla de benchmarks (hasta 905,6 tok/s en 8 streams con MTP2; 301,4 tok/s en un stream a 258K de profundidad).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (este) | ~35B | ~3B | 262.144 | `.ninfer` | Apache 2.0 | RTX 4090 |
| Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | safetensors BF16 | Apache 2.0 | Multi-GPU |
| Unsloth UD-Q4_K_M (mismo base) | ~35B | ~3B | no disponible | GGUF | Apache 2.0 | CPU/GPU genérica |
| Unsloth UD-IQ4_NL (mismo base) | ~35B | ~3B | no disponible | GGUF | Apache 2.0 | CPU/GPU genérica |

Las variantes Unsloth se incluyen como referencia de cuantización: UD-Q4_K_M obtiene KLD 0,01651 y top-1 95,90%, frente a 0,01999 y 95,55% de los pesos de este artefacto en FP32; UD-IQ4_NL queda en 0,02008 y 95,53%. La ventaja de NInfer no es la fidelidad de pesos sino el rendimiento y el contexto largo en una sola GPU de consumo.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-4090 compilado para `sm_89`; no es portable a otras GPUs, a otras herramientas ni a otros formatos.
- No es un checkpoint Transformers, Safetensors ni GGUF: no se puede cargar con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Requiere Linux de 64 bits, CUDA 12.8+ y ~11 GiB de RAM host adicionales para la tabla de n-gramas.
- El Vision dinámico tiene restricciones: con `--vision on` a 262.144 tokens solo arranca con un lane y sin MTP.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los LLM.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales.
- El repositorio tiene 37 descargas y 1 like, lo que indica escasa validación comunitaria; conviene verificar el SHA-256 antes de usar el archivo.
- La model card se corta al final del apartado de calidad ("NInfer's execution sta..."), por lo que puede faltar información adicional.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/tensorninja2/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de rendimiento: https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/performance.md#qwen4_35b_a3b
- Sección Qwen4-35B-A3B del README: https://github.com/tensorninja/ninfer-4090#qwen4-35b-a3b
- Imagen Docker: ghcr.io/tensorninja/ninfer-4090:latest
