# SicariusSicariiStuff/Luna_Sanguinea_12B

## Resumen

Luna_Sanguinea_12B es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, publicado por el usuario SicariusSicariiStuff en Hugging Face. Se trata de un modelo de 12.247.802.880 parámetros (aproximadamente 12,2 B) orientado a generación creativa, escritura de ficción, roleplay y personajes, con un enfoque explícitamente sin censura ("uncensored") según las etiquetas del autor.

El modelo se entrenó sobre el dataset SicariusSicariiStuff/UBW_Tapestries y hereda la arquitectura y la ventana de contexto del modelo base Mistral-Nemo-Instruct-2407. Está distribuido en formato safetensors con pesos en bfloat16 y se publica bajo licencia Apache 2.0. Su relevancia radica en ser una alternativa especializada en escritura creativa y personajes conversacionales, un nicho donde los modelos generalistas suelen aplicar filtros de contenido que limitan la narrativa de ficción.

No obstante, la información pública disponible es muy limitada: el repositorio tiene 61 descargas y 9 "likes" en el momento de la consulta, y la model card no documenta detalles de entrenamiento, benchmarks ni configuración recomendada más allá de etiquetas y enlaces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Nemo-Instruct-2407) |
| Parámetros totales | 12.247.802.880 (aproximadamente 12,2 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Mistral-Nemo-Instruct-2407 soporta hasta 128 000 tokens, pero el autor no lo confirma) |
| Tipos de cuantización | Pesos en bfloat16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Mistral-Nemo-Instruct-2407 de Mistral AI, con aproximadamente 12,2 B de parámetros y pesos en bfloat16. No se ha documentado en la información disponible ninguna modificación estructural respecto al modelo base (como atención lineal, decodificación especulativa u otras innovaciones).

El ajuste fino se realizó sobre el dataset SicariusSicariiStuff/UBW_Tapestries. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. Las etiquetas del repositorio indican un enfoque en escritura creativa, ficción, roleplay, personajes y contenido "uncensored", lo que sugiere que el ajuste fino se orientó a reducir los filtros de contenido del modelo base en contextos narrativos.

## Capacidades

- Generación de texto creativo: escritura de ficción, relatos y narrativa ("story generation", "fiction writing").
- Roleplay y personajes ("character", "persona", "roleplaying"): el modelo está etiquetado específicamente para mantener personajes en conversaciones.
- Chat conversacional en inglés.
- Contenido "uncensored": según las etiquetas del autor, el ajuste busca reducir las restricciones de contenido del modelo base.
- Capacidades de "shitposting" y "schizorambling", etiquetas que indican un estilo de generación informal y excéntrico.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés según la etiqueta de idioma.

## Casos de uso

- Escritura de ficción y narrativa interactiva: el modelo está ajustado para generación de historias y roleplay, por lo que se usaría como motor de texto en proyectos de ficción colaborativa o juegos de texto.
- Personajes de rol conversacionales: su etiquetado como "character" y "rp" lo hace apto para chatbots con personalidad definida en entornos de rol.
- Creación de contenido narrativo sin restricciones temáticas: para autores que necesitan explorar tramas oscuras o controvertidas que los modelos generalistas suelen filtrar.
- Generación de diálogos para guiones o novelas: el modelo puede producir diálogos de personajes consistentes en inglés.
- Prototipado de asistentes de escritura: como base para herramientas de ayuda a la escritura creativa en inglés.
- Experimentación en investigación sobre ajuste fino de modelos: el repositorio y el dataset asociado sirven como referencia para estudiar técnicas de fine-tuning orientadas a creatividad y reducción de censura.
- Generación de contenido informal o humorístico: las etiquetas "shitposting" y "schizorambling" sugieren un uso en contextos de contenido irreverente o absurdo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24-25 GB solo para los pesos (12,25 B × 2 bytes), más memoria para el contexto y las cachés KV.
- VRAM estimada con cuantización a 8 bits: aproximadamente 12-13 GB para los pesos.
- VRAM estimada con cuantización a 4 bits: aproximadamente 6-7 GB para los pesos.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de gama alta como RTX 4090 (24 GB) para inferencia en bfloat16 con contexto moderado.
- En GPU consumer: cabe en RTX 4090 (24 GB) con bfloat16 y contexto limitado; en GPUs de 12-16 GB sería necesario cuantizar (8 bits o 4 bits) usando herramientas como llama.cpp o GGUF.
- Opciones de despliegue: al ser pesos safetensors compatibles con la arquitectura Mistral, es desplegable con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión). No se documentan configuraciones oficiales del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Luna_Sanguinea_12B | ~12,2 B | No disponible | Apache 2.0 | Escritura creativa, roleplay, uncensored | Hugging Face |
| Mistral-Nemo-Instruct-2407 (base) | ~12,2 B | Hasta 128 000 tokens | Apache 2.0 | Instrucciones generales | Hugging Face |
| Otros fine-tunes de Mistral-Nemo para roleplay | ~12,2 B | Variable | Variable | Roleplay/creativo | Hugging Face |

El modelo base Mistral-Nemo-Instruct-2407 ofrece la misma arquitectura y licencia, pero con alineamiento generalista y mayor contexto documentado; Luna_Sanguinea_12B se diferencia por su especialización en escritura creativa y su enfoque sin censura. No hay datos de rendimiento comparativos disponibles.

## Limitaciones y advertencias

- Solo soporta inglés: no hay capacidades multilingües documentadas.
- Sesgos conocidos: no documentados por el autor, pero al ser un fine-tune sobre un dataset propio y con enfoque "uncensored", puede amplificar sesgos y generar contenido sensible o inapropiado.
- Riesgo de alucinación: no evaluado; como todo modelo de 12 B, puede inventar datos en contextos factuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo no está alineado para producción.
- Caveats para producción: la falta de benchmarks, de configuración recomendada documentada y el enfoque explícitamente "uncensored" lo hacen poco adecuado para aplicaciones donde se requiera control de contenido o fiabilidad factual.
- Longitud de contexto: no confirmada por el autor; conviene verificar la configuración de RoPE del modelo base antes de usar contextos largos.
- Baja tracción del repositorio (61 descargas, 9 likes) y ausencia de documentación técnica detallada.

## Enlaces

- Hugging Face: https://huggingface.co/SicariusSicariiStuff/Luna_Sanguinea_12B
- Dataset: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio de tarjetas de roleplay del autor: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
