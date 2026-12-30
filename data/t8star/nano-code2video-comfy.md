# t8star/Nano-Code2video-Comfy

## Resumen

Nano-Code2video-Comfy es una redistribucion cuantizada del modelo Qwen3-1.7B (Qwen team) en formato GGUF Q8_0, publicada por el usuario t8star como pieza opcional del ecosistema Nano-Code2video, un flujo de trabajo de direccion cinematografica asistida para ComfyUI y Blender. El modelo recibe instrucciones de texto y propone sugerencias de movimiento de camara, iluminacion y ritmo narrativo; el renderizado lo realiza Blender, no el modelo.

Se trata de un transformer denso de 1.720.574.976 parametros (1.7B) derivado de Qwen3-1.7B, con soporte de chino e ingles y licencia Apache 2.0. El autor indica que los pesos son un espejo sin modificar del GGUF Q8_0 oficial de Qwen, con el mismo SHA-256, por lo que no hay fine-tuning sobre el modelo base. Su relevancia actual es practica: permite ejecutar un asistente de direccion de escena de forma local y offline dentro de ComfyUI, sin depender de APIs externas.

El repositorio pesa 1.8 GB y el archivo GGUF concreto 1,834,426,016 bytes, lo que lo hace desplegable en GPU de consumo y tambien en CPU mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), no disponible el detalle de capas y dimensiones en la informacion suministrada |
| Parametros totales | 1.720.574.976 (1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion suministrada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado en el repo) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); archivo `Qwen3-1.7B-Q8_0.gguf` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q8_0 del Qwen3-1.7B original, empaquetada en GGUF para su uso con llama.cpp. La model card declara explicitamente que se trata de un espejo sin modificar de los pesos oficiales de Qwen, con SHA-256 `061b54daade076b5d3362dac252678d17da8c68f07560be70818cace6590cb1a`, publicado bajo Apache 2.0. Por tanto, la arquitectura y el entrenamiento corresponden integramente a Qwen3-1.7B: transformer denso con soporte nativo de razonamiento y de etiquetas think, aunque la informacion suministrada no detalla numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

No se documenta en la informacion disponible ninguna innovacion tecnica adicional por parte del redistribuidor: no hay fine-tuning, destilacion ni adaptacion especifica al dominio de direccion cinematografica. El valor anadido de esta publicacion es la integracion operativa con el nodo de ComfyUI (paquete 1.3.1 o superior) y con la aplicacion Studio, que esperan un archivo GGUF en `ComfyUI/models/nano-code2video/` o en la ruta heredada `ComfyUI/models/nanolize/`, con `llama-completion` de llama.cpp, version verificada b13721.

## Capacidades

- Generacion de texto conversacional en chino e ingles (pipeline `text-generation`, tag `conversational`).
- Sugerencia de decisiones de direccion para escenas generadas por codigo: movimiento de camara, iluminacion y ritmo, segun la model card del ecosistema Nano-Code2video.
- Integracion como proveedor local en el nodo «编导提议» (propuestas de direccion) de ComfyUI, seleccionable con la opcion `gguf`, mediante el nodo «Director».
- Integracion en Nano-Code2video Studio mediante «Ajustes > Modelos y activos > seleccionar archivo GGUF» y la ruta «Direccion inteligente > GGUF local».
- Compatibilidad con endpoints estilo OpenAI por el tag `endpoints_compatible` y con el runtime `llama.cpp`.
- Soporte de razonamiento con etiquetas think, heredado del modelo base Qwen3-1.7B (no verificado en la informacion suministrada para esta cuantizacion).
- Tool calling y function calling: no disponible en la informacion suministrada.
- Capacidades de agentes multi-paso y modo vision o audio: no disponibles en la informacion suministrada.

## Casos de uso

- Planificacion de planos en ComfyUI: cargar el GGUF en el nodo Director con la opcion `gguf` y obtener propuestas de encuadre, tipo de plano y movimiento de camara que alimenten un grafo que luego renderiza Blender. Adecuado porque el modelo esta pensado para ejecutarse offline dentro del propio flujo, sin salida a red.
- Flujo de trabajo 09 de ejemplo (Local GGUF Director): llamar a Blender desde el grafo para producir hojas de storyboard a partir de las propuestas del modelo; sirve como plantilla reproducible para equipos que quieran validar el pipeline completo antes de adaptarlo.
- Edicion asistida en Nano-Code2video Studio: seleccionar el GGUF en Ajustes y usar la ruta de direccion local para iterar sobre luz y ritmo en proyectos de edicion manual, sin descargar modelos adicionales.
- Prototipado por lotes de variantes de escena: con 1.7B parametros y Q8_0 (1.83 GB), el modelo puede ejecutarse en paralelo o en bucle sobre decenas de prompts de escena en una sola GPU de consumo, lo que permite comparar alternativas de iluminacion y pacing.
- Entornos sin conexion o con requisitos de confidencialidad: al ser un GGUF ejecutable con `llama-completion`, las descripciones de guion y las decisiones de direccion no salen de la maquina; es el modo natural cuando el material del proyecto no puede subirse a servicios en la nube.
- Comprobacion de instalaciones de ComfyUI con node pack 1.3.1 o superior: el modelo sirve como prueba minima de extremo a extremo (archivo en `models/nano-code2video/`, arranque, seleccion de `gguf`) para diagnosticar rutas y versiones antes de invertir tiempo en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y al ser un espejo sin modificar de Qwen3-1.7B, cualquier comparacion de calidad deberia apoyarse en la documentacion oficial de Qwen3, que no se aporta en la informacion suministrada. Tampoco se publican mediciones de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no publicada en la informacion suministrada. Con pesos Q8_0 de 1,834,426,016 bytes (1.83 GB) mas la cache KV, cabe holgadamente en GPUs de 4 a 6 GB de VRAM; esa estimacion es inferida del tamano del archivo, no un dato del autor.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o mas; el modelo es un caso tipico de 1.7B cuantizado y no requiere aceleradores de datacenter.
- Despliegue: llama.cpp (`llama-completion`, version verificada b13721), ComfyUI con el node pack 1.3.1 o superior, y Nano-Code2video Studio mediante la seleccion de fichero GGUF. vLLM, Ollama y TGI no estan mencionados en la informacion suministrada.
- CPU: viable por el tamano del modelo, aunque no hay datos de latencia en la informacion disponible.
- Latencia y throughput: no disponibles.
- Version de llama.cpp verificada: release b13721.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nano-Code2video-Comfy (este) | 1.7B | no disponible | Apache 2.0 | GGUF Q8_0 | Espejo de Qwen3-1.7B integrado en el ecosistema Nano-Code2video; 108 descargas y 0 likes al consultar |
| Qwen3-1.7B (modelo base) | 1.7B | no disponible | Apache 2.0 | safetensors y GGUF oficial | Mismos pesos; el repositorio oficial de Qwen ofrece mas formatos y CHAT template propio |
| Qwen3-1.7B-GGUF | 1.7B | no disponible | Apache 2.0 | GGUF Q8_0 y otras cuantizaciones | Origen del archivo; la cuantizacion de este repo se copia de aqui |
| Modelos comparables de ~1.7B | no disponible | no disponible | no disponible | no disponible | No se aportan alternativas en la informacion suministrada |

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no existe adaptacion al dominio de direccion cinematografica, por lo que las propuestas de camara y luces dependen solo del conocimiento general del modelo base y de las instrucciones del usuario.
- Riesgo de alucinacion: el modelo puede inventar parametros de camara, focales o esquemas de luz plausibles pero incorrectos; deben revisarse antes de pasarlos a Blender.
- Idiomas: la model card declara soporte de chino e ingles. El rendimiento en castellano no esta documentado.
- Sesgos: no hay informacion disponible sobre sesgos especificos del modelo base en la informacion suministrada.
- Unica cuantizacion publicada: Q8_0, de 1.83 GB. No hay versiones Q4_K_M ni otras que reduzcan huella de memoria o latencia.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de licencia; al derivar de Qwen3-1.7B conviene conservar tambien los avisos del proyecto Qwen.
- Enlaces con parametros de referido: la model card incluye enlaces a API y aplicaciones con codigos de afiliacion (por ejemplo, `aff=` y `inviteCode=`), una practica que conviene tener en cuenta al redistribuir la documentacion.
- Dependencias de version: el autor solo verifico llama.cpp b13721 y el node pack 1.3.1; versiones distintas no estan validadas.
- Trazabilidad: el autor indica un cambio de nombre del repositorio sin cambios en pesos, nombres de archivo ni checksums; utilice siempre el SHA-256 publicado para validar el fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t8star/Nano-Code2video-Comfy
- GGUF Q8_0 (descarga): https://huggingface.co/t8star/Nano-Code2video-Comfy/resolve/main/Qwen3-1.7B-Q8_0.gguf?download=true
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF oficial de origen: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF/blob/90862c4b9d2787eaed51d12237eafdfe7c5f6077/Qwen3-1.7B-Q8_0.gguf
- Llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- Version verificada b13721: https://github.com/ggml-org/llama.cpp/releases/tag/b13721
- Repositorio Comfyui-Nano-Code2video-T8: https://github.com/T8mars/Comfyui-Nano-Code2video-T8
- Guia en ingles: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/blob/main/README.en.md
- Ultima release de Nano-Code2video Studio: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/releases/latest
- Workflows de ejemplo: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/tree/main/example_workflows
- Workflow 09 (Local GGUF Director): https://github.com/T8mars/Comfyui-Nano-Code2video-T8/blob/main/example_workflows/09_Local_GGUF_Director.json
- Rutas de herramientas: https://github.com/T8mars/Comfyui-Nano-Code2video-T8/blob/main/docs/Paths.md
- Perfil de Hugging Face del autor: https://huggingface.co/t8star
- Licencia Apache 2.0 en el repo: https://huggingface.co/t8star/Nano-Code2video-Comfy/blob/main/LICENSE</summary>
