# sebidev/Qwen3.6-35B-A3B-MTP-GGUF

## Resumen
Qwen3.6-35B-A3B-MTP-GGUF es una cuantización en formato GGUF del modelo Qwen3.6-35B-A3B, publicada por el usuario sebidev a partir de los pesos originales de Qwen (Alibaba). Se trata de un modelo de lenguaje causal de tipo Mixture of Experts (MoE) con 35.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, pensado para despliegue eficiente con decodificación especulativa MTP (multi-token prediction).

El modelo incorpora un codificador de visión (pipeline image-text-to-text), por lo que acepta entradas de texto e imagen, y destaca por su orientación a programación agéntica, razonamiento a nivel de repositorio y tool calling con objetos anidados. La versión GGUF con MTP permite una inferencia entre 1,5 y 2 veces más rápida sin pérdida apreciable de precisión según las notas del autor de la cuantización.

Es relevante ahora porque ofrece una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, con licencia Apache 2.0, en un formato ejecutable en llama.cpp y en hardware de consumo mediante cuantizaciones dinámicas de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE y encoder de vision; layout hibrido Gated DeltaNet + Gated Attention |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | ~3 B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativa; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0, p. ej. UD-Q4_K_XL) con imatrix; pesos originales en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo) y safetensors (modelo base Qwen/Qwen3.6-35B-A3B) |

## Arquitectura y entrenamiento
El modelo es un transformer causal con encoder de visión y arquitectura MoE. El layout de capas es híbrido: repetición de bloques "Gated DeltaNet → MoE" y "Gated Attention → MoE" (10 × [3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)]), con dimensión oculta de 2048, 40 capas, embedding de 248.320 tokens (padded) y salida LM de igual tamaño. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. El modelo está entrenado con MTP (multi-token prediction) en varios pasos, lo que habilita decodificación especulativa nativa y acelera la inferencia entre 1,5 y 2 veces sin pérdida de precisión. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los métodos concretos de alineación (RLHF/DPO).

## Capacidades
- Generación de texto y razonamiento en conversaciones multi-turno con contexto muy largo (262.144 tokens nativos).
- Programación agéntica: workflows de frontend y razonamiento a nivel de repositorio.
- Tool calling / function calling, con mejoras en el parseo de objetos anidados.
- Modo de razonamiento con preservación de contexto histórico ("Thinking Preservation") para desarrollo iterativo.
- Entrada de imagen junto a texto (pipeline image-text-to-text).
- Decodificación especulativa MTP para acelerar la inferencia.
- Soporte de rol "developer" para integrarse en Codex, OpenCode y herramientas similares.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de programación en IDE: el modelo puede mantener contexto de repositorio completo gracias a sus 262.144 tokens y razonar sobre múltiples archivos en una sola sesión.
- Generación de código en pipelines de CI/CD: su soporte de tool calling y parseo de objetos anidados permite invocar herramientas de build, tests y despliegue de forma fiable.
- Agentes autónomos multi-paso: la decodificación MTP y la preservación de razonamiento histórico reducen la latencia y el coste en bucles de agente largos.
- Atención al cliente con contexto extenso: conversaciones multi-turno con historial muy largo y adjuntos de imagen (capturas, documentos escaneados).
- Análisis de documentos e imágenes: al incluir encoder de visión, puede extraer información de capturas de pantalla o diagramas y responder preguntas sobre ellos.
- Desarrollo frontend asistido: la mejora declarada en workflows de frontend lo hace adecuado para generar y refactorizar componentes UI a partir de descripciones o capturas.
- Despliegue local en estación de trabajo: con cuantización GGUF UD-Q4_K_XL y llama.cpp puede ejecutarse en GPU de consumo para prototipado y uso personal.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa de benchmarks de lenguaje frente a Qwen3.5-27B, Gemma4-31B y Qwen3.5-35BA3B, pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada). No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 35,5 B de parámetros totales, una cuantización Q4 ronda los 20-22 GB de pesos, pero el dato exacto no está en la información proporcionada.
- GPU recomendadas: no disponible en la información; el ejemplo de llama.cpp usa `-ngl 99` con CUDA y soporta CPU/Metal con `-DGGML_CUDA=OFF`.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de 24 GB o más con cuantización Q4, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli, llama-mtmd-cli), Unsloth Studio; los pesos originales son compatibles con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: MTP ofrece ~1,5-2x más velocidad de inferencia sin pérdida de precisión; no se dan cifras absolutas.
- Restricción: `-np > 1` y `--mmproj` no están soportados aún con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (este) | 35,5 B totales / ~3 B activos | 262.144 (ext. 1.010.000) | Apache 2.0 | GGUF y safetensors |
| Qwen3.5-27B | 27 B | no disponible | no disponible | no disponible |
| Gemma4-31B | 31 B | no disponible | no disponible | no disponible |
| Qwen3.5-35BA3B | 35 B / A3B | no disponible | no disponible | no disponible |

Los tres comparables aparecen citados en la tabla de benchmarks de la model card, pero sus especificaciones detalladas no están en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, requiere verificación en producción.
- Limitaciones de contexto o idioma: el listado de idiomas soportados no está disponible; el contexto nativo es de 262.144 tokens y la extensión a 1.010.000 no está garantizada en todas las configuraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar el fichero LICENSE del modelo base.
- Caveats de producción: con MTP activo en llama.cpp no se soportan `-np > 1` ni `--mmproj`; el repo pesa 531,4 GB por incluir múltiples cuantizaciones, por lo que conviene descargar solo el fichero deseado.
- Es una cuantización de terceros (sebidev) sobre el modelo base de Qwen; la fidelidad respecto al original depende del proceso de cuantización y del imatrix empleado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sebidev/Qwen3.6-35B-A3B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Guía MTP de Unsloth: https://unsloth.ai/docs/models/qwen3.6#mtp-guide
- Benchmarks de cuantización Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Documentación Qwen3.6 en Unsloth: https://unsloth.ai/docs/models/qwen3.6
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
