# Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF

## Resumen

Qwen3-Coder-Next-Turbo-GGUF es una compilación comprimida y cuantizada del modelo Qwen/Qwen3-Coder-Next, publicada por Omega-Factory. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación que combina dos operaciones: la poda de expertos del modelo MoE original (de 512 a 432 expertos enrutados, con top-10) y la cuantización posterior a formato GGUF Q4_K_M y Q2_K. El resultado reduce el peso en disco de 159,46 GB a 41,80 GB en la variante recomendada, un 73,8 % menos.

El modelo base Qwen3-Coder-Next es un transformer de tipo mezcla de expertos (MoE) con 67.586.931.456 parámetros totales, 48 capas y una longitud de contexto declarada de 262.144 tokens. Está orientado a generación de texto y tareas de código, y se distribuye bajo licencia Apache 2.0. Esta compilación mantiene esa licencia y está pensada para despliegues con llama.cpp, llama-server u Ollama.

La relevancia de esta ficha radica en que documenta de forma explícita el coste de calidad de la compresión: el autor publica una matriz de precisión con resultados medidos sobre ARC-MC, GSM8K y MATH-500, con intervalos de confianza y análisis de flips a nivel de ítem. Es un ejemplo poco habitual de model card que declara tanto lo que se gana en tamaño como lo que se pierde (o no) en capacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 48 capas |
| Parámetros totales | 67.586.931.456 |
| Parámetros activos | no disponible (top-10 expertos enrutados de 432) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | GGUF Q4_K_M (recomendada), GGUF Q2_K |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q2_K) |
| Expertos enrutados | 512 en el base, 432 tras poda |
| Tamaño en disco (Q4_K_M) | 41.798.406.016 bytes (~41,80 GB) |
| Tamaño en disco (Q2_K) | 25.786.011.520 bytes (~25,79 GB) |
| Revisión base | a7fbcb5c0e12d62a448eaa0e260346bf5dcc0feb |
| SHA-256 (Q4_K_M) | fad6147bec0bfd6154cd7d2f80d6c8e9c3fcbe05eb64a2f576433b2a7b4a7359 |
| SHA-256 (Q2_K) | f9621e07e23784cdd1a06fd93a95c6344461ef939a2cf522ec4d6af385a20bed |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados en origen. Esta compilación aplica una poda que reduce el número de expertos enrutados a 432 (manteniendo top-10 por token) y después cuantiza los pesos resultantes a GGUF. El autor advierte que el campo `base_model_relation` de Hugging Face solo admite los valores adapter, finetune, merge y quantized, y que ninguno significa "podado", por lo que se ha usado quantized como el valor más cercano y la derivación completa se detalla en la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. Tampoco se documentan innovaciones de decodificación o atención específicas más allá de la propia arquitectura MoE. La model card no incluye detalles del proceso de poda más allá del recuento de expertos, ni criterios de selección de los expertos eliminados.

## Capacidades

- Generación de texto y código: heredadas del modelo base Qwen3-Coder-Next, orientado a tareas de programación.
- Razonamiento matemático: evaluado en GSM8K y MATH-500 en la matriz de precisión del autor.
- Razonamiento de sentido común: evaluado en ARC-MC.
- Conversación multi-turno: la etiqueta conversational está presente en el repositorio.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integración con servicios de inferencia tipo API.
- Capacidades multilingües: limitadas al inglés según el campo language (en).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede ejecutarse con llama-cli o llama-server sobre una única máquina con suficiente VRAM o memoria unificada, lo que permite autocompletado y generación de funciones sin depender de APIs externas.
- Revisión de código en pipelines de CI: con 262.144 tokens de contexto, puede analizar diffs extensos o ficheros completos y señalar problemas en una sola pasada.
- Generación de documentación técnica: a partir de código fuente y comentarios, el modelo puede redactar guías y referencias de API en inglés.
- Razonamiento matemático asistido: útil para resolver problemas de GSM8K y MATH-500 en entornos educativos o de análisis, con la precisión documentada en la matriz del autor.
- Prototipado de agentes conversacionales: la etiqueta conversational y la compatibilidad con endpoints permiten montar un servicio de chat multi-turno con contexto largo.
- Despliegue en hardware con memoria limitada: la variante Q2_K (25,79 GB) está pensada para entornos "constrained edge" según el autor, lo que facilita su uso en estaciones de trabajo con menos VRAM.
- Investigación sobre compresión de modelos: la model card publica análisis de flips a nivel de ítem (McNemar), útil para estudiar el impacto de la poda y la cuantización en MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos sobre 200 ítems por categoría:

| Variante | Disco | Compresión | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|---:|
| Base-BF16 | 159,46 GB | 1,00x | 95,50 % | 94,00 % | 47,50 % |
| Q4_K_M (recomendada) | 41,80 GB | 3,81x | 96,50 % (+1,00 pp) | 94,50 % (+0,50 pp) | 49,00 % (+1,50 pp) |
| Q2_K | 25,79 GB | 6,18x | 97,50 % (+2,00 pp) | 93,00 % (-1,00 pp) | 47,50 % (+0,00 pp) |

Análisis de flips (McNemar) para Q4_K_M: ARC-MC 2 rotos / 4 arreglados, GSM8K 2 rotos / 3 arreglados, MATH-500 6 rotos / 9 arreglados. Para Q2_K: ARC-MC 1 roto / 5 arreglados, GSM8K 3 rotos / 1 arreglado, MATH-500 11 rotos / 11 arreglados. El autor indica que las diferencias están dentro del intervalo de confianza del 95 % y no deben interpretarse como mejora de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor; el tamaño en disco no equivale a requisito de VRAM, ya que la caché KV depende de la arquitectura, el backend, el batch y la longitud de contexto.
- GPU recomendadas: el autor cita NVIDIA H200 en el entorno de evaluación, pero no califica el modelo como "qualified" para ningún hardware concreto.
- ¿Cabe en GPU de consumo? No confirmado. La variante Q4_K_M ocupa 41,80 GB en disco y la Q2_K 25,79 GB, por lo que la Q2_K podría caber en GPUs de consumo de gama alta con 24 GB solo si el runtime y la caché KV lo permiten; el autor no lo garantiza.
- Opciones de despliegue: llama-cli, llama-server y Ollama (comando `ollama run hf.co/Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-Coder-Next-Turbo-GGUF (este) | 67,59 B (MoE, 432 expertos) | 262.144 | GGUF Q4_K_M, Q2_K | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-Next (base) | 67,59 B (MoE, 512 expertos) | 262.144 | BF16 / GGUF BF16 | Apache 2.0 | Hugging Face |
| Otras compilaciones GGUF de Qwen3-Coder-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la información proporcionada no incluye otras compilaciones ni modelos alternativos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- La compresión no añade capacidad: el autor lo declara explícitamente ("compression, not improvement").
- Las diferencias en ARC-MC, GSM8K y MATH-500 están dentro del intervalo de confianza del 95 %; no deben interpretarse como mejoras ni como ausencia de degradación.
- El modelo solo declara soporte de inglés; el uso en castellano no está validado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos.
- Sesgos: no documentados en la model card.
- La poda de expertos (512 a 432) puede afectar a dominios no cubiertos por las tres pruebas publicadas; no se han medido otras capacidades.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada en la model card.
- El autor no califica el modelo para ningún hardware concreto ("Not qualified") ni publica requisitos de VRAM medidos; es necesario hacer perfilado de memoria en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-Coder-Next-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia del base: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Página de release de Omega Factory: https://omega-factory.ai/models/qwen3-coder-next-turbo-gguf-v1
- Organización en Hugging Face: https://huggingface.co/Omega-Factory
- Sitio de Omega Factory: https://omega-factory.ai
