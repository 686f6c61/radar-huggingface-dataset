# netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-opencode-adapted-LayerFit-MLX-2.5bit es una cuantizacion mixta de precision de un adaptador OpenCode sobre el modelo base Inkling-2-Mini, empaquetada para Apple Silicon mediante la libreria MLX y el esquema LayerFit. El autor de la publicacion es el usuario netprojects, que parte de la version adaptada publicada por harness-hub, a su vez derivada de thinkingmachines/Inkling-2-Mini. El modelo es multimodal image-text-to-text y esta pensado para ejecutarse en local sobre hardware Apple con un consumo de memoria reducido.

El interes de esta ficha radica en que combina tres capas de transformacion: un adaptador de tarea orientado a flujos de agente tipo OpenCode, una fusion a BF16 de las proyecciones de atencion y una recuantizacion a 2,5 bits con precision por modulo dentro del layout LayerFit. El resultado ocupa 10,9 GB en el repositorio y declara 26.388.641.280 parametros totales segun los safetensors, lo que situa al modelo en la categoria de 26B.

La relevancia es practica: permite probar un modelo de vision-lenguaje de gran tamano y con soporte de tool calling en un Mac, sin GPU dedicada, usando el servidor compatible con la API de OpenAI que incluye mlx-vlm. No obstante, el propio autor advierte de que las pruebas realizadas son fixtures locales y no constituyen un benchmark ni garantizan compatibilidad con el cliente OpenCode real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (detalles no disponibles); esquema de cuantizacion LayerFit |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits mixta con precision por modulo (torre de vision en 4 bits); tag 4-bit en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini mas alla de su naturaleza multimodal image-text-to-text. Esta publicacion concreta no entrena el modelo desde cero: parte del adaptador OpenCode de Harness Hub en el commit 4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92, fusiona a BF16 las 96 proyecciones de atencion y las recuantiza al layout estandar de LayerFit. La torre de vision conserva el layout donante verificado de 4 bits con precision especifica por modulo.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa: el autor indica explicitamente que no se incluyen pesos draft. El valor tecnico anadido de esta version es la mezcla de precisiones, que reduce el peso a 10,9 GB manteniendo las proyecciones de atencion en un formato recuantizado compatible con LayerFit.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno, segun el pipeline declarado image-text-to-text y las pruebas de dos turnos realizadas por el autor.
- Comprension de imagenes: la torre de vision en 4 bits permite entrada image-text-to-text.
- Tool calling / function calling: el adaptador OpenCode esta orientado a este uso y el autor verifico nombre de funcion, argumentos y continuacion con resultado de herramienta.
- Uso como agente: el tag harness-adapter y la orientacion a opencode sugieren integracion en flujos de agente, aunque no se documenta el alcance completo.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: el adaptador OpenCode y el soporte de tool calling permiten integrar el modelo en un flujo de edicion y ejecucion de comandos, ejecutandolo con mlx-vlm en Apple Silicon sin GPU dedicada.
- Automatizacion de tareas de agente con llamadas a funciones: el modelo puede recibir definiciones de herramientas y devolver nombre y argumentos, lo que encaja en pipelines de agentes que necesitan continuar tras un resultado de herramienta.
- Analisis de capturas de pantalla o diagramas: al ser image-text-to-text, puede describir interfaces, extraer texto de imagenes o interpretar diagramas tecnicos en un entorno local.
- Prototipado de asistentes conversacionales multi-turno: la ventana de contexto no esta documentada, pero las pruebas del autor cubren dos turnos con continuidad, suficiente para validar dialogos basicos.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas para comparar la calidad de LayerFit a 2,5 bits frente al modelo base en BF16 o en 4 bits.
- Despliegue de servidor compatible con OpenAI en red local: el comando `python -m mlx_vlm.server` expone una API que puede consumir cualquier cliente compatible, util para demos internas y pruebas de integracion.
- Investigacion sobre adaptadores de tarea: permite estudiar como un adaptador OpenCode fusionado y recuantizado se comporta en tareas de agente frente al modelo base sin adaptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor senala que las pruebas realizadas consisten en un fixture local de generacion con vision y un test de API compatible con OpenAI de dos turnos, y advierte que no constituyen un benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 10,9 GB, por lo que se necesita al menos ese espacio libre; con overhead de ejecucion conviene disponer de 14-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX; no se documentan requisitos de GPU NVIDIA.
- Cabe en equipos consumer Apple con 16 GB o mas de memoria unificada; en configuraciones de 8 GB es probable que no sea viable.
- Despliegue: `mlx-vlm==0.8.2` con el servidor `python -m mlx_vlm.server --host 127.0.0.1 --port 8000 --model /path/to/snapshot`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-opencode-adapted-LayerFit-MLX-2.5bit | 26,4B | no disponible | 2,5 bits mixta | Apache 2.0 | Hugging Face |
| harness-hub/Inkling-2-Mini-opencode-adapted (base de esta version) | no disponible | no disponible | BF16/4 bits segun publicacion | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (modelo original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits puede degradar la calidad frente al modelo base en BF16; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El autor advierte que las pruebas no establecen compatibilidad con el cliente OpenCode real, solo con la API compatible de OpenAI.
- No se incluyen pesos draft, por lo que no hay decodificacion especulativa.
- No se documentan sesgos, riesgos de alucinacion especificos ni cobertura idiomatica; deben asumirse los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y del adaptador de Harness Hub.
- El modelo esta atado al ecosistema MLX y Apple Silicon; no es portable directamente a CUDA sin reconversion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-2.5bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
