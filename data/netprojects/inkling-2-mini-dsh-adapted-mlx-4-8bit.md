# netprojects/Inkling-2-Mini-dsh-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-dsh-adapted-MLX-4-8bit es una cuantizacion en formato MLX del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab y adaptado por Harness Hub mediante un harness de DeepSeek. Esta version concreta, publicada por el usuario netprojects, empaqueta los pesos en precision mixta 4/8 bits para su ejecucion nativa en Apple Silicon a traves de la libreria MLX, con un total de 26.388.641.280 parametros y un repositorio de 20,2 GB.

El modelo resuelve el problema de desplegar un modelo de vision-lenguaje de gran tamano en hardware de Apple sin necesidad de servidores CUDA, manteniendo la disposicion de precision mixta original del autor. La adaptacion de Harness Hub integra los tensores de atencion adaptados directamente en los pesos, de modo que no se requiere cargar un adaptador separado por encima del modelo base.

Es relevante ahora porque demuestra un flujo de publicacion reproducible para cuantizaciones MLX verificadas byte a byte en los tensores no modificados, e incluye pruebas de humo locales de imagen y de continuacion de herramientas en dos turnos via API. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; se desconoce si es transformer denso o hibrido) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4/8 bits en precision mixta (layout fijado por el autor, sin variantes adicionales publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling 2 Mini en la documentacion proporcionada: se desconoce si emplea un transformer denso, una mezcla de expertos o un diseno hibrido, asi como el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Lo unico confirmado es su naturaleza multimodal image-text-to-text y su pipeline conversacional.

La innovacion tecnica documentada en esta publicacion es de empaquetado, no de entrenamiento. Se ha conservado el layout de precision mixta fijado por el autor original, se han fusionado los 96 tensores de atencion adaptados del harness de DeepSeek y se han verificado byte a byte los tensores empaquetados no modificados. El paquete resultante supero pruebas de humo locales con imagenes y de continuacion de herramientas en dos turnos via API. El cliente DeepSeek Harness y la decodificacion especulativa no fueron probados.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en formato image-text-to-text.
- Soporte de tool calling y continuacion de herramientas en dos turnos, segun las pruebas de humo del autor.
- Integracion con el harness de DeepSeek mediante los tensores de atencion adaptados ya fusionados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible.
- Vision y audio: vision confirmada por el pipeline; audio no disponible.

## Casos de uso

- Asistente conversacional con imagenes en local: el modelo puede procesar capturas, diagramas o fotografias junto a texto y responder en un Mac con Apple Silicon, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Automatizacion de soporte tecnico con capturas de pantalla: gracias al pipeline image-text-to-text, el modelo puede interpretar errores mostrados en imagenes y generar respuestas de diagnostico en conversaciones multi-turno.
- Agente con llamadas a herramientas en escritorio: la prueba de continuacion de herramientas en dos turnos sugiere su uso en flujos donde el modelo invoca funciones y consume sus resultados, integrable en asistentes locales.
- Prototipado de aplicaciones de vision-lenguaje en macOS: el servidor `mlx_vlm.server` permite exponer el modelo por HTTP en 127.0.0.1 y conectarlo a interfaces propias durante el desarrollo.
- Procesamiento por lotes de documentos escaneados con contexto textual: el modelo puede combinar OCR implicito con razonamiento sobre el contenido, adecuado para tareas de extraccion y resumen en local.
- Evaluacion e investigacion de cuantizaciones MLX: al conservar el layout de precision mixta y verificar los tensores intactos, sirve como referencia para estudiar el impacto de la cuantizacion 4/8 bits en tareas multimodales.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware local, los datos de imagen y texto no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 20,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos; con overhead de inferencia conviene disponer de 24 GB o mas.
- Hardware objetivo: Apple Silicon con MLX (familias M1, M2, M3 y M4). No esta pensado para GPUs NVIDIA ni para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no aplica a RTX 4090 ni A100 por la dependencia de MLX.
- Opciones de despliegue: `mlx_vlm.server` (comando documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan soportados por tratarse de pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-dsh-adapted-MLX-4-8bit | 26,39 mil millones | no disponible | MLX safetensors 4/8 bits | Apache 2.0 | Hugging Face, 0 descargas |
| harness-hub/Inkling-2-Mini-dsh-adapted (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de tamano o tarea similares en la documentacion proporcionada.

## Limitaciones y advertencias

- El cliente DeepSeek Harness y la decodificacion especulativa no fueron probados por el autor, por lo que su funcionamiento en esos modos no esta verificado.
- Solo se han realizado pruebas de humo locales de imagen y de continuacion de herramientas en dos turnos; no hay evaluacion sistematica de calidad.
- Los idiomas soportados no estan documentados, lo que impide garantizar un rendimiento multilingue homogeneo.
- La longitud de contexto no esta especificada, lo que limita la planificacion de cargas con documentos largos.
- Al ser una cuantizacion 4/8 bits, es esperable una degradacion de calidad frente al modelo original en precision completa, aunque no se han publicado mediciones.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado tasas de error.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE y la guia del modelo base por si existen condiciones adicionales.
- Dependencia exclusiva de MLX limita el despliegue a hardware Apple; no es portable a CUDA sin reconversion.
- El modelo tiene 0 descargas y 0 likes, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-MLX-4-8bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Guia de ejecucion de Inkling: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md
