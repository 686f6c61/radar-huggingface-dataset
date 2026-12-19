# snow884/forbidden-peach-king-aldric

## Resumen

`forbidden-peach-king-aldric` es un LoRA de personaje publicado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2. El adaptador permite reproducir el personaje "King Aldric" en generaciones de video, activado mediante la palabra clave `fpchr0kingaldric`, y se distribuye con dos ficheros correspondientes a los expertos de bajo ruido y alto ruido del modelo base.

El repositorio ocupa 0,6 GB e incluye, ademas de los pesos del LoRA, un retrato y el video fuente utilizados para el entrenamiento. Fue entrenado a partir de material alojado en la plataforma Forbidden Peach, un sitio de personajes y LoRAs, y se publica bajo licencia "other" sin especificar.

Su relevancia es limitada y muy especifica: no es un modelo fundacional sino un adaptador de nicho para un personaje concreto dentro del ecosistema Wan 2.2. Resulta util unicamente para quien necesite generar video con ese personaje sobre el modelo base citado, y su adopcion practica depende por completo de las condiciones del modelo base y de la licencia no detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B, modelo de difusion texto-a-video |
| Parametros totales | no disponible (pesos del adaptador; el repo ocupa 0,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (ficheros de LoRA para Wan 2.2; se desconoce si safetensors) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje entrenado sobre Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2 con arquitectura de difusion y dos expertos (bajo ruido y alto ruido). El repositorio proporciona ficheros separados para ambos expertos, lo que indica que el adaptador se aplica de forma diferenciada en cada etapa del proceso de difusion.

La model card no detalla el numero de pasos de entrenamiento, el dataset, la resolucion de entrenamiento, el rango del LoRA ni si se aplicaron tecnicas de regularizacion o aumento de datos. El material de referencia es un personaje de la plataforma Forbidden Peach, con un retrato y un video fuente incluidos en el repositorio. La activacion del personaje se realiza mediante la palabra clave `fpchr0kingaldric`.

## Capacidades

- Generacion de video texto-a-video con el personaje King Aldric, condicionada a la palabra clave `fpchr0kingaldric`.
- Aplicacion sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, por lo que hereda las capacidades de generacion de video de dicho modelo.
- Soporte de los dos expertos (bajo ruido y alto ruido) del modelo base mediante ficheros LoRA separados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingueismo propias del adaptador.
- No se documenta modo de pensamiento ni ninguna capacidad especial adicional.

## Casos de uso

- Generacion de clips de video con un personaje concreto: el LoRA permite mantener la identidad visual de King Aldric en escenas generadas con Wan 2.2, usando la palabra clave `fpchr0kingaldric` en el prompt.
- Creacion de contenido narrativo o fan art en video: util para autores que quieran integrar el personaje en cortos o escenas de fantasia oscura sobre el modelo base.
- Prototipado de personajes para proyectos de animacion: permite iterar visualmente sobre un diseno de personaje antes de invertir en un pipeline de produccion.
- Pruebas de investigacion sobre LoRA de personaje en modelos de video: sirve como ejemplo de adaptador con dos expertos de ruido para estudiar el efecto del entrenamiento de bajo rango en difusion de video.
- Integracion en flujos de trabajo con Forbidden Peach: el LoRA esta pensado para su uso dentro de la plataforma donde se entreno, con la pagina de LoRA enlazada en la model card.
- Experimentacion con el modelo base Wan 2.2: permite evaluar como un adaptador de personaje afecta a la coherencia temporal y a la fidelidad del prompt en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Wan-AI/Wan2.2-T2V-A14B, no del adaptador, que ocupa 0,6 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; al tratarse de un modelo de video de 14B, se requiere hardware de gama alta, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el adaptador esta vinculado al ecosistema Wan 2.2 y a la plataforma Forbidden Peach.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| forbidden-peach-king-aldric | LoRA sobre Wan 2.2 T2V A14B | no disponible (0,6 GB) | no disponible | no disponible | other | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | 14B (segun nombre del modelo) | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de personaje sobre Wan 2.2 | LoRA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de comparativas publicadas para este adaptador.

## Limitaciones y advertencias

- El adaptador solo funciona sobre Wan-AI/Wan2.2-T2V-A14B; no es un modelo autonomo.
- La licencia "other" no especifica condiciones de uso comercial; es necesario revisar los terminos del modelo base y de la plataforma Forbidden Peach antes de usarlo en produccion.
- No se documentan sesgos conocidos, pero al ser un LoRA de personaje entrenado con un dataset muy reducido (un retrato y un video fuente), es probable que la generalizacion sea limitada.
- Riesgo de alucinacion y de deriva visual: no disponible como dato, pero un LoRA de personaje con pocos datos puede producir artefactos o perder la identidad del personaje fuera de las condiciones de entrenamiento.
- No se especifican idiomas soportados ni limitaciones de contexto; el modelo base determina el comportamiento del prompt.
- No se han publicado benchmarks ni evaluaciones de calidad.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-king-aldric
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/c81238bc-0786-45db-9052-a8010f491422
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Video fuente: https://forbiddenpeach.adamland.net/browse/v/0345203d-5d81-48b3-b0c3-c3aa8fb1bd4d
