# priyansupanda/Noctorne-12B

## Resumen

Noctorne 12B es un ajuste fino (fine-tune) del modelo google/gemma-4-12B-it, desarrollado por el usuario priyansupanda y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en escritura creativa y roleplay, con un enfoque explícito en drama de personajes de desarrollo lento (slow-burn), prosa atmosférica y realismo psicológico. El modelo se presenta como "uncensored", es decir, sin los rechazos preventivos típicos de los modelos alineados, lo que lo orienta a narrativa adulta y temas maduros.

El modelo hereda la arquitectura y el tamaño del Gemma 4 de 12B parámetros, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento. Su propuesta de valor se centra en el comportamiento: disciplina respecto a las cartas de personaje y el lore, anti-godmodding (deja espacio al usuario para actuar), y capacidad de mantener estado multi-turno en ventanas de contexto largas de hasta 32.768 tokens.

Es relevante para desarrolladores e investigadores interesados en modelos de rol y narrativa que necesiten control fino sobre el personaje y eviten los clichés de escritura generativa. No obstante, la información publicada es escasa: cero descargas, cero likes en el momento de la consulta, y sin datos de benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 12B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (la model card recomienda KV cache en Q8_0 o FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería transformers; se asume safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base google/gemma-4-12B-it, por lo que hereda la arquitectura del Gemma 4 de 12B parámetros. La model card no especifica la arquitectura exacta (atención, tipo de normalización, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla el método de ajuste (LoRA, full fine-tune, etc.).

La única innovación técnica destacable que menciona la model card es el uso del modo NoThink del chat template de Gemma 4 para evitar que aparezcan tokens de razonamiento no deseados durante el roleplay. También recomienda una KV cache en Q8_0 o FP16 para preservar el recuerdo de props y lore en contextos largos. No hay información sobre decodificación especulativa ni otras optimizaciones.

## Capacidades

- Generación de texto narrativo y creativo en inglés, con énfasis en prosa atmosférica y sensorial.
- Roleplay de personajes con ritmo slow-burn: mantiene defensas y arcos de personaje sin romper la persona prematuramente.
- Disciplina estricta respecto a cartas de personaje y lore: separa el conocimiento del narrador del conocimiento in-character y respeta restricciones negativas.
- Seguimiento de estado multi-turno: props, cronologías y reglas lógicas en formato JSON a lo largo de contextos largos.
- Anti-godmodding: deja espacio al usuario para actuar y hablar, centrando la narración en reacciones internas y entorno.
- Manejo de temas maduros y drama oscuro sin rechazos preventivos (uncensored).
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas, código ni visión.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Roleplay de personajes con arcos lentos: el modelo está diseñado para que personajes reservados o traumatizados mantengan sus defensas hasta que se ganen la confianza, lo que encaja en experiencias interactivas de ficción conversacional.
- Ficción narrativa multi-turno con cartas de personaje complejas: permite mantener reglas lógicas en JSON y restricciones negativas a lo largo de contextos de hasta 32.768 tokens, útil para autores que construyen tramas ramificadas.
- Drama psicológico y suspense: su énfasis en tensión interna y realismo psicológico lo hace adecuado para historias de misterio o drama oscuro donde importa el subtexto.
- Escritura sensorial y atmosférica: útil para generar descripciones táctiles, iluminación y lenguaje corporal sin caer en clichés genéricos, por ejemplo en borradores de escenas.
- Prototipado de videojuegos narrativos o novelas visuales: al respetar el estado multi-turno y el lore, puede integrarse como motor de diálogo de personajes no jugadores en prototipos.
- Contenido adulto y temas maduros: al ser uncensored, se emplea en narrativa para adultos donde otros modelos alineados rechazarían la petición; requiere control de contenido por parte del desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 12B, en FP16 requeriría aproximadamente 24 GB de VRAM; en cuantizaciones de 8 bits, unos 12-13 GB; en 4 bits, unos 7-8 GB. Estas cifras son estimaciones genéricas y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Para FP16 se necesitaría una GPU con 24 GB o más (RTX 3090/4090, A10G, L4, A100). Para cuantizaciones de 8 o 4 bits podría caber en GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en FP16 y en GPUs de 12-16 GB con cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: la model card solo menciona transformers y el chat template de Gemma 4. No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo transformers es plausible su conversión, sin confirmación oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Noctorne 12B | 12B | 32.768 | Apache 2.0 | Roleplay y escritura creativa uncensored | Hugging Face (0 descargas) |
| google/gemma-4-12B-it | 12B | no disponible | Gemma license (no confirmada) | Modelo base alineado, propósito general | Hugging Face |
| Alternativas de roleplay de 12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría. La comparación con el modelo base es la más directa, ya que Noctorne es un fine-tune de google/gemma-4-12B-it.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tune uncensored, puede reproducir sesgos y estereotipos presentes en los datos de ajuste.
- Riesgo de alucinación: no evaluado; en narrativa el riesgo es menor, pero puede inventar detalles de lore si el contexto no está bien delimitado.
- Limitaciones de contexto o idioma: solo inglés según la model card; el contexto máximo recomendado es de 32.768 tokens y requiere KV cache en Q8_0 o FP16 para mantener el recuerdo a larga distancia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/gemma-4-12B-it, que puede imponer condiciones adicionales.
- Caveat para producción: el modelo es uncensored y está orientado a temas adultos; requiere moderación y control de contenido por parte del desarrollador. Además, no hay benchmarks, descargas ni validación comunitaria, por lo que su calidad en producción no está contrastada.
- El modo NoThink del chat template es necesario para evitar tokens de razonamiento no deseados en roleplay; usarlo en modo Think puede degradar la inmersión.

## Enlaces

- Hugging Face: https://huggingface.co/priyansupanda/Noctorne-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
