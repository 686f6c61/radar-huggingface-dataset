# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen

Qwen3.6-35B-A3B-MLX-8bit es una conversión cuantizada a 8 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su uso con la librería MLX de Apple. Se trata de una variante en formato MLX (safetensors) pensada para ejecutarse en hardware Apple Silicon mediante `mlx-lm`, no de un modelo entrenado desde cero. La conversión es solo de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo original.

El modelo base es un transformer de tipo MoE (mixture of experts) con 34.660.608.768 parámetros totales y la designación A3B, que indica aproximadamente 3.000 millones de parámetros activos por token. La ventana de contexto que reporta la model card es de 256K tokens (con 203K en configuraciones de 36 GB de memoria unificada). La licencia es Apache 2.0, heredada del modelo original.

Su relevancia práctica radica en que permite ejecutar un MoE de ~35B parámetros en equipos Mac con memoria unificada de 64 GB o superior, manteniendo una fidelidad alta respecto a BF16: la divergencia KL media frente a BF16 es de 0,004650 en WikiText-2, con un 97,48% de acuerdo top-1. Es, por tanto, la opción de mayor calidad dentro de la familia de cuantizaciones MLX publicada por Xylolabs para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), tipo `qwen3_5_moe` |
| Parametros totales | 34.660.608.768 |
| Parametros activos | ~3B (designación A3B) |
| Longitud de contexto | 256K tokens (203K en configuraciones de 36 GB) |
| Tipos de cuantizacion | 8 bits (esta variante); la familia incluye 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Tamano del repo | 36,8 GB |
| Fidelidad vs BF16 (WikiText-2) | KL 0,004650; top-1 97,48% |
| Fidelidad vs BF16 (chat) | KL 0,005061; top-1 98,30% |
| Fidelidad vs BF16 (held-out) | KL 0,006632; top-1 97,31% |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), identificado en los tags como `qwen3_5_moe`. Con 34.660.608.768 parámetros totales y una designación A3B que apunta a unos 3.000 millones de parámetros activos por token, el modelo activa solo una fracción de sus expertos en cada paso, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Esta ficha describe la conversión MLX, no el entrenamiento original: no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

La innovación técnica de esta publicación es la conversión y cuantización a 8 bits realizada por Xylolabs sobre los pesos originales en BF16, con evaluación de fidelidad mediante divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y texto reservado. La conversión omite explícitamente la torre de visión y la capa MTP del modelo original, por lo que esta variante es exclusivamente de texto. El modelo conserva el modo de razonamiento (thinking) por defecto del original; la model card indica que se puede desactivar pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline `text-generation` y `conversational`.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante configuración de plantilla de chat. La model card menciona etiquetas think para delimitar el razonamiento.
- Razonamiento multi-paso y resolución de problemas, heredado del modelo base Qwen3.6.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas no están listados).
- Sin capacidades de visión en esta variante: la torre de visión fue eliminada durante la conversión.
- Sin capa MTP: no se beneficia de decodificación multi-token especulativa nativa del modelo original.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.

## Casos de uso

- Asistente de razonamiento en local sobre Mac: con 256K de contexto y modo thinking, el modelo puede abordar problemas de análisis multi-paso en un Mac Studio con 64 GB o más de memoria unificada, sin depender de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 256K permite resumir, extraer y responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada, adecuado para flujos de trabajo de investigación en escritorio.
- Generación y revisión de código en entornos Apple Silicon: al ser un MoE de ~3B activos, ofrece un equilibrio entre calidad y velocidad en tareas de autocompletado y refactorización ejecutadas con `mlx-lm`.
- Chat conversacional de producción en local: el pipeline `conversational` y la fidelidad del 98,30% top-1 en datos de chat lo hacen apto para asistentes desplegados en estaciones de trabajo Mac, con la opción de desactivar el modo thinking para respuestas directas de baja latencia.
- Evaluación y prototipado de modelos MoE: investigadores que necesiten comparar el comportamiento de un MoE de 35B en hardware de consumo pueden usar esta variante de 8 bits como referencia de alta fidelidad frente a BF16.
- Sustituto de cuantizaciones más agresivas: cuando la calidad es prioritaria sobre el ahorro de memoria, esta variante de 36,83 GB ofrece mejor fidelidad que las versiones de 3, 4 y 6 bits de la misma familia, adecuada para tareas sensibles a la precisión como análisis técnico o generación de documentación.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a BF16), no benchmarks de tareas estándar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta) | 36,83 GB | 0,004650 | 97,48% | 0,005061 | 98,30% | 0,006632 | 97,31% | 6/7 (BF16: 7/7) |
| MLX 6-bit | 28,795 GB | 0,005390 | 97,17% | 0,005816 | 98,02% | 0,008581 | 96,85% | 6/7 |
| MLX 4-bit | 20,722 GB | 0,018223 | 94,534% | 0,019602 | 96,069% | 0,033360 | 94,157% | 6/7 |
| MLX 3-bit | 16,530 GB | 0,049861 | 90,91% | 0,049752 | 93,47% | 0,094646 | 90,19% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia exclusiva en Apple Silicon mediante MLX; no hay soporte para CUDA en esta conversión.
- VRAM/memoria unificada: el archivo de 8 bits ocupa 36,83 GB, por lo que requiere equipos con al menos 64 GB de memoria unificada para contexto completo (256K).
- Configuraciones recomendadas por la model card:
  - Mac Studio M5 Max, 40-core GPU, 64 GB: 8-bit, contexto 256K.
  - Mac Studio M5 Ultra, 96 GB: 8-bit, contexto 256K.
  - Mac Studio M5 Max, 40-core GPU, 128 GB: 8-bit, contexto 256K.
  - Mac Studio M5 Ultra, 256 GB: 8-bit, contexto 256K.
  - Mac Studio M5 Ultra, 80-core GPU, 512 GB: 8-bit, contexto 256K.
- Para equipos de 32 GB o 48 GB, la model card recomienda la variante de 4 bits (20,72 GB), con contexto de 203K y 256K respectivamente.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (requerida), con `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B MLX 8-bit | 34,66B (~3B activos) | 256K | MLX safetensors | Apache 2.0 | Esta ficha; fidelidad KL 0,004650 |
| Xylolabs Qwen3.6-35B-A3B MLX 6-bit | 34,66B (~3B activos) | 256K | MLX safetensors | Apache 2.0 | 28,795 GB; KL 0,005390 |
| Xylolabs Qwen3.6-35B-A3B MLX 4-bit | 34,66B (~3B activos) | 256K | MLX safetensors | Apache 2.0 | 20,722 GB; KL 0,018223 |
| Qwen/Qwen3.6-35B-A3B (base) | 34,66B (~3B activos) | no disponible | BF16 | Apache 2.0 | Modelo original; incluye visión y MTP |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros proveedores de la misma categoría.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP fueron eliminadas, por lo que no admite entradas de imagen ni decodificación multi-token especulativa.
- Exclusivo para MLX: no se puede ejecutar con vLLM, llama.cpp, Ollama ni TGI; requiere Apple Silicon y `mlx-lm==0.32.2`.
- Requiere 64 GB o más de memoria unificada para el contexto completo de 256K; en equipos de 32-48 GB hay que recurrir a la variante de 4 bits.
- Ligera pérdida de fidelidad frente a BF16: 6/7 en el chequeo de 7 preguntas frente a 7/7 del original, y un acuerdo top-1 del 97-98%.
- Modo thinking activado por defecto: aumenta la latencia y el consumo de tokens si no se desactiva explícitamente.
- Idiomas soportados no documentados en esta conversión; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Sesgos y riesgo de alucinación: no documentados específicamente para esta conversión; heredados del modelo base, que no se detalla en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` de la conversión y la licencia original.
- Publicación con pocas descargas (192) y sin likes: ecosistema de validación limitado; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
