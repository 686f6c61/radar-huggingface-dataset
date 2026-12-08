# netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2.5bit es una cuantizacion empaquetada para MLX del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab. NetProjects parte del adaptador Hermes publicado por Harness Hub, lo fusiona en 96 tensores de atencion verificados y recuantiza el resultado con el layout LayerFit de 2,5 bits para el lenguaje, manteniendo una torre de vision en 4 bits. El paquete resultante ocupa 10,9 GB en disco y esta pensado para ejecutarse en hardware Apple Silicon mediante MLX-VLM.

El modelo resuelve el problema de desplegar un modelo image-text-to-text de 26.388.641.280 parametros en equipos con memoria unificada limitada, reduciendo el peso de los pesos de lenguaje a 2,5 bits sin necesidad de un LoRA separado ni de un drafter especulativo. La ficha se centra en esta variante cuantizada concreta, no en el modelo base original.

Es relevante porque demuestra una ruta de empaquetado reproducible (fusión del adaptador, verificacion de tensores y recuantizacion) sobre un modelo multimodal grande, con licencia Apache-2.0 y soporte de tool calling validado en una prueba local de API. La informacion publica disponible es escasa: no hay benchmarks amplios ni lista de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; layout LayerFit para cuantizacion) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits en el lenguaje; 4 bits en la torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset ni fases de RLHF o DPO). Lo que si se documenta es el proceso de empaquetado de esta variante: el adaptador Hermes de Harness Hub se fusiona en 96 tensores de atencion verificados y despues esos tensores se recuantizan usando el layout LayerFit estandar de 2,5 bits. No se requiere un LoRA separado y no se incluye drafter especulativo.

La torre de vision se sustituye por los pesos de vision estandar de LayerFit en 4 bits, mientras que el layout de lenguaje es el LayerFit estandar de 2,5 bits. El autor indica que el paquete exacto identifico un cuadrado rojo y un circulo azul en una prueba sintetica, y que supero una prueba local de API para nombre de herramienta, argumentos y una continuacion que usaba el resultado de la herramienta. No se trata de una prueba de cliente Hermes Agent ni de un benchmark amplio de calidad.

## Capacidades

- Generacion de texto conversacional en un pipeline image-text-to-text.
- Procesamiento de imagenes junto con texto (entrada multimodal), con torre de vision en 4 bits.
- Tool calling / function calling: validado en una prueba local de API para nombre de herramienta, argumentos y uso del resultado en un turno posterior.
- Razonamiento multi-turno con uso de resultados de herramientas (segun la prueba descrita por el autor).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el servidor MLX-VLM en un Apple Silicon y enviar imagenes junto con preguntas de texto, aprovechando los 10,9 GB de pesos para caber en memoria unificada de equipos de gama alta.
- Automatizacion de herramientas en escritorio: usar el soporte de tool calling validado para encadenar llamadas a funciones locales (lectura de ficheros, consultas a APIs) en un flujo de agente de un solo equipo.
- Prototipado de agentes con vision: construir pipelines que reciban capturas de pantalla o imagenes y devuelvan acciones estructuradas, usando la prueba de API como punto de partida para integraciones propias.
- Evaluacion de cuantizacion extrema: comparar esta variante de 2,5 bits con el modelo base o con otras cuantizaciones para medir la perdida de calidad en tareas concretas antes de adoptarla en produccion.
- Servicio de inferencia local para desarrollo: levantar `mlx_vlm.server` en `127.0.0.1:8000` como backend compatible con clientes que hablen el protocolo de API, sin depender de la nube.
- Investigacion sobre fusion de adaptadores: reutilizar el procedimiento documentado (fusion en 96 tensores verificados y recuantizacion LayerFit) como referencia para empaquetar otros adaptadores sobre modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas cualitativas: identificacion de un cuadrado rojo y un circulo azul en una prueba sintetica, y una prueba local de API de tool calling (nombre, argumentos y uso del resultado). No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 10,9 GB en disco; la inferencia requiere memoria unificada suficiente para pesos mas estados de activacion y cache, no cuantificada en la informacion disponible.
- Hardware objetivo: Apple Silicon con MLX; no se documentan GPU NVIDIA ni CUDA para esta variante.
- Cabe en consumer GPU: no aplica segun la informacion; el formato es MLX y la libreria declarada es `mlx`.
- Despliegue: MLX-VLM 0.8.2 mediante `mlx_vlm.server --model netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2.5bit --host 127.0.0.1 --port 8000`.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este paquete segun la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2.5bit (esta ficha) | 26.388.641.280 | no disponible | 2,5 bits lenguaje / 4 bits vision | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Inkling-2-Mini-hermes-adapted (base) | no disponible | no disponible | sin cuantizar (adaptador Hermes) | no disponible | Hugging Face |
| netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit | no disponible | no disponible | 2,5 bits LayerFit estandar | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion reportada es acotada: una prueba sintetica de vision y una prueba local de API de tool calling; no equivale a un benchmark de calidad ni a una prueba de cliente Hermes Agent.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del usado en las pruebas.
- La cuantizacion a 2,5 bits puede degradar la calidad frente al modelo sin cuantizar; no se documenta la magnitud de esa perdida.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo con garantias.
- El paquete esta atado a MLX y a MLX-VLM 0.8.2; no se documentan rutas de despliegue en CUDA, vLLM, llama.cpp u Ollama.
- No incluye drafter especulativo, por lo que no se beneficia de decodificacion especulativa en esta configuracion.
- Licencia Apache-2.0 para este empaquetado; deben revisarse `LICENSE` y `NOTICE` del repositorio, y las condiciones del modelo base y del adaptador de origen antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2.5bit
- Modelo base (adaptador Hermes): https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted/tree/df327d81a82f124e6f8abf2ae303c04922ee5130
- Layout LayerFit estandar de referencia: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit/tree/d481a9da4eb43e9254e87bdfce949404528f1525
- Guia de ejecucion de Inkling 2 Mini: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md#pick-a-build
