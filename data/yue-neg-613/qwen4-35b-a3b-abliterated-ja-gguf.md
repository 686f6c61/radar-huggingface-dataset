# yue-neg-613/Qwen4-35B-A3B-abliterated-Ja-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Ja-GGUF es una cuantizacion GGUF del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario yue-neg-613. Se trata de una variante "abliterated" (es decir, con los mecanismos de rechazo atenuados mediante la modificacion de ciertas direcciones de activacion) del modelo Qwen4-35B-A3B, del cual hereda una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B del identificador.

La relevancia de esta publicacion es fundamentalmente practica y experimental: el autor documenta un flujo de trabajo concreto de cuantizacion (conversion a GGUF en BF16 y posterior cuantizacion UD-IQ4_XS usando datos imatrix de Unsloth) y una modificacion del cabezal de salida (LM Head) para reforzar el comportamiento en japones, tomada del trabajo de mattyatea. No obstante, el propio autor advierte explicitamente de que no ha realizado mediciones de rendimiento ni validaciones, por lo que no debe considerarse un modelo listo para produccion sin evaluacion previa.

El modelo esta etiquetado con licencia apache-2.0 e idiomas japones e ingles. La model card es escasa en detalles tecnicos y no aporta informacion sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que muchos apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere Mixture-of-Experts; el modelo base no detalla la arquitectura) |
| Parametros totales | aproximadamente 35.000 millones (deducido del identificador "35B"; no confirmado en la model card) |
| Parametros activos | aproximadamente 3.000 millones (deducido del identificador "A3B"; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. El identificador "Qwen4-35B-A3B" apunta a un transformer con capas Mixture-of-Experts, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero esta informacion no se confirma en la documentacion proporcionada. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si documenta el autor es el proceso de post-procesado aplicado sobre el modelo base orcarouter/Qwen4-35B-A3B-abliterated: primero una conversion a formato GGUF ejecutada en BF16, despues una cuantizacion a UD-IQ4_XS empleando los datos imatrix publicados en Unsloth/Qwen4-35B-A3B-GGUF, y finalmente una modificacion del cabezal de salida (LM Head) en la que se fijan a 0.0 los valores de 28.428 tokens, usando el script patch_qwen4_ja.py obtenido de mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF. Esta ultima intervencion busca reforzar el comportamiento en japones, presumiblemente suprimiendo tokens problematicos (el nombre del repositorio de origen incluye "NoZhLeak", lo que sugiere una mitigacion de fugas de caracteres chinos). El autor no aporta justificacion tecnica detallada de por que esos 28.428 tokens concretos se anulan.

## Capacidades

- Generacion de texto en japones e ingles, segun los idiomas declarados en la model card.
- Razonamiento y respuesta a preguntas de caracter general, a partir de las capacidades heredadas del modelo base Qwen4-35B-A3B.
- Comportamiento "abliterated": el modelo base ha atenuado sus mecanismos de rechazo, por lo que tiende a responder a peticiones que otros modelos alineados declinarian.
- Capacidad reforzada en japones mediante la modificacion del LM Head (anulacion de 28.428 tokens), orientada a reducir artefactos de fuga de caracteres de otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo "thinking" explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con cuantizaciones GGUF: el repositorio sirve como referencia documentada de un pipeline completo (BF16 a GGUF, imatrix, UD-IQ4_XS y parcheo del LM Head), util para desarrolladores que quieran replicar el proceso con otros modelos.
- Procesamiento de texto en japones en local: al estar cuantizado en UD-IQ4_XS y reforzado para japones, puede ejecutarse en equipos con VRAM limitada para tareas de redaccion, resumen o traduccion asistida, siempre tras validar su calidad.
- Investigacion sobre alineacion y "abliteration": permite estudiar como se comporta un modelo con los rechazos atenuados y como afecta el parcheo del cabezal de salida a la coherencia linguistica.
- Generacion de contenido en japones con despliegue en estaciones de trabajo modestas: el formato GGUF y la cuantizacion de 4 bits permiten su uso con motores compatibles en GPUs de consumo, segun el propio autor con una Intel ARC Pro B70 de 32 GB.
- Base para ajuste fino o evaluacion comparativa: al ser un modelo pequeno en parametros activos (MoE), puede servir como punto de partida para experimentos de evaluacion de calidad en japones frente al modelo base sin parchear.
- Pruebas de robustez y seguridad: util para medir hasta que punto la atenuacion de rechazos y la anulacion de tokens del LM Head degradan la coherencia o introducen comportamientos indeseados en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha realizado mediciones de rendimiento ni validaciones ("性能測定等の検証はしていません"). La unica evidencia empirica es una muestra cualitativa de generacion en japones sobre el terremoto de Kumamoto de 2016, que presenta errores gramaticales y mezclas de idiomas (por ejemplo, palabras en ingles insertadas en el texto japones), lo que sugiere que la calidad del modelo no esta garantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para una cuantizacion de 4 bits de un modelo de aproximadamente 35.000 millones de parametros totales, el peso en disco rondaria los 18-20 GB, por lo que se necesitaria al menos esa cantidad de VRAM (o RAM si se descarga a CPU) para cargarlo.
- GPU recomendadas: el autor lo ha probado en una Intel ARC Pro B70 de 32 GB de VRAM con el motor Strata-Engine (SYCL) v0.1.78. Para GPUs NVIDIA, serian adecuadas tarjetas con 24 GB o mas (RTX 3090, RTX 4090, A100, H100); no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 24 GB de VRAM o mas, dado el tamano de la cuantizacion de 4 bits, aunque no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el autor uso Strata-Engine (SYCL). No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponible. El autor no aporta mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas que permitan una comparacion rigurosa con alternativas. Como referencia estructural, podria compararse con el modelo base orcarouter/Qwen4-35B-A3B-abliterated (sin cuantizar y sin parche de japones) y con mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF (origen del parche), pero no se dispone de sus especificaciones ni resultados para elaborar una tabla comparativa fiable.

## Limitaciones y advertencias

- El autor declara explicitamente que no ha realizado verificacion ni medicion de rendimiento, por lo que no garantiza la calidad del modelo.
- La muestra de generacion incluida en la model card presenta errores gramaticales, mezcla de idiomas (palabras en ingles dentro del texto japones) y construcciones incorrectas, lo que indica una calidad limitada en japones.
- Al ser una variante "abliterated", el modelo base ha atenuado sus mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, danino o no alineado con politicas de seguridad.
- La anulacion de 28.428 tokens en el LM Head puede degradar la coherencia y la correccion del modelo en determinados contextos; no se documenta que tokens son ni por que se eliminan.
- Riesgo de alucinacion: no evaluado, pero previsiblemente alto dado que no hay validacion alguna.
- Idiomas limitados a japones e ingles; el castellano no esta soportado oficialmente.
- Longitud de contexto no disponible, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Licencia apache-2.0, que permite uso comercial, pero el autor no asume responsabilidad sobre el comportamiento del modelo; conviene revisar tambien las condiciones del modelo base y del repositorio de origen del parche.
- No apto para produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yue-neg-613/Qwen4-35B-A3B-abliterated-Ja-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Repositorio de cuantizaciones de referencia (imatrix): https://huggingface.co/Unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de origen del parche de japones: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
