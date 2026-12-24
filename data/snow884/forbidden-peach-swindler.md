# snow884/forbidden-peach-swindler

## Resumen

`forbidden-peach-swindler` es un adaptador LoRA publicado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2. El adaptador esta etiquetado con los terminos "lora", "wan" y "forbidden-peach", y su model card incluye ejemplos de prompt orientados a la generacion de retratos fotorrealistas de un mismo personaje (un estafador maldito) y de videos cortos con ese personaje.

El repositorio ocupa 0,6 GB, un tamano coherente con un adaptador LoRA de bajo rango mas que con un modelo completo, y no registra descargas ni likes en el momento de la consulta. El modelo se publico el 19 de diciembre de 2026 y se actualizo el mismo dia.

Su relevancia es limitada y muy especifica: se trata de un ajuste fino comunitario, sin documentacion tecnica detallada ni resultados de evaluacion, pensado para personalizar el modelo base Wan2.2-T2V-A14B en la generacion de un personaje concreto y de variaciones de plano (perfil, tres cuartos, cuerpo entero) manteniendo la identidad visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B (modelo de difusion texto-a-video) |
| Parametros totales | no disponible (el repo ocupa 0,6 GB; el modelo base Wan2.2-T2V-A14B tiene 14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (repo de 0,6 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Hereda la arquitectura del modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2 con 14.000 millones de parametros segun la nomenclatura del propio identificador. La model card no detalla el rango del LoRA, las capas adaptadas, el dataset de entrenamiento, el numero de pasos ni si se emplearon tecnicas como DPO o RLHF.

Los ejemplos incluidos en la model card sugieren que el adaptador se entreno para reforzar la consistencia de identidad de un personaje concreto (un "swindler" o estafador) y para producir tomas de camara variadas del mismo sujeto: primeros planos, perfiles, tres cuartos y cuerpo entero. Los prompts de ejemplo insisten en mantener "exactamente el mismo sujeto de la imagen 1" y prohiben sustituirlo por paisajes o anadir otras personas, lo que indica un ajuste orientado a la coherencia de personaje en generacion de imagen y video.

## Capacidades

- Generacion de video texto-a-video a partir de prompts descriptivos en ingles, heredada del modelo base Wan2.2-T2V-A14B.
- Generacion de imagenes fijas (retratos y stills) segun los ejemplos de la model card (salidas `portrait.png` y `stills/*.png`).
- Consistencia de identidad de un personaje concreto a lo largo de diferentes angulos y planos: perfil izquierdo y derecho, tres cuartos, vista trasera, primer plano y cuerpo entero.
- Control de encuadre y de iluminacion mediante instrucciones textuales (luz de estudio, hora dorada, luz de ventana, contraluz).
- Instrucciones negativas explicitas en el prompt para evitar sujetos adicionales o fondos vacios.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de hojas de personaje para preproduccion audiovisual: el adaptador mantiene la identidad del sujeto en planos frontales, perfiles y cuerpo entero, lo que permite obtener una bible visual coherente de un personaje antes de rodar o animar.
- Storyboarding de escenas cortas: los ejemplos de la model card incluyen un clip de un estafador que no puede mentir sin emitir un chillido, util para prototipar escenas narrativas breves con un personaje fijo.
- Creacion de avatares y retratos consistentes: los prompts de stills con distintos angulos e iluminaciones sirven para generar retratos de un mismo personaje para fichas de juego, novelas visuales o materiales de marketing.
- Pruebas de concepto para estudios independientes: al ser un LoRA de 0,6 GB sobre un modelo abierto de video, permite experimentar con coherencia de personaje sin entrenar un modelo completo.
- Prototipado de contenido para redes sociales: generacion de clips cortos con un personaje recurrente a partir de prompts en ingles.
- Investigacion sobre personalizacion de modelos de video: el adaptador sirve como caso practico para estudiar como los LoRA afectan a la consistencia de identidad en modelos texto-a-video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en disco; el requisito real de VRAM lo marca el modelo base Wan2.2-T2V-A14B (14B parametros), no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles para el modelo base en la informacion proporcionada; por el tamano del base (14B) se requiere normalmente una GPU de datacenter, pero no se confirma en los datos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; el formato de pesos y el pipeline no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forbidden-peach-swindler (este LoRA) | 0,6 GB el adaptador; base 14B | no disponible | no disponible | other | Hugging Face, 0 descargas, 0 likes |
| Wan-AI/Wan2.2-T2V-A14B (modelo base) | 14B | no disponible | no disponible | no disponible en los datos | Hugging Face |
| Otros LoRA de personaje sobre Wan 2.2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, el metodo de ajuste ni evaluaciones, por lo que el comportamiento fuera de los prompts de ejemplo es impredecible.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso o validacion por parte de la comunidad.
- La licencia es "other" sin terminos detallados en la informacion disponible; es necesario consultar los terminos exactos antes de cualquier uso comercial o de redistribucion.
- Los prompts de ejemplo estan en ingles y estan muy sesgados hacia un unico personaje; la generalizacion a otros sujetos no esta demostrada.
- Los prompts de la model card incluyen instrucciones negativas muy largas y repetitivas para evitar que el sujeto desaparezca o se anadan personas, lo que sugiere modos de fallo conocidos en la generacion de personajes con este tipo de modelos.
- Riesgo de alucinacion visual y de deriva de identidad entre tomas no cuantificado.
- No hay informacion sobre sesgos, idiomas soportados ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-swindler
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
