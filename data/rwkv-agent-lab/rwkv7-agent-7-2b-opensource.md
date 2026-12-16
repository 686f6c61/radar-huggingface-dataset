# RWKV-Agent-Lab/RWKV7-Agent-7.2B-OpenSource

## Resumen

RWKV7-Agent-7.2B-OpenSource es un repositorio unificado de la familia de modelos agente RWKV-7 de 7.200 millones de parametros desarrollada por RWKV-Agent-Lab. Incluye un checkpoint fundacional de proposito general para uso de herramientas y razonamiento multi-turno, junto con dos derivados especializados: Pi, un agente de programacion, y DSH, un agente de busqueda profunda. Todos los pesos `.pth` son checkpoints BF16 fusionados de forma autonoma, sin adaptadores LoRA o NoRA externos.

El modelo emplea la arquitectura RWKV-7, una atencion lineal recurrente que evita el coste cuadratico de la atencion clasica y permite un estado de contexto constante en memoria. Esta orientacion lo hace especialmente adecuado para despliegues locales en GPU de consumo, con una variante cuantizada W8A16 de 7,16 GiB pensada para tarjetas de 12 a 16 GB. El lanzamiento es relevante porque ofrece un agente completo, con protocolos de edicion de codigo y busqueda, bajo licencia Apache-2.0 y con scripts de despliegue de un solo comando para Linux, WSL2 y Windows.

La familia se distribuye con soporte para chino e ingles, y el repositorio incluye binarios precompilados de `rwkv_lightning_cuda` v1.8.15 para CUDA 12.9 y 13.2, lo que reduce la friccion de puesta en marcha frente a otros modelos agente de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (atencion lineal recurrente, `linear-attention`) |
| Parametros totales | 7.200 millones (7.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoints `.pth`), W8A16 (`.rwkvq`, 7,16 GiB) |
| Idiomas soportados | chino (`zh`), ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (BF16 fusionado), `.rwkvq` (W8A16 nativo de `rwkv_lightning_cuda`) |

## Arquitectura y entrenamiento

RWKV-7 es una arquitectura de atencion lineal recurrente que sustituye la atencion por producto escalar cuadratica por una formulacion recurrente con estado fijo. Esto implica que el coste de inferencia y la memoria de estado no crecen con la longitud de la secuencia, lo que resulta ventajoso para conversaciones largas y bucles de agente con muchas llamadas a herramientas. La libreria de inferencia asociada es `rwkv_lightning_cuda`, con soporte nativo para los pesos cuantizados `.rwkvq`.

El entrenamiento se organiza en dos niveles. El checkpoint fundacional `RWKV7-Agent-7.2B-v0.1` cubre uso de herramientas y razonamiento multi-turno. Sobre el se construyen dos ramas: Pi, un agente de programacion, y DSH, un agente de busqueda profunda. La rama Pi ha pasado por etapas de SFT y annealing, y su version recomendada `v0.2` incorpora el protocolo Line-Edit v2 junto con DAgger, activado mediante la variable de entorno `RWKV_EDIT_MODE=line`. La version legacy `v0.1-final` usaba el protocolo `oldText/newText` (`RWKV_EDIT_MODE=text`). El numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno orientado a tareas de agente.
- Uso de herramientas y llamadas a funciones (`tool-use`) como capacidad central del checkpoint fundacional.
- Agente de programacion (Pi): edicion de codigo mediante protocolo Line-Edit v2 con DAgger, y protocolo legacy `oldText/newText`.
- Agente de busqueda profunda (DSH): recuperacion y sintesis de informacion en multiples pasos.
- Razonamiento multi-paso y ejecucion de flujos de agente con estado recurrente.
- Capacidades multilingues limitadas a chino e ingles.
- Inferencia con estado constante en memoria gracias a la atencion lineal de RWKV-7.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Asistente de programacion en local: el checkpoint Pi `v0.2` puede integrarse en un editor o CLI para proponer y aplicar ediciones de codigo mediante el protocolo Line-Edit v2, con despliegue en una GPU de 12 a 16 GB usando la variante W8A16.
- Agente de busqueda y sintesis: el checkpoint DSH permite construir un asistente que descompone una consulta, recupera informacion de fuentes externas y compone una respuesta multi-paso, aprovechando el estado recurrente para mantener contexto sin crecimiento de memoria.
- Automatizacion de tareas con herramientas: el checkpoint fundacional `v0.1` sirve como base para agentes que invocan APIs y funciones encadenadas en conversaciones multi-turno.
- Copiloto de edicion en pipelines de CI: Pi puede ejecutarse como servicio local en `127.0.0.1:8000` y recibir solicitudes de parcheo de codigo desde scripts de integracion continua.
- Prototipado de agentes de investigacion: DSH permite iterar sobre estrategias de busqueda profunda en entornos controlados sin depender de APIs de terceros.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion W8A16 de 7,16 GiB y los scripts de arranque para Linux, WSL2 y Windows facilitan la puesta en marcha en equipos con RTX de gama media-alta.
- Evaluacion comparativa de arquitecturas recurrentes: RWKV-7 permite medir latencia y memoria frente a transformers de tamano equivalente en tareas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14 a 15 GB para BF16 (7.2B parametros a 2 bytes por parametro, mas estado y overhead); 7,16 GiB para el checkpoint W8A16 `.rwkvq`.
- GPU recomendadas: tarjetas de 12 a 16 GB para la variante W8A16 (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090); BF16 requiere GPUs con 16 GB o mas, como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas de 12 GB o superiores con la variante cuantizada.
- Opciones de despliegue: `rwkv_lightning_cuda` v1.8.15 (binarios precompilados para Linux y Windows, CUDA 12.9 y 13.2), con scripts `quickstart-linux.sh` y `quickstart-windows.ps1`; se registran los comandos `pi`, `rwkv-engine` y `rwkv-demos`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-Agent-7.2B-OpenSource | 7.2B | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos BF16 y W8A16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a chino e ingles, lo que puede degradar el rendimiento en otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; en tareas de busqueda profunda y uso de herramientas conviene validar las salidas.
- Limitaciones de contexto: la longitud de contexto no esta publicada, aunque la atencion lineal de RWKV-7 mantiene memoria constante.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; los binarios de `rwkv_lightning_cuda` se redistribuyen con permiso del autor.
- Caveats para produccion: los checkpoints Pi `v0.1-final` estan marcados como legacy y sustituidos por `v0.2`; el protocolo de edicion depende de la variable `RWKV_EDIT_MODE`. El repositorio ocupa 75,7 GB, por lo que conviene descargar solo los ficheros necesarios. La libreria de inferencia es especifica (`rwkv-lightning-cuda`) y no se documenta compatibilidad con ecosistemas estandar como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Agent-7.2B-OpenSource
- Repositorio rwkv-pi: https://github.com/w1c2j3/rwkv-pi
- Guia de despliegue local: https://github.com/w1c2j3/rwkv-pi/blob/main/docs/LOCAL_DEPLOYMENT.zh-CN.md
- Motor rwkv_lightning_cuda: https://github.com/Alic-Li/rwkv_lightning_cuda
