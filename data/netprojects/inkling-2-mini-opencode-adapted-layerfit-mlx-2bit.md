# netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-2bit

## Resumen

Inkling 2 Mini OpenCode-adapted LayerFit MLX 2-bit es una cuantizacion de precision mixta para Apple Silicon del adaptador OpenCode de Harness Hub, construida sobre el modelo base thinkingmachines/Inkling-2-Mini. El autor de esta publicacion es el usuario netprojects, que ha reempaquetado los pesos en el formato LayerFit de MLX para su ejecucion en hardware de Apple. El modelo cuenta con 26.070.385.152 parametros totales y un repositorio de 9,4 GB, lo que refleja una compresion agresiva respecto a los pesos en BF16.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue muy especifico: una build de 2 bits orientada a inferencia local en Mac, con soporte exclusivamente de texto (sin tensores de vision) y un adaptador afinado para el flujo de trabajo de OpenCode. La model card documenta una ruta de servidor offline probada con mlx-vlm 0.8.2 y una prueba de API compatible con OpenAI de dos turnos que cubre nombre de funcion, argumentos y continuacion con resultado de herramienta.

No obstante, la informacion publicada es muy limitada: no hay datos de entrenamiento, benchmarks ni idiomas declarados, y el propio autor advierte que la prueba realizada no constituye un benchmark ni garantiza compatibilidad con el cliente OpenCode. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base de Inkling-2-Mini; detalles no disponibles), empaquetado MLX con esquema LayerFit de precision mixta |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (build principal), con proyecciones de atencion en precision mixta; el autor menciona requisito de 4-bit en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (thinkingmachines/Inkling-2-Mini), por lo que no se dispone de informacion sobre tipo de atencion, capas, cabezas ni si emplea mezcla de expertos. Lo que si se documenta es el proceso de cuantizacion: las 96 proyecciones de atencion que estaban fusionadas en BF16 fueron recuantizadas al layout estandar de LayerFit, generando una build de precision mixta para Apple Silicon. El adaptador subyacente es el OpenCode de Harness Hub, fijado en el commit 4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base o en el adaptador. Tampoco se incluyen pesos draft, lo que descarta la decodificacion especulativa en esta build. El unico detalle tecnico adicional es la ausencia total de tensores de vision: es una build estrictamente de texto.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Soporte de function calling y tool calling: la prueba documentada cubre nombre de funcion, argumentos y continuacion con resultado de herramienta en una API compatible con OpenAI.
- Integracion con flujos de agentes tipo OpenCode a traves del adaptador Harness, aunque el autor no garantiza compatibilidad con el cliente OpenCode real.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Vision: no soportada; el autor indica explicitamente que no hay entrada de imagen ni tensores de vision.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el adaptador OpenCode y el soporte de tool calling permiten usar el modelo como agente de edicion de codigo en un servidor MLX local, sin depender de la nube.
- Automatizacion de agentes con herramientas: la prueba de dos turnos con nombre de funcion, argumentos y continuacion con resultado indica que puede encadenar llamadas a herramientas en pipelines de agentes.
- Prototipado de APIs compatibles con OpenAI: el script serve_text.py expone un endpoint local en 127.0.0.1:8000 que imita la API de OpenAI, util para probar clientes existentes contra un modelo local.
- Desarrollo offline y entornos air-gapped: al ejecutarse con mlx-vlm sobre un snapshot descargado, funciona sin conexion, adecuado para entornos con restricciones de red.
- Experimentacion con cuantizacion extrema: la build de 2 bits con proyecciones de atencion en precision mixta sirve para estudiar el impacto de la compresion agresiva en calidad y latencia sobre Apple Silicon.
- Evaluacion de adaptadores Harness: permite comparar el comportamiento del adaptador OpenCode frente al modelo base en tareas de codigo y uso de herramientas.
- Inferencia de bajo consumo en portatiles Apple: el tamano de 9,4 GB del repo facilita cargar el modelo en equipos con memoria unificada moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor senala explicitamente que la prueba de dos turnos realizada no es un benchmark y no establece compatibilidad con el cliente OpenCode.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 9,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar el snapshot; el consumo real en inferencia no esta documentado.
- Hardware objetivo: Apple Silicon con MLX (la build esta disenada para memoria unificada de Apple); no se indica compatibilidad con GPU NVIDIA.
- GPU consumer: cabe en equipos Apple con 16 GB o mas de memoria unificada, segun el tamano del repo; no se confirma el minimo exacto.
- Despliegue: servidor offline mediante serve_text.py con mlx-vlm 0.8.2; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini OpenCode-adapted LayerFit MLX 2-bit | 26,07 B | no disponible | Apache 2.0 | safetensors MLX | Build de 2 bits para Apple Silicon, solo texto |
| harness-hub/Inkling-2-Mini-opencode-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador base del que deriva esta build |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas como para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo texto: no admite entrada de imagenes ni dispone de tensores de vision.
- Cuantizacion de 2 bits: la compresion extrema puede degradar la calidad de generacion y el seguimiento de instrucciones respecto a los pesos BF16; no se han publicado evaluaciones que lo cuantifiquen.
- Sin pesos draft: no hay decodificacion especulativa en esta build.
- Compatibilidad no garantizada: el autor advierte que la prueba de API no establece compatibilidad con el cliente OpenCode.
- Idiomas no declarados: no se puede confirmar el soporte multilingue ni el rendimiento por idioma.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo afinado para codigo, cabe esperar los riesgos habituales de generacion de APIs o funciones inexistentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador de origen, cuyas licencias no se detallan en esta ficha.
- Artefacto de nicho: sin descargas ni validacion comunitaria (0 descargas, 1 like), por lo que la fiabilidad en produccion no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de origen: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
