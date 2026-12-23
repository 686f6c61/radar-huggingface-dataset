# Outlier-Ai/Outlier-10B-V3.2

## Resumen

Outlier-10B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) construido como adaptador (overlay) sobre el modelo base Qwen2.5-7B-Instruct. El modelo emplea una representación ternaria / 1-bit en sus capas expertas, orientada a inferencia local y on-device, con especial atención a Apple Silicon y macOS. Su nombre comercial indica 10B, aunque el recuento de parámetros del repositorio no está verificado y el modelo base tiene 7B, por lo que el tamaño efectivo debe tratarse con cautela.

El modelo está marcado explícitamente como "superseded" y "archival": el propio autor indica que este repositorio precede a la línea v1.8 de Outlier y que no se recomienda como descarga de producción. Se conserva únicamente por reproducibilidad e interés histórico. La familia actual del mismo autor incluye Outlier Nano 4B, Lite 9B, Quick 26B y Core 27B, distribuidas en formato MLX 4-bit.

A pesar de su estado archivado, resulta relevante como ejemplo temprano de overlay MoE ternario sobre un transformer denso de Qwen2.5, con soporte declarado para 15 idiomas y licencia Apache 2.0, lo que facilita su estudio y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Qwen2.5-7B-Instruct, con capas expertas ternarias / 1-bit |
| Parametros totales | No verificado (el nombre comercial indica 10B; el modelo base tiene 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria / 1-bit (según etiquetas del autor); no se detallan otras variantes |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (relación: adapter) |
| Tamaño del repositorio | 60,9 GB |
| Estado | Archivado / superseded (checkpoint de investigación) |

## Arquitectura y entrenamiento

El modelo se presenta como un adaptador MoE ("overlay") sobre Qwen2.5-7B-Instruct. La innovación declarada reside en el uso de pesos ternarios o de 1 bit en las capas expertas, lo que reduce el coste de memoria y cómputo de los expertos y permite ejecutar el modelo en hardware de consumo, en particular equipos Apple Silicon. El repositorio requiere `custom_code`, lo que implica que la arquitectura MoE y las rutinas de cuantización ternaria se cargan mediante código personalizado incluido en el propio repo, no mediante una implementación estándar de transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor advierte que las afirmaciones técnicas de revisiones anteriores de la model card deben considerarse provisionales, y que el checkpoint puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en 15 idiomas (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen2.5-7B-Instruct.
- Ejecución local y on-device, con orientación explícita a Apple Silicon y macOS.
- Arquitectura MoE dispersa (sparse) que activa solo una fracción de los expertos por token.
- Compatibilidad con `text-generation-inference` y endpoints compatibles según las etiquetas del repositorio.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Estudio de arquitecturas MoE ternarias: el modelo sirve como referencia reproducible para investigar cómo un overlay MoE de 1 bit sobre un transformer denso de 7B afecta a la calidad y al coste de memoria.
- Inferencia local en Mac: gracias a su orientación a Apple Silicon y a la cuantización ternaria, puede ejecutarse en equipos con memoria unificada limitada para tareas de chat y generación de texto.
- Evaluación comparativa de cuantización: útil para medir la degradación de calidad entre el modelo base Qwen2.5-7B-Instruct en precisión completa y esta variante ternaria.
- Prototipado de asistentes conversacionales multilingües: cubre 15 idiomas, incluido español, para pruebas internas de conversación multi-turno.
- Reproducción de experimentos: al estar archivado con licencia Apache 2.0 y pesos safetensors, permite replicar resultados de investigación en entornos controlados.
- Docencia y formación: ejemplo práctico de cómo se construye un adaptador MoE con código personalizado en transformers y se publica en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los números mencionados en versiones anteriores procedían de experimentos internos y no de pruebas de release, y recomienda consultar los benchmarks verificados de la línea actual en outlier.host.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 60,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles. El autor orienta el modelo a Apple Silicon (Mac) y a inferencia on-device.
- Cabe en GPU de consumo: no confirmado; la cuantización ternaria sugiere que el objetivo es hardware de gama consumer, pero no hay cifras verificadas.
- Opciones de despliegue: transformers con `custom_code`, text-generation-inference y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Outlier-10B-V3.2 | No verificado (nombre 10B; base 7B) | No disponible | Apache 2.0 | Archivado / superseded | MoE ternario sobre Qwen2.5-7B-Instruct |
| Qwen2.5-7B-Instruct | 7B | 128K (según el modelo base) | Apache 2.0 | Activo | Modelo denso base del que deriva el adaptador |
| Outlier Lite 9B (MLX 4bit) | 9B (según nombre) | No disponible | No disponible | Activo (tier gratuito) | Reemplazo recomendado por el autor |
| Outlier Nano 4B (MLX 4bit) | 4B (según nombre) | No disponible | No disponible | Activo (tier gratuito) | Alternativa más ligera de la misma familia |

## Limitaciones y advertencias

- Checkpoint archivado y superseded: el autor no lo recomienda para producción y lo conserva solo por reproducibilidad.
- Naturaleza experimental: puede contener adaptadores, overlays o variantes de cuantización que no llegaron al producto final.
- Recuento de parámetros no verificado: el nombre "10B" no debe usarse para estimar VRAM ni tamaño de pesos.
- Benchmarks no verificados: los datos de rendimiento de revisiones anteriores son provisionales y proceden de experimentos internos.
- Riesgo de alucinación: no evaluado en la información disponible; al derivar de Qwen2.5-7B-Instruct, hereda los riesgos típicos de un modelo de 7B.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en contextos largos.
- Requiere `custom_code`: la carga en transformers depende de código personalizado del repositorio, lo que añade superficie de confianza y posibles problemas de compatibilidad.
- Licencia Apache 2.0: permite uso comercial, pero el estado archivado y la falta de soporte desaconsejan su uso en producción.
- Sesgos: no documentados; se heredan los del modelo base Qwen2.5-7B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-10B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio del autor: https://outlier.host/
