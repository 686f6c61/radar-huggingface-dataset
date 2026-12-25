# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

Xylolabs/gemma-4-E2B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo google/gemma-4-E2B, la variante más pequeña de la familia Gemma 4 de Google DeepMind. El modelo está pensado para ejecutarse en hardware Apple mediante la librería mlx-lm y conserva únicamente las capacidades de texto del modelo original, descartando las entradas de imagen y audio que sí soporta el modelo base.

Con 3,160 GB de pesos, esta cuantización de menos de 4,5 bits por peso (bpw) está orientada a entornos con memoria limitada, como portátiles Apple Silicon. Según los datos del autor, mantiene un 92,80 % de coincidencia top-1 con los pesos BF16 de referencia en WikiText-2, con una divergencia KL de 0,026901.

Es relevante porque permite desplegar localmente, sin GPU dedicada, un modelo que hereda de Gemma 4 el soporte de 128K tokens de contexto, multimodidad (limitada aquí a texto), soporte nativo de system prompt, function calling y modos de razonamiento configurables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: atención local con ventana deslizante intercalada con atención global completa (última capa siempre global) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (según la model card de Gemma 4 para modelos pequeños; E2B pertenece a ese grupo) |
| Tipos de cuantizacion | 4-bit MLX (menos de 4,5 bpw); el autor publica además variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible en esta ficha; el modelo base Gemma 4 declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 3,160 GB; librería mlx |
| Modelo base | google/gemma-4-E2B (relación: quantized) |
| Pipeline | text-generation |
| Librería | mlx-lm (probado con mlx-lm==0.32.2) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E2B, miembro más pequeño de la familia Gemma 4 de Google DeepMind, que incluye variantes densas y Mixture-of-Experts (E2B, E4B, 12B, 26B A4B y 31B). Gemma 4 emplea un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global; este diseño reduce el consumo de memoria y acelera el procesado en contexto largo. En el caso concreto de E2B, la model card del modelo base indica que es multimodal (texto, imagen, vídeo y audio), pero esta conversión MLX es solo de texto.

Xylolabs ha realizado la conversión de los pesos BF16 a MLX y su cuantización a 4 bits, sin información disponible sobre el proceso de cuantización (por ejemplo, calibración o método exacto más allá de la etiqueta "quantized"). Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card del repositorio remite al informe técnico de Gemma 4 (arXiv:2607.02770) para esos detalles, no incluidos en la información disponible. La familia Gemma 4 sí declara modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system`.

## Capacidades

- Generación de texto en modo conversacional y de continuación.
- Razonamiento con modos de razonamiento configurables (etiquetas think), heredado del modelo base.
- Codificación y capacidades agénticas mejoradas respecto a Gemma 3, según la model card del modelo base.
- Function calling nativo, orientado a agentes autónomos.
- Soporte nativo del rol `system` para conversaciones más estructuradas.
- Contexto de 128K tokens (familia pequeña de Gemma 4).
- Multilingüismo heredado del modelo base (más de 140 idiomas declarados en la familia Gemma 4).
- Capacidades multimodales del modelo base (imagen, vídeo y audio en E2B) **no están disponibles** en esta conversión, que es solo de texto.

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: ejecución mediante `mlx_lm.generate` con 3,160 GB de pesos, adecuada para portátiles con memoria unificada moderada sin GPU dedicada.
- Generación de código en editor o CLI integrada en flujos locales: el soporte de function calling y de rol `system` permite construir agentes de codificación que invocan herramientas desde el terminal.
- Automatización de tareas agénticas de varios pasos: el native function calling y el contexto de 128K permiten mantener el estado de una tarea larga con múltiples llamadas a herramientas.
- Procesado de documentos largos en local: resúmenes, extracción de datos y preguntas y respuestas sobre textos de hasta 128K tokens sin enviar datos a servicios externos.
- Chat de atención al cliente con conversaciones multi-turno: el rol `system` nativo y el contexto largo facilitan mantener instrucciones persistentes y el historial completo de la conversación.
- Prototipado e investigación en entornos sin GPU NVIDIA: al ser MLX, se integra directamente en el ecosistema Apple (mlx-lm) para experimentar con cuantización e inferencia local.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de fidelidad frente a BF16 (WikiText-2, chat y held-out), útil para decidir entre las variantes de 3, 4, 6 y 8 bits según el presupuesto de memoria.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantización publicados por el autor (WikiText-2, chat y held-out, frente a los pesos MLX BF16 del modelo):

| Variante | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 3,160 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| Xylolabs MLX 6-bit | 3,886 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| Xylolabs MLX 3-bit | 2,542 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores miden la fidelidad de la cuantización respecto a los pesos BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- El repositorio ocupa 3,2 GB y los pesos de la variante 4-bit ocupan 3,160 GB; la memoria necesaria para inferencia debe añadir el coste del contexto KV, del que no se dispone de cifras concretas.
- Diseñado para Apple Silicon mediante MLX y mlx-lm (versión de referencia: mlx-lm==0.32.2); no hay datos de soporte en GPU NVIDIA.
- Cabe en portátiles y equipos Apple con memoria unificada moderada, aunque no se publican requisitos mínimos concretos.
- Opción de menor huella: la variante de 3 bits del mismo autor (2,542 GB), con una fidelidad notablemente inferior (top-1 del 80,97 % en WikiText-2).
- Opciones de despliegue documentadas: `mlx_lm.generate` y la guía de model zoo del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Cuantización | Contexto | Fidelidad top-1 (WikiText-2) | Licencia | Plataforma |
|---|---:|---|---:|---:|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | 3,160 GB | 4-bit MLX | 128K (familia Gemma 4 pequeña) | 92,80 % | Apache 2.0 | Apple MLX |
| Xylolabs/gemma-4-E2B-MLX-6bit | 3,886 GB | 6-bit MLX | 128K | 96,39 % | Apache 2.0 | Apple MLX |
| Xylolabs/gemma-4-E2B-MLX-8bit | 4,918 GB | 8-bit MLX | 128K | 97,44 % | Apache 2.0 | Apple MLX |
| Xylolabs/gemma-4-E2B-MLX-3bit | 2,542 GB | 3-bit MLX | 128K | 80,97 % | Apache 2.0 | Apple MLX |

No se dispone de datos de rendimiento absoluto del modelo base (google/gemma-4-E2B) en esta información, por lo que la comparativa se limita a las variantes de cuantización del mismo autor. Modelos comparables de otros fabricantes: no disponible.

## Limitaciones y advertencias

- Esta conversión es solo de texto: pierde las capacidades de imagen, vídeo y audio del modelo base google/gemma-4-E2B.
- La cuantización a 4 bits introduce una degradación medible frente a BF16: KL de 0,026901 en WikiText-2 y top-1 del 92,80 %; en el "answer check" obtiene 6/7 frente a 7/7 de las variantes de 6 y 3 bits.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación de veracidad publicada para esta variante.
- No hay datos sobre sesgos del modelo en la información disponible.
- Los idiomas soportados por esta conversión no están declarados explícitamente; los "más de 140 idiomas" corresponden al modelo base Gemma 4.
- Licencia Apache 2.0, permisiva para uso comercial, con los avisos de LICENSE y NOTICE incluidos en el repositorio.
- Dependencia del ecosistema MLX: no es directamente utilizable en vLLM, llama.cpp ni TGI sin conversión adicional.
- El repositorio tiene 313 descargas y 0 "likes"; es una conversión reciente (creada el 2026-12-01) con poca validación comunitaria.
- No hay datos de comportamiento en contexto largo (128K) para esta cuantización concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Model card upstream (commit): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Guía de ejecución (model zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
