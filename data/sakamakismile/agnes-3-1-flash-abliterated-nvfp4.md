# sakamakismile/Agnes-3.1-Flash-abliterated-NVFP4

## Resumen

Agnes 3.1 Flash abliterated NVFP4 es una conversion cuantizada a NVFP4 (W4A16) del checkpoint BF16 `genomechan/Agnes-3.1-Flash-abliterated`, a su vez derivado del modelo Agnes 3.1 Flash de Agnes AI. El autor de la conversion es sakamakismile y el repositorio se publica bajo licencia Apache 2.0. Se trata de un modelo de la familia Agnes-MoE, segun las etiquetas del repositorio, orientado a inferencia con pesos de 4 bits en formato NVFP4 y activaciones en 16 bits.

El modelo base ha sido sometido a un proceso de "abliteration", una modificacion de los pesos que altera el comportamiento de rechazo del modelo. Esta conversion NVFP4 busca reducir el espacio de almacenamiento y el ancho de banda de memoria necesario para servir el modelo en GPU con soporte para el formato NVFP4 (tipicamente arquitecturas Blackwell de NVIDIA).

El repositorio se encuentra en estado de transferencia en el momento de la consulta: la model card advierte de que la transferencia de los 37 shards y de la model card completa aun no ha finalizado, por lo que no debe descargarse todavia. No hay descargas ni "likes" registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agnes-MoE (mixture of experts, segun etiquetas del repositorio); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos de 4 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 (custom_code); index de 37 shards en transferencia; no se indica GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que el modelo pertenece a la familia Agnes-MoE del modelo Agnes 3.1 Flash de Agnes AI y que la conversion emplea el formato NVFP4 con esquema W4A16 (4 bits en pesos, 16 bits en activaciones). El repositorio requiere `custom_code`, lo que implica que la carga del modelo depende de codigo personalizado incluido o referenciado en el propio repositorio.

No se dispone de datos sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos, ni sobre si el modelo base recibio tecnicas de alineamiento como RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas especificas. El checkpoint del que deriva ha sido modificado mediante abliteration, que altera los pesos para reducir los rechazos del modelo; el proceso concreto de abliteration no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad inferida por tratarse de un modelo de la familia Agnes 3.1 Flash; no hay descripcion explicita de capacidades en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- Comportamiento de rechazo alterado: el modelo deriva de un checkpoint "abliterated", por lo que se espera una reduccion de los rechazos respecto al modelo base; el alcance y las consecuencias no se especifican.

## Casos de uso

- Evaluacion de cuantizacion NVFP4: el repositorio sirve para comprobar la calidad y el rendimiento de la conversion W4A16 frente al checkpoint BF16 de origen en tareas de generacion de texto. Es adecuado como banco de pruebas para validar el formato NVFP4 en hardware compatible.
- Despliegue con ahorro de memoria en GPU NVFP4: en entornos con GPU que soporten NVFP4 (arquitecturas Blackwell), la cuantizacion a 4 bits reduce la huella de pesos respecto a BF16, permitiendo servir el modelo con menor ancho de banda de memoria. Es adecuado cuando el cuello de botella es la memoria y no la precision.
- Experimentacion en investigacion sobre abliteration: permite estudiar el efecto combinado de la abliteration y la cuantizacion NVFP4 sobre la distribucion de respuestas, comparando frente al checkpoint BF16 equivalente.
- Pipelines de inferencia con `custom_code`: util como ejemplo de integracion de modelos que requieren codigo personalizado para cargar pesos en formatos no estandar.
- Prototipado en entornos aislados: al estar bajo Apache 2.0, puede usarse en pruebas internas y prototipos sin restricciones copyleft, siempre que se cumplan las obligaciones de aviso de la licencia.
- Comparativas de eficiencia: permite medir latencia y throughput de NVFP4 frente a otras cuantizaciones del mismo modelo base cuando existan.

Advertencia: el repositorio esta en transferencia y no debe descargarse hasta que se publiquen el index de 37 shards y la model card completa, segun indica el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del numero de parametros del modelo base, que no se indica. Con cuantizacion W4A16, el peso en memoria es aproximadamente 0,5 bytes por parametro mas las activaciones en 16 bits, pero no se puede calcular sin el recuento de parametros.
- GPU recomendadas: no disponible. El formato NVFP4 requiere hardware con soporte nativo para NVFP4; no se especifican modelos concretos en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del soporte de NVFP4 y del tamano del modelo.
- Opciones de despliegue: el repositorio usa `custom_code` y pesos en NVFP4; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. No disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| sakamakismile/Agnes-3.1-Flash-abliterated-NVFP4 | no disponible | no disponible | NVFP4 (W4A16) | Apache 2.0 | En transferencia (37 shards pendientes) |
| genomechan/Agnes-3.1-Flash-abliterated | no disponible | no disponible | BF16 (checkpoint de origen) | no disponible | Modelo base de la conversion |
| Agnes-AI/Agnes-3.1-Flash | no disponible | no disponible | no disponible | no disponible | Modelo original de Agnes AI |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa.

## Limitaciones y advertencias

- Repositorio incompleto: la model card indica que la transferencia de 37 shards no ha finalizado y que no debe descargarse hasta que se publique el index completo y la model card definitiva.
- Sin datos de rendimiento: no hay benchmarks, parametros ni contexto publicados en la informacion disponible; no es posible evaluar su calidad frente al modelo base.
- Abliteration: el modelo deriva de un checkpoint con el comportamiento de rechazo modificado. Esto puede aumentar la probabilidad de generar contenido que el modelo original rechazaria y reducir las salvaguardas; debe revisarse el aviso de cambios (`NOTICE`) y la licencia del repositorio.
- Alineamiento y seguridad: no se documenta el proceso de alineamiento del modelo original ni el efecto de la cuantizacion sobre el.
- Riesgo de alucinacion: no evaluado; no hay informacion sobre tasas de alucinacion del modelo base ni de la version cuantizada.
- Idiomas: el campo de idiomas del repositorio esta vacio; el soporte multilingue no esta documentado.
- Licencia: Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y la licencia, e indicar cambios; el repositorio incluye `NOTICE` con avisos de cambio que deben respetarse.
- Soporte de hardware limitado al formato NVFP4: no se documenta compatibilidad con backends de inferencia habituales ni conversiones a GGUF.
- Dependencia de `custom_code`: la carga del modelo requiere codigo personalizado, lo que implica revisar dicho codigo antes de ejecutarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakamakismile/Agnes-3.1-Flash-abliterated-NVFP4
- Modelo base (abliterated): https://huggingface.co/genomechan/Agnes-3.1-Flash-abliterated
- Modelo original: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Licencia del repositorio: ./LICENSE (relativa al repositorio)
- Aviso de cambios: ./NOTICE (relativo al repositorio)
