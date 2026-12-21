# Xylolabs/gemma-4-E4B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-6bit` es una conversión cuantizada a 6 bits en formato MLX del modelo `google/gemma-4-E4B`, publicado por Xylolabs. Se trata de una ficha de pesos cuantizados, no de un modelo entrenado desde cero: el trabajo del autor consiste en aplicar cuantización OBS/GPTQ sobre el modelo base de Google DeepMind y empaquetar los pesos para su ejecución con `mlx-lm` en hardware Apple Silicon. El repositorio ocupa 6,4 GB y se distribuye bajo licencia Apache 2.0.

El modelo base, Gemma 4 E4B, pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts (MoE) en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). La familia es multimodal (texto, imagen, vídeo y audio en los modelos pequeños) y soporta más de 140 idiomas, con ventanas de contexto de 128K tokens en los modelos pequeños y 256K en los medianos. La relevancia de esta versión cuantizada radica en que reduce el coste de memoria del modelo base manteniendo una fidelidad alta respecto a la referencia BF16: 95,50 % de coincidencia top-1 en WikiText-2 con una divergencia KL de 0,008834.

Al estar orientada a MLX, la ficha está pensada para desarrolladores que quieran ejecutar un modelo de razonamiento y multimodalidad de gama pequeña en Mac con chip de la serie M, sin necesidad de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; variante E4B; el modelo base incluye componentes de proyección por capa) |
| Parámetros totales | No disponible (el recuento de parámetros del repo Hugging Face no está verificado y no se debe inferir el tamaño de los pesos a partir de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | 128K tokens (según la documentación de la familia Gemma 4 para los modelos pequeños; no se detalla de forma específica en la model card de esta conversión) |
| Tipos de cuantización | 6 bits (OBS/GPTQ) con mapa de precisión mixto: 8 bits para embeddings, proyecciones de atención y proyecciones por capa; 6 bits para MLP y `embed_tokens_per_layer`; BF16 para RMSNorm y `layer_scalar`; `group_size=64` |
| Idiomas soportados | Más de 140 idiomas (según la documentación de la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

Esta ficha no contiene información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí describe la model card es la arquitectura de cuantización aplicada por Xylolabs: cuantización OBS/GPTQ con precisión mixta y `group_size=64`, donde las capas más sensibles (embeddings, proyecciones de atención y proyecciones por capa) se mantienen en 8 bits, las capas MLP y `embed_tokens_per_layer` se cuantizan a 6 bits con recorte L2-MSE y ALS, y las normas RMSNorm y `layer_scalar` permanecen en BF16.

La familia Gemma 4, según la documentación incluida, introduce modos de razonamiento configurables (etiquetas think), multimodalidad extendida con soporte de imagen de relación de aspecto y resolución variables, vídeo y audio nativo en los modelos E2B, E4B y 12B, soporte nativo del rol `system` en el prompt y mejoras en capacidades de código y agentes con function calling nativo. La arquitectura de la familia incluye tanto variantes densas como MoE; no se especifica en la información disponible a qué variante concreta corresponde E4B.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Capacidades multimodales: entrada de texto e imagen (con relación de aspecto y resolución variables), vídeo y audio nativo en los modelos E2B, E4B y 12B.
- Generación de código y soporte mejorado en benchmarks de programación.
- Function calling / tool calling nativo.
- Capacidades agénticas y razonamiento multi-paso para flujos autónomos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Ejecución local optimizada para dispositivos on-device (portátiles y móviles) en los tamaños pequeños.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el formato MLX y la cuantización a 6 bits permiten ejecutar el modelo con `mlx-lm` en un portátil sin GPU dedicada, manteniendo una fidelidad del 95,50 % top-1 respecto a BF16.
- Procesamiento multimodal en el dispositivo: al heredar el soporte de imagen, vídeo y audio del modelo base, puede usarse para describir imágenes, transcribir o analizar audio y resumir vídeo en aplicaciones locales con requisitos de privacidad.
- Agentes autónomos con tool calling: el soporte nativo de function calling y razonamiento multi-paso permite integrarlo en pipelines que consultan APIs, ejecutan herramientas y encadenan decisiones.
- Generación de código asistida en el editor: con 128K tokens de contexto y capacidades de código mejoradas, puede mantener el contexto de un repositorio mediano en tareas de autocompletado y refactorización.
- Atención al cliente multilingüe: los más de 140 idiomas soportados y el rol `system` nativo permiten construir asistentes con instrucciones de sistema persistentes y conversaciones multi-turno.
- Prototipado rápido de aplicaciones de razonamiento: la cuantización 6 bits reduce el tamaño a 6,4 GB frente a los 7,93 GB de la versión 8 bits, lo que facilita iterar en equipos con memoria unificada limitada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16, útil para decidir entre las variantes 4, 6 y 8 bits según el presupuesto de memoria y la tolerancia a pérdida de precisión.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización medidas en `mlx-lm` frente a la referencia BF16 (`bos=2`) sobre WikiText-2 (`80x512`) y prosa reservada (`40x512`), con decodificación greedy:

| Cuantización | Tamaño (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50 % | 0,007882 | 95,87 % | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64 % | 0,007503 | 95,92 % | no disponible |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34 % | 0,023972 | 93,23 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 6,4 GB en disco; la memoria necesaria para inferencia será algo superior por el contexto y los buffers de ejecución, pero no se proporciona una cifra oficial.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips de la serie M); no se indican GPU NVIDIA recomendadas.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el tamaño del repo, 6,4 GB, es la referencia mínima; no se especifica el mínimo exacto de memoria unificada).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-E4B-MLX-6bit --prompt "Hello"`), según la guía del Model Zoo de Xylolabs.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | WikiText-2 KL | Top-1 | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs MLX 6-bit (este) | 6,400 GB | 6 bits OBS/GPTQ | 0,008834 | 95,50 % | Apache 2.0 |
| Xylolabs MLX 8-bit | 7,930 GB | 8 bits | 0,007998 | 95,64 % | Apache 2.0 |
| Xylolabs MLX 4-bit | 5,282 GB | 4 bits | 0,029642 | 92,34 % | Apache 2.0 |

Frente a la versión 8 bits, la 6 bits ahorra 1,53 GB con una pérdida de 0,14 puntos de top-1; frente a la 4 bits, gana 3,16 puntos de top-1 a cambio de 1,12 GB adicionales. No se dispone de datos para comparar con otras cuantizaciones de terceros del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todas las limitaciones del modelo base `google/gemma-4-E4B`, que no se detallan en esta ficha.
- La cuantización introduce pérdida de precisión: 95,50 % de coincidencia top-1 frente a BF16 implica que aproximadamente 1 de cada 20 tokens difiere de la referencia en WikiText-2.
- Riesgo de alucinación: no se documenta en la información disponible; es un riesgo general de los modelos de lenguaje que debe evaluarse en el caso de uso concreto.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google y las condiciones de la licencia de Gemma 4 enlazada en la model card.
- Compatibilidad: los pesos están en formato MLX, por lo que no son directamente utilizables en vLLM, llama.cpp, Ollama ni TGI; requieren `mlx-lm` y hardware Apple Silicon.
- Idiomas: se declaran más de 140 idiomas para la familia, pero la calidad por idioma no está verificada en esta ficha.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
