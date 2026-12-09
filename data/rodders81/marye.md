# rodders81/marye

## Resumen

MaryE es un adaptador LoRA de tipo DreamBooth para el modelo de difusion Krea 2, desarrollado por el usuario rodders81 y publicado en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje ni de un modelo fundacional completo, sino de un ajuste fino ligero (0,8 GB de pesos) que se carga sobre el modelo base krea/Krea-2-Raw y que inyecta un concepto visual concreto invocable mediante la palabra clave `MaryE`. Su funcion es ensenar al modelo base a generar representaciones coherentes de un sujeto o concepto especifico a partir de un token dedicado.

El adaptador se entrena sobre Krea 2 RAW y las muestras publicadas se han generado sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que indica que el flujo de uso previsto es la generacion rapida con el modelo Turbo. El repositorio tiene un tamano de 0,8 GB y un formato compatible con la libreria diffusers, lo que permite cargarlo con `pipe.load_lora_weights()` sobre un pipeline `Krea2Pipeline`.

La relevancia de esta ficha es acotada: se trata de un LoRA de nicho con 11 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada. Resulta util como ejemplo de flujo de personalizacion sobre Krea 2 y como referencia para quien quiera replicar un DreamBooth-LoRA sobre esa familia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible (repo de 0,8 GB; numero de parametros del adaptador no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con diffusers (safetensors presumiblemente; no confirmado en la informacion) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo DreamBooth entrenado sobre el modelo base krea/Krea-2-Raw. DreamBooth es una tecnica de personalizacion que ajusta un numero reducido de parametros para asociar un token raro (en este caso `MaryE`) a un concepto o sujeto concreto, preservando el conocimiento previo del modelo base. Al ser LoRA, solo se entrenan matrices de bajo rango inyectadas en las capas del modelo, lo que explica el reducido tamano del repositorio (0,8 GB) frente al modelo base completo.

No se proporciona informacion sobre el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset. Tampoco se documenta si se aplicaron tecnicas adicionales como regularizacion por class prior preservation o aumentos de datos. Las muestras publicadas se generaron sobre Krea 2 Turbo con 8 pasos y `guidance_scale=0.0`, lo que sugiere que el adaptador esta pensado para el regimen de inferencia rapida del modelo Turbo.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token `MaryE` sobre el modelo Krea 2.
- Personalizacion de un concepto o sujeto concreto (presumiblemente una persona, a juzgar por el nombre y los prompts de ejemplo) en distintos escenarios: interior sobre mesa de madera, exterior sobre hierba y primer plano sobre fondo liso.
- Compatibilidad con la API de diffusers mediante `load_lora_weights`.
- Uso con el pipeline `Krea2Pipeline` y el modelo Krea 2 Turbo en 8 pasos de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modos de pensamiento.

## Casos de uso

- Personalizacion de marca o personaje: entrenar un LoRA como este sobre un sujeto recurrente permite generar variaciones coherentes del mismo en distintos entornos (interior, exterior, estudio) manteniendo la identidad visual, util para ilustracion editorial o contenido de redes.
- Prototipado rapido de conceptos visuales: con Krea 2 Turbo y 8 pasos, el adaptador permite iterar bocetos de un personaje concreto en segundos, adecuado para fases tempranas de diseno.
- Generacion de imagenes de producto con sujeto fijo: si el concepto entrenado es un objeto, el LoRA permite colocarlo en escenas controladas (mesa, hierba, fondo neutro) para catalogos o mockups.
- Creacion de assets para videojuegos o animacion: generar poses y encuadres variados de un mismo personaje para sprites, storyboards o referencias de modelado.
- Ilustracion de narrativa o comic: mantener la consistencia de un personaje a lo largo de varias vinetas usando el token `MaryE` en cada prompt.
- Experimentacion educativa con DreamBooth y LoRA: sirve como ejemplo reproducible de como ajustar un adaptador sobre Krea 2 y cargarlo con diffusers, util para talleres o documentacion interna.
- Pruebas de concepto de personalizacion en pipelines de generacion: integrar el adaptador en un flujo automatizado que genere variaciones controladas de un sujeto para evaluacion de calidad o A/B testing visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para este adaptador; depende del modelo base Krea 2 Turbo, que no se detalla en la informacion proporcionada. El adaptador en si anade una sobrecarga minima (repo de 0,8 GB).
- GPU recomendadas: no disponible en la informacion. Al ser un LoRA sobre un modelo de difusion, se espera que requiera una GPU con memoria suficiente para el modelo base completo; no se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no confirmado en la informacion; depende del modelo base Krea 2 Turbo, cuyos requisitos no se documentan aqui.
- Opciones de despliegue: diffusers (flujo documentado en la model card con `Krea2Pipeline` y `load_lora_weights`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponible; la model card indica 8 pasos de inferencia sobre Krea 2 Turbo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA o adaptadores comparables sobre Krea 2, ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un LoRA entrenado sobre un concepto concreto, puede reproducir sesgos del dataset de entrenamiento del modelo base y del propio conjunto de imagenes usado para el ajuste.
- Riesgo de alucinacion: en generacion de imagen, el equivalente es la deriva visual; el adaptador puede producir representaciones inconsistentes del concepto `MaryE` fuera de los encuadres vistos en las muestras.
- Limitaciones de contexto o idioma: no hay informacion sobre el idioma de los prompts; los ejemplos estan en ingles y no se confirma soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base krea/Krea-2-Raw y de Krea 2 Turbo, que puede imponer condiciones adicionales no reflejadas en este adaptador.
- Caveat para produccion: el modelo tiene 11 descargas y 0 likes, sin benchmarks ni validacion externa; no se recomienda su uso en produccion sin una evaluacion propia de calidad y consistencia.
- No se documenta el numero de imagenes de entrenamiento ni la metodologia exacta, lo que dificulta reproducir o auditar el ajuste.
- El uso esta ligado a la familia Krea 2; no es portable a otros modelos base sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/marye
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo Turbo referenciado en la model card: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
