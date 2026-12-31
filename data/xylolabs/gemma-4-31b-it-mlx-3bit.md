# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-31B-it-MLX-3bit` es una cuantización a 3 bits en formato MLX de `google/gemma-4-31B-it`, el modelo denso de 31B de la familia Gemma 4 de Google DeepMind. La ficha corresponde al artefacto publicado por Xylolabs, no al modelo original: pesos solo de texto, convertidos y cuantizados para su uso con `mlx-lm` en hardware Apple Silicon (y ejecutable también con el backend de MLX sobre GPU NVIDIA). El objetivo es permitir la inferencia del modelo de 31B en equipos con memoria limitada: el repositorio ocupa 14,8 GB, con 3,84 bits por peso y un tamaño de ficheros de 14,726 GB, frente a los 17,974 GB de la variante de 4 bits y los 32,617 GB de la de 8 bits.

El modelo base Gemma 4 31B es multimodal (texto e imagen de entrada, salida de texto), con ventana de contexto de hasta 256K tokens, soporte multilingüe de más de 140 idiomas, modo de razonamiento configurable (etiquetas think), function calling nativo y soporte nativo del rol `system`. Esta versión cuantizada conserva únicamente los pesos de texto: las capacidades de imagen, vídeo y audio del modelo original no están presentes en este checkpoint.

La relevancia actual de esta build es su relación precisión/memoria: según la model card, logra 7/7 en una comprobación de respuestas de 7 elementos y reduce a la mitad la KL frente a la plantilla de chat del 3-bit estándar de `mlx-lm` (0,215754 frente a 0,436248), a cambio de una caída notable de la fidelidad frente a BF16 (top-1 del 84,779 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: intercala atención local de ventana deslizante con atención global completa, con la última capa siempre global (según la model card de Gemma 4) |
| Parametros totales | 31B nominales según el nombre del modelo base; el recuento de parámetros del repositorio está sin verificar |
| Parametros activos | No aplica (variante densa; el 26B A4B es la variante MoE de la familia) |
| Longitud de contexto | Hasta 256K tokens en el modelo base (los modelos pequeños de la familia tienen 128K) |
| Tipos de cuantizacion | 3-bit (3,84 bits por peso); la familia de builds de Xylolabs incluye 4, 6 y 8 bits |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4; la lista concreta de esta ficha no está disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B emplea una arquitectura transformer densa con atención híbrida: capas de atención local con ventana deslizante intercaladas con capas de atención global completa, garantizando que la última capa sea global. La familia combina modelos densos (E2B, E4B, 12B, 31B) y MoE (26B A4B), con modo de razonamiento configurable y soporte nativo del rol `system`. El informe técnico asociado es arXiv:2607.02770. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

Esta build concreta es una conversión de pesos realizada por Xylolabs: conversión a MLX y cuantización con OBS (optimal brain surgeon) y reconstrucción por bloques, según la sección de licencia y avisos de la model card. La evaluación de precisión se midió en una NVIDIA H200 con `mlx-lm` contra la referencia MLX BF16, sobre conversaciones en inglés y coreano con la plantilla de chat del modelo. No se documenta entrenamiento adicional ni fine-tuning: es exclusivamente una cuantización post-entrenamiento del checkpoint `@842da3794eaa` de `google/gemma-4-31B-it`.

## Capacidades

- Generación de texto y conversación multi-turno en el idioma indicado, con plantilla de chat propia del modelo.
- Razonamiento con modo de pensamiento configurable (etiquetas think), heredado del modelo base.
- Generación de código y soporte de function calling nativo, según la model card de la familia.
- Flujos agénticos y razonamiento multi-paso, con soporte nativo del rol `system`.
- Multilingüe: más de 140 idiomas en la familia Gemma 4 (la evaluación de esta build se hizo en inglés y coreano).
- Capacidad de contexto largo: hasta 256K tokens en el modelo base.
- Sin capacidades de visión, vídeo ni audio en este checkpoint: son pesos solo de texto y no incluyen el codificador multimodal.
- Inferencia local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Desarrollo local en Mac con memoria unificada limitada: ejecutar el modelo de 31B en un portátil o estación Apple Silicon con 16-24 GB de memoria unificada usando los 14,726 GB de pesos, algo inviable con la variante de 8 bits (32,617 GB).
- Asistente de programación en el IDE o en terminal: mediante `mlx_lm.chat` o la API de `mlx-lm`, con function calling para invocar herramientas locales del entorno de desarrollo.
- Agentes autónomos de corta duración: el soporte del rol `system` y de function calling permite orquestar llamadas a herramientas en pipelines locales; la cuantización agresiva hace recomendable limitar la profundidad de los pasos y validar la salida.
- Procesamiento de documentos largos con contexto de 256K: resúmenes, extracción de entidades y preguntas sobre documentos extensos en memoria reducida, aceptando la pérdida de precisión del 3-bit.
- Prototipado de aplicaciones multilingües: evaluar comportamiento en más de 140 idiomas antes de pasar a una cuantización de 4 o 6 bits o al modelo BF16, usando esta build como paso intermedio barato.
- Generación de texto en entornos con restricciones de memoria (laboratorios, contenedores con cuota de memoria): alternativa cuando no cabe nada por encima de 15 GB y no se dispone de GPU de gran VRAM.
- Investigación en cuantización: la ficha publica curvas de KL y top-1 por tamaño, útil como referencia reproducible para comparar métodos de cuantización con OBS y reconstrucción por bloques.

## Benchmarks y rendimiento

La model card proporciona métricas propias de fidelidad frente a BF16 (evaluación con `mlx-lm` sobre NVIDIA H200, conversaciones en inglés y coreano con la plantilla de chat del modelo):

| Quant | Tamaño | KL plantilla de chat | top-1 |
| --- | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % |
| Xylolabs MLX 3-bit (esta build) | 14,726 GB | 0,215754 | 84,779 % |

Además, la model card indica que esta build obtiene 7/7 (100 % de BF16) en una comprobación de respuestas de 7 elementos y que reduce la KL a la mitad frente al 3-bit estándar de `mlx-lm` (0,215754 frente a 0,436248).

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar del modelo base ni de esta cuantización.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los ficheros del repositorio ocupan 14,8 GB en disco (14,726 GB de pesos); para inferencia hay que añadir el contexto KV y el overhead de runtime, de modo que un margen práctico es de 16-24 GB de memoria unificada o VRAM.
- GPU recomendadas: el runtime principal es MLX, orientado a Apple Silicon (M-series, con memoria unificada); la model card indica que las mediciones se realizaron en NVIDIA H200 con `mlx-lm`.
- Cabe en GPU de consumo: la familia de cuantizaciones de Xylolabs apunta a memoria reducida; con 14,726 GB de pesos, esta build es la única de la serie que encaja razonablemente en configuraciones de 16 GB de memoria unificada en Mac, y queda lejos de macOS de 8 GB.
- Opciones de despliegue: `mlx-lm==0.32.2` (bloqueo de versión explícito en la model card) con `mlx_lm.generate` y `mlx_lm.chat`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo.

## Comparativa con modelos similares

| Build | Tamaño | KL chat-template | top-1 | Licencia | Disponibilidad |
| --- | ---: | ---: | ---: | --- | --- |
| Xylolabs MLX 3-bit (esta) | 14,726 GB | 0,215754 | 84,779 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % | Apache 2.0 | Hugging Face |
| `google/gemma-4-31B-it` (BF16, referencia) | No disponible | 0 (referencia) | 100 % | Apache 2.0 | Hugging Face |

Alternativas de otros autores para el mismo modelo base (cuantizaciones GGUF o AWQ) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa: el top-1 frente a BF16 baja al 84,779 % y la KL sube a 0,215754, frente al 92,135 % y 0,061549 de la build de 4 bits. La propia model card la etiqueta como build para uso con memoria limitada.
- Solo texto: no incluye las capacidades multimodales (imagen, vídeo, audio) del Gemma 4 31B original.
- Riesgo de alucinación: la evaluación de calidad se limita a una comprobación de 7 elementos y a métricas de KL/top-1; no hay evidencia publicada de robustez en tareas de razonamiento, código o matemáticas tras la cuantización a 3 bits.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad específicas para esta build; los sesgos del modelo base no se mitigan con la cuantización.
- Idiomas: la evaluación se realizó en inglés y coreano; no hay datos de rendimiento en español ni en el resto de los más de 140 idiomas declarados.
- Requisito de versión: la model card fija `mlx-lm==0.32.2`; otras versiones pueden no cargar la cuantización correctamente.
- Licencia: Apache 2.0 según la ficha y la model card, si bien el modelo base de Google distribuye la familia Gemma 4 con su propia licencia enlazada en la documentación de Google; conviene verificar la compatibilidad antes de un uso comercial.
- El recuento de parámetros del repositorio está sin verificar; el tamaño de 31B proviene del nombre del modelo base, no de una medición del artefacto.
- En producción, se recomienda validar con la versión de 4 bits o superior cualquier tarea sensible a errores, y usar la de 3 bits solo como alternativa por restricción de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Builds relacionadas: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit ; https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit ; https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-3bit/
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Informe técnico: https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página del equipo: https://deepmind.google/models/gemma/
