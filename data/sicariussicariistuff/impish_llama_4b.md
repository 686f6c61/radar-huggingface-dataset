# SicariusSicariiStuff/Impish_LLAMA_4B

## Resumen

Impish_LLAMA_4B es un ajuste fino (fine-tune) de tipo roleplay y escritura creativa desarrollado por SicariusSicariiStuff sobre el modelo base nvidia/Llama-3.1-Minitron-4B-Width-Base. Se trata de la continuacion de la saga Impish, iniciada con Impish_LLAMA_3B, y supone un salto de tamano y calidad respecto a sus predecesores. El modelo esta disenado principalmente para conversaciones de rol, narrativa interactiva y aventuras de texto, aunque incorpora datos de asistente general para no degradar en exceso sus capacidades cognitivas generales.

La arquitectura subyacente es un transformer tipo Llama 3.1 con 4.512.746.496 parametros totales, derivado del recorte por anchura (width pruning) que Nvidia aplico al modelo Llama-3.1-8B para producir la familia Minitron. Segun el autor, este linaje hace que el modelo no se comporte como un 8B convencional, lo que le permite mantener una coherencia notable para su tamano. El entrenamiento se realizo sobre aproximadamente 400 millones de tokens, con enfasis en roleplay y aventura, pero incluyendo tambien datos de asistente general.

El modelo se entreno originalmente en julio de 2025 y fue reentrenado el 16 de julio del mismo ano con 200 millones de tokens adicionales y formato ChatML, corrigiendo problemas de generacion infinita reportados en varias interfaces. Es relevante ahora como una opcion compacta (4B) para despliegue en hardware limitado, movil o entornos con pocos recursos, donde modelos mayores no son viables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1, variante Minitron con width pruning) |
| Parametros totales | 4.512.746.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona cuantizaciones en la model card, pero no se detallan los tipos) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en la arquitectura Llama 3.1, concretamente en la variante Minitron-4B-Width de Nvidia, obtenida mediante poda por anchura del Llama-3.1-8B. Esta tecnica reduce las dimensiones internas del modelo (numero de cabezas, dimension del hidden state, etc.) en lugar de eliminar capas, lo que segun el autor produce un comportamiento distinto al de un 8B podado por profundidad y ayuda a conservar capacidad cognitiva con menos parametros.

El ajuste fino se realizo sobre aproximadamente 400 millones de tokens en total, con una mezcla que prioriza datos de roleplay y escritura creativa (dataset SicariusSicariiStuff/UBW_Tapestries) pero que incluye una proporcion significativa de datos de asistente general para mitigar la perdida de inteligencia general que suele acompanar a los ajustes de roleplay. El reentrenamiento de julio de 2025 anadio 200 millones de tokens y migro el formato de prompt a ChatML, resolviendo problemas de generacion infinita en varios front-ends. No se especifica si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto narrativo y creativo: roleplay multi-turno, ficcion interactiva y aventuras de texto con coherencia sostenida.
- Conversacion de asistente general: el autor indica que incorpora capacidades adicionales de asistente, aunque con menor prioridad que el roleplay.
- Conciencia de contexto mejorada respecto a los modelos Impish de 3B, segun la model card.
- Formato de prompt ChatML, compatible con la mayoria de front-ends de inferencia.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Vision, audio o thinking mode: no disponible.

## Casos de uso

- Roleplay conversacional en produccion: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones multi-turno, lo que lo hace adecuado para plataformas de chat con personajes o asistentes de ficcion interactiva.
- Escritura creativa asistida: generacion de narrativa, dialogos y descripciones para autores que necesitan un modelo ligero que quepa en hardware de consumo y responda con rapidez.
- Aventuras de texto interactivas: el autor destaca su capacidad para "pull off very coherent adventures", lo que lo hace util para motores de ficcion interactiva tipo juego de rol por texto.
- Despliegue en movil o dispositivos de borde: con 4,5B parametros y cuantizacion agresiva, es viable en telefonos de gama alta o mini-PCs, un nicho donde los modelos de 7B o superiores no caben.
- Prototipado rapido de aplicaciones conversacionales: su tamano reducido permite iterar en local con llama.cpp u Ollama sin necesidad de GPU dedicada de gran capacidad.
- Generacion de contenido para comunidades de rol: integracion en bots de Discord o Telegram para partidas de rol por texto, donde la latencia baja y el coste por token son criticos.
- Educacion y experimentacion: como modelo pequeno y abierto, sirve para estudiar el efecto del ajuste fino en roleplay sobre la inteligencia general de modelos compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 9 GB (4,5B parametros x 2 bytes), mas overhead de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas en cuantizacion de 4 bits; en FP16 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, text-generation-webui y cualquier runtime compatible con safetensors y arquitectura Llama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Impish_LLAMA_4B | 4,5B | no disponible | nvidia-open-model-license | Roleplay y escritura creativa |
| Impish_LLAMA_3B | ~3B | no disponible | no disponible | Roleplay (predecesor) |
| Fiendish_LLAMA_3B | ~3B | no disponible | no disponible | Roleplay (variante alternativa) |
| Llama-3.1-Minitron-4B-Width-Base | 4B | no disponible | nvidia-open-model-license | Modelo base generalista |

La comparacion con alternativas de otros autores no esta disponible en la informacion proporcionada. Los modelos Impish y Fiendish de 3B son los predecesores directos del mismo autor y sirven como referencia de la evolucion de la saga.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo entrenado principalmente con datos de roleplay y en ingles, puede reflejar sesgos de ese dominio y corpus.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; el autor advierte explicitamente que, aunque es competente para su tamano, sigue siendo un 4B y hay que "manage expectations".
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible; no se debe asumir la ventana de 128K de Llama 3.1 sin verificacion.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia nvidia-open-model-license impone condiciones para uso comercial; es necesario revisar el acuerdo antes de desplegar en produccion.
- Caveat de produccion: el ajuste fino de roleplay puede degradar la inteligencia general y la fiabilidad en tareas de asistente; el autor lo reconoce y por eso incluyo datos de asistente general, pero no elimina el riesgo.
- El modelo fue reentrenado para corregir generacion infinita en varios front-ends; versiones anteriores del repositorio pueden presentar ese problema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Impish_LLAMA_4B
- Modelo base: https://huggingface.co/nvidia/Llama-3.1-Minitron-4B-Width-Base
- Predecesor Impish_LLAMA_3B: https://huggingface.co/SicariusSicariiStuff/Impish_LLAMA_3B
- Variante Fiendish_LLAMA_3B: https://huggingface.co/SicariusSicariiStuff/Fiendish_LLAMA_3B
- Dataset de entrenamiento: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Licencia Nvidia Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Apoyo al autor (Ko-fi): https://ko-fi.com/sicarius
