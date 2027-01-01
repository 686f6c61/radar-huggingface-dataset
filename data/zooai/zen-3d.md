# zooai/zen-3d

## Resumen

Zen 3D (`zooai/zen-3d`) es un modelo de generacion de activos y geometria 3D publicado bajo el paraguas de Zen LM, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (entidad 501(c)(3)). Esta ficha corresponde a la Zoo Labs Foundation Edition, una distribucion derivada del maestro canonico `zenlm/zen-3d` mediante fine-tuning, orientada a investigacion abierta y evolucion federada en zoo.network. El pipeline declarado es `image-to-3d`, con capacidad adicional de `text-to-3d` segun las etiquetas del autor.

El modelo se distribuye en la libreria `transformers` con un tamano de repositorio de 3,3 GB y licencia MIT, lo que lo hace directamente reutilizable en entornos de produccion y en flujos de investigacion sin restricciones comerciales. Su proposito es convertir imagenes (y, segun las etiquetas, texto) en representaciones 3D, un nicho que en la practica suele requerir pipelines multisalida (mallas, nubes de puntos o campos implicitos) y que aqui se empaqueta como un modelo auto-contenido compatible con endpoints.

La relevancia de esta edicion es sobre todo practica: al derivar por fine-tuning de `zenlm/zen-3d` y conservar la licencia MIT, permite examinar y reproducir el proceso de adaptacion sobre un modelo base abierto, algo poco habitual en modelos de generacion 3D de codigo abierto. La fecha de creacion y actualizacion es el 1 de enero de 2027, con 0 descargas y 0 likes en el repositorio en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline `image-to-3d`, libreria `transformers`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 3,3 GB en `transformers`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card no especifica tipo de red (transformer, diffusion, campo implicito o representacion neuronal de mallas), numero de parametros ni composicion del conjunto de datos. Se sabe que es un modelo de la suite multimodal Zen LM con pipeline `image-to-3d` y etiquetas `3d-generation` y `text-to-3d`, pero no se documenta si la generacion produce mallas poligonales, nubes de puntos, UV/psNR o una combinacion.

Respecto al entrenamiento, el repositorio indica que esta edicion es un fine-tune del modelo canonico `zenlm/zen-3d` (`base_model` declarado y relacion `finetune`). No se aportan cifras de tokens, horas de GPU, ni si se utilizo RLHF, DPO o una funcion de perdida perceptual especifica. Tampoco se describe ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, representacion explicita de campo). Todo ello debe considerarse no disponible.

## Capacidades

- Generacion de asset 3D a partir de imagen (`image-to-3d`), tal como declara el pipeline.
- Generacion condicionada por texto (`text-to-3d`), segun la etiqueta incluida por el autor.
- Produccion de geometria para el ecosistema de activos 3D, orientada a prototipado y reutilizacion en cadenas de contenido.
- Compatibilidad con la libreria `transformers`, lo que permite cargarlo con `AutoModel`-style pipelines.
- Soporte declarado de `endpoints_compatible`, es decir, exposicion mediante endpoints de inferencia.
- Multilingue: no; el autor declara unicamente ingles (`en`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Vision/audio: no se declara; el pipeline es 3D, no vision general.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos: a partir de una imagen de concepto, el modelo puede producir una representacion 3D explorable que reduzca el tiempo de previsualizacion en estudios pequenos sin pipeline artesanal inicial.
- Diseno de producto y e-commerce: un fabricante puede capturar una foto de una pieza y obtener una aproximacion 3D para validar silueta, escala y proporciones antes de modelar en CAD, siempre que la precision metrologica no sea requisito.
- Realidad aumentada en escaparates o catalogos: conversion de imagenes de catalogo a modelos 3D ligeros para visores web que exigen geometria real; el limite de 3,3 GB en pesos sugiere un modelo ajustado a produccion.
- Publicacion cientifica y replicabilidad: al ser un fine-tune abierto de `zenlm/zen-3d` con licencia MIT y `base_model` documentado, sirve como punto de partida para estudios de adaptacion de dominios 3D y comparacion de metodos de fine-tuning.
- Contenido educativo: generacion de ejemplos 3D para cursos de geometria, modelado o vision por computador, donde el coste cero de licencia y la facilidad de despliegue son prioritarios.
- Integracion en pipelines de datos: enriquece conjuntos de capturas 2D con geometria aproximada para tareas de pre-entrenamiento o aumento de datos en vision artificial.
- Exposicion como endpoint interno: gracias a la compatibilidad con endpoints, puede desplegarse tras una API REST para aplicaciones de diseno asistido, sin integrarse manualmente en cada cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas cuantitativas como chamfer distance, IoU volumetrico, FID, PSNR, ni comparaciones con modelos de referencia. En consecuencia, no es posible presentar una tabla comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el repositorio ocupa 3,3 GB, lo que da una cota inferior practica para pesos en el formato actual, pero las necesidades reales dependen de la resolucion de la malla de salida y de si se usa fp16/bf16.
- GPU recomendadas: no disponibles en la documentacion; por el tamano del repo, cabria esperar GPUs con al menos 8-16 GB de memoria, aunque no esta confirmado.
- Cabe en consumer GPU: no disponible; con 3,3 GB de pesos, es plausible en tarjetas de 8 GB o superiores, pero sin datos oficiales de VRAM pico no puede afirmarse.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (y, al no ser un modelo de lenguaje, vLLM/llama.cpp no serian aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Licencia | Disponibilidad | Contexto/entrada | Comentarios |
|---|---|---|---|---|---|
| `zooai/zen-3d` (Zoo Labs Foundation Edition) | image-to-3d, fine-tune de `zenlm/zen-3d` | MIT | Hugging Face, transformers | no disponible | Repositorio de 3,3 GB, solo ingles |
| `zenlm/zen-3d` (modelo base) | image-to-3d | MIT (segun la edicion derivada) | Hugging Face, transformers | no disponible | Maestro canonico del que deriva esta edicion |
| Otros modelos image-to-3d de codigo abierto | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion comparativa en la documentacion proporcionada |

La unica comparativa documentada con fiabilidad es la que existe entre `zooai/zen-3d` y su modelo base `zenlm/zen-3d`; ambos comparten pipeline `image-to-3d`, licencia MIT y libreria `transformers`. El resto de alternativas de generacion 3D open source no esta referenciado en la informacion disponible, por lo que no se incluyen datos no verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un modelo de generacion visual enmarcado en assets podria heredar sesgos del corpus de imagenes 2D-3D con el que se entreno el base. No hay datos publicados al respecto.
- Riesgo de alucinacion geometrica: en modelos de image-to-3d es habitual que las partes no visibles en la imagen de entrada se sinteticen sin correspondencia real; la model card no incluye metricas de fidelidad.
- Solo ingles: la ficha declara `en` como unico idioma, lo que limita prompts de texto y la manipulacion condicionada por lenguaje natural a esa lengua.
- Licencia MIT: permite uso comercial y modificaciones; no obstante, conviene revisar `LICENSE` y `NOTICE` del repositorio, que la model card invoca como parte de las condiciones.
- Trazabilidad de la edicion: aunque se declara `base_model: zenlm/zen-3d` y `finetune`, no se describe el metodo ni los datos de fine-tuning, lo que dificulta reproducir los resultados o auditar cambios respecto del base.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia de su actualizacion; la documentacion es escasa y no se han publicado benchmarks.
- Limitaciones de produccion: al no especificarse formato de salida 3D (malla, nube de puntos, SDF), ni resolucion, ni topologia, el modelo requiere envoltura propia para integrarse en pipelines de renderizado o CAD reales.
- Cautela sobre el determinismo: sin datos de seed, resolucion y pasos de muestreo, la reproducibilidad exacta de una geometria no garantiza un resultado identico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen-3d
- Modelo base canonico: https://huggingface.co/zenlm/zen-3d
- Coleccion Zen 3D: https://huggingface.co/collections/zenlm/zen-3d-shape-generation
- Sitio del proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red federada Zoo: https://zoo.network
- Archivos del repositorio: https://huggingface.co/zenlm/zen-3d/tree/main
- Lideres del proyecto: https://www.linkedin.com/in/antje-worring/ (CEO), https://www.linkedin.com/in/zeekay/ (CTO fundador)
