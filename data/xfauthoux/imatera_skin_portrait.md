# xfauthoux/Imatera_skin_portrait

## Resumen

Imatera Skin Portrait es un LoRA (Low-Rank Adaptation) de rango 16 desarrollado por el usuario xfauthoux para el modelo de generacion de imagenes FLUX.2 [dev] de Black Forest Labs. Su proposito es corregir el aspecto excesivamente liso que produce el modelo base en retratos fotograficos, anadiendo realismo de piel: poros, ridulas, pecas y tonos mas naturales. Fue creado para el proyecto Imatera (imatera.fr) y se distribuye como adaptador PEFT en formato safetensors.

El adaptador no requiere palabra de activacion (trigger word) y se recomienda aplicarlo con una fuerza de 0.6, pudiendo subirse hasta 1.0 para un resultado mas documental. El repositorio ocupa 0.3 GB y esta pensado para cargarse directamente en ComfyUI mediante el nodo LoraLoaderModelOnly sobre el UNET de FLUX.2 [dev].

Es relevante porque los modelos de difusion de ultima generacion tienden a un acabado "plasticoso" en la piel, y este tipo de LoRA de bajo rango permite ajustar ese comportamiento sin reentrenar el modelo base ni consumir recursos adicionales significativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.2 [dev] |
| Parametros totales | no disponible (rango 16; tamano del repo 0.3 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos) |
| Licencia | flux-dev-non-commercial-license (FLUX [dev] Non-Commercial) |
| Formato de pesos | safetensors (PEFT, `pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 disenado para inyectarse en las capas del modelo base FLUX.2 [dev], un modelo de difusion texto-a-imagen de Black Forest Labs. El LoRA modifica el comportamiento del modelo base en la generacion de texturas de piel en retratos, sin alterar la arquitectura subyacente ni requerir un modelo completo adicional.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes utilizadas, el numero de pasos de entrenamiento ni la composicion de los datos. Tampoco se documenta el uso de tecnicas como RLHF o DPO (no aplicables en este contexto de difusion). La unica innovacion tecnica destacable es el propio enfoque de LoRA de bajo rango para ajuste fino de estilos fotograficos sobre un modelo de difusion moderno.

## Capacidades

- Generacion de retratos fotograficos realistas con textura de piel mejorada (poros, ridulas, pecas, tono natural).
- Funciona como adaptador sobre FLUX.2 [dev], heredando las capacidades de generacion texto-a-imagen del modelo base.
- No requiere palabra de activacion: el efecto se aplica directamente al cargar el LoRA.
- Fuerza ajustable entre 0.6 (recomendada) y 1.0 (rendimiento mas documental).
- Compatible con ComfyUI mediante `UNETLoader` + `LoraLoaderModelOnly` + `BasicGuider`.
- No dispone de capacidades de tool calling, agentes, vision ni audio (es un modelo text-to-image).
- Capacidades multilingues: no documentadas; los ejemplos de prompt estan en ingles.

## Casos de uso

- Retratos editoriales de alta gama: el LoRA anade textura de piel realista (poros, pecas, ridulas) que el modelo base suaviza en exceso, adecuado para simulaciones de fotografia profesional con luz natural.
- Generacion de avatares realistas para aplicaciones: permite crear retratos con aspecto fotografico creible para perfiles, demos o prototipos de producto, con control sobre el nivel de realismo via fuerza del LoRA.
- Pruebas de concepto en estudios de fotografia o agencias: generar variaciones de retratos con estetica editorial antes de una sesion real, usando prompts detallados (edad, iluminacion, optica).
- Prototipado de campanas de imagen de marca: generar retratos consistentes con un estilo fotografico controlado (fondo neutro, luz de ventana, 85mm f/2) para validar direccion creativa.
- Investigacion en generacion de imagenes: como caso de estudio de ajuste fino de bajo rango (LoRA rango 16) sobre modelos de difusion para modificar un atributo concreto (realismo de piel) sin reentrenar el modelo base.
- Educacion y divulgacion: demostrar el impacto de un LoRA en la textura de piel comparando el modelo base frente a distintas fuerzas (0.6, 1.0) con la misma semilla y prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el LoRA; depende del modelo base FLUX.2 [dev]. El adaptador en si ocupa 0.3 GB en disco.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un adaptador sobre FLUX.2 [dev], los requisitos vendran determinados por el modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (via `UNETLoader`, `LoraLoaderModelOnly` y `BasicGuider`). Otras opciones de despliegue no documentadas.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan 28 pasos, guidance 4.0, sampler euler y resolucion 896x1152.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imatera Skin Portrait (este LoRA) | LoRA rango 16 sobre FLUX.2 [dev] | no disponible (0.3 GB) | no aplica | FLUX [dev] Non-Commercial | Hugging Face (xfauthoux) |
| FLUX.2 [dev] (modelo base) | Modelo de difusion texto-a-imagen | no disponible en la informacion | no aplica | FLUX [dev] Non-Commercial | Hugging Face (black-forest-labs) |
| Otros LoRA de retrato sobre FLUX | LoRA | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este LoRA y alternativas similares.

## Limitaciones y advertencias

- A partir de fuerza 0.8-1.0, el LoRA enfria y desatura toda la imagen y modifica ligeramente los rasgos faciales, segun advierte el autor.
- Licencia no comercial: al ser derivado de FLUX.2 [dev], su uso esta sujeto a la FLUX [dev] Non-Commercial License de Black Forest Labs. Para uso comercial es necesario consultar las licencias de BFL (https://bfl.ai/licensing).
- Riesgo de alucinacion: no aplica en el sentido de texto, pero como todo modelo de difusion puede generar artefactos o anatomia incorrecta en retratos.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento de FLUX.2 [dev], puede reflejar los sesgos del modelo base en representacion de personas.
- Limitaciones de idioma: no documentadas; los ejemplos de prompt estan en ingles.
- Caveat de produccion: el LoRA modifica rasgos faciales a fuerzas altas, por lo que conviene validar la fuerza optima (0.6 recomendada) antes de desplegar en produccion.
- No se documentan requisitos de hardware especificos ni benchmarks de calidad objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/xfauthoux/Imatera_skin_portrait
- Modelo base FLUX.2 [dev]: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Licencia FLUX [dev] Non-Commercial: https://huggingface.co/black-forest-labs/FLUX.2-dev/blob/main/LICENSE.txt
- Licencias comerciales de Black Forest Labs: https://bfl.ai/licensing
- Proyecto Imatera: https://imatera.fr
