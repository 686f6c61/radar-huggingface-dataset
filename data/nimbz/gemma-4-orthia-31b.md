# Nimbz/Gemma-4-Orthia-31B

## Resumen

Gemma-4-Orthia-31B es un modelo de lenguaje de 32 682 375 020 parámetros (aproximadamente 32,7 mil millones) obtenido mediante un merge de tres modelos de la familia Gemma 4. Lo desarrolla el usuario Nimbz y se publica en Hugging Face bajo licencia Apache 2.0. El modelo está orientado explícitamente a roleplay, interpretación de personajes, escritura creativa, narración y conversación, con una política de rechazo reducida (low-refusal) y sin restricciones declaradas para contenido para adultos.

El problema que aborda es la rigidez de los modelos instructivos generalistas en tareas de ficción y diálogo de personaje: los merges de modelos afinados para roleplay suelen combinar capacidades creativas con el conocimiento y la estabilidad de un modelo base instructivo grande. Orthia combina `google/gemma-4-31B-it` como base instructiva, `Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1` y `TheDrummer/Artemis-31B-v1.2`, dos modelos ya orientados a roleplay y escritura creativa.

Es relevante ahora porque los merges de gran tamaño con licencia permisiva y sin gating permiten desplegar modelos creativos de 31B en infraestructura propia, algo que los modelos propietarios de roleplay no ofrecen. La model card destaca además el uso de `untied-lm_head`, es decir, la separación de la matriz de salida del embedding de entrada, un detalle técnico poco habitual en merges de esta escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 4 (según tags del repo); detalles internos no disponibles |
| Parámetros totales | 32 682 375 020 (~32,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al ser safetensors, admite cuantización posterior a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 65,4 GB) |

## Arquitectura y entrenamiento

El modelo es un merge, no un entrenamiento desde cero. Según los metadatos, se construye con mergekit a partir de tres modelos: `google/gemma-4-31B-it` (base instructiva), `Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1` y `TheDrummer/Artemis-31B-v1.2`. La relación declarada es `merge`, y la model card menciona el tag `untied-lm_head`, lo que indica que durante el merge se mantuvo o generó una cabeza de lenguaje separada del embedding de entrada, en lugar de compartir pesos entre ambas matrices.

No se especifican en la información disponible la receta exacta del merge (método tipo SLERP, TIES, DARE, passthrough, etc.), los hiperparámetros, el número de tokens de entrenamiento de los modelos de origen ni si hubo etapas de RLHF o DPO en los componentes. Tampoco se detalla la composición del dataset de los modelos base. Cualquier afirmación sobre datos de entrenamiento o innovaciones como decodificación especulativa o atención lineal sería especulativa y no se incluye aquí.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en mantener la coherencia de personaje a lo largo de la conversación.
- Roleplay e interpretación de personajes (character-rp), incluyendo fichas de personaje, system prompts y narrativa en primera o tercera persona.
- Escritura creativa y narración: relatos, diálogos, descripciones y continuaciones de ficción.
- Política de rechazo reducida (low-refusal) y soporte declarado de contenido para adultos (tag `nsfw`), sujeto a la licencia y a la legislación aplicable.
- Capacidades instructivas heredadas de `google/gemma-4-31B-it`: razonamiento general, respuesta a instrucciones y conocimiento factual, aunque no cuantificadas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Roleplay de personaje en producción: el modelo se usa como backend de una aplicación de chat con fichas de personaje y system prompts largos; su naturaleza de merge orientado a character-rp reduce las salidas fuera de personaje y los rechazos innecesarios en ficción.
- Escritura creativa asistida: generación de relatos, capítulos y diálogos donde se necesita un tono narrativo consistente y menor tendencia a la moralización que un instructivo generalista.
- Videojuegos y narrativa interactiva: motor de diálogo para NPCs o ficción interactiva, con respuestas coherentes dentro de un personaje definido y capacidad de mantener contexto conversacional.
- Plataformas de ficción para adultos: dado el tag `nsfw` y la política low-refusal, encaja en entornos con verificación de edad y moderación propia, donde un modelo con rechazo alto rompería la experiencia.
- Generación de contenido para comunidades de fanfiction: borradores de escenas, continuaciones de historias existentes y variaciones de trama, con el modelo desplegado en infraestructura propia para control de datos.
- Prototipado de asistentes con personalidad: creación de chatbots de marca o compañía con un tono definido, usando el modelo como base y ajustando el system prompt en lugar de reentrenar.
- Evaluación comparativa de merges: como referencia en experimentos de mergekit para estudiar cómo interactúan un instructivo grande con dos modelos de roleplay, gracias a que los tres componentes están identificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 65 GB solo para pesos, más overhead de KV cache; requiere al menos 80 GB y idealmente 2×80 GB para contexto largo.
- Cuantización de 8 bits: alrededor de 33-35 GB de pesos, viable en una A100 80 GB o H100 80 GB con margen.
- Cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): alrededor de 17-20 GB de pesos, viable en una RTX 4090 de 24 GB con contexto moderado, o en dos RTX 3090/4090.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB o RTX 4090 24 GB para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits y contexto limitado; en 16 GB solo con cuantizaciones agresivas y contexto muy corto.
- Opciones de despliegue: vLLM y TGI para safetensors en FP16/BF16; llama.cpp y Ollama para GGUF; también es posible servir con transformers y accelerate. Los GGUF no están publicados en el repo según la información disponible, por lo que habría que generarlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Orthia-31B | ~32,7B | no disponible | Roleplay, escritura creativa, low-refusal | Apache 2.0 | Hugging Face, sin gating declarado |
| google/gemma-4-31B-it | ~31B (según nombre) | no disponible | Instructivo generalista | Términos de Gemma (no verificados aquí) | Hugging Face |
| TheDrummer/Artemis-31B-v1.2 | ~31B (según nombre) | no disponible | Roleplay y escritura creativa | no disponible | Hugging Face |
| Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1 | ~31B (según nombre) | no disponible | Roleplay y escritura creativa | no disponible | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para Orthia ni datos de evaluación de los modelos de origen en la información proporcionada.

## Limitaciones y advertencias

- Al ser un merge, hereda los sesgos de los tres modelos de origen; no se documenta ninguna evaluación de sesgos.
- Riesgo de alucinación factual: el énfasis en creatividad y roleplay puede aumentar la generación de datos inventados en contextos que requieren precisión.
- La política low-refusal implica que el modelo puede producir contenido sensible, incluido contenido para adultos; requiere moderación propia y verificación de edad en producción.
- El tag `not-for-all-audiences` indica que el repo no es apto para todo público.
- No se declaran idiomas soportados; el rendimiento fuera del inglés es incierto.
- No se especifica la longitud de contexto; asumir contextos muy largos sin verificación puede provocar degradación.
- La licencia Apache 2.0 se declara en los metadatos, pero conviene verificar que los términos de los modelos base (en particular los de Gemma) sean compatibles con el uso comercial previsto, ya que los merges pueden arrastrar restricciones de origen.
- No hay benchmarks ni evaluación de calidad publicados; el uso en producción debería ir precedido de una evaluación propia en el dominio objetivo.
- El modelo tiene 160 descargas y 22 likes en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nimbz/Gemma-4-Orthia-31B
- Modelo base instructivo: https://huggingface.co/google/gemma-4-31B-it
- Modelo base de roleplay: https://huggingface.co/Blazed-Forge/Gemma-4-Giftige-Blume-31B-v1
- Modelo base de roleplay: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Herramienta de merge citada: https://github.com/arcee-ai/mergekit
- Paper de referencia de Gemma: no disponible en la información proporcionada.
