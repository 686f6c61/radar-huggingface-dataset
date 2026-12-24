# snow884/forbidden-peach-the-poet

## Resumen

Forbidden Peach the Poet es un adaptador LoRA para el modelo de generacion de video texto-a-video Wan2.2-T2V-A14B, publicado por el usuario snow884 en Hugging Face el 19 de diciembre de 2026. El repositorio ocupa 0,6 GB, un tamano coherente con un conjunto de pesos LoRA y no con un modelo completo. Su funcion es especializar el modelo base en un estilo visual concreto, orientado a escenas goticas y a la generacion de retratos e imagenes consistentes de un mismo sujeto.

El adaptador se distribuye bajo licencia "other" y no declara idiomas soportados ni un pipeline concreto. La model card incluye ejemplos de prompts con resultados de muestra: un retrato fotografico de un joven con abrigo, una escena gotica de cementerio con una estatua animada y una serie de "stills" en distintas poses del mismo personaje. Esto indica que el LoRA tambien funciona en tareas de imagen fija condicionadas por identidad, no solo en video.

Es relevante ahora porque Wan2.2-T2V-A14B es uno de los modelos abiertos de generacion de video con arquitectura Mixture-of-Experts de mayor difusion a finales de 2026, y los adaptadores LoRA permiten personalizarlo con un coste de almacenamiento de cientos de megabytes en lugar de decenas de gigabytes. Sin embargo, este adaptador concreto no tiene descargas ni likes y carece de documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.2-T2V-A14B (transformer de difusion texto-a-video; detalle de la arquitectura base no disponible) |
| Parametros totales | no disponible (repo de 0,6 GB, compatible con pesos LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica / no disponible (modelo de difusion, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (consistente con safetensors; el formato exacto no se indica) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Wan-AI/Wan2.2-T2V-A14B, un modelo de difusion texto-a-video de la familia Wan 2.2 con aproximadamente 14.000 millones de parametros y arquitectura Mixture-of-Experts. En un LoRA de este tipo (Low-Rank Adaptation) se congela el modelo base y se entrenan matrices de bajo rango que modifican las capas de atencion y proyeccion. El resultado es un fichero pequeno que ha de cargarse sobre el modelo base original para poder inferir. El tamano de 0,6 GB encaja con un adaptador de rango modesto, pero el autor no publica el rango, los modulos objetivo ni la tasa de aprendizaje.

No hay informacion sobre datos de entrenamiento: se desconoce el numero de imagenes o clips, la resolucion, la composicion del dataset, si se utilizo regularizacion (reg rank, LoRA dropout) o si hubo una fase de ajuste para mantener identidad. Los prompts de ejemplo de la model card sugieren un entrenamiento orientado a dos usos: estetica gotica y generacion consistente de un mismo personaje en multiples angulos y planos, pero no se documenta ningun metodo tecnico concreto.

## Capacidades

- Generacion de video texto-a-video condicionada por el LoRA sobre Wan2.2-T2V-A14B.
- Generacion de imagenes fijas (stills) en distintos planos y angulos del mismo sujeto, segun los ejemplos de la model card.
- Preservacion de identidad del sujeto a lo largo de una toma o serie de tomas, mediante prompts de instruccion explicita.
- Estilizacion de escenas goticas y narrativas con descripciones atmosfericas detalladas.
- Generacion de retratos fotograficos y planos de cuerpo entero.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, dado que el modelo es generativo visual y no linguistico.
- No se documenta modo de pensamiento, audio ni vision como modulos independientes; la entrada es texto.

## Casos de uso

- Prototipado de storyboards para produccion audiovisual: el LoRA permite generar secuencias de planos del mismo personaje manteniendo la identidad, y luego componer una linea visual antes de rodar.
- Generacion de arte conceptual para videojuegos o rol: las escenas goticas con estatua animada sugieren utilidad para ambientacion sobrenatural y personajes de terror.
- Creacion de retratos y fichas de personaje consistentes: la serie de "stills" con vistas frontal, tres cuartos, perfil y cuerpo entero sirve para documentar un personaje con identidad estable.
- Ilustracion editorial para relatos de ficcion: escenas atmosfericas con texto descriptivo largo que se traducen en clips breves.
- Generacion de contenido para redes y videos musicales: clips cortos de tipo onirico o gotico producidos sobre Wan2.2 sin entrenar un modelo propio.
- Experimentacion e investigacion en LoRA de difusion: sirve como ejemplo de adaptador de identidad sobre un modelo video-to-text open source para estudiar tecnicas de consistencia de personaje.
- Edicion de video publicitaria o generativa: con prompts de instruccion sobre un sujeto fijo (como los de la ficha), se podrian generar variaciones de plano para material promocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metrica de calidad visual (FVD, CLIPScore), ni evaluaciones de consistencia de identidad o de fidelidad al prompt.

## Requisitos de hardware

- Los pesos del LoRA ocupan 0,6 GB, pero para inferir hay que cargar el modelo base Wan2.2-T2V-A14B completo (unos 14.000 millones de parametros, aproximadamente 28 GB en precision bf16), mas el adaptador.
- Se recomienda GPU con 40-80 GB de VRAM para el modelo base (A100 80GB, H100). En consumer GPU solo es viable con cuantizacion del base (no documentata para este LoRA).
- Al ser un LoRA no cambia los requisitos del base: el modelo no cabe en RTX 4090 con precision completa; con cuantizacion 4-8 bits y resolucion reducida puede intentarse, pero no hay datos de viabilidad publicados.
- Opciones de despliegue: la model card no indica framework; los adaptadores Wan se suelen cargar en Diffusers o en ComfyUI, pero esto no esta documentado para este LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Forbidden Peach the Poet | LoRA sobre Wan2.2-T2V-A14B | 0,6 GB de adaptador sobre base de ~14B | other | Hugging Face, 0 descargas |
| Wan2.2-T2V-A14B (base) | Texto-a-video MoE | ~14 mil millones | segun Wan-AI (no verificada en esta ficha) | Hugging Face, alto uso |
| LoRAs de Wan2.2 genericos | Adaptadores para estilo o movimiento | tipicamente cientos de MB | variable por autor | abundantes en Hugging Face |
| Otros adaptadores de identidad (no disponibles en la busqueda) | LoRA sobre video base | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas publicadas para este adaptador.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y no tiene documentacion tecnica mas alla de los ejemplos; no hay validacion externa del resultado.
- La licencia "other" no concreta permisos de uso comercial; es necesario revisar los terminos del autor y, en particular, los de Wan2.2-T2V-A14B, que se aplican a cualquier obra generada.
- Los prompts de ejemplo insistente en "Keep this exact same single subject..." sugieren que la consistencia de identidad no es automatica y depende de instrucciones muy explicitas.
- No se documenta el rango del LoRA ni los modulos entrenados, lo que dificulta fusionarlo con otros adaptadores o ajustar su intensidad.
- Riesgo de sobreajuste al estilo y a los prompts de ejemplo: es probable que el modelo degrade en escenas no goticas o sin sujeto humano.
- El modelo base, al ser texto-a-video y no un LLM, no soporta tareas de razonamiento ni codigo; cualquier afirmacion en ese sentido no procede.
- No hay informacion sobre sesgos visuales ni sobre derechos de imagen de los sujetos representados; en produccion conviene evitar identidades que puedan corresponder a personas reales.
- El estado del fichero se actualizo a los pocos dias de su creacion (19 a 20 de diciembre de 2026), lo que puede indicar cambios aun en curso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-poet
- Modelo base referenciado: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio oficial de Wan: no disponible en la informacion proporcionada
- Paper o blog de Wan2.2: no disponible en la informacion proporcionada
