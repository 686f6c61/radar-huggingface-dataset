# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

Gemma 4 31B IT MLX 6-bit es una conversión cuantizada a 6 bits en formato MLX de `google/gemma-4-31B-it`, el modelo de 31.000 millones de parámetros en variante instruida de la familia Gemma 4 de Google DeepMind. La publicación corre a cargo de Xylolabs y está pensada para su uso con `mlx-lm` (versión de referencia 0.32.2), lo que la hace directamente ejecutable en el stack MLX de Apple Silicon. El modelo base es multimodal (texto e imagen de entrada, salida de texto) con ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas, aunque esta conversión es text-only.

El problema que resuelve es el de desplegar un modelo de razonamiento de 31B en hardware con memoria restringida, por ejemplo portátiles con Apple Silicon, manteniendo una fidelidad alta respecto al BF16 original. En la medición del autor, la versión 6-bit ocupa 24,943 GB (frente a 32,617 GB del 8-bit) y conserva un 97,676 % de acuerdo top-1 con BF16 y una divergencia KL media de 0,007726 en conversaciones en inglés y coreano, lo que la sitúa en el punto dulce entre tamaño y fidelidad frente a las variantes de 4 y 3 bits.

Es relevante ahora porque permite ejecutar inferencia de un modelo de frontera abierto y de contexto muy largo en equipos locales sin GPU de centro de datos, con licencia Apache 2.0 y pesos en safetensors compatibles con el ecosistema MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global (última capa siempre global); modelo base de Google DeepMind |
| Parámetros totales | 31B (según denominación del modelo base `google/gemma-4-31B-it`); recuento no verificado en esta conversión |
| Parámetros activos | no disponible (no consta que esta variante sea MoE; la familia Gemma 4 incluye una variante MoE separada de 26B A4B) |
| Longitud de contexto | hasta 256K tokens en el modelo base (los modelos medianos de la familia soportan 256K; los pequeños, 128K) |
| Tipos de cuantización | 6 bits por peso (cuantización con OBS y reconstrucción por bloques); existen variantes hermanas de 8, 4 y 3 bits del mismo autor |
| Idiomas soportados | más de 140 en el modelo base; la model card de esta conversión indica "no disponibles" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`), repositorio de 25,0 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de atención híbrida que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Este diseño reduce el coste de memoria y el tiempo de procesamiento en contextos largos sin perder la capacidad de modelar dependencias entre posiciones distantes, y es coherente con la ventana de hasta 256K tokens del modelo base. La familia Gemma 4 combina variantes densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B); esta conversión corresponde al tamaño 31B en su variante instruida.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni de detalles sobre RLHF o DPO del modelo base; sí consta que Gemma 4 añade modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades de function calling. La contribución técnica propia de esta publicación es la conversión a MLX y la cuantización a 6 bits realizada por Xylolabs mediante OBS (optimal brain score) y reconstrucción por bloques, con el detalle recogido en el fichero `NOTICE`. El autor publica además una comparativa de fidelidad frente a BF16 medida en NVIDIA H200 con `mlx-lm` sobre conversaciones en inglés y coreano.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Generación de código y tareas de matemáticas, con mejoras declaradas por Google en benchmarks de programación respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling / tool calling y de agentes autónomos con razonamiento multi-paso.
- Conversación multi-turno con rol `system` nativo para control estructurado del comportamiento.
- Capacidades multilingües: más de 140 idiomas en el modelo base.
- Nota importante: esta conversión es exclusivamente de texto (`Text-only MLX weights`), por lo que las capacidades de imagen, vídeo y audio del modelo base multimodales no se anuncian para esta versión.

## Casos de uso

- Asistente local de programación en Apple Silicon: el modelo puede ejecutarse con `mlx_lm.chat` en un portátil o Mac Studio y mantener sesiones largas de edición de código gracias a la ventana de contexto de hasta 256K tokens del modelo base.
- Atención al cliente multilingüe en local: con más de 140 idiomas en el modelo base y rol `system` nativo, permite desplegar un asistente con directrices persistentes sin depender de servicios en la nube.
- Agentes con llamadas a herramientas: el soporte nativo de function calling y multi-step reasoning permite construir flujos que consultan APIs, bases de datos o herramientas de cálculo en pipelines internos.
- Análisis de documentos extensos: la combinación de ventana de 256K y cuantización a 6 bits permite resumir, extraer información y responder preguntas sobre contratos, informes o expedientes técnicos que no cabrían en contextos de 8K o 32K.
- Generación y revisión de código en entornos de desarrollo integrados con inferencia local: útil en entornos con requisitos de confidencialidad donde el código no puede salir de la máquina.
- Prototipado de razonamiento matemático y científico: el modo de pensamiento configurable del modelo base permite activar decodificación con cadenas de razonamiento extensas para problemas de lógica y cálculo.
- Investigación sobre cuantización en MLX: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que lo convierte en un punto de partida reproducible para comparar fidelidad por tamaño de cuantización.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares; únicamente ofrece métricas de fidelidad de la cuantización frente al modelo MLX BF16, medidas en NVIDIA H200 con `mlx-lm` sobre conversaciones en inglés y coreano:

| Variante Xylolabs MLX | Tamaño | KL chat-template | Top-1 |
|---|---:|---:|---:|
| 8-bit | 32,617 GB | 0,003032 | 98,360 % |
| 6-bit (esta) | 24,943 GB | 0,007726 | 97,676 % |
| 4-bit | 17,974 GB | 0,061549 | 92,135 % |
| 3-bit | 14,726 GB | 0,215754 | 84,779 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio pesa 25,0 GB y la medición del autor cifra la variante 6-bit en 24,943 GB, por lo que se requiere memoria unificada o VRAM suficiente para cargar ese volumen de pesos más el caché KV.
- El formato MLX está orientado a Apple Silicon; la ejecución de referencia es `mlx-lm`, por lo que el hardware natural son equipos con memoria unificada (Mac con 36 GB o 48 GB en adelante para trabajar con holgura y contexto largo).
- El propio autor realizó las mediciones de fidelidad en NVIDIA H200 con `mlx-lm`, aunque el uso final recomendado es el stack MLX.
- No cabe en GPUs de consumo con 8 o 12 GB en esta cuantización; para capacidades más modestas el mismo autor publica versiones de 4-bit (17,974 GB) y 3-bit (14,726 GB).
- Despliegue en MLX: `mlx_lm.generate` y `mlx_lm.chat` con `mlx-lm==0.32.2`; guía de ejecución en el Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Biblioteca / formato | Tamano | Contexto | Fidelidad vs BF16 | Licencia |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 8-bit | MLX safetensors | 32,617 GB | 256K (base) | KL 0,003032 / top-1 98,360 % | Apache 2.0 |
| Xylolabs gemma-4-31B-it MLX 6-bit | MLX safetensors | 24,943 GB | 256K (base) | KL 0,007726 / top-1 97,676 % | Apache 2.0 |
| Xylolabs gemma-4-31B-it MLX 4-bit | MLX safetensors | 17,974 GB | 256K (base) | KL 0,061549 / top-1 92,135 % | Apache 2.0 |
| Xylolabs gemma-4-31B-it MLX 3-bit | MLX safetensors | 14,726 GB | 256K (base) | KL 0,215754 / top-1 84,779 % | Apache 2.0 |
| google/gemma-4-31B-it (BF16) | safetensors | no disponible | 256K | referencia | Apache 2.0 (base) |

La comparativa con modelos de otras familias (por ejemplo, modelos densos o MoE de 30B de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión es solo de texto: pierde las capacidades multimodales (imagen, vídeo, audio) del modelo base.
- Al ser una cuantización a 6 bits, no es idéntica al BF16 original: el autor reporta una divergencia KL de 0,007726 y un 97,676 % de acuerdo top-1, lo que puede traducirse en degradación en tareas sensibles a la precisión (matemáticas exactas, formato estricto de salida).
- El recuento de parámetros no se ha verificado para esta conversión; el tamaño de pesos y los requisitos de memoria deben tomarse de la medición de 24,943 GB reportada por el autor.
- Riesgo de alucinación no cuantificado en la información disponible; es inherente a los modelos de lenguaje de 31B y debe mitigarse con verificación y tool calling.
- Idiomas: la model card de esta conversión marca los idiomas como "no disponibles"; el dato de más de 140 idiomas proviene del modelo base y puede no reflejarse íntegramente tras la cuantización.
- Licencia: Apache 2.0 según la model card y el fichero `LICENSE`; conviene revisar el `NOTICE` para las condiciones de la conversión y la cuantización.
- Requiere `mlx-lm==0.32.2` (versión fijada por el autor); versiones distintas pueden presentar incompatibilidades de carga.
- Dependencia del ecosistema Apple MLX para la inferencia optimizada; no es un formato GGUF ni directamente compatible con vLLM o llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
