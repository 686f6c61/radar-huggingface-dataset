# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Xylolabs/Qwen4-35B-A3B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado por Qwen (Alibaba) y convertido por Xylolabs para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. Se trata de una variante MoE (Mixture of Experts) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite una inferencia eficiente en máquinas con memoria unificada.

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa (sparse attention), con una ventana de contexto nativa de 1.000.000 de tokens, además de embeddings n-gram para mejorar la calidad sin coste adicional de cómputo. Esta cuantización de 6 bits reduce el tamaño del repositorio a 47,1 GB, con una pérdida mínima de precisión respecto a la referencia BF16 (KL de 0,0297 en WikiText-2 y 93,21 % de coincidencia top-1).

La relevancia actual del modelo radica en su enfoque en capacidades agénticas de largo alcance y en la eficiencia para despliegues locales en Apple Silicon, donde el formato MLX y la inclusión de un drafter MTP de 8 bits permiten decodificación especulativa para acelerar la generación. La licencia Apache 2.0 facilita su uso comercial y su integración en flujos de trabajo de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa) con embeddings n-gram |
| Parametros totales | ~35.000 millones (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3.000 millones (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.000.000 tokens nativos (modelo base); en MLX: hasta 256K en Mac Studio M5 Ultra con 256 GB |
| Tipos de cuantizacion | 6 bits (MLX), con drafter MTP de 8 bits adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (Mixture of Experts) que combina atención lineal y atención dispersa, diseñada para reducir drásticamente la huella de la caché KV y acelerar la inferencia en secuencias largas. Esta combinación permite alcanzar una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings n-gram que mejoran la calidad del modelo sin incrementar el cómputo ni la memoria del acelerador.

La cuantización realizada por Xylolabs convierte los pesos de texto a formato MLX y los cuantiza a 6 bits, con un tamaño de repositorio de 47,1 GB. Se incluye un drafter MTP (Multi-Token Prediction) de 8 bits en `model-mtp.safetensors` (913 MB, 76 tensores `mtp.*` extraídos de la revisión `e45bb9529f` del modelo base), que habilita decodificación especulativa en `oMLX` para acelerar la generación. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y resolución de problemas de múltiples pasos, orientado a tareas agénticas de largo alcance.
- Generación de código, incluyendo código para aplicaciones visuales (según se menciona en la model card del modelo base).
- Capacidades de visión e imagen-a-texto (el pipeline declarado es `image-text-to-text`), aunque esta cuantización concreta es solo de texto según la model card.
- Soporte de tool calling y function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas; no se detalla en la cuantización).
- Capacidades multilingües: no se especifican los idiomas soportados en la información disponible.
- Decodificación especulativa mediante el drafter MTP de 8 bits incluido en el repositorio.
- Modo de razonamiento extendido (etiquetas think) según las referencias del modelo base.

## Casos de uso

- Asistente de conocimiento en local para Apple Silicon: el modelo puede ejecutarse en Mac Studio con 128 GB o 256 GB de memoria unificada, gestionando conversaciones multi-turno con contexto de hasta 128K o 256K tokens, lo que lo hace adecuado para análisis de documentos extensos sin salir del dispositivo.
- Generación de código en producción: el modelo base soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de pruebas y documentación técnica, aprovechando la licencia Apache 2.0 para uso comercial.
- Agentes autónomos de largo alcance: la arquitectura híbrida con contexto de 1M tokens y el enfoque en tareas agénticas permiten ejecutar flujos de trabajo que requieren mantener estado durante muchas interacciones, como automatización de tareas de conocimiento.
- Análisis de documentos largos: con 128K-256K tokens de contexto en configuraciones de 128-256 GB de memoria unificada, el modelo puede procesar informes extensos, contratos o bases de código completas en una sola pasada.
- Desarrollo y prototipado en macOS: gracias a `mlx-lm` y `oMLX`, los desarrolladores pueden probar y ajustar prompts localmente sin depender de servicios en la nube, con la decodificación especulativa del drafter MTP para reducir la latencia.
- Investigación en eficiencia de modelos MoE: la cuantización de 6 bits con métricas de KL y coincidencia top-1 publicadas permite estudiar el impacto de la cuantización en modelos MoE de gran escala, comparando con las variantes de 8, 4 y 3 bits del mismo autor.

## Benchmarks y rendimiento

Los datos de precisión de la cuantización se midieron en `mlx-lm` frente a la referencia BF16 en WikiText-2 (80 fragmentos), Chat (40 fragmentos) y un conjunto reservado de coreano/código/prosa (40 fragmentos):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| **Xylolabs MLX-6bit** | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de 6 bits ocupa 47,1 GB; se necesita memoria adicional para la caché KV y el drafter MTP (913 MB).
- GPU recomendadas: Apple Silicon con memoria unificada. Según la tabla del autor:
  - MacBook Pro / Mac mini (M4/M5 Max) con 48 GB: no cabe.
  - MacBook Pro / Mac Studio (M4/M5 Max) con 64 GB: requiere elevar el límite de memoria GPU de macOS.
  - Mac Studio M5 Max con 128 GB: contexto de 128K.
  - Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- No cabe en GPU consumer NVIDIA (el formato es MLX, específico de Apple Silicon).
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140 de `mlx-lm` con soporte para Qwen4) y `oMLX >= 0.8.6rc1` (con `mtp_enabled = true` para activar el drafter MTP).
- Latencia y throughput: no se proporcionan cifras concretas; la decodificación especulativa mediante el drafter MTP de 8 bits está orientada a reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-6bit | ~35B totales / ~3B activos (no verificado) | 1M nativo; 128K-256K en MLX según RAM | 6 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | ~35B totales / ~3B activos (no verificado) | 1M nativo; según RAM | 8 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | ~35B totales / ~3B activos (no verificado) | 1M nativo; según RAM | 4 bits MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (no verificado) | 1M nativo | BF16 (Transformers) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, Llama o Mistral de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una degradación de precisión medible (KL de 0,0297 en WikiText-2 frente a 0,0269 en 8 bits), aunque la coincidencia top-1 se mantiene por encima del 93 %.
- El modelo está diseñado para Apple Silicon y el formato MLX; no es directamente compatible con vLLM, SGLang o TGI sin reconversión.
- En macOS con 64 GB de memoria unificada es necesario elevar el límite de memoria GPU del sistema para cargar el modelo.
- La cuantización es solo de texto según la model card, aunque el pipeline declarado sea `image-text-to-text`; las capacidades de visión del modelo base pueden no estar disponibles en esta variante.
- No se especifican los idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad en la información proporcionada.
- Aunque la licencia Apache 2.0 permite uso comercial, deben revisarse las condiciones del modelo base Qwen4-35B-A3B y las dependencias de `mlx-lm` (PR #2140) para producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-6bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- PR #2140 de mlx-lm (soporte Qwen4): https://github.com/ml-explore/mlx-lm/pull/2140
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
