# SLT-AI/gpt-oss-20b-ru-abliterated

## Resumen

gpt-oss-20b-ru-abliterated es una variante "abliterated" (sin mecanismos de rechazo) de la familia gpt-oss, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de 20 mil millones de parametros. Lo desarrolla la organizacion SLT-AI como un ajuste fino sobre NotEvilAI/gpt-oss-20b-ru-reasoner, una version orientada a razonamiento y especializada en ruso del modelo base gpt-oss-20b de OpenAI. El objetivo declarado es eliminar los comportamientos de rechazo del modelo original, manteniendo las capacidades de razonamiento y el sesgo hacia el idioma ruso.

El modelo se distribuye en dos formatos: pesos completos en safetensors (BF16) para inferencia de alta velocidad y destilacion mediante vLLM o transformers, y una cuantizacion GGUF Q4_K_M de aproximadamente 13,5 GB pensada para ejecucion local en llama.cpp, LM Studio y Ollama. Esta orientado a tareas de razonamiento en ruso e ingles, con soporte de etiquetas think para el modo de pensamiento.

Su relevancia actual radica en combinar tres elementos poco frecuentes en un mismo paquete: una arquitectura MoE de 20B, especializacion en ruso y una intervencion de abliteration que elimina las negativas del modelo. Esto lo hace atractivo para investigacion sobre alineamiento, para despliegues en entornos donde los rechazos del modelo base resultan limitantes, y para aplicaciones rusoparlantes que requieren capacidad de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer |
| Parametros totales | 20 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M (GGUF) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b original, un transformer con capas de mezcla de expertos (MoE) que activa solo una fraccion de sus 20 mil millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card no detalla el numero de parametros activos, el numero de expertos ni la longitud de contexto nativa.

El entrenamiento parte de NotEvilAI/gpt-oss-20b-ru-reasoner, un ajuste fino orientado a razonamiento en ruso, sobre el que SLT-AI aplica una intervencion de abliteration. Esta tecnica identifica y suprime las direcciones de activacion asociadas a los comportamientos de rechazo, de modo que el modelo deja de negarse a responder a ciertas peticiones. La model card no especifica el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales. El modelo conserva el modo de razonamiento con etiquetas think propio de la familia gpt-oss.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento mediante etiquetas think.
- Razonamiento especializado en ruso, con soporte secundario de ingles.
- Ausencia de mecanismos de rechazo (abliterated): responde a peticiones que el modelo base rechazaria.
- Capacidad de destilacion de razonamientos gracias a la disponibilidad de pesos completos en BF16.
- Ejecucion local en hardware de consumo mediante la cuantizacion Q4_K_M.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y vision: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base, al disponer de ambas versiones en el ecosistema gpt-oss.
- Procesamiento de textos en ruso: analisis, resumen y generacion de contenido en ruso con razonamiento explicito, aprovechando la especializacion de la que parte el modelo.
- Destilacion de razonamientos: los pesos BF16 permiten generar trazas de razonamiento de alta calidad para entrenar modelos mas pequenos mediante vLLM o transformers.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M de 13,5 GB permite ejecutar el modelo en llama.cpp, LM Studio u Ollama sin GPU de datacenter.
- Desarrollo de asistentes sin filtros para entornos controlados: aplicaciones internas donde los rechazos del modelo base interrumpen flujos legitimos de trabajo.
- Evaluacion comparativa de cuantizaciones: el par BF16/GGUF facilita medir la degradacion de calidad entre precision completa y Q4_K_M en tareas de razonamiento en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos completos en BF16: aproximadamente 40 GB de VRAM solo para los pesos, mas overhead de contexto; requiere GPU de datacenter como A100 80 GB o H100.
- Cuantizacion Q4_K_M: aproximadamente 13,5 GB de archivo; cabe en GPU de consumo con 16 GB o mas de VRAM (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090) y en Apple Silicon con memoria unificada suficiente.
- Despliegue de alta velocidad: vLLM o transformers para los pesos BF16; llama.cpp, LM Studio u Ollama para el GGUF.
- Al ser MoE, el numero de parametros activos por token es menor que el total, lo que reduce los requisitos de computo en inferencia, aunque los pesos completos deben residir en memoria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLT-AI/gpt-oss-20b-ru-abliterated | 20B (MoE) | no disponible | no disponible | Hugging Face, safetensors y GGUF |
| NotEvilAI/gpt-oss-20b-ru-reasoner (base) | 20B (MoE) | no disponible | no disponible | Hugging Face |
| gpt-oss-20b (original de OpenAI) | 20B (MoE) | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos del mismo linaje, ya que la informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan contrastarlo con alternativas de otros autores.

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo, lo que implica un riesgo elevado de generar contenido danino, ilegal o inseguro; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La especializacion en ruso puede degradar el rendimiento en otros idiomas distintos del ruso y el ingles.
- La licencia no esta declarada en la informacion disponible; debe verificarse antes de cualquier uso comercial.
- Modelo con cero descargas y cero likes en el momento de la ficha, sin validacion comunitaria conocida.
- La model card no documenta el metodo exacto de abliteration, los datos de entrenamiento ni las evaluaciones de seguridad.
- La fecha de creacion indicada (2026-12-06) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/gpt-oss-20b-ru-abliterated
- Modelo base: https://huggingface.co/NotEvilAI/gpt-oss-20b-ru-reasoner
