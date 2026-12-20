# R0GUEEE/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

R0GUEEE/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario R0GUEEE en Hugging Face. El nombre indica una variante de tipo MoE (35B de parametros totales con aproximadamente 3B activos, segun la convencion de nomenclatura "35B-A3B"), sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original, y orientada a su uso con llama.cpp y entornos de chat atomicos.

El repositorio combina pesos GGUF con archivos safetensors y etiquetas que apuntan a un pipeline image-text-to-text, lo que sugiere que el modelo base podria tener capacidades multimodales, aunque la model card no detalla la arquitectura ni los datos de entrenamiento. El interes practico de esta ficha es limitado: se trata de un repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha (20 de diciembre de 2026), con acceso restringido mediante gating y un tamano de repositorio de 517,5 GB, lo que indica multiples cuantizaciones del mismo modelo.

La relevancia de este tipo de publicaciones radica en la comunidad de modelos "uncensored": variantes derivadas que buscan reducir las negativas del modelo original para casos de uso de investigacion o generacion creativa sin filtros. No obstante, al no existir informacion tecnica verificable en la model card, cualquier evaluacion debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura del ID sugiere transformer MoE, no confirmado) |
| Parametros totales | no disponible (el ID indica "35B", dato no verificado) |
| Parametros activos | no disponible (el ID indica "A3B", dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes, no especificadas) y safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card disponible. Las etiquetas del repositorio mencionan "abliteration" e "imatrix", terminos que en la practica indican, respectivamente, una modificacion de los pesos para reducir el comportamiento de rechazo y el uso de una matriz de importancia para guiar la cuantizacion. El modelo base declarado es Qwen/Qwen4-35B-A3B, pero no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La etiqueta "atomic-chat" sugiere que el autor ha ajustado o preparado el modelo para un formato de conversacion especifico, pero no hay documentacion que describa ese procedimiento. Tampoco se especifica si la variante "uncensored" fue obtenida mediante abliteration pura, fine-tuning adicional o una combinacion de ambas tecnicas.

## Capacidades

- Generacion de texto conversacional en formato chat (segun la etiqueta "atomic-chat").
- Procesamiento de imagen y texto (pipeline declarado: image-text-to-text), aunque no se detalla el alcance real de la vision.
- Capacidad de razonamiento y codigo: no confirmada en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio).
- Comportamiento "uncensored": el modelo busca reducir los rechazos del modelo base, sin garantia de que elimine por completo los filtros.
- Ejecucion local mediante llama.cpp, segun las etiquetas del repositorio.

## Casos de uso

- Generacion creativa sin filtros: el modelo puede utilizarse en entornos de escritura de ficcion o roleplay donde el modelo base rechazaria ciertos temas, aprovechando la modificacion "uncensored" y su formato de chat.
- Investigacion sobre alineacion y seguridad: permite estudiar como cambia el comportamiento de un modelo tras la abliteration, comparando respuestas con el modelo base Qwen/Qwen4-35B-A3B.
- Evaluacion de cuantizaciones GGUF: el repositorio incluye varias cuantizaciones, lo que permite medir el impacto de la cuantizacion en calidad y velocidad dentro de llama.cpp.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp en equipos con GPU consumer, siempre que la variante elegida quepa en memoria.
- Experimentos de vision-lenguaje: si el modelo base conserva capacidades multimodales, podria usarse para tareas de descripcion de imagenes o preguntas visuales, aunque esto no esta confirmado.
- Pruebas de robustez de filtros: util para evaluar la eficacia de mecanismos de seguridad en modelos derivados y comparar con las politicas del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El ID sugiere 35B de parametros totales, pero el aviso del repositorio indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. Como referencia orientativa no confirmada, un modelo de 35B en cuantizacion Q4 requeriria del orden de 20-25 GB de VRAM, pero esto es una estimacion generica y no un dato del repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; dependeria de la cuantizacion elegida y del tamano real del modelo.
- Opciones de despliegue: llama.cpp (etiqueta explicita), y potencialmente otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| R0GUEEE/Qwen4-35B-A3B-Uncensored-GGUF | no disponible (ID indica 35B-A3B) | no disponible | apache-2.0 | Gated, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible (ID indica 35B-A3B) | no disponible | no disponible | Referenciado como base |
| Otras variantes uncensored GGUF de la comunidad | no disponible | no disponible | variable | variable |

No se dispone de datos suficientes para una comparativa tecnica rigurosa con alternativas concretas.

## Limitaciones y advertencias

- La model card no aporta informacion sobre arquitectura, contexto, idiomas ni datos de entrenamiento; la ficha se basa casi exclusivamente en etiquetas y metadatos.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, lo que indica que no ha sido validado por la comunidad.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- El aviso del propio repositorio indica que el recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir del ID.
- El proceso de abliteration puede degradar la calidad del modelo base, aumentar la tasa de alucinacion o producir respuestas incoherentes en dominios sensibles.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base puede tener condiciones adicionales; conviene revisar la licencia del modelo original antes de uso comercial.
- La etiqueta image-text-to-text sugiere vision, pero no hay documentacion que confirme su funcionamiento ni su calidad.
- El tamano del repositorio (517,5 GB) refleja multiples cuantizaciones; el usuario debe seleccionar la variante adecuada a su hardware.
- No hay garantia de que el modelo elimine por completo los filtros de seguridad, ni de que su comportamiento sea estable en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/R0GUEEE/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
