# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit

## Resumen

Inkling 2 Mini Codex-adapted LayerFit MLX 3bit es una cuantizacion mixta de precision reducida del modelo harness-hub/Inkling-2-Mini-codex-adapted, publicada por el usuario netprojects. Se distribuye en formato MLX (safetensors) para su ejecucion en Apple Silicon mediante la libreria mlx-vlm, e incorpora un adaptador LoRA ya fusionado en los pesos, de modo que no requiere cargar adaptadores adicionales. El modelo base es una adaptacion orientada a tareas de tipo Codex (generacion de codigo y uso de herramientas) del modelo multimodal Inkling 2 Mini.

El repositorio contiene 26.388.641.280 parametros en safetensors (unos 26,4 mil millones), con un tamano total de 14,1 GB, lo que refleja una cuantizacion agresiva con asignacion LayerFit de precision mixta (etiquetado como 3bit en el nombre, con algunos tensores a 4 bits segun los tags). El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto dentro de una conversacion.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~26B en hardware Apple con un consumo de memoria contenido, a costa de una validacion limitada: el autor solo ha probado la cuantizacion con MLX-VLM 0.8.2 en escenarios concretos (fixture de vision, llamada a herramienta con API estructurada y seguimiento usando el resultado) y advierte de que no se ha probado en el cliente Codex ni con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text, familia Inkling 2; detalles de capas no publicados en la informacion disponible) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit de precision mixta (etiquetado 3bit; tags indican 4-bit en parte de los tensores); atencion readaptada y recuantizada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el pipeline image-text-to-text y la libreria mlx-vlm se deduce un transformer multimodal con codificador de vision y decodificador de lenguaje, pero no se especifican numero de capas, dimension oculta, mecanismo de atencion ni tipo de positional encoding. Tampoco se detalla el proceso de entrenamiento del modelo base (volumen de tokens, composicion del dataset, uso de RLHF o DPO).

Lo que si documenta el autor es el proceso de cuantizacion: se aplica la asignacion LayerFit estandar (stock) sobre el modelo base, y los tensores de atencion del adaptador se recuantizan para integrarse en los pesos principales. El resultado es un unico artefacto con el LoRA fusionado, sin necesidad de cargar adaptadores por separado. El autor indica que la decodificacion especulativa no debe activarse al inicio, ya que el draft incluido no fue validado para esta adaptacion.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Entrada multimodal imagen-texto: procesamiento de imagenes junto con instrucciones textuales.
- Generacion de codigo y tareas de tipo Codex, segun la adaptacion del modelo base.
- Uso de herramientas (tool calling) con nombre y argumentos estructurados: el autor valido una llamada a herramienta mediante API estructurada.
- Razonamiento de varios pasos con resultados de herramientas: se probo un turno de seguimiento que utilizaba el resultado de la herramienta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo puede integrarse en un servidor mlx-vlm y usarse como backend de autocompletado o generacion de funciones en un IDE, aprovechando el formato MLX para ejecucion nativa en macOS.
- Automatizacion con tool calling: al soportar llamadas a funciones con argumentos estructurados, puede conectarse a APIs internas para consultar datos, lanzar tareas o encadenar acciones en flujos de agentes.
- Analisis de capturas de pantalla o diagramas: con entrada image-text-to-text, puede describir interfaces, extraer texto de imagenes o interpretar diagramas tecnicos en un pipeline de documentacion.
- Prototipado de agentes multi-paso: el escenario validado por el autor (llamada a herramienta y uso del resultado en un turno posterior) sirve como base para agentes que consultan herramientas y razonan sobre la respuesta.
- Entornos de desarrollo sin GPU dedicada: al caber en memoria unificada de equipos Apple, permite desplegar un modelo de ~26B para pruebas de integracion sin infraestructura CUDA.
- Evaluacion y experimentacion con cuantizacion LayerFit: util para investigadores que quieran comparar la calidad de esta asignacion de precision mixta frente a otras cuantizaciones del mismo modelo base.
- Generacion de codigo en pipelines de integracion: puede exponerse via mlx_vlm.server en un puerto local y consumirse desde scripts de CI para tareas de revision o generacion de parches, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 14,1 GB, por lo que la inferencia requiere al menos esa cantidad de memoria unificada mas el overhead de MLX y del servidor; se recomienda un minimo de 16 GB y, para margen comodo con contexto largo, 24-32 GB.
- Hardware objetivo: equipos Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No esta pensado para GPU NVIDIA con este formato.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada, aunque el rendimiento dependera del ancho de banda de memoria del chip.
- Despliegue: mlx-vlm (version probada 0.8.2) mediante el comando `mlx_vlm.server --model netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit --host 127.0.0.1 --port 8000`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este artefacto.
- Latencia y throughput: no disponibles. El autor recomienda arrancar sin decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit (este) | ~26,4B | no disponible | safetensors MLX 3bit mixto | Apache 2.0 | Cuantizacion para Apple Silicon, LoRA fusionado |
| harness-hub/Inkling-2-Mini-codex-adapted (base) | no disponible | no disponible | safetensors | Apache 2.0 (segun este repo) | Modelo base sin cuantizar; requiere adaptador y mayor memoria |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | No se dispone de datos de otras variantes en la informacion |

No se dispone de informacion sobre modelos alternativos de la misma categoria con la que comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Validacion limitada: el autor solo probo la cuantizacion con MLX-VLM 0.8.2 en tres escenarios (fixture de vision, tool calling estructurado y seguimiento con resultado de herramienta); no se ha probado en el cliente Codex.
- Decodificacion especulativa no validada: el draft incluido no fue verificado para esta adaptacion, por lo que debe desactivarse inicialmente.
- Perdida de calidad por cuantizacion: la asignacion LayerFit a 3 bits con recuantizacion de tensores de atencion puede degradar la precision en tareas de codigo o razonamiento, sin benchmarks publicados que lo cuantifiquen.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo ni tasas de alucinacion; al ser una adaptacion sin datos de entrenamiento publicos, el riesgo es desconocido.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Contexto: se desconoce la longitud maxima de contexto del modelo base, lo que limita la planificacion de cargas con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero debe revisarse el archivo NOTICE del repositorio para las atribuciones del modelo base y de terceros.
- Repositorio de autor no oficial: publicado por el usuario netprojects, no por el equipo original de Inkling, con 61 descargas y 0 likes en el momento de la consulta; conviene fijar la revision concreta antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
