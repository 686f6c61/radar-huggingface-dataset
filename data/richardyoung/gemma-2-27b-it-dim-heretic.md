# richardyoung/gemma-2-27b-it-DiM-heretic

## Resumen

`richardyoung/gemma-2-27b-it-DiM-heretic` es una variante "abliterated" (también etiquetada como heretic, uncensored o decensored) del modelo `google/gemma-2-27b-it` de Google DeepMind. El autor, richardyoung, aplica una técnica de modificación de pesos orientada a eliminar los mecanismos de rechazo y alineación de seguridad del modelo original, manteniendo la arquitectura y el conocimiento subyacente. El resultado es un modelo conversacional de 27.227.128.320 parámetros (unos 27,2 mil millones) que responde a instrucciones sin las negativas típicas del modelo base.

El modelo hereda la arquitectura transformer decoder-only de la familia Gemma 2, con atención local y global alternada y una ventana de contexto de 8.192 tokens en el modelo original. Al tratarse de un derivado directo, conserva la tokenización, el tamaño de contexto y las capacidades multilingües del Gemma 2 original, aunque la información disponible no detalla cambios en esos aspectos. El repositorio ocupa 54,5 GB y se distribuye en formato safetensors compatible con la librería transformers y con text-generation-inference.

La relevancia de esta ficha radica en que documenta un modelo de la categoría "uncensored" con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. Su licencia es la Gemma, con las restricciones de uso comercial que esta implica. El número de descargas (2) y de likes (0) indica que es un modelo de nicho con escasa validación comunitaria.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, atención local/global alternada) |
| Parametros totales | 27.227.128.320 (≈27,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Gemma 2 27B usa 8.192 tokens) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado de `google/gemma-2-27b-it`, un transformer decoder-only denso de aproximadamente 27,2 mil millones de parámetros. Gemma 2 introduce en su arquitectura una alternancia entre capas de atención local y atención global, junto con normalización RMSNorm y activaciones GeGLU, lo que reduce el coste computacional frente a un transformer convencional del mismo tamaño. El modelo base fue entrenado por Google DeepMind y posteriormente ajustado por instrucciones (it), e incluye un ajuste de alineación con RLHF según la documentación pública de Gemma 2.

Sobre esa base, el autor aplica una técnica de "abliteration" o modificación de direcciones de rechazo en el espacio de activaciones/pesos, que busca eliminar la tendencia del modelo a negarse a responder ante ciertas peticiones. La model card no detalla el método exacto (por ejemplo, si se usa una dirección de rechazo calculada por diferencias de activaciones, un ajuste LoRA o una edición directa de pesos), ni el volumen de datos de ajuste adicional, ni si hubo una fase de fine-tuning supervisado tras la modificación. Tampoco se especifican los tokens de entrenamiento del modelo base en esta información.

No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido más allá de lo que ya incorpora Gemma 2.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste de instrucciones de Gemma 2.
- Razonamiento y respuesta a preguntas generales, con conocimiento enciclopédico del modelo base.
- Generación de código y resolución de problemas matemáticos, en línea con las capacidades del Gemma 2 27B-it original.
- Respuesta sin rechazos ante peticiones que el modelo base declinaría, gracias a la modificación heretic/abliterated.
- Soporte multilingüe heredado del modelo base (la información disponible no detalla los idiomas concretos).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de visión/audio en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo responde un modelo de 27B cuando se eliminan sus mecanismos de rechazo, comparando salidas con el Gemma 2 original en experimentos controlados.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo base rechazaría, con revisión humana posterior.
- Evaluación de robustez de filtros: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderación en pipelines de producción.
- Red teaming de aplicaciones: simular entradas maliciosas o límite para validar las defensas de un asistente desplegado, aprovechando que el modelo no se niega a generar respuestas.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo denso de 27B en safetensors, puede servir como base para ajustes con LoRA en tareas verticales donde se quiera evitar el sesgo de rechazo del modelo alineado.
- Despliegue conversacional autoalojado: con text-generation-inference y GPUs de suficiente VRAM, para prototipos internos donde el equipo asume la responsabilidad del contenido generado.
- Análisis de sesgos y toxicidad: generar grandes volúmenes de texto sin filtro para medir la prevalencia de sesgos en el modelo base y en su variante modificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 54,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 64-80 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB, viable en una A100 40GB o en dos RTX 4090.
- VRAM estimada en cuantización de 4 bits: en torno a 15-18 GB, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090, siempre que se generen pesos GGUF/AWQ a partir del safetensors (no se ofrecen en el repo).
- GPU recomendadas: A100 80GB, H100 80GB para FP16 sin cuantizar; A100 40GB o 2× RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (según tags), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-2-27b-it-DiM-heretic | 27,2 B | No disponible | Gemma | Restringido (gated) | Variante abliterated de Gemma 2 27B-it |
| google/gemma-2-27b-it | 27,2 B | 8.192 tokens | Gemma | Restringido (gated) | Modelo base alineado, con rechazos |
| Meta Llama 3.1 70B Instruct | 70 B | 128.000 tokens | Llama 3.1 | Restringido | Mayor tamaño y contexto, requiere más VRAM |
| Mistral Large / Mistral Nemo 12B | 12 B (Nemo) | 128.000 tokens (Nemo) | Apache 2.0 (Nemo) | Abierto | Alternativa de menor tamaño con licencia permisiva |

La comparación de rendimiento en benchmarks no está disponible para este modelo concreto. Frente al Gemma 2 27B-it original, la diferencia principal es la eliminación de rechazos, no una mejora medible en tareas estándar.

## Limitaciones y advertencias

- La modificación heretic/abliterated elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtro; no es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación, como en cualquier modelo de 27B, agravado por la falta de benchmarks publicados que validen su calidad tras la modificación.
- La información disponible no especifica los idiomas soportados ni el contexto exacto; se asume el del modelo base (8.192 tokens), pero no está confirmado.
- Licencia Gemma: impone restricciones de uso comercial, obligaciones de atribución y una política de uso aceptable que puede entrar en conflicto con el propósito "uncensored" del modelo; conviene revisar los términos antes de cualquier despliegue.
- Acceso restringido en Hugging Face: es necesario aceptar las condiciones del repositorio y disponer de una cuenta autorizada.
- Escasa validación comunitaria: 2 descargas y 0 likes en el momento de la consulta, sin discusiones ni evaluaciones independientes conocidas.
- No se ofrecen pesos cuantizados en el repositorio; el usuario debe generarlos, lo que añade coste y posibles pérdidas de calidad.
- El autor no documenta el método de abliteración ni los datos usados, lo que dificulta la reproducibilidad y la auditoría del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-2-27b-it-DiM-heretic
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- Documentación de Gemma 2 (Google): https://ai.google.dev/gemma/docs
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio transformers: https://github.com/huggingface/transformers
- text-generation-inference: https://github.com/huggingface/text-generation-inference
