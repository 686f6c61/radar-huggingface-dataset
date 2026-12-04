# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit es una cuantizacion en 3 bits con asignacion de precision mixta (LayerFit) del modelo multimodal Inkling-2-Mini-codex-adapted, publicada por el usuario netprojects. El modelo original procede de harness-hub y esta adaptado para tareas de generacion de codigo en el estilo de Codex. Esta version emplea la libreria MLX de Apple, por lo que esta pensada para ejecutarse en hardware Apple Silicon (chips M-series) y no en GPU NVIDIA.

El modelo resuelve el problema de ejecutar un modelo de vision-lenguaje de 26.388.641.280 parametros en equipos con memoria unificada limitada, reduciendo el peso del repositorio a 14,1 GB mediante cuantizacion de 3 bits con precision mixta por capas. Al estar adaptado a Codex, esta orientado a tareas de generacion y edicion de codigo asistida, ademas de procesamiento de imagenes y texto combinados (pipeline image-text-to-text).

La relevancia actual radica en que permite desplegar localmente un modelo multimodal de gran tamano en un Mac, con soporte de tool calling estructurado, sin necesidad de adaptadores adicionales. La model card indica que los tensores de atencion adaptados fueron recuantizados y que la asignacion LayerFit es la estandar, lo que simplifica el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de libreria: inkling2_loop) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con precision mixta (LayerFit); el repositorio tambien aparece etiquetado como 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La etiqueta de libreria `inkling2_loop` sugiere una arquitectura propia de la familia Inkling 2, pero no se especifica si es un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura hibrida. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta imagenes y texto como entrada y genera texto.

El proceso de cuantizacion aplicado es LayerFit en 3 bits con asignacion de precision mixta por capas, recuantizando los tensores de atencion adaptados. La model card indica que no se necesita un adaptador separado, ya que la adaptacion esta integrada en los pesos cuantizados. No se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta el uso de decodificacion especulativa; de hecho, la model card recomienda arrancar sin ella porque el borrador (draft) incluido no fue validado para esta adaptacion.

## Capacidades

- Generacion de texto y codigo en el estilo de Codex, orientada a tareas de programacion asistida.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto como entrada.
- Tool calling estructurado: la model card confirma que se probo el nombre y los argumentos de una herramienta mediante API estructurada.
- Razonamiento de varios pasos con resultados de herramientas: se verifico una continuacion que utilizaba el resultado de la herramienta.
- Conversacion multi-turno (etiqueta conversational).
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar y completar codigo dentro de un flujo de trabajo en Apple Silicon, aprovechando la cuantizacion de 3 bits para caber en memoria unificada de equipos de gama alta.
- Integracion en pipelines de CI/CD con tool calling: al soportar llamadas a funciones estructuradas, puede invocarse desde agentes que ejecuten pruebas, consulten repositorios o lancen comandos controlados.
- Analisis de capturas de pantalla o diagramas tecnicos: gracias a su pipeline image-text-to-text, puede recibir una imagen de una interfaz o un esquema y generar explicaciones o codigo asociado.
- Prototipado de agentes de codigo con razonamiento multi-paso: la verificacion de una continuacion que usa el resultado de una herramienta lo hace adecuado para bucles de agente que encadenan llamadas.
- Despliegue de servidor local con MLX-VLM: mediante `mlx_vlm.server` se puede exponer el modelo como API en localhost para pruebas de integracion y demos.
- Evaluacion de cuantizaciones en investigacion: util para comparar el comportamiento de una cuantizacion LayerFit de 3 bits frente al modelo base en tareas de codigo y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 14,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas el overhead de inferencia; se recomienda un minimo practico de 16 GB y, preferiblemente, 24 GB o mas.
- GPU recomendadas: hardware Apple Silicon (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max) con memoria unificada suficiente. No es compatible de forma nativa con GPU NVIDIA, ya que usa MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior, segun el margen disponible para el contexto y el procesamiento de imagenes.
- Opciones de despliegue: MLX-VLM (probado con la version 0.8.2) mediante `mlx_vlm.server`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda iniciar sin decodificacion especulativa.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia, el modelo base sin cuantizar es harness-hub/Inkling-2-Mini-codex-adapted, del que esta version es una cuantizacion; no se han facilitado datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card indica que el modelo no fue probado en el cliente Codex, solo mediante MLX-VLM 0.8.2.
- Se recomienda arrancar sin decodificacion especulativa, ya que el borrador incluido no fue validado para esta adaptacion.
- La cuantizacion de 3 bits puede degradar la calidad respecto al modelo base; no se aportan metricas de la perdida de rendimiento.
- Existe una inconsistencia en las etiquetas del repositorio, que indican tanto 3 bits como 4 bits; debe verificarse la configuracion real antes de usarlo en produccion.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia es Apache 2.0, lo que permite uso comercial, pero deben revisarse los archivos `LICENSE` y `NOTICE` para la atribucion correspondiente.
- El modelo esta limitado al ecosistema Apple MLX; no es portable directamente a otras plataformas sin conversion.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un comportamiento correcto fuera del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Libreria MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- MLX (Apple): https://github.com/ml-explore/mlx
