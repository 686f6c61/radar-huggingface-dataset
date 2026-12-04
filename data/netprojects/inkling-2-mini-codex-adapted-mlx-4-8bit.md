# netprojects/Inkling-2-Mini-codex-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-codex-adapted-MLX-4-8bit es una cuantizacion mixta de 4 y 8 bits, empaquetada en formato MLX, del modelo multimodal harness-hub/Inkling-2-Mini-codex-adapted. La publica el usuario netprojects y esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX y el servidor MLX-VLM. El modelo procesa entradas de imagen y texto y genera texto, con un enfoque declarado hacia el uso tipo Codex (asistencia de codigo y llamadas a herramientas).

El modelo base es una adaptacion con LoRA de Inkling-2-Mini orientada a Codex. En esta version, el adaptador LoRA ya esta fusionado en las capas de atencion en BF16, de modo que no hace falta cargar un adaptador separado. El repositorio ocupa 20,2 GB y contiene 26.388.641.280 parametros segun los pesos en safetensors.

La relevancia de esta ficha es acotada: se trata de una cuantizacion de comunidad con cero descargas y cero likes en el momento de la consulta, sin model card detallada ni resultados de benchmarks publicados. Su interes practico esta en ofrecer una via de despliegue local en Mac para un modelo multimodal con soporte de tool calling, no en un rendimiento validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); tag de libreria `inkling2_loop` |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/8 bits (MLX); LoRA fusionado en atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo multimodal de tipo image-text-to-text con un tag de familia `inkling2_loop`, lo que sugiere un esquema de procesamiento iterativo o en bucle, aunque no se especifica su funcionamiento. El modelo base es harness-hub/Inkling-2-Mini-codex-adapted, del que no se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El proceso de esta version concreta consiste en una cuantizacion mixta de 4 y 8 bits para MLX, con el adaptador LoRA del modelo base fusionado en las capas de atencion en BF16. Segun la model card, no se valido la decodificacion especulativa con el draft incluido, por lo que se recomienda arrancar sin ella. No se documentan innovaciones tecnicas adicionales ni detalles del entrenamiento del modelo base.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto).
- Comprension de imagenes combinada con instrucciones en lenguaje natural, segun el pipeline image-text-to-text.
- Soporte de tool calling estructurado: la model card indica que se probaron el nombre de herramienta y los argumentos en una API estructurada.
- Razonamiento multi-paso con uso del resultado de una herramienta en un turno posterior, segun las pruebas del autor.
- Enfoque orientado a asistencia de codigo (adaptacion Codex del modelo base).
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistencia de codigo local en Mac: el modelo puede recibir capturas de pantalla de un editor o terminal junto con una peticion en texto y devolver sugerencias de codigo, aprovechando su naturaleza image-text-to-text y su adaptacion a Codex.
- Automatizacion con herramientas en escritorio: gracias al soporte de tool calling estructurado, puede encadenar una llamada a funcion, leer su resultado y continuar la conversacion, lo que permite construir agentes locales que consulten APIs o ejecuten comandos.
- Analisis de interfaces y documentos visuales: al aceptar imagenes, sirve para extraer informacion de capturas de UI, diagramas o documentos y responder preguntas sobre ellos en un flujo conversacional.
- Prototipado rapido en Apple Silicon: con MLX-VLM se puede levantar un servidor local en el puerto 8000 y conectar clientes propios sin depender de servicios en la nube, util para entornos con requisitos de privacidad.
- Evaluacion de modelos multimodales en local: investigadores pueden comparar el comportamiento de esta cuantizacion 4/8 bits frente al modelo base en tareas de vision y tool calling.
- Integracion en pipelines de desarrollo asistido: el modelo puede actuar como backend de un asistente que combine contexto visual (capturas de errores, diffs) y texto para proponer correcciones, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 20,2 GB, por lo que se necesita al menos esa cantidad de memoria libre para cargar los pesos; con overhead de ejecucion conviene disponer de 24 GB o mas.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 32 GB o superiores). No esta pensado para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; en Mac, los chips M-series con 32 GB o mas son el escenario realista.
- Despliegue: MLX y MLX-VLM (probado con MLX-VLM 0.8.2) mediante `mlx_vlm.server`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: desaconsejada por el autor con el draft incluido, al no haberse validado para esta adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de comunidad con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de su calidad.
- La model card es minima: no hay datos de contexto, idiomas, dataset de entrenamiento ni benchmarks.
- El autor indica que no se ha probado en el cliente Codex, solo con MLX-VLM 0.8.2 en un fixture de vision y tool calling.
- La decodificacion especulativa con el draft incluido no esta validada para esta adaptacion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero se debe revisar `LICENSE` y `NOTICE` del repositorio para la atribucion correcta.
- Al ser una cuantizacion mixta 4/8 bits, puede haber perdida de precision frente al modelo base en tareas sensibles.
- Dependencia del ecosistema MLX: no es portable directamente a otras pilas de inferencia sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-MLX-4-8bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
