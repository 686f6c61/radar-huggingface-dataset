# onekhe/onekhe-2.0-ebolo

## Resumen

onekhe 2.0-ebolo es un modelo fundacional multimodal de aproximadamente 30.000 millones de parametros (denso) desarrollado por onekhe. Se presenta como un modelo de ingenieria de software autonomo y agente de codigo, con capacidad de percepcion sobre texto, imagenes de alta resolucion y video, y una ventana de contexto nativa de 1.048.576 tokens (1M).

El modelo esta disenado para navegacion multi-archivo de repositorios, arquitectura de sistemas a gran escala, seguridad de tipos estricta, flujos de ejecucion en terminal y depuracion de causa raiz. Incorpora una persona de ingenieria de sistemas integrada ("onekhe 2.0-ebolo") y razonamiento profundo configurable en niveles (`low`, `medium`, `high`, `xhigh`), con valor por defecto en alta precision analitica antes de generar codigo de produccion.

Su relevancia actual radica en combinar en un unico checkpoint denso de 30B una ventana de 1M tokens, soporte multimodal (texto, imagen y video) y tool calling agentico nativo multi-paso, distribuido bajo licencia Apache-2.0. Esta version constituye la base de la serie Ebolo 2.0 previa al entrenamiento especializado de `onekhe-2.0-ebolo-max`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `OnekheEboloForConditionalGeneration` (`model_type: onekhe_ebolo`), transformer denso multimodal |
| Parametros totales | 29.776.626.688 (~30B), en `bfloat16` |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible (el repo solo distribuye pesos en `bfloat16`) |
| Idiomas soportados | Ingles e indonesio (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (12 shards, ~59,6 GB en el repo) |

Otros datos de configuracion y generacion: sampling por defecto `temperature=1.0`, `top_p=0.95`, `top_k=64`. Modalidades de entrada: texto, imagen y video. Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`) para su carga en `transformers`.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso multimodal identificado como `OnekheEboloForConditionalGeneration`, con `model_type: onekhe_ebolo` y pipeline `image-text-to-text`. El checkpoint se distribuye en 12 shards safetensors en `bfloat16` con un tamano total de repositorio de 59,6 GB, coherente con ~29,8B de parametros densos. Integra un procesador multimodal (`AutoProcessor`) que acepta texto, imagen y video, y una plantilla de chat para conversaciones multi-turno.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, ni innovaciones tecnicas concretas mas alla del razonamiento configurable por niveles (`low`, `medium`, `high`, `xhigh`) y el soporte nativo de tool calling agentico multi-paso. La model card tampoco detalla el mecanismo de extension de contexto que permite alcanzar los 1.048.576 tokens (si es nativo o mediante RoPE escalado, atencion lineal u otra tecnica). Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y codigo en lenguajes de programacion mayoritarios.
- Razonamiento profundo configurable en cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`), con enfasis por defecto en precision analitica alta.
- Ingenieria de software autonoma: navegacion multi-archivo de repositorios, diseno de arquitecturas de gran escala, depuracion de causa raiz y flujos de trabajo con ejecucion en terminal.
- Tool calling y function calling nativos, con soporte de agentes y razonamiento multi-paso.
- Capacidades multimodales: comprension de imagenes de alta resolucion (capturas de interfaz, diagramas de arquitectura) y secuencias de video.
- Soporte bilingue de desarrolladores: ingles e indonesio, ademas de lenguajes de programacion.
- Conversacion multi-turno con contexto nativo de 1M tokens.
- Persona de ingenieria de sistemas integrada, orientada a seguridad de tipos estricta y calidad de codigo de produccion.

## Casos de uso

- Refactorizacion de monorepos extensos: gracias a la ventana de 1M tokens, el modelo puede cargar decenas de miles de lineas de codigo en un unico contexto y proponer cambios coherentes entre modulos sin perder referencias cruzadas.
- Mantenimiento y depuracion de causa raiz: el modelo analiza trazas de ejecucion largas, logs de terminal y el codigo fuente asociado en la misma sesion para localizar el origen real de un fallo, no solo el sintoma.
- Generacion de codigo integrada en CI/CD: su soporte de tool calling nativo permite conectarlo a herramientas de compilacion, linters y ejecutores de pruebas para validar candidatos antes de abrir un pull request.
- Revision de codigo asistida por agente: con razonamiento `high` o `xhigh`, el modelo puede inspeccionar un diff completo junto con el resto del repositorio y emitir comentarios tecnicos con contexto suficiente.
- Comprension de interfaces a partir de capturas: el modelo interpreta screenshots de UI y diagramas de arquitectura para generar o corregir componentes frontend o documentar sistemas existentes.
- Analisis de grabaciones de video: for tarefas como revision de demo o auditoria de comportamiento de aplicaciones, el modelo procesa secuencias de video junto con especificaciones tecnicas.
- Asistencia a desarrolladores en ingles e indonesio: equipos en esos idiomas pueden mantener conversaciones tecnicas y documentacion en su lengua nativa sin cambiar de modelo.
- Documentacion automatizada de arquitecturas: a partir de diagramas y codigo fuente, el modelo puede redactar especificaciones tecnicas y explicar garantias de ordenacion de memoria o concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 60 GB de pesos, lo que exige del orden de 70-80 GB de VRAM contando cache KV, activaciones y margen de ejecucion.
- Con contexto de 1M tokens, el consumo de cache KV crece de forma significativa; la VRAM real puede superar ampliamente el minimo de pesos y depende de la implementacion fortalezas de la atencion.
- GPU recomendadas: H100 80 GB o A100 80 GB para cargar el modelo completo en `bfloat16`; configuraciones multi-GPU (por ejemplo, 2x A100 40 GB con `device_map="auto"`) para repartir shards.
- No cabe en una GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion; el repositorio no publica versiones cuantizadas, por lo que el uso en consumer GPU no esta soportado de forma oficial.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, usando `torch_dtype=torch.bfloat16`, `device_map="auto"` y `trust_remote_code=True`.
- No se han publicado datos de latencia ni throughput.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible, dado el `custom_code` y el `model_type` no estandar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de informacion verificable del resto de modelos de la serie Ebolo para estableces una comparativa cuantitativa. Como referencia estructural frente a modelos densos de tamano y contexto comparables:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| onekhe 2.0-ebolo | ~29,8B denso | 1.048.576 tokens | Apache-2.0 | Safetensors | No disponible |
| Alternativas densas de ~30B con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El modelo solo declara soporte para ingles e indonesio; no se documenta cobertura de otros idiomas.
- Riesgo de alucinacion en generacion de codigo y razonamiento: no se publican tasas de error ni evaluaciones, por lo que debe validarse en produccion con pruebas y revisiones humanas.
- Limitacion de contexto: aunque se declara una ventana nativa de 1M tokens, no se documenta el mecanismo (escalado de RoPE, atencion lineal, etc.) ni si la precision se degrada en contextos extremadamente largos.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor en el entorno del usuario; es recomendable auditar el codigo antes de desplegarlo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserven los avisos de licencia y patentes asociadas.
- Para produccion: no hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en infraestructura sin GPUs de 80 GB; la ausencia de benchmarks publicados obliga a realizar evaluaciones propias.
- El modelo se presenta como base previa a `onekhe-2.0-ebolo-max`, por lo que su comportamiento puede diferir del de la version especializada.

## Enlaces

- Hugging Face: https://huggingface.co/onekhe/onekhe-2.0-ebolo
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
