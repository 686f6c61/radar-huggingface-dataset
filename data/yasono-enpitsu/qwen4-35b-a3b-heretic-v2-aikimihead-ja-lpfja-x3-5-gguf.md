# yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF es una derivación no oficial del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario yasono-enpitsu en Hugging Face. Se distribuye exclusivamente en formato GGUF cuantizado (UD-Q4_K_XL) y su objetivo es doble: reducir la tasa de rechazos del modelo original y minimizar la mezcla de palabras en inglés y chino dentro de respuestas en japonés. El resultado es un modelo conversacional orientado a japonés (con soporte secundario de inglés) bajo licencia Apache 2.0.

Técnicamente, el modelo parte de una arquitectura Qwen4 con 56.376.690.560 parámetros totales según los pesos safetensors del modelo base, aunque el nombre comercial "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros y unos 3.000 millones activos por token. La longitud de contexto no se especifica en la información disponible. El autor no publica detalles sobre el entrenamiento original, sino solo sobre las modificaciones aplicadas sobre el modelo base.

La relevancia de esta ficha radica en que ilustra un patrón habitual en la comunidad: la composición de varios derivados Apache 2.0 (un modelo "uncensored", una cabeza de salida japonesa, un parche de tokenizador y una LoRA de corrección multilingüe) para obtener un comportamiento específico sin reentrenar. Es un caso de estudio útil para quienes despliegan modelos locales en japonés con llama.cpp u Ollama, pero también un ejemplo de los riesgos de trazabilidad y de licencias encadenadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B, derivado) |
| Parámetros totales | 56.376.690.560 (pesos safetensors del base); ~35B nominales según nombre comercial |
| Parámetros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-Q4_K_XL (GGUF, 2 shards); mmproj-BF16 para visión |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_XL), mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B de Alibaba Cloud, un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, según la convención de nombres. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La información disponible solo describe las modificaciones realizadas sobre el base.

Las modificaciones son cuatro y todas operan sobre pesos ya publicados, sin reentrenamiento completo. Primero, se parte de OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (UD-Q4_K_XL), que ya tiene intervenidas algunas capas intermedias para reducir rechazos. Segundo, se sustituyen los cuatro tensores de la cabeza de salida por los de Aikimi/Qwen4-35B-A3B-JP-GGUF, orientados a japonés. Tercero, se aplica el script patch_qwen4_ja.py de mattyatea, que impide seleccionar kanjis no JIS, hangul y partículas funcionales chinas. Cuarto, se incorpora al output layer la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v2.0) escalada ×3,5, limitada al componente que suprime palabras inglesas en contexto japonés. El segundo shard y el mmproj-BF16.gguf provienen sin cambios de unsloth/Qwen4-35B-A3B-GGUF.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con énfasis en reducir la fuga de inglés y chino en respuestas japonesas.
- Razonamiento con modo de pensamiento (thinking mode), según la evaluación del autor que menciona "思考あり" (con razonamiento).
- Capacidad multimodal de visión heredada del modelo base, disponible mediante el archivo opcional mmproj-BF16.gguf.
- Tool calling y function calling: no confirmado explícitamente en la información disponible; heredado potencialmente del base Qwen4.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación del autor.
- Capacidades multilingües limitadas a ja y en según la model card; otros idiomas no evaluados.
- Menor tasa de rechazo que el modelo original, por herencia del derivado Heretic v2.
- Tokenizador parcheado para evitar kanjis fuera de JIS, hangul y funcionales chinos en la salida.

## Casos de uso

- Asistente conversacional en japonés para atención al cliente: el parche de tokenizador y la cabeza de salida japonesa reducen la aparición de caracteres chinos y palabras inglesas, lo que mejora la naturalidad en respuestas de soporte multi-turno en japonés.
- Generación de contenido editorial en japonés: adecuado para redacción de borradores, resúmenes y reescritura donde se requiere coherencia lingüística estricta y se quiere evitar la contaminación con términos en inglés.
- Procesamiento de documentación técnica japonesa: el modelo puede resumir y responder preguntas sobre manuales y textos en japonés, con la salvedad de que la longitud de contexto no está documentada y debe validarse empíricamente.
- Investigación sobre alineación y censura: al ser un derivado "uncensored" con rechazos reducidos, sirve como objeto de estudio para analizar comportamientos de rechazo y sesgos en modelos japoneses.
- Evaluación comparativa de derivados comunitarios: útil para medir el impacto de la sustitución de cabezas de salida y de parches de tokenizador sobre la calidad lingüística, usando JCommonsenseQA y MGSM como referencia.
- Prototipado local en estaciones con GPU de consumo: al distribuirse en GGUF Q4_K_XL (24,7 GB el primer shard), puede ejecutarse con llama.cpp u Ollama en GPUs de gama alta para pruebas de concepto.
- Análisis de imágenes con texto en japonés: mediante el mmproj-BF16 opcional, puede describir o responder preguntas sobre imágenes, aunque el autor advierte que la comprensión de imágenes no está suficientemente evaluada.

## Benchmarks y rendimiento

El autor publica dos mediciones propias, con razonamiento activado, 100 preguntas por tarea, Strata 0.2.28 y una RTX 5090:

| Tarea | Resultado |
|---|---|
| JCommonsenseQA | 96 / 100 |
| MGSM (japonés) | 91 / 100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la información disponible. El autor advierte que la mezcla de idiomas se reduce pero no desaparece, y que contexto largo, visión e idiomas distintos de ja/en no están suficientemente medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: el primer shard pesa 24,7 GB y el segundo completa el Q4_K_XL; se requiere al menos ~25-30 GB de VRAM para cargar el modelo completo en GPU, o descarga parcial a RAM/CPU.
- GPU recomendadas: RTX 5090 (usada por el autor), A100 40 GB, H100, RTX 4090 24 GB (ajustada, posible con offload parcial).
- Cabe en GPU de consumo: sí, en RTX 5090 y potencialmente en RTX 4090 con offload de capas a CPU; en GPUs de 16 GB o menos requiere cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput: no disponibles. El autor reporta ejecución en RTX 5090 con Strata 0.2.28, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF) | ~35B nominales, ~3B activos | no disponible | Apache 2.0 | Japonés, sin censura, GGUF |
| Qwen/Qwen4-35B-A3B | ~35B nominales, ~3B activos | no disponible | Apache 2.0 | Base multilingüe |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF | ~35B nominales, ~3B activos | no disponible | Apache 2.0 | Sin censura, GGUF |
| Aikimi/Qwen4-35B-A3B-JP-GGUF | ~35B nominales, ~3B activos | no disponible | Apache 2.0 | Japonés, GGUF |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está respaldado por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan.
- Reducción de rechazos deliberada: puede producir contenido que el modelo original rechazaría; el autor recomienda tratar todas las salidas como no confiables y verificarlas.
- Riesgo de alucinación: no cuantificado; el autor advierte explícitamente sobre la fiabilidad de las salidas.
- Mezcla de idiomas reducida pero no eliminada; pueden aparecer términos en inglés o chino en respuestas japonesas.
- Idiomas distintos de ja y en no evaluados; el comportamiento en castellano u otros idiomas es incierto.
- Contexto largo, visión y tareas multimodales no suficientemente evaluadas.
- Licencia Apache 2.0, pero los datos de entrenamiento de componentes como Aikimi incluyen JaQuAD (CC BY-SA 3.0), lo que introduce obligaciones de atribución encadenadas a revisar en notices/.
- El autor remite a una versión más reciente (Qwen4-35B-A3B-Enpitsu-JA-v2) con base Unbound y soporte NVFP4 para RTX 5000, por lo que este modelo puede considerarse superado.
- Sin garantías de ningún tipo; el usuario asume toda la responsabilidad legal, ética y de licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Versión más reciente recomendada por el autor: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Derivado sin censura: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Cabeza de salida japonesa: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche de tokenizador japonés: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
