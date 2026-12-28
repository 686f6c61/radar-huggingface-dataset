# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen

Qwen3.8-27B-MLX-3bit es una cuantización en formato MLX a 3 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs el 5 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Xylolabs ha convertido los pesos originales a MLX y los ha cuantizado con error de sesgo lineal (OBS) y reconstrucción por bloques, consiguiendo un peso medio de 3,99 bits por parámetro. El resultado ocupa 13,901 GB en disco, lo que permite ejecutar un modelo de 27.000 millones de parámetros en equipos con memoria limitada.

El modelo base, Qwen3.8-27B, es un modelo denso de la generación Qwen3.8 desarrollado por el equipo Qwen (Alibaba), sucesor de las series Qwen3.5 y Qwen3.6. Combina un decodificador de lenguaje causal con un codificador de visión: es un modelo visión-lenguaje nativo que comprende imágenes y vídeos, con control flexible de razonamiento (modo de pensamiento activado por defecto, desactivable por petición, y nivel de esfuerzo ajustable mediante `reasoning_effort`). Xylolabs ofrece además un borrador MTP (multitoken prediction) cuantizado a 8 bits de 500 MB (`model-mtp.safetensors`) para decodificación especulativa en `mlx-lm` y `oMLX`.

La relevancia práctica de esta publicación es de memoria y despliegue: es la variante más pequeña del zoo de Xylolabs para este modelo, pensada para entornos con poca memoria (Mac con Apple Silicon y, según la model card, también ejecutable bajo `mlx-lm` en GPU NVIDIA). Xylolabs declara que su divergencia KL de WikiText-2 es la mitad que la de la cuantización estándar de 3 bits de `mlx-lm` y que, en una prueba de siete preguntas, solo falla una (una adivinanza).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador causal de lenguaje denso con codificador de visión (transformador); base tomada de Qwen3.8 (arquitectura derivada de Qwen3.5) |
| Parametros totales | 27.000 millones (según el nombre del modelo base, Qwen3.8-27B) |
| Parametros activos | No aplica: el modelo base es denso |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX 3 bits (peso medio 3,99 bits por parámetro, por debajo de 4,5 bpw); borrador MTP adicional de 8 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors; borrador MTP en safetensors (`model-mtp.safetensors`) |
| Tamano del repositorio | 13,9 GB (el peso de esta variante 3-bit es de 13,901 GB) |
| Librería | mlx (`mlx-lm` 0.32.2 o posterior; `oMLX` >= 0.8.6rc1 para MTP) |
| Modalidad | Texto e imagen/vídeo por diseño del base; este paquete se anuncia como *text-only* (solo pesos de texto) |
| Modelo base | Qwen/Qwen3.8-27B (revisión `@37561816e66b`) |

Nota: el recuento de parámetros del repositorio en Hugging Face figura como no verificado; el número de 27.000 millones procede del nombre del modelo base. El tamaño de los pesos y los requisitos de memoria sí están documentados (13,901 GB para esta variante).

## Arquitectura y entrenamiento

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión integrado: el modelo base incluye una etapa de preentrenamiento y otra de postentrenamiento (con técnicas de alineación cuyo detalle no se especifica en la información disponible). Se apoya en la base arquitectónica de Qwen3.5 y, según la model card del base, incorpora mejoras en programación, trabajo profesional, investigación y tareas agénticas de largo horizonte, así como un modo de razonamiento controlable por petición (`enable_thinking`, `reasoning_effort`, `preserve_thinking`).

Sobre la cuantización de Xylolabs: los pesos originales en formato Transformers se convierten a MLX y se cuantizan con error de sesgo lineal (OBS) y reconstrucción por bloques. El resultado es un modelo de 3,99 bits por parámetro (13,901 GB) que, según la documentación, reduce a la mitad la divergencia KL de WikiText-2 respecto a la cuantización stock de 3 bits de `mlx-lm`. El repositorio incluye además un borrador MTP cuantizado a 8 bits (500 MB, 29 tensores `language_model.mtp.*` extraídos de la revisión `37561816e6`) que habilita decodificación especulativa multitoken en `oMLX >= 0.8.6rc1`. La evaluación de precisión se realizó, según la model card, en una NVIDIA H200 con `mlx-lm` y comparando frente a BF16 sobre WikiText-2, conversación y texto reservado.

## Capacidades

- Generación de texto conversacional y de propósito general (`pipeline_tag: text-generation`).
- Modo de razonamiento ("pensamiento") activado por defecto; se puede desactivar por petición con `enable_thinking: false` y ajustar su profundidad con `reasoning_effort`; conservación del razonamiento histórico con `preserve_thinking`.
- Programación (coding) y tareas de trabajo profesional y de investigación, según los puntos destacados de la model card del base.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno, con soporte de tareas de múltiples pasos.
- Compatibilidad con *harnesses* y herramientas de desarrollo, según el base.
- Comprensión visión-lenguaje nativa en el base (imágenes, diagramas STEM, documentos y vídeos de hasta una hora), aunque este paquete MLX 3-bit se publica explícitamente como *text-only*.
- Decodificación especulativa MTP mediante el borrador de 8 bits incluido (solo en `oMLX >= 0.8.6rc1`).
- Idiomas soportados: no disponibles.
- No se documenta función de *tool calling*/function calling específica en la información disponible, aunque la model card del base menciona herramientas integradas en la versión alojada en Qwen Cloud.

## Casos de uso

- **Inferencia local en Mac con memoria limitada:** cargar el modelo con `mlx_lm.generate` en un equipo Apple Silicon donde una versión BF16 o de 8 bits no cabría; el tamaño de 13,901 GB y el límite de memoria unificada son el criterio de selección.
- **Chat interactivo en local:** usar `mlx_lm.chat --model Xylolabs/Qwen3.8-27B-MLX-3bit` para conversaciones de asistencia general, desactivando el modo think con `--chat-template-config '{"enable_thinking": false}'` cuando se priorice la latencia.
- **Asistencia de programación en local:** el base declara mejoras en *coding* y el paquete se integra con `mlx-lm`; se puede usar como asistente de código sin conexión en un portátil Apple Silicon.
- **Prototipado de agentes:** aprovechar el soporte agéntico del base para construir flujos de múltiples pasos con planificación y reacción a la retroalimentación del entorno, aceptando la pérdida de precisión de la cuantización a 3 bits en un entorno de desarrollo.
- **Evaluación de cuantización en investigación:** comparar la divergencia KL y la concordancia top-1 con BF16 de Xylolabs (0,071032 de KL en WikiText-2 y 88,755 % de top-1) frente a otros esquemas de 3 bits, usando los CSV e imágenes de precisión del repositorio.
- **Aceleración de decodificación con MTP:** activar `mtp_enabled = true` en `oMLX >= 0.8.6rc1` para usar el borrador de 500 MB y reducir la latencia en generación de texto largo.
- **Aplicaciones incrustadas o de escritorio en macOS:** distribuir el repositorio (`hf download`) como componente local de una aplicación sin depender de servicios en la nube, bajo licencia Apache 2.0.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad frente a BF16 (divergencia KL y concordancia top-1) sobre WikiText-2, conversación y texto reservado, medidas con `mlx-lm` en una NVIDIA H200. No son benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| Xylolabs MLX 6-bit | 22,357 GB | 0,001938 | 97,304 % | 0,005256 | 97,806 % | 0,003460 | 97,755 % |
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245 % | 0,033833 | 93,768 % | 0,044713 | 92,137 % |
| Xylolabs MLX 3-bit | 13,901 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |
| Xylolabs Q4_K_M (GGUF, referencia) | 16,564 GB | 0,007451 | 96,123 % | 0,011824 | 97,096 % | 0,018714 | 95,804 % |

La model card indica que, en una prueba de verificación de respuestas de siete preguntas, la variante 3-bit falla una (una adivinanza). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Tamaño de pesos:** 13,901 GB para los pesos de la variante 3-bit, más 500 MB del borrador MTP (solo si se usa decodificación especulativa). La memoria total de trabajo incluye además la caché KV, cuyo tamaño depende del contexto y no está documentado.
- **GPU/plataforma:** la librería es `mlx`, desarrollada para Apple Silicon; la model card indica que las mediciones de precisión se hicieron en una NVIDIA H200 con `mlx-lm`, lo que sugiere ejecución viable en GPU NVIDIA, aunque no se detalla el soporte oficial.
- **Consumer GPU:** el tamaño de 13,901 GB cabe en memoria unificada de 16 GB o más en Mac Apple Silicon; en GPU de escritorio con 16 GB de VRAM sería muy justo y no está verificado en la información disponible.
- **Opciones de despliegue:** `mlx-lm` 0.32.2 o posterior (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX` >= 0.8.6rc1 (`omlx serve --model-dir ./models`). La model card del base menciona compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed para los pesos originales, no para este paquete MLX.
- **Latencia y throughput:** no disponibles en la información proporcionada; el MTP está orientado a reducir latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

Comparación dentro de la misma familia de cuantizaciones del mismo modelo base:

| Modelo | Parámetros | Contexto | Precisión (WikiText-2 KL / top-1) | Licencia | Tamaño |
|---|---|---|---|---|---|
| Qwen3.8-27B (BF16, base) | 27.000 millones | No disponible | Referencia | Apache 2.0 | No disponible |
| Xylolabs Qwen3.8-27B-MLX-4bit | 27.000 millones | No disponible | 0,024419 / 92,245 % | Apache 2.0 | 15,633 GB |
| Xylolabs Qwen3.8-27B-MLX-3bit (este) | 27.000 millones | No disponible | 0,071032 / 88,755 % | Apache 2.0 | 13,901 GB |
| Xylolabs Qwen3.8-27B-GGUF Q4_K_M | 27.000 millones | No disponible | 0,007451 / 96,123 % | Apache 2.0 | 16,564 GB |
| Cuantización stock `mlx-lm` 3-bit | 27.000 millones | No disponible | No disponible; la model card afirma el doble de KL que esta versión | No disponible | No disponible |

La variante 8-bit de Xylolabs (29,080 GB, KL 0,000384) y la 6-bit (22,357 GB, KL 0,001938) quedan por encima en precisión y por debajo en requisitos de memoria, por lo que la elección de 3-bit solo se justifica por restricción de memoria.

## Limitaciones y advertencias

- **Pérdida de precisión acusada:** la divergencia KL en WikiText-2 (0,071032) es unas 190 veces mayor que la de la variante 8-bit y unas 9,5 veces mayor que la de la 4-bit; la concordancia top-1 cae al 88,755 %. La propia model card recomienda esta variante solo para uso con memoria limitada.
- **Contenido multimodal recortado:** aunque el base es visión-lenguaje, este repositorio se describe como pesos MLX *solo de texto*; no debe esperarse comprensión de imágenes con este paquete.
- **Repetición de preguntas simple:** en la prueba de siete preguntas de la model card falla una (una adivinanza), lo que apunta a fallos en razonamiento sutil.
- **Contexto e idiomas sin documentar:** no se especifica la longitud de contexto ni la lista de idiomas soportados; no se puede asumir cobertura multilingüe ni ventanas largas sin verificación.
- **Riesgo de alucinación:** no se documentan tasas de alucinación; en una cuantización agresiva de 3 bits este riesgo aumenta y debe validarse en el dominio de aplicación.
- **Licencia:** Apache 2.0 permite uso comercial, pero la model card remite a `NOTICE` para los detalles del proceso de conversión y cuantización y al `LICENSE` del repositorio; conviene revisar las restricciones de herramientas de terceros (p. ej. Apple MLX) antes de redistribuir.
- **Versión del entorno:** se requiere `mlx-lm==0.32.2` o posterior; el borrador MTP solo funciona en `oMLX >= 0.8.6rc1`.
- **Peso de parámetros no verificado:** Hugging Face advierte que el recuento de parámetros no está verificado; el dato de 27.000 millones proviene del nombre del base.
- **Modo think por defecto:** si se integra en producción, el razonamiento activado añade latencia y tokens; debe desactivarse explícitamente cuando no se quiera.
- **Servicio gestionado:** la model card del base menciona Qwen Cloud como servicio en preparación con contexto de 1M por defecto; a fecha de la información, no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variantes de la familia (Xylolabs): https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit , https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-3bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio del proceso de cuantización de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Servicio gestionado Qwen Cloud (en preparación): https://www.qwencloud.com/models/qwen3.8-27b
- Archivos de evaluación del repositorio: `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-kl-dark.png`, `accuracy-top1-dark.png` (referenciados en la model card)
