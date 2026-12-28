# turkishai/turkish-gpt2-large-750m-instruct-v0.1

## Resumen

`turkish-gpt2-large-750m-instruct-v0.1` es un modelo de lenguaje en turco de tipo GPT-2 fine-tuneado para seguir instrucciones, desarrollado por YTÜ COSMOS y redistribuido en el Hub por el usuario `turkishai` (esta copia conserva los pesos originales y añade material divulgativo). Parte del modelo base `ytu-ce-cosmos/turkish-gpt2-large` y se ha ajustado con un conjunto de 35 000 instrucciones en turco, siguiendo el formato de prompts de estilo Alpaca con etiquetas de turno `### Kullanıcı:` y `### Asistan:`.

Con 774 031 360 parámetros (aproximadamente 750M, 774M en los metadatos del Hub), es un modelo pequeño y de arquitectura transformer causal clásica, sin mecanismos MoE ni atención lineal, pensado para despliegue ligero en GPU de consumo y para tareas de generación de texto en turco. Su relevancia radica en que ocupa el segmento de modelos turcos abiertos de tamaño reducido con licencia MIT, lo que permite uso comercial sin restricciones y ejecución en hardware modesto.

Es importante señalar que la ventana de contexto y los detalles de cuantización no aparecen publicados en la información disponible, y que el modelo, por su tamaño y por la naturaleza diversa de los datos de entrenamiento, puede presentar sesgos y respuestas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (decoder-only) |
| Parametros totales | 774.031.360 (según metadatos del Hub; ~750M nominal) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamaño del repositorio 3,1 GB, pipeline `text-generation`, etiquetas `gpt2`, `instruction-tuning`, `alpaca`, `text-generation`, `conversational`, referencia arXiv:2404.17336. Descargas: 30; likes: 0. Fechas: creado 2026-12-22, actualizado 2026-12-27.

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo GPT-2 (decoder-only), la arquitectura estándar de la familia GPT-2 large, con 774 millones de parámetros y una tokenización propia del modelo base `ytu-ce-cosmos/turkish-gpt2-large`. No incorpora innovaciones como decodificación especulativa, atención lineal, estado de espacio o mezcla de expertos; el detalle de capas, cabezas y dimensión de embeddings no se explicita en la información proporcionada.

El entrenamiento de instrucciones se realizó sobre un conjunto de 35 000 instrucciones en turco, con formato de prompt estilo Alpaca (`### Kullanúci:`/`### Asistan:`). Según la model card, los datos base proceden de fuentes diversas (webs, libros y otros textos), lo que introduce sesgos y puede producir respuestas erróneas. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF o DPO; no consta información de ese tipo en la model card.

## Capacidades

- Generación de texto en turco con formato de instrucciones y respuesta conversational.
- Respuesta a preguntas factuales y de conocimiento general (p. ej. «Türkiye'nin başkenti neresidir?»).
- Redacción y resumen: propuesta de títulos a partir de artículos, generación de listas de palabras clave y resúmenes en longitudes controladas.
- Generación creativa y de rol («role-play») a partir de un contexto dado.
- Recomendaciones y listados (lenguajes de programación populares, inventos históricos, beneficios de la lectura o del uso de ordenadores).
- Capacidades multilingües: limitadas al turco; no se documentan otros idiomas.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio o modo de pensamiento.

## Casos de uso

- **Atención al cliente automatizada en turco**: el modelo puede gestionar conversaciones multi-turno simples siguiendo el formato de instrucciones; su tamaño (774M) permite un despliegue económico en un servicio de chat con baja concurrencia.
- **Resumen y extracción de titulares**: la model card propone explícitamente resumir anuncios o artículos en titulares de cinco palabras, útil para redacción editorial y boletines.
- **Generación de listas de palabras clave**: a partir de un tema (p. ej. cambio climático), el modelo genera listas para SEO o clasificación de contenidos.
- **Asistente de redacción creativa**: generación de textos breves, guiones o respuestas en un contexto de entrevista simulada, aprovechando la capacidad de seguir instrucciones de rol.
- **Educación y soporte básico**: explicación de conceptos (beneficios de la lectura, del ejercicio en casa, de los ordenadores) para contenidos formativos en turco.
- **Prototipado e investigación**: evaluación de técnicas de instruction tuning en turco con un modelo pequeño y de licencia permisiva, reutilizable como baseline en experimentos de ajuste o cuantización.
- **Generación de texto general en entornos con recursos limitados**: integración en aplicaciones locales que no requieren GPUs de gran capacidad y donde basta un modelo de generación de texto en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: para los pesos en fp32 (774M × 4 bytes) se requieren aproximadamente 3,1 GB de VRAM solo para parámetros, más overhead de inferencia (KV cache y activaciones) que eleva el consumo real; en fp16/bf16 el peso ronda los 1,5 GB y en int8 aproximadamente 0,8 GB.
- **GPU recomendadas**: no se especifican GPU concretas en la información disponible; por tamaño, el modelo cabe en tarjetas de consumo de gama media y alta (por ejemplo, RTX 3060/4060 o superiores) en fp16, y en GPU de datacenter como A100 o H100 sobra capacidad.
- **Compatibilidad con GPU de consumo**: sí, es esperable que quepa en GPU de consumo con VRAM suficiente (al menos 4-6 GB para fp16 con overhead), aunque no se han publicado mediciones concretas.
- **Opciones de despliegue**: la model card muestra un ejemplo con `transformers` (`AutoTokenizer`, `GPT2LMHeadModel` y `pipeline("text-generation")`). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-gpt2-large-750m-instruct-v0.1 | 774M | No disponible | No disponible | MIT | Hub de Hugging Face (esta copia: 30 descargas) |
| turkish-gpt2-large (base, ytu-ce-cosmos) | ~750M | No disponible | No disponible | No disponible en la información | Hub de Hugging Face |
| Modelos comparables de otros tamaños | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de contexto para modelos alternativos en la información proporcionada, por lo que la comparativa queda limitada a la existencia del modelo base y a la ausencia de mediciones publicadas.

## Limitaciones y advertencias

- **Sesgos**: la model card advierte de que los datos de entrenamiento proceden de webs, libros y otras fuentes diversas, por lo que el modelo puede mostrar sesgos.
- **Alucinación**: el modelo puede generar respuestas incorrectas; la model card recomienda uso responsable.
- **Idioma**: el modelo está orientado al turco; no se documenta soporte de otros idiomas y la calidad fuera del turco no está garantizada.
- **Contexto**: la longitud máxima de contexto no está publicada, lo que dificulta dimensionar aplicaciones con entradas largas.
- **Formato de prompt**: la calidad de las respuestas depende de respetar el formato `### Kullanúci:` / `### Asistan:`; desviarse puede degradar la generación.
- **Licencia**: MIT, permisiva para uso comercial y modificación, siempre que se conserve el aviso de copyright.
- **Producción**: no se han publicado benchmarks, mediciones de latencia ni pruebas de robustez; el modelo es adecuado para prototipos y aplicaciones de bajo riesgo, no para decisiones críticas.
- **Redistribución**: esta copia mantiene los pesos originales; la autora de la model card indica que, para citación, se utilice el trabajo original de YTÜ COSMOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/turkish-gpt2-large-750m-instruct-v0.1
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-large
- Versión original instruct: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-large-750m-instruct-v0.1
- Revisión concreta referenciada en la model card: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-large-750m-instruct-v0.1/tree/7b0f8554ee38e5c3ab273700de5f414544ca7875
- Tarjeta interactiva (Turkish AI): https://turkishai-blog.static.hf.space/kartlar/turkish-gpt2-large-750m-instruct-v0-1.html
- Blog relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Listado de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de resumen en turco mencionado: https://huggingface.co/datasets/musabg/wikipedia-tr-summarization
- Licencia MIT: https://opensource.org/license/mit
- Referencia arXiv: 2404.17336
