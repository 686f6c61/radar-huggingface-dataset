# Xall-AI/XaLLbi-CoM-GGUF

## Resumen

XaLLbi CoM es una edición compacta del modelo MoE Qwen4-35B-A3B, publicada por Xall AI como archivo GGUF cuantizado para inferencia local. El modelo parte del checkpoint base Qwen/Qwen4-35B-A3B y aplica una estrategia de cuantización mixta denominada R40-mixed, que reduce el peso en disco y en RAM aproximadamente 12,5 GB respecto a la variante completa (XaLLbi IoN) manteniendo en alta precisión los 788 tensores críticos de atención, SSM, router y salida. El resultado es un archivo de 19,46 GB con precisión media de 2,76 bpw y 56,38B parámetros totales, de los que unos 3B se activan por token.

La propuesta central es ejecutar un MoE de gran tamaño con contexto nativo de 512K a 1M tokens en hardware de consumo: la telemetría del autor verifica 512K de contexto con 4,0 GB de VRAM y 1M con 7,2 GB en una RTX 3070 Ti de 8 GB más 32 GB de RAM de sistema, con velocidades de decodificación de 18,2 a 20,6 t/s usando descarga de expertos a CPU y caché KV en q4_0. El modelo está afinado para generación de código y razonamiento, con soporte bilingüe inglés-ruso.

La relevancia actual reside en la combinación de tres factores: contexto ultra-largo, arquitectura MoE con bajo coste de activación por token y un empaquetado GGUF que cabe en portátiles de gama media. La licencia Apache 2.0 facilita su uso comercial, aunque la model card advierte que la recuperación de aguja en contextos de 512K a 1M aún requiere benchmarks dedicados de recall.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM y PLE (según model card); base Qwen4-35B-A3B |
| Parámetros totales | 56,38B (incluyendo PLE) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 512K por defecto; 1M nativo verificado |
| Tipos de cuantización | GGUF mixta R40: Q2_K en expertos enrutados, Q2_0 en PLE, F16/Q6_K/Q5_K/IQ4_XS/F32 en tensores críticos; caché KV q4_0 |
| Idiomas soportados | Inglés, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `xallbi-com.gguf`, 19,46 GB, 2,76 bpw) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token sobre un total de 56,38B, e incorpora componentes SSM y PLE (probablemente parameter-level embeddings o capa equivalente según la nomenclatura del autor). La model card menciona tensores de atención, SSM, router y salida como elementos críticos que se preservan en alta precisión durante la cuantización, lo que sugiere una arquitectura híbrida entre atención y state space models.

El proceso de adaptación consiste en una cuantización mixta R40-mixed que reduce un 40 % el tamaño respecto a la variante completa: los expertos enrutados se cuantizan a Q2_K (10,83 GB) y el PLE a Q2_0 (5,76 GB), mientras que los 788 tensores críticos se mantienen en F16, Q6_K, Q5_K, IQ4_XS o F32. Sobre esa base se ha integrado un LoRA de seguridad bilingüe inglés-ruso con r=32 y alpha=64, entrenado con DPO y NLL, fusionado permanentemente en 190 matrices compartidas de atención, SSM y expertos compartidos, sin recuantizar los expertos enrutados ni el PLE. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de RLHF más allá de esta mención al DPO de seguridad.

## Capacidades

- Generación de texto y razonamiento multi-paso, con paridad declarada de 46/48 en la suite de ingeniería 48Q respecto a la variante completa.
- Generación de código, incluyendo tareas de ingeniería de software evaluadas en la suite 48Q.
- Contexto ultra-largo: 512K por defecto y 1M nativo verificado en la telemetría del autor.
- Soporte bilingüe inglés-ruso, reforzado por el LoRA de seguridad bilingüe integrado.
- Capacidad de ejecución local en hardware de consumo mediante llama.cpp y Ollama.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido más allá de lo heredado del modelo base.

## Casos de uso

- Análisis de repositorios completos: con 512K a 1M tokens de contexto, el modelo puede ingerir varios módulos de un proyecto y responder preguntas de arquitectura o refactorización sin trocear el código en fragmentos que pierdan dependencias cruzadas.
- Asistencia de código en portátiles de gama media: el empaquetado de 19,46 GB y la descarga de expertos a CPU permiten ejecutar un MoE de 56B en equipos con 8 GB de VRAM y 24-32 GB de RAM, cubriendo autocompletado y generación de funciones en local.
- Procesamiento de documentación técnica extensa: contratos, manuales o especificaciones de cientos de miles de tokens pueden cargarse en una sola ventana para extracción de cláusulas, resúmenes estructurados o preguntas de detalle.
- Auditoría de seguridad en código: la ventana larga permite revisar un conjunto amplio de archivos en busca de patrones de vulnerabilidad, con el LoRA de seguridad bilingüe como capa adicional de alineación en las respuestas.
- Atención al cliente bilingüe inglés-ruso: el modelo puede gestionar conversaciones multi-turno con historial largo y contexto de producto extenso, aprovechando el soporte nativo de ambos idiomas.
- Investigación y experimentación con MoE en local: útil para estudiar el comportamiento de un MoE de 56B con cuantización agresiva en expertos y evaluar el impacto en calidad frente a la variante completa de 31,95 GB.
- Generación de informes técnicos largos: la combinación de contexto de 512K y velocidad de 18-20 t/s permite producir documentos extensos con coherencia a lo largo de decenas de miles de tokens.

## Benchmarks y rendimiento

| Métrica | Resultado medido (RTX 3070 Ti 8 GB + 32 GB RAM) |
|---|---|
| Tamaño de archivo / precisión media | 19,46 GB / 2,76 bpw (56,38B totales, ~3B activos) |
| Contexto nativo con 8 GB de GPU | 512K (4.040 MiB VRAM, 3.855 MiB libres); 1M (7.176 MiB VRAM, 719 MiB libres) |
| Velocidad de decodificación | 18,2–20,6 t/s con `--cpu-moe` y KV q4_0 |
| Suite de ingeniería 48Q | 46/48 (95,8 %), 23/24 en la parte verificada, paridad con XaLLbi IoN |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,0 GB para 512K de contexto y 7,2 GB para 1M, con caché KV en q4_0 y descarga de expertos a CPU.
- RAM de sistema: 24-32 GB recomendados para sostener el archivo de 19,46 GB junto con la caché KV y el resto del runtime.
- GPU verificada por el autor: RTX 3070 Ti de 8 GB. Cualquier GPU con 8 GB o más de VRAM debería poder ejecutar el modelo con la misma configuración.
- GPU de gama alta (A100, H100, RTX 4090) no están verificadas en la información disponible; con 24 GB o más de VRAM podría intentarse mantener más capas en GPU, pero no hay telemetría publicada.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con el modo `--cpu-moe`.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLbi-CoM-GGUF`) y llama.cpp (`llama-server`). No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput: 18,2-20,6 t/s de decodificación en la configuración verificada; no se publica latencia de prefill ni throughput con contexto lleno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Notas |
|---|---|---|---|---|---|
| XaLLbi CoM (este modelo) | 56,38B totales / ~3B activos | 512K / 1M nativo | 19,46 GB | Apache 2.0 | Cuantización R40-mixed, verificado en 8 GB VRAM |
| XaLLbi IoN | MoE completo | 1M nativo | 31,95 GB | Apache 2.0 | Variante completa, mayor huella de RAM |
| XaLLmi LeM 9B | 9B | 512K (YaRN) | 5,64 GB | Apache 2.0 | Máxima precisión de código en 9B (92,07 % HumanEval+) |
| XaLLmi HoM 9B | 9B | 256K | 4,38 GB | Apache 2.0 | 100 % GPU en portátiles de 6-8 GB (54-60 t/s) |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La recuperación de aguja en contextos de 512K a 1M no está validada con benchmarks de recall dedicados; la model card lo señala explícitamente como pendiente.
- La cuantización Q2_K en expertos enrutados y Q2_0 en PLE puede degradar la calidad frente a la variante completa de 31,95 GB; la paridad de 46/48 en la suite 48Q es una métrica interna del autor y no un benchmark independiente.
- El modelo solo declara soporte de inglés y ruso; el rendimiento en castellano u otros idiomas no está verificado.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso; conviene validarlas antes de usarlas en producción.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la cuantización agresiva en los expertos.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia del checkpoint base Qwen4-35B-A3B debe verificarse en el NOTICE.md del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El LoRA de seguridad integrado mitiga respuestas dañinas en inglés y ruso, pero no sustituye una capa de moderación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante completa: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Modelo 9B completo: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Modelo 9B compacto: https://huggingface.co/Xall-AI/XaLLmi-HoM-9B-GGUF
