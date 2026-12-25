# Xylolabs/gemma-4-E2B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-8bit` es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal `google/gemma-4-E2B` de Google DeepMind, publicada por Xylolabs y orientada a su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, ventanas de contexto de hasta 256K tokens en los modelos medianos y 128K en los pequeños, y soporte multilingüe en más de 140 idiomas. E2B es el tamaño más pequeño de la familia, con audio e imagen nativos en el modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 en equipos con memoria unificada limitada: el repo ocupa 5,0 GB y el artefacto cuantizado declarado por el autor mide 4,918 GB. El autor reporta una divergencia KL de 0,002460 frente a los pesos MLX BF16 en WikiText-2, con un 97,44 % de coincidencia top-1, datos que sitúan la pérdida de fidelidad respecto al original en un rango bajo para un esquema de 8 bits.

Se trata de una conversión de pesos, no de un modelo entrenado desde cero: no hay datos de entrenamiento propios ni innovaciones algorítmicas más allá del pipeline de cuantización aplicado. El uso previsto es generación de texto en local sobre macOS con Apple Silicon, mediante la librería MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle para la variante E2B; la familia Gemma 4 emplea atención híbrida que intercala ventana deslizante local con atención global completa, con la última capa siempre global |
| Parametros totales | No disponible (el recuento de parámetros del repo figura sin verificar y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens en los modelos pequeños de la familia (el modelo base E2B pertenece a ese grupo); no confirmado específicamente para esta conversión |
| Tipos de cuantizacion | 8 bits (esta variante). El autor publica además variantes de 6, 4 y 3 bits del mismo modelo base |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; la model card de esta conversión no lista idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`), pipeline `text-generation` |

Datos adicionales del repo: tamaño 5,0 GB, 302 descargas, 0 likes, creado el 2026-12-01 y actualizado el 2026-12-24. Referencia arXiv asociada: 2607.02770.

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` forma parte de Gemma 4, la familia de modelos abiertos de Google DeepMind, que incluye variantes densas y Mixture-of-Experts en cinco tamaños: E2B, E4B, 12B, 26B A4B y 31B. La model card del modelo base describe un mecanismo de atención híbrido que alterna atención local con ventana deslizante y atención global completa, garantizando que la última capa sea siempre global, lo que reduce el coste de memoria y mantiene el procesamiento de secuencias largas. No se detallan para E2B el número de capas, dimensiones ocultas ni el número de expertos, y no hay datos sobre tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Esta publicación concreta no añade entrenamiento: Xylolabs convierte los pesos del modelo base a MLX y los cuantiza a 8 bits, según se indica en el aviso de licencia y en el archivo `NOTICE` del repositorio. La model card del modelo base menciona que la familia incorpora modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system`, pero la conversión se etiqueta como `text-generation` y se describe explícitamente como pesos solo de texto, orientados a `mlx-lm`.

## Capacidades

- Generación de texto en local con `mlx-lm` (versión recomendada 0.32.2 en el quickstart del autor).
- Razonamiento con modos de pensamiento configurables, según la familia Gemma 4; en el modelo base se habilitan mediante etiquetas think.
- Soporte nativo del rol `system` en la conversación, según la model card del modelo base.
- Capacidad multilingüe en más de 140 idiomas (modelo base).
- Capacidades de codificación y agentes con function calling nativo (modelo base); esta variante se publica solo con la tarea `text-generation`.
- En el modelo base E2B, entrada multimodal de texto, imagen, vídeo y audio; esta conversión declara ser de pesos solo de texto, por lo que no se garantizan las capacidades multimodales.
- Despliegue con decodificación y generación por lotes mediante `mlx_lm` (el repositorio enlaza a `ml-explore/mlx-lm`).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: la cuantización a 8 bits reduce el artefacto a 4,918 GB, lo que permite cargar el modelo en equipos de memoria unificada moderada y ejecutar generación de texto sin conexión mediante `mlx_lm.generate`.
- Asistentes de desarrollo en机上 local: con el soporte de function calling del modelo base, se puede integrar como backend de un agente de codificación que ejecute herramientas locales desde un Mac sin depender de API externas.
- Procesamiento de documentos largos en local: el contexto de 128K tokens de los modelos pequeños de Gemma 4 permite resumir, extraer campos o responder preguntas sobre contratos, informes y transcripciones sin segmentación agresiva.
- Aplicaciones multilingües en escritorio: con más de 140 idiomas en el modelo base, sirve para traducción, redacción y clasificación en entornos sin conexión donde no se puede enviar texto a un servicio en la nube.
- Prototipado rápido de pipelines RAG: al caber en memoria unificada y disponer de una interfaz Python directa con `mlx-lm`, es adecuado para iterar localmente antes de mover el sistema a un modelo mayor o a un servidor.
- Generación de texto embebida en herramientas CLI: la API de `mlx_lm.generate` permite incorporar el modelo a scripts de línea de comandos para reescritura, resumen o generación de GLOSARIOS en documentación técnica.
- Experimentación académica con cuantización: el repositorio publica comparativas de KL y top-1 frente a BF16 para variantes de 8, 6, 4 y 3 bits, lo que lo convierte en un punto de partida útil para estudios de compromiso tamaño-fidelidad.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantización frente a los pesos MLX BF16 del mismo modelo base, no de evaluaciones de capacidad como MMLU o HumanEval. El autor reporta las siguientes métricas en WikiText-2, conjunto de chat y conjunto held-out:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| Xylolabs MLX 6-bit | 3,886 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| Xylolabs MLX 3-bit | 2,542 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el artefacto de 8 bits mide 4,918 GB, por lo que cabe en equipos Apple Silicon con suficiente memoria unificada (orientativamente, configuraciones de 16 GB o más, considerando caché KV y overhead de `mlx-lm`). No hay mediciones publicadas de pico de memoria.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1, M2, M3, M4 y superiores); no está soportado en GPU NVIDIA ni AMD por el backend de esta publicación.
- En GPU de consumo x86: no aplica directamente; para esos entornos habría que usar los pesos originales de `google/gemma-4-E2B` u otras cuantizaciones (por ejemplo, GGUF) no presentes en esta ficha.
- Despliegue: `pip install mlx-lm==0.32.2`, con `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-8bit --prompt "..."`. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama para este repositorio.
- Latencia y throughput: no disponibles.
- Variantes alternativas del mismo autor para entornos con menos memoria: 6 bits (3,886 GB), 4 bits (3,160 GB) y 3 bits (2,542 GB), con pérdidas de fidelidad crecientes según la tabla de accuracy.

## Comparativa con modelos similares

| Modelo | Tamano del artefacto | Contexto | Licencia | Formato / backend | Notas |
|---|---:|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 4,918 GB | 128K (modelo base) | Apache 2.0 | safetensors MLX / mlx-lm | KL 0,002460, top-1 97,44 % frente a BF16 |
| Xylolabs MLX 6-bit | 3,886 GB | 128K (modelo base) | Apache 2.0 | safetensors MLX / mlx-lm | KL 0,004603, top-1 96,39 % |
| Xylolabs MLX 4-bit | 3,160 GB | 128K (modelo base) | Apache 2.0 | safetensors MLX / mlx-lm | KL 0,026901, top-1 92,80 % |
| `google/gemma-4-E2B` (original) | No disponible | 128K | Apache 2.0 | Pesos originales de Google | Referencia de calidad; soporte multimodal completo en el original |

No hay datos en la información proporcionada para comparar con cuantizaciones GGUF del mismo modelo ni con modelos de otros autores de tamaño equivalente.

## Limitaciones y advertencias

- Es una conversión cuantizada: el autor documenta una divergencia no nula frente a BF16 (KL 0,002460 y top-1 97,44 % en WikiText-2), por lo que la salida no es idéntica al modelo original.
- Solo texto: la model card describe la publicación como pesos MLX solo de texto de un modelo cuyo original es multimodal (texto, imagen, vídeo y audio en E2B); las capacidades de visión y audio no están garantizadas en esta conversión.
- Formato exclusivo para Apple Silicon: no se puede desplegar en GPU NVIDIA, AMD ni en servidores x86 con el stack `mlx-lm`; requiere usar otra distribución de pesos.
- Compatibilidad de versiones: el quickstart fija `mlx-lm==0.32.2`; versiones distintas pueden presentar diferencias de carga o de resultados.
- Riesgo de alucinación habitual en modelos generativos de tamaño pequeño; no hay datos publicados de evaluación de seguridad o de sesgos para esta conversión ni para el modelo base en la información disponible.
- El recuento de parámetros del repositorio está marcado como no verificado y no debe emplearse para estimar tamaño de pesos ni memoria.
- Licencia Apache 2.0: no impone restricciones de uso comercial, pero la model card original de Gemma enlaza a los términos de licencia de Gemma 4 en `ai.google.dev`, que conviene revisar antes de un despliegue en producción.
- No se documentan resultados de benchmarks de capacidad ni mediciones de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Model card original del modelo base (commit fijado): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio del pipeline de cuantización de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
