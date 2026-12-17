# nobodZ00000/yun-persona-v1.2.1

## Resumen

`nobodZ00000/yun-persona-v1.2.1` es un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, publicado por el usuario nobodZ00000 en Hugging Face. Se trata de un modelo de generación de texto conversacional orientado a un "personaje" o persona concreta (de ahí el sufijo `persona`), entrenado mediante la librería Unsloth sobre el framework TRL de Hugging Face, lo que permite un entrenamiento aproximadamente dos veces más rápido que un pipeline estándar.

El modelo hereda la arquitectura de la familia Gemma 4 en su variante E4B, es decir, una variante eficiente de alrededor de 4.000 millones de parámetros (el dato exacto no está disponible en la información proporcionada) con soporte de instrucciones (`-it`) y cuantización BNB de 4 bits en el punto de partida. El repositorio ocupa 0,2 GB, lo que es coherente con pesos cuantizados o con un ajuste de adaptadores sobre el modelo base.

Su relevancia es limitada pero ilustrativa: es un ejemplo de ajuste fino ligero y de bajo coste sobre un modelo pequeño, publicado con licencia MIT (aunque la model card menciona también Apache 2.0, lo que supone una discrepancia que conviene revisar). El modelo declara únicamente inglés como idioma soportado y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | No disponible (la nomenclatura E4B sugiere ~4B, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BNB 4-bit (heredada del modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT segun metadatos de Hugging Face; la model card indica Apache 2.0 (discrepancia) |
| Formato de pesos | Safetensors; compatible con transformers y text-generation-inference |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint cuantizado en 4 bits `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`. La arquitectura subyacente corresponde a la familia Gemma 4 de Google en su variante E4B, orientada a eficiencia computacional; no se dispone en la información proporcionada de detalles sobre número exacto de capas, dimensiones de atención, mecanismos de atención lineal o decodificación especulativa.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según declara la model card, con una mejora de velocidad de aproximadamente 2x respecto a un entrenamiento convencional. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT exclusivamente. Tampoco se detalla el método de ajuste (LoRA, QLoRA u otros), aunque el tamaño del repositorio (0,2 GB) sugiere pesos cuantizados o adaptadores de bajo rango.

## Capacidades

- Generación de texto conversacional en inglés, orientada a mantener una "persona" o estilo de personaje concreto.
- Instrucciones y seguimiento de diálogo multi-turno (heredado del modelo `-it`).
- Razonamiento básico y respuesta a preguntas, sujeto a las capacidades del modelo base Gemma 4 E4B.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de pensamiento (thinking).

## Casos de uso

- Personajes conversacionales en aplicaciones de chat: el ajuste `persona` está pensado para mantener un estilo de personaje consistente en conversaciones multi-turno, adecuado para asistentes con identidad definida.
- Prototipado de chatbots de nicho: al estar cuantizado en 4 bits y ocupar 0,2 GB, permite iterar rápidamente en entornos de desarrollo con recursos limitados.
- Investigación sobre ajuste fino ligero: sirve como ejemplo reproducible de fine-tuning con Unsloth y TRL sobre un modelo Gemma 4 pequeño.
- Generación de diálogo en inglés para videojuegos o narrativa interactiva: el tono de personaje puede integrarse en guiones o árboles de diálogo.
- Evaluación comparativa de técnicas de cuantización: al partir de un checkpoint BNB 4-bit, es útil para medir degradación de calidad frente al modelo base sin cuantizar.
- Educación y demostraciones: modelo pequeño y de licencia permisiva (MIT/Apache 2.0) para enseñar pipelines de fine-tuning en talleres o cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de ~4B en 4 bits suele requerir del orden de 3-4 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en GPUs con 8 GB o más de VRAM si se confirma el tamaño de ~4B en 4 bits, pero no está verificado en la información disponible.
- Opciones de despliegue: transformers y text-generation-inference (tags del repositorio); otras opciones como llama.cpp, Ollama o vLLM no están documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `nobodZ00000/yun-persona-v1.2.1` | No disponible (~4B segun nomenclatura E4B) | No disponible | MIT / Apache 2.0 (discrepancia) | Hugging Face, 0 descargas |
| `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` (modelo base) | No disponible (~4B) | No disponible | Segun Gemma 4 (no disponible) | Hugging Face |
| `AlmostNobody/yun-persona-v1.3` (version posterior citada) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, contexto o parámetros exactos con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo base Gemma, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje de tamaño medio; no se han publicado evaluaciones específicas.
- Limitaciones de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: existe una discrepancia entre la licencia MIT de los metadatos de Hugging Face y Apache 2.0 en la model card; conviene verificar antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes, y el autor indica una versión más reciente (`AlmostNobody/yun-persona-v1.3`), lo que sugiere que v1.2.1 puede estar obsoleta.
- El tamaño del repositorio (0,2 GB) es reducido para un modelo de ~4B en safetensors; podría tratarse de adaptadores o pesos cuantizados, lo que afecta a cómo debe cargarse.
- No hay documentación sobre el dataset de ajuste, lo que dificulta evaluar la calidad y la naturaleza de la "persona" entrenada.

## Enlaces

- Hugging Face: https://huggingface.co/nobodZ00000/yun-persona-v1.2.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Versión posterior citada: https://huggingface.co/AlmostNobody/yun-persona-v1.3
- Unsloth (repositorio): https://github.com/unslothai/unsloth
