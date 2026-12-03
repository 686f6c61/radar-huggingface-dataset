# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen

Gemma 4 12B MLX 4-bit es una cuantización de 4 bits en formato MLX del modelo google/gemma-4-12B, publicada por Xylolabs para su ejecución con la librería `mlx-lm` en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una saga de modelos abiertos multimodales (texto, imagen, audio y vídeo) que en esta variante de 12B conserva las torres de audio y visión nativas en el modelo original, aunque esta conversión concreta las omite y deja únicamente los pesos de texto.

El interés de esta ficha radica en que permite ejecutar un modelo de casi 12.000 millones de parámetros en un Mac con memoria unificada relativamente modesta: los pesos cuantizados ocupan 6,9 GB y caben en equipos con 16 GB de RAM unificada, como un Mac mini M4. La cuantización a 4 bits introduce una degradación medible frente a BF16 (KL de 0,054 en WikiText-2 y una concordancia top-1 del 91,4 %), pero mantiene una calidad aceptable para generación de texto en local.

La licencia Apache 2.0 del modelo base y de esta conversión facilita el uso comercial, aunque conviene revisar el NOTICE y la licencia específica de Gemma 4 publicada por Google. El modelo está pensado para desarrolladores que quieran inferencia local en macOS sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; el 12B es denso, no MoE) |
| Parametros totales | 11.907.350.272 (11,9 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens en esta conversión MLX según la guía de hardware del autor; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 4 bits (MLX); existe también una versión MLX 8-bit y pesos GGUF en repos separados |
| Idiomas soportados | no disponible en esta conversión; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6,9 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B es un transformer denso de la familia Gemma 4, que combina variantes densas y Mixture-of-Experts (E2B, E4B, 12B, 26B A4B y 31B). La familia incorpora modos de razonamiento configurables (thinking modes), soporte multimodal nativo sin codificadores separados (encoder-free) para texto, imagen, vídeo y audio, y una ventana de contexto de hasta 256K tokens en el modelo original. El 12B es la variante que conserva audio y visión nativos dentro de la familia.

Esta conversión concreta, realizada por Xylolabs, transforma los pesos a formato MLX y los cuantiza a 4 bits, eliminando las torres de visión y audio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base a partir de la información proporcionada. La model card del autor no detalla innovaciones de decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Generación de texto en formato MLX para `mlx-lm`, orientada a ejecución local en Apple Silicon.
- Razonamiento y resolución de problemas, heredado de la familia Gemma 4 diseñada como modelos razonadores.
- Generación de código y matemáticas, capacidades declaradas para la familia Gemma 4.
- Capacidades multilingües del modelo base (más de 140 idiomas), aunque no verificadas en esta conversión.
- Modos de razonamiento configurables (thinking modes) en el modelo base; no se confirma su disponibilidad en esta cuantización.
- Tool calling y function calling: no disponible en la información proporcionada para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión y audio: no disponibles en esta conversión, ya que el autor omite explícitamente las torres de visión y audio.

## Casos de uso

- Inferencia local en Mac con 16 GB: el modelo cabe en un Mac mini M4 con memoria unificada de 16 GB gracias a sus 6,9 GB de pesos, lo que permite generar texto sin conexión y sin GPU dedicada.
- Prototipado rápido en macOS: con `mlx-lm` y un único comando (`mlx_lm.generate`) se puede probar el modelo en un portátil Apple Silicon, ideal para validar ideas antes de desplegar en servidores.
- Generación de texto en aplicaciones de escritorio: integrar el modelo en apps macOS mediante la librería MLX para tareas de redacción, resumen o reescritura con contexto de hasta 32K tokens.
- Asistentes de documentación técnica: usar la ventana de 32K para procesar manuales o ficheros de código extensos y generar explicaciones o resúmenes.
- Experimentación académica con cuantización: comparar la calidad de la versión 4-bit frente a la 8-bit y BF16 usando las métricas KL y top-1 publicadas por el autor.
- Desarrollo de chatbots de ámbito cerrado: desplegar un asistente conversacional en local para dominios con datos sensibles donde no se quiere enviar información a la nube.
- Evaluación de modelos base Gemma 4 sin infraestructura NVIDIA: servir como banco de pruebas para comparar el comportamiento del 12B en tareas de razonamiento antes de adquirir hardware dedicado.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo, medidas sobre WikiText-2 y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 12,652 GB | 0,004048 | 97,451 % | 0,003660 | 97,873 % | 6/7 |
| MLX 4-bit | 6,896 GB | 0,054240 | 91,422 % | 0,053412 | 91,608 % | 5/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta conversión.

## Requisitos de hardware

- VRAM/memoria estimada: 6,9 GB de pesos en 4 bits; se recomienda al menos 16 GB de memoria unificada para dejar margen al contexto y al runtime.
- Hardware validado por el autor: Mac mini M4 (16 GB y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB), todos con contexto de 32K.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o superior; para otros formatos existen los repos MLX 8-bit y GGUF del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-4bit | 11,9 B | 32K (esta conversión); 256K en el base | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-MLX-8bit | 11,9 B | 32K (según guía del autor) | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-GGUF | 11,9 B | no disponible | GGUF | Apache 2.0 | Hugging Face |
| google/gemma-4-12B (base) | 11,9 B | hasta 256K | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la calidad: la concordancia top-1 frente a BF16 cae al 91,4 % y el KL sube a 0,054, frente al 97,5 % y 0,004 de la versión 8-bit.
- Esta conversión elimina las torres de visión y audio, por lo que no puede procesar imágenes, vídeo ni audio aunque el modelo base sí lo haga.
- El contexto práctico en esta conversión se limita a 32K tokens según la guía del autor, muy por debajo de los 256K del modelo base.
- No se han verificado las capacidades multilingües ni el tool calling en esta cuantización concreta.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo para esta conversión.
- Aunque la licencia es Apache 2.0, conviene revisar el NOTICE y la licencia específica de Gemma 4 de Google para uso comercial y redistribución.
- Requiere hardware Apple Silicon y la librería `mlx-lm`; no es directamente compatible con vLLM, TGI o llama.cpp en su formato MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Versión MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Versión GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
