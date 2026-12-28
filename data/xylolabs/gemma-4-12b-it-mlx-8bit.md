# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-8bit` es una conversión a 8 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicada por Xylolabs el 1 de diciembre de 2026. No es un modelo entrenado desde cero, sino una cuantización del checkpoint instructivo oficial de Google DeepMind orientada a ejecución local en Apple Silicon mediante `mlx-lm`. El repositorio ocupa 12,7 GB y está etiquetado con la arquitectura `gemma4_unified`, licencia Apache 2.0 y pipeline de generación de texto.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con ventanas de contexto de 128K para los modelos pequeños y 256K para los medianos, más de 140 idiomas y capacidades multimodales nativas. La variante 12B, según la model card del autor original, admite entradas de texto, imagen, vídeo y audio sin codificadores externos ("encoder-free").

La relevancia de esta ficha concreta es práctica: permite ejecutar un modelo de 12B parámetros con calidad cercana a BF16 en un Mac con memoria unificada, con una divergencia KL media de 0,2192 frente al original y un 87,5 % de coincidencia top-1, según las métricas publicadas por el cuantizador. Es, por tanto, la opción más fiel de la escalera de cuantizaciones MLX de Xylolabs para este modelo, a costa de un mayor consumo de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4; densa o MoE no especificado para la variante 12B) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens segun la model card del modelo base (los modelos pequenos de la familia usan 128K) |
| Tipos de cuantizacion | 8 bits (MLX); el mismo autor publica variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible en esta ficha; la familia Gemma 4 declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Datos adicionales del repositorio: tamano de 12,7 GB, 405 descargas, 0 likes, creado el 2026-12-01 y actualizado el 2026-12-28. El campo de idiomas del repositorio figura como no disponible.

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe el entrenamiento: se limita a indicar que se trata de "Text-only 8-bit MLX weights of gemma-4-12B-it" para `mlx-lm`. La información arquitectónica disponible procede de la model card del modelo base, incluida de forma literal en el README. Según esa fuente, Gemma 4 es una familia multimodal de Google DeepMind con variantes densas y Mixture-of-Experts, ventana de contexto de hasta 256K tokens en los modelos medianos, soporte nativo del rol `system`, modos de razonamiento configurables y capacidades mejoradas de código y agentes con function calling nativo.

La innovación específica de la variante 12B "Unified" es que integra audio y visión de forma nativa sin codificadores separados, lo que reduce el tamaño de despliegue y facilita la ejecución local en dispositivos de consumo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; tampoco se detalla el método de cuantización empleado por Xylolabs más allá de la referencia a su repositorio `tensix-bfp-gptq`.

La cuantización a 8 bits está evaluada por el autor con dos métricas frente al modelo en BF16 sobre WikiText-2, conversaciones y texto reservado: divergencia KL media de 0,2192 y acuerdo top-1 medio del 87,5 %. Para comparar, la variante de 6 bits obtiene 0,2952 de KL y 85,1 % de top-1, con un tamaño de 9,676 GB.

## Capacidades

- Generación de texto conversacional e instructiva, con soporte nativo del rol `system` heredado del modelo base.
- Razonamiento con modos de "thinking" configurables (la model card del base menciona modos de pensamiento; no se citan etiquetas literales).
- Generación y asistencia de código, con mejoras declaradas en benchmarks de programación por parte de Google DeepMind.
- Function calling y tool calling nativos, orientados a agentes autónomos y razonamiento multi-paso.
- Capacidades multimodales del modelo base: texto, imagen con relación de aspecto y resolución variables, vídeo y audio (audio nativo en E2B, E4B y 12B).
- Multilingüismo declarado en más de 140 idiomas en la familia Gemma 4.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones de muchos turnos.

Advertencia importante: el repositorio cuantizado se describe explícitamente como "Text-only", por lo que las capacidades de imagen, vídeo y audio del modelo base no están garantizadas en esta conversión MLX de 8 bits.

## Casos de uso

- Asistente local en Mac con Apple Silicon: ejecución mediante `mlx_lm.chat` o `mlx_lm.generate` sin GPU dedicada, aprovechando la memoria unificada del chip y la fidelidad del 8 bits respecto a BF16.
- Atención al cliente multi-turno: la ventana de hasta 256K tokens permite mantener historiales largos y contexto de cuenta sin truncar, con soporte del rol `system` para fijar políticas de respuesta.
- Copiloto de código en el portátil: integración en flujos de edición y revisión de código con function calling para invocar herramientas locales; el base declara mejoras específicas en benchmarks de programación.
- Agentes autónomos de varios pasos: el soporte nativo de tool calling y los modos de razonamiento configurables permiten orquestar tareas con llamadas encadenadas a APIs o scripts locales.
- Procesamiento de documentos extensos: resumen, extracción de entidades y preguntas y respuestas sobre contratos, informes o documentación técnica de cientos de miles de tokens.
- Asistencia multilingüe en local: traducción y redacción en más de 140 idiomas sin enviar datos a servicios en la nube, relevante para entornos con requisitos de privacidad.
- Razonamiento matemático y analítico: resolución de problemas paso a paso activando el modo de pensamiento del modelo base, útil en prototipos de educación o análisis financiero.
- Evaluación comparativa de cuantizaciones: uso del archivo como referencia de máxima fidelidad en la escalera 3/4/6/8 bits publicada por Xylolabs para decidir el equilibrio entre tamaño y calidad en producción.

## Benchmarks y rendimiento

La model card del repositorio solo publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,071 | 2,0230 | 53,6 % |
| Xylolabs MLX 4-bit | 6,896 | 0,8527 | 70,3 % |
| Xylolabs MLX 6-bit | 9,676 | 0,2952 | 85,1 % |
| Xylolabs MLX 8-bit | 12,652 | 0,2192 | 87,5 % |

Las métricas se calculan sobre WikiText-2, conversaciones y texto reservado; un KL menor indica mayor cercanía al modelo en BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta conversión.

## Requisitos de hardware

- Inferencia en Apple Silicon con `mlx-lm` 0.32.2; el repositorio pesa 12,652 GB, por lo que se necesita memoria unificada suficiente para cargar los pesos más la caché KV del contexto utilizado.
- Para contexto largo (hasta 256K tokens) el consumo de memoria crece de forma apreciable; conviene presupuestar holgadamente por encima del tamaño de los pesos.
- Equipos Apple con 24 GB o más de memoria unificada son el objetivo razonable para esta variante de 8 bits; no hay datos oficiales de VRAM publicados en la información disponible.
- Si el presupuesto de memoria es limitado, las variantes de 6 bits (9,676 GB) y 4 bits (6,896 GB) del mismo autor reducen el requisito con pérdidas medibles de fidelidad.
- No está pensado para GPUs NVIDIA: el formato es MLX y la librería declarada es `mlx`, no vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-8bit | no disponible (base 12B) | hasta 256K (base) | Apache 2.0 | Hugging Face, 405 descargas | 8 bits, 12,652 GB, KL media 0,2192 |
| Xylolabs/gemma-4-12B-it-MLX-6bit | no disponible (base 12B) | hasta 256K (base) | Apache 2.0 | Hugging Face | 6 bits, 9,676 GB, KL media 0,2952 |
| Xylolabs/gemma-4-12B-it-MLX-4bit | no disponible (base 12B) | hasta 256K (base) | Apache 2.0 | Hugging Face | 4 bits, 6,896 GB, KL media 0,8527 |
| Xylolabs/gemma-4-12B-it-MLX-3bit | no disponible (base 12B) | hasta 256K (base) | Apache 2.0 | Hugging Face | 3 bits, 5,071 GB, KL media 2,0230 |
| google/gemma-4-12B-it (BF16) | no disponible | hasta 256K | Apache 2.0 | Hugging Face | Modelo base oficial; referencia de calidad |

No se dispone de datos de comparación frente a modelos de otros fabricantes de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Los indicadores del repositorio figuran como no verificados; no se debe inferir el tamaño real del modelo o del consumo de memoria a partir de ellos.
- La conversión es "Text-only": las capacidades multimodales del base (imagen, vídeo y audio) no están confirmadas en este archivo.
- La cuantización introduce divergencia frente a BF16 (KL media 0,2192, top-1 87,5 %); en tareas sensibles a la precisión, como razonamiento matemático largo o generación de código crítico, conviene validar contra el modelo base.
- Compatibilidad limitada al ecosistema MLX; no es directamente usable en vLLM, TGI, llama.cpp u Ollama sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin evaluación específica publicada para esta conversión.
- No se han publicado análisis de sesgos ni evaluaciones de seguridad para esta cuantización concreta.
- Los datos de idiomas del repositorio figuran como no disponibles; el soporte multilingüe se hereda del modelo base y no ha sido verificado en el archivo MLX.
- La licencia declarada es Apache 2.0, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base por si existen condiciones adicionales.
- El campo de parámetros RSA del repositorio no es fiable; cualquier presupuesto de hardware debe basarse en el tamaño de 12,652 GB del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
