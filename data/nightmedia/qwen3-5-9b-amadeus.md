# nightmedia/Qwen3.5-9B-Amadeus

## Resumen

Qwen3.5-9B-Amadeus es un modelo de lenguaje de 9.000 millones de parametros publicado por el usuario nightmedia en Hugging Face, construido como un merge (fusión de pesos) de varios modelos derivados de la familia Qwen3.5 y Qwen3.6. El modelo se presenta como una variante orientada a razonamiento, generación de código, escritura creativa y roleplay, con soporte declarado para contexto largo (hasta 1M de tokens según las etiquetas) y capacidades multimodales de tipo image-text-to-text.

El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen y texto, aunque la información disponible no detalla la arquitectura exacta del componente visual. El modelo está etiquetado como instruction-tuned, conversacional y multilingüe (inglés, chino, japonés y español), con licencia Apache 2.0. Su relevancia radica en ser un ejemplo de modelo comunitario especializado en escritura creativa y razonamiento de cadena larga, con técnicas declaradas como distillation, LoRA, mergekit, multi-token-prediction y speculative-decoding.

El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos. En el momento de la consulta el modelo registra 0 descargas y 0 likes, lo que sugiere una publicación muy reciente o de baja difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.6), pipeline image-text-to-text; detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (etiqueta); también se menciona 256k context |
| Tipos de cuantizacion | no disponible (pesos en bf16 según etiquetas) |
| Idiomas soportados | inglés (en), chino (zh), japonés (ja), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (inferido de la librería transformers y la etiqueta bf16); no se confirma GGUF |
| Biblioteca | transformers |
| Acceso | restringido (gated) |
| Modelo base | OmniJev/OneJev1.6-9B (base_model); merges adicionales de nightmedia y otros |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna más allá de que pertenece a la familia Qwen3.5/Qwen3.6 y que el pipeline es image-text-to-text. Las etiquetas indican que el modelo es el resultado de un merge (mediante mergekit) de varios modelos: nightmedia/Qwen3.5-9B-Brainwaves-X, nightmedia/Qwen3.5-9B-USS-Emergent, allenai/molmoweb2_9B, nightmedia/Qwen3.5-9B-DS9-USS-Defiant, DavidAU/Qwen3.5-9B-Dystopia-DL-Uncensored-Heretic, OmniJev/OneJev1.6-9B y nightmedia/Qwen3.5-9B-OmniCoder-Claude-Polaris. El modelo base declarado es OmniJev/OneJev1.6-9B.

Las etiquetas mencionan técnicas de entrenamiento y ajuste como distillation (con referencias a "claude-distillation" y "claude4.6"), SFT, LoRA, reasoning, chain-of-thought y long-cot. También se citan multi-token-prediction y speculative-decoding, lo que sugiere que el modelo está pensado para aprovechar decodificación especulativa y predicción de múltiples tokens. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. No se han publicado detalles sobre el componente de visión ni sobre cómo se integra la entrada de imagen.

## Capacidades

- Generación de texto conversacional e instruction-tuned.
- Razonamiento con cadena de pensamiento (etiquetas think) y cadenas largas (long-cot).
- Generación de código y tareas de programación (etiqueta coding, referencia a OmniCoder-Claude-Polaris).
- Matemáticas y STEM (etiquetas math, stem).
- Escritura creativa y de ficción: generación de historias, tramas, subtramas, continuación de escenas, prosa vívida, todos los géneros.
- Roleplay.
- Capacidades multilingües en inglés, chino, japonés y español.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Soporte declarado de contexto largo (hasta 1M de tokens según etiquetas).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con MLX (etiqueta mlx).
- No se confirma explícitamente soporte de tool calling o function calling ni de agentes multi-paso; no disponible.

## Casos de uso

- Escritura creativa y generación de ficción: el modelo está etiquetado específicamente para story generation, plot generation, sub-plot generation y scene continue, por lo que encaja en pipelines de asistencia a autores que necesitan continuar escenas o desarrollar tramas con prosa vívida.
- Roleplay y personajes conversacionales: las etiquetas roleplaying y conversational lo orientan a chatbots de personaje con contexto largo, aprovechando la ventana declarada de hasta 1M de tokens para mantener coherencia en sesiones extensas.
- Asistencia a la programación: con etiquetas coding y la base OmniCoder-Claude-Polaris, puede usarse para generación y revisión de código en entornos de desarrollo, aunque no se confirma tool calling.
- Razonamiento matemático y STEM: las etiquetas math, stem y long-cot lo hacen adecuado para resolver problemas paso a paso con cadenas de razonamiento extensas.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse en tareas que combinen capturas, diagramas o imágenes con texto, como extracción de información de documentos escaneados.
- Atención al cliente multilingüe: con soporte para inglés, chino, japonés y español, puede gestionar conversaciones multi-turno en varios idiomas, siempre que se acepte la licencia y el acceso restringido.
- Investigación experimental: las etiquetas research y experimental indican uso en experimentos de destilación, merges y evaluación de técnicas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9B en bf16, se necesitan aproximadamente 18-20 GB de VRAM; en cuantización de 8 bits, en torno a 10-12 GB; en 4 bits, alrededor de 6-8 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de 24 GB (RTX 4090, A10G) en bf16 o cuantizado, y en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) en bf16 o cuantizado; en GPU de 16 GB requeriría cuantización. No confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada), MLX (etiqueta mlx), endpoints compatibles (etiqueta endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para establecer una comparativa rigurosa. Se indica "no disponible". Como referencia estructural, el modelo se apoya en la familia Qwen3.5/Qwen3.6 de 9B y en merges comunitarios de nightmedia, pero no hay cifras públicas que permitan comparar parámetros activos, contexto efectivo o rendimiento frente a alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Modelo comunitario derivado de merges: no hay documentación oficial de entrenamiento, dataset ni evaluación, lo que dificulta reproducir o auditar su comportamiento.
- Riesgo de alucinación: al ser un modelo de 9B ajustado para razonamiento y escritura creativa, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Contexto declarado de hasta 1M de tokens: no hay evidencia publicada de que el modelo mantenga calidad en ventanas tan largas; conviene validar el rendimiento real en contexto extenso.
- Idiomas: solo se declaran inglés, chino, japonés y español; el rendimiento en español no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la falta de documentación de los modelos base pueden introducir obligaciones adicionales no detalladas.
- Capacidades multimodales (image-text-to-text) declaradas pero sin documentación sobre el componente visual ni sobre su calidad.
- Etiquetas como "experimental" y "research" sugieren que no está pensado para producción sin validación previa.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Amadeus
- Modelo base declarado: https://huggingface.co/OmniJev/OneJev1.6-9B
- Merges referenciados (según etiquetas): nightmedia/Qwen3.5-9B-Brainwaves-X, nightmedia/Qwen3.5-9B-USS-Emergent, allenai/molmoweb2_9B, nightmedia/Qwen3.5-9B-DS9-USS-Defiant, DavidAU/Qwen3.5-9B-Dystopia-DL-Uncensored-Heretic, nightmedia/Qwen3.5-9B-OmniCoder-Claude-Polaris (rutas en Hugging Face, no se han verificado enlaces directos).
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
