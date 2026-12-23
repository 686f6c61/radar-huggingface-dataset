# tuhoiisa/Muse-Glimmer-1.5-30B-Unbound-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Unbound-MLX-8bit es una conversion cuantizada en 8 bits, en formato MLX, del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario tuhoiisa. El modelo base es un modelo de vision-lenguaje (pipeline `image-text-to-text`) de tipo conversacional, orientado a generacion de codigo, razonamiento agentico, roleplay y dialogos, con la particularidad de ser una variante "uncensored" (sin filtros de contenido). La conversion esta pensada para ejecutarse en Apple Silicon mediante `mlx-vlm`.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de ~30B en hardware Apple con memoria unificada relativamente moderada (48 GB+, 64 GB+ recomendados), gracias a la cuantizacion 8-bit con `group_size=64` del modelo de lenguaje, mientras que el codificador de vision y el proyector se mantienen en BF16 completo. El repositorio ocupa unos 33,5 GB y se distribuye en 7 shards safetensors.

Se trata, por tanto, de una variante de despliegue local para macOS, no de un modelo nuevo: la arquitectura, datos de entrenamiento y capacidades provienen del modelo base, sobre el cual no se proporciona informacion tecnica detallada en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje (image-text-to-text); arquitectura interna del modelo base no disponible |
| Parametros totales | ~30B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine (MLX), `group_size=64` en el modelo de lenguaje; codificador de vision y proyector en BF16 |
| Idiomas soportados | Ingles (`en`) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 7 shards, ~31,2 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (`nokeepai/Muse-Glimmer-1.5-30B-Unbound`), por lo que no se dispone de datos sobre tipo de transformer, atencion, capas, dimensiones ni mecanismos de mezcla de expertos. Lo unico documentado es la naturaleza multimodal: un modelo de lenguaje cuantizado en 8 bits junto a un codificador de vision y un proyector conservados en BF16, empaquetados en el mismo checkpoint (sin fichero `mmproj` separado).

Tampoco se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). La unica informacion sobre la naturaleza del modelo proviene de sus etiquetas: `unbound`, `uncensored`, `agentic`, `coding`, `roleplay`, `multimodal`, `vision` y `video`, lo que sugiere un ajuste orientado a dialogos sin restricciones de contenido y a tareas de agente y programacion. La conversion a MLX se realizo con la herramienta `mlx-vlm`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con soporte de entrada de imagen.
- Capacidades de video indicadas mediante etiqueta (`video`), aunque no se detalla el formato ni la resolucion admitidos.
- Generacion de codigo (etiqueta `coding`).
- Razonamiento agentico y flujos de varios pasos (etiqueta `agentic`).
- Roleplay y dialogos creativos (etiquetas `roleplay`, `rp`).
- Multilingue (etiqueta `multilingual`), aunque el idioma principal declarado es el ingles.
- Variante sin censura (`uncensored`), orientada a respuestas sin filtros de contenido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en macOS: el modelo puede procesar una imagen junto con una pregunta y generar una descripcion o analisis en el propio equipo, sin enviar datos a la nube, gracias a la ejecucion en MLX sobre Apple Silicon.
- Analisis de capturas de pantalla y documentos escaneados: se puede alimentar con una imagen de una interfaz o un documento y pedir extraccion de texto, resumen o explicacion, aprovechando el codificador de vision en BF16.
- Generacion y revision de codigo en local: la etiqueta `coding` indica que el modelo esta orientado a programacion; se usaria como asistente en el editor o en scripts de linea de comandos via `mlx_vlm.generate`.
- Flujos agenticos de varios pasos: la etiqueta `agentic` sugiere uso en tareas encadenadas como planificacion, uso de herramientas o automatizacion de escritorio, siempre que se valide el soporte real de tool calling (no documentado).
- Roleplay y escritura creativa: la variante `uncensored` y las etiquetas `roleplay`/`rp` la hacen adecuada para dialogos de personaje y ficcion sin filtros, en un entorno local controlado por el usuario.
- Prototipado de aplicaciones de vision-lenguaje: util para desarrolladores que quieran probar prompts multimodales en Apple Silicon antes de desplegar en servidor con el modelo base.
- Procesamiento de video para resumen o descripcion: la etiqueta `video` apunta a este uso, aunque no se detallan capacidades concretas ni limites de duracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas; 64 GB o mas para contextos largos (segun la model card).
- Tamano en disco: ~31,2 GiB en 7 shards safetensors (repositorio de 33,5 GB).
- Hardware objetivo: Apple Silicon (MLX). No aplica a GPU NVIDIA/AMD en este formato.
- Cabe en equipos con 48 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta con M-series Max/Ultra); con 64 GB se recomienda para contextos largos.
- Opciones de despliegue: `mlx-vlm` (linea de comandos), LM Studio (backend MLX) y oMLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-MLX-8bit | ~30B (sin verificar) | No disponible | MLX 8-bit safetensors | Apache 2.0 | Conversion local para Apple Silicon, multimodal, uncensored |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | ~30B (sin verificar) | No disponible | No disponible | Apache 2.0 | Modelo base sin cuantizar |
| Otros modelos multimodales de ~30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La variante `uncensored` elimina filtros de contenido: puede generar respuestas inapropiadas, ofensivas o peligrosas; requiere supervision en produccion.
- Riesgo de alucinacion: no hay benchmarks publicados que permitan estimar la fiabilidad; en tareas factuales o de codigo conviene validar las salidas.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Idioma principal ingles; el soporte multilingue esta declarado pero no se detalla su calidad.
- Formato exclusivo MLX: no es directamente utilizable en vLLM, TGI, llama.cpp ni Ollama; para esos entornos habria que usar el modelo base u otra conversion.
- El recuento de parametros (~30B) proviene del nombre y no esta verificado; el tamano real de pesos es ~31,2 GiB en 8 bits.
- El codificador de vision en BF16 incrementa el uso de memoria frente a una cuantizacion completa.
- La licencia Apache 2.0 del modelo base se hereda, pero conviene revisar las condiciones del modelo base original antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Unbound-MLX-8bit
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Herramienta de conversion: `mlx-vlm` (instalable con `pip install -U mlx-vlm`)
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
