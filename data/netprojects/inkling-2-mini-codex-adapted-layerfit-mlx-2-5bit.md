# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit es una cuantizacion de precision mixta publicada por el usuario netprojects sobre el modelo base harness-hub/Inkling-2-Mini-codex-adapted, a su vez una adaptacion tipo Codex del modelo Inkling-2-Mini. El resultado es un checkpoint multimodal de tipo image-text-to-text empaquetado en formato MLX (safetensors) y pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. El repositorio ocupa 10,9 GB y declara 26.388.641.280 parametros totales segun los tensores safetensors.

La particularidad tecnica del build es la mezcla de precisiones: los pesos del lenguaje se toman del build LayerFit de 2,5 bits adaptado a Codex, mientras que la torre de vision se sustituye por el layout LayerFit de 4 bits de NetProjects, reemplazando la cuantizacion de vision original de 2 bits. No se incluye adaptador separado ni drafter especulativo. La model card documenta pruebas puntuales con mlx-vlm 0.8.2 sobre un fixture sintetico y sobre un test local de tool calling, sin que ello constituya un benchmark amplio.

El interes del modelo es acotado pero concreto: ofrece un checkpoint multimodal de ~26 mil millones de parametros ejecutable en hardware Apple con un consumo de disco contenido (10,9 GB), lo que lo hace atractivo para prototipado local de asistentes con vision y uso de herramientas. La licencia Apache-2.0 facilita su uso comercial, aunque la ausencia de evaluaciones publicadas obliga a validar su calidad por cuenta propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + modelo de lenguaje); variante inkling2_loop segun tags |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 2,5 bits en pesos de lenguaje; 4 bits en torre de vision (precision mixta) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini ni de la adaptacion Codex. Los tags indican la variante inkling2_loop y la presencia de una torre de vision junto al modelo de lenguaje, coherente con el pipeline image-text-to-text. El checkpoint es el resultado de un proceso de cuantizacion LayerFit en dos fases: pesos de lenguaje a 2,5 bits desde el build adaptado a Codex y torre de vision a 4 bits desde el layout LayerFit estandar de NetProjects.

No se especifican en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona que la adaptacion Codex proviene de Harness Hub en la revision a82c463b5c7715d35baed9a9d58b155756c84ef5 y que los pesos se han fusionado (tag lora-merged), pero no se documenta el procedimiento de entrenamiento del adaptador. Tampoco se incluye drafter especulativo ni adaptador adicional en este repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante torre de vision a 4 bits.
- Tool calling / function calling: la model card reporta un test local superado de nombre de herramienta, argumentos y continuacion tras resultado de herramienta.
- Razonamiento orientado a codigo por herencia de la adaptacion Codex del modelo base.
- Integracion con servidor local mediante mlx_vlm.server.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado local de asistentes multimodales en Mac: el checkpoint se ejecuta con mlx-vlm 0.8.2 en Apple Silicon y permite levantar un servidor OpenAI-compatible en localhost para probar flujos de imagen y texto sin depender de la nube.
- Agentes con uso de herramientas en desarrollo: el soporte verificado de tool calling (nombre, argumentos y continuacion) permite construir agentes que consulten APIs o ejecuten funciones en un entorno controlado.
- Asistencia de codigo en local: la adaptacion Codex del modelo base lo orienta a tareas de generacion y edicion de codigo, util para autocompletado o revision en un portatil Apple sin GPU dedicada.
- Analisis de capturas e imagenes tecnicas: la torre de vision a 4 bits permite describir o extraer informacion de diagramas, capturas de pantalla o fixtures sinteticos en pipelines de documentacion.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de la precision mixta 2,5/4 bits frente a builds de 4 bits sobre el mismo modelo base.
- Entornos con restricciones de almacenamiento: con 10,9 GB de repo, encaja en equipos con disco limitado donde un checkpoint de 26B en BF16 no cabria.
- Investigacion sobre cuantizacion LayerFit: sirve como caso de estudio de como afecta reducir pesos de lenguaje a 2,5 bits manteniendo vision a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas cualitativas: identificacion correcta de un cuadrado rojo y un circulo azul en un fixture sintetico donde un build previo confundio el circulo con un ovalo, y superacion de un test local de tool calling. El autor indica explicitamente que no se trata de un benchmark amplio de vision ni de una certificacion de cliente Codex.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 10,9 GB, por lo que se necesita al menos ese espacio libre en memoria unificada mas overhead de ejecucion; en la practica, prever 14-16 GB para margen.
- Hardware objetivo: Apple Silicon con mlx-vlm 0.8.2 (probado por el autor). No se documenta soporte CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (por ejemplo, Mac con 16 GB o mas); no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: mlx_vlm.server (documentado en la model card); otras opciones como llama.cpp, vLLM, Ollama o TGI no estan indicadas y no son compatibles directamente con pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit | 26,4B | no disponible | MLX safetensors, 2,5/4 bits | Apache-2.0 | Build cuantizado para Apple Silicon |
| harness-hub/Inkling-2-Mini-codex-adapted | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Build LayerFit MLX 4-bit de NetProjects (referencia en la model card) | no disponible | no disponible | MLX safetensors, 4 bits | no disponible | Precision mayor en vision; usado como fuente de la torre visual |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados: la validacion del autor se limita a un fixture sintetico y un test de tool calling, insuficientes para certificar calidad general.
- La cuantizacion de pesos de lenguaje a 2,5 bits puede degradar el razonamiento, la fidelidad factual y la coherencia en comparacion con el modelo base sin cuantizar; no se documenta la magnitud de esa perdida.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado potencialmente por la baja precision de pesos.
- Idiomas soportados no declarados: no hay garantia de rendimiento en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no disponible, lo que impide planificar flujos con ventanas largas.
- Dependencia de mlx-vlm y Apple Silicon: no es portable a CUDA ni a otros runtimes sin conversion adicional.
- El autor advierte que el test de tool calling no constituye una certificacion de cliente Codex; integrarlo en produccion exige validacion propia.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y las condiciones del modelo base harness-hub/Inkling-2-Mini-codex-adapted, cuyo regimen de licencia no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Revision del adaptador Codex en Harness Hub: a82c463b5c7715d35baed9a9d58b155756c84ef5 (referenciada en la model card; no se proporciona URL directa)
