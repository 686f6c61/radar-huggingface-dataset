# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit es una cuantización en 8 bits para MLX de una variante "sin censura" (abliterated) del modelo Qwen3.8-27B de Alibaba, publicada por el usuario Xylolabs bajo licencia Apache-2.0. El modelo base es un transformer causal denso de 27.000 millones de parámetros con codificador de visión nativo, 64 capas, dimensión oculta de 5120 y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000. La variante uncensored elimina los rechazos del modelo de lenguaje mediante una proyección sin entrenamiento, mientras que el codificador de visión permanece inalterado en BF16.

El paquete pesa 29,5 GB repartidos en 7 ficheros en formato safetensors, pensado para ejecutarse con la librería mlx-vlm en Macs con Apple Silicon. La relevancia de esta versión radica en que ofrece una alternativa de despliegue local para hardware de Apple con requisitos de memoria moderados (48 GB de memoria unificada), manteniendo una fidelidad muy alta respecto al modelo sin cuantizar (KL media de 0,0012 y 98,73 % de coincidencia top-1 frente al BF16). Además, el modelo base incorpora visión-lenguaje, modo de razonamiento configurable y soporte para tareas agénticas de largo horizonte, lo que lo convierte en una opción interesante para evaluación de modelos abiertos en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con Multi-Token Prediction (MTP) |
| Parametros totales | 27B (modelo de lenguaje); el total exacto incluyendo el codificador de visión no está disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el autor publica también una variante MLX 4-bit de 17,74 GB |
| Idiomas soportados | No disponible en la ficha; el modelo base Qwen3.8-27B es multilingüe pero no se detallan los idiomas concretos |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 7 ficheros, 29,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso que combina bloques de Gated DeltaNet (atención lineal, 48 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention convencional (24 cabezas Q, 4 cabezas KV, dimensión 256, RoPE de 64). La disposición se repite 16 veces según el patrón 3 bloques DeltaNet seguidos de 1 bloque de atención clásica, cada uno seguido de una FFN con dimensión intermedia de 17.408. El vocabulario está acolchado a 248.320 tokens y el entrenamiento incluyó Multi-Token Prediction. La cuantización a 8 bits es una cuantización de pesos MLX aplicada tras el post-entrenamiento del modelo original; el codificador de visión se mantiene en BF16.

El proceso de eliminación de rechazos ("abliteration") se realizó mediante una proyección sin entrenamiento sobre los pesos del modelo de lenguaje, manteniendo el codificador de visión sin modificar. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada. El autor indica que ciertas métricas de KL de chat se recalcularon el 28 de diciembre de 2026 tras detectarse que se habían medido sobre textos de prueba incorrectos.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto y desactivable por petición.
- Control del esfuerzo de razonamiento mediante el parámetro `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (pipeline image-text-to-text, incluye vídeos de hasta una hora según el modelo base).
- Capacidades de programación y trabajo profesional reforzadas frente a generaciones anteriores (declaraciones del modelo base, sin cifras adicionales en la ficha).
- Ejecución agéntica y planificación autónoma en tareas multi-paso, con manejo de retroalimentación del entorno.
- Compatibilidad con harnesses y herramientas de desarrollo populares (según el modelo base).
- Respuestas sin rechazos en la variante uncensored, orientada a casos donde el modelo base aplica filtros o negativas.
- Multilingüismo: el modelo base pertenece a la familia Qwen multilingüe, pero no se detalla el conjunto exacto de idiomas.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno de hasta 262.144 tokens nativos permiten mantener historiales extensos y contexto de producto sin truncar; el modelo puede gestionar múltiples interacciones en un mismo hilo.
- Generación y revisión de código de forma local en Mac: el modelo base declara mejoras en programación y soporte para harnesses de desarrollo, por lo que puede integrarse en editores o pipelines locales mediante mlx-vlm.
- Análisis de documentos y diagramas técnicos: el codificador de visión permite procesar capturas de pantalla, PDF renderizados o gráficos STEM junto con texto de soporte, útil para tareas de QA documental.
- Investigación con modelos sin filtros de contenido: la variante uncensored resulta adecuada para investigación de seguridad, red-teaming o estudios sobre sesgos y alineación donde los rechazos del modelo original interfieren con la evaluación.
- Automatización agéntica de tareas de larga duración: el modelo base está diseñado para tareas de horizonte largo con planificación autónoma, por lo que puede encadenar acciones sobre herramientas y procesar feedback del entorno.
- Procesamiento de vídeo y transcripciones: al soportar vídeos de larga duración según el modelo base, puede usarse para resúmenes o análisis de contenido audiovisual en local.
- Análisis en entornos con requisitos de privacidad: al ejecutarse en memoria unificada en Mac, los datos no salen del dispositivo, lo que es útil para datos médicos o confidenciales.
- Educación y tutoría: el control del modo de razonamiento permite generar explicaciones paso a paso ajustando la profundidad con `reasoning_effort`.

## Benchmarks y rendimiento

El autor publica resultados del modelo base BF16 antes de la cuantización, con el modo de pensamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen3.8-27B) | 82,63 % | 96,82 % | 72,78 % | 76,07 % | 80,41 % |
| Uncensored (BF16) | 82,92 % | 96,66 % | 72,44 % | 78,13 % | 82,62 % |

Métricas de fidelidad de la cuantización MLX 8-bit frente al modelo BF16 uncensored, medidas en PyTorch sobre H200 con ventanas de 512 tokens (80 WikiText-2, 39 chat, 40 held-out):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73 % |
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35 % |

No se han publicado cifras de benchmarks específicas para la variante abliterated en MMLU-pro, HumanEval ni otras tareas no listadas arriba.

## Requisitos de hardware

- Requiere Apple Silicon con al menos 48 GB de memoria unificada para cargar el modelo completo (29,5 GB de pesos más overhead de ejecución).
- Alternativa más ligera: la variante MLX 4-bit de 17,74 GB podría cargarse en equipos con menos memoria, con una degradación notable en fidelidad (Mean KL 0,0256 frente a 0,0012 y top-1 93,35 % frente a 98,73 %).
- No está orientado a GPUs CUDA: requiere la librería `mlx-vlm >= 0.8.6` y el formato MLX, por lo que no se despliega con vLLM, TGI ni llama.cpp de forma nativa.
- El modelo base Qwen3.8-27B en BF16 sí es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según el modelo base.
- Latencia y throughput específicos de MLX no están disponibles en la información proporcionada; las mediciones de fidelidad se hicieron en H200 con PyTorch, no en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | 27B (dense) | 262.144 nativo, hasta 1.000.000 | Apache-2.0 | MLX safetensors 8-bit (29,5 GB) | Variante sin censura, solo MLX/Apple Silicon |
| hletrd/Qwen3.8-27B-Uncensored | 27B (dense) | 262.144 nativo | Apache-2.0 | BF16 (no disponible tamaño exacto) | Mismo linaje uncensored, sin cuantizar |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | 27B (dense) | 262.144 nativo | Apache-2.0 | MLX 4-bit (17,74 GB) | Menor fidelidad (Mean KL 0,0256) |
| Qwen/Qwen3.8-27B | 27B (dense) | 262.144 nativo | Apache-2.0 | Transformers BF16 | Modelo original con filtros de seguridad |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo de lenguaje, por lo que puede generar contenido inapropiado o potencialmente dañino. Es responsabilidad del usuario implementar moderación adicional en producción.
- El modelo base y la variante pueden alucinar; la cuantización 8-bit añade cierta pérdida de fidelidad (Mean KL 0,0012, top-1 98,73 %, no despreciable en tareas sensibles).
- Solo funciona en Apple Silicon vía MLX; no hay pesos para CUDA ni engines como vLLM sin reconvertir.
- Requiere 48 GB de memoria unificada mínimo, lo que excluye muchos equipos de consumo estándar.
- El autor corrigió métricas de KL de chat previamente publicadas (28 de diciembre de 2026), lo que indica que la documentación puede cambiar; comprobar las versiones de la ficha antes de confiar en las cifras.
- No se detallan los idiomas soportados; el rendimiento en español y otras lenguas no está documentado en la ficha.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre los contenidos generados recae en el usuario final.
- No es compatible con despliegue en GPU NVIDIA pese a que las métricas de fidelidad se midieron en H200 con PyTorch; no se han publicado cifras de rendimiento real en Apple Silicon.
- El modelo está orientado a tareas multimodales (image-text-to-text), pero el codificador de visión no ha sido verificado tras la abliteration salvo por la afirmación del autor de mantenerlo en BF16 sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante BF16 uncensored: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/MANIFEST
- Qwen Cloud (servicio oficial): https://www.qwencloud.com/system/files?file=https://www.qwencloud.com/models/qwen3.8-27b
