# XuhuoRenxian/Xuhuo_7b_mt3_v1

## Resumen

Xuhuo 7B · mt3 · v1 es un modelo de traduccion especializado en la direccion japones -> chino simplificado, orientado especificamente a la localizacion de videojuegos creados con RPG Maker y novelas visuales (galgame). Lo desarrolla el usuario XuhuoRenxian como un ajuste fino sobre el modelo base tencent/Hy-MT3-7B, un transformer denso de 7.504.568.320 parametros (aproximadamente 7,5 mil millones) publicado por Tencent. El modelo se distribuye unicamente en formato GGUF cuantizado en Q6_K (5,74 GB), pensado para su uso con llama.cpp y servidores compatibles con la API de completado.

El problema que aborda es concreto: los textos de RPG Maker y galgame contienen numerosos codigos de control (secuencias como `\C[n]`, `\V[n]` o combinaciones con barras invertidas) que los modelos de traduccion genericos tienden a perder o corromper, rompiendo el juego. Segun la model card, este ajuste se entreno con abundante texto que incluye estos codigos de control y contenido de juegos para adultos, con el objetivo de preservar la integridad de las secuencias de control durante la traduccion.

Es relevante ahora porque ofrece una alternativa local y ligera (7B, cuantizada a 5,74 GB) para un nicho mal cubierto por los modelos comerciales, con un formato de prompt documentado que incorpora contexto previo y un glosario de terminos. La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial, mientras que el modelo base se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de tencent/Hy-MT3-7B); detalles internos no disponibles |
| Parametros totales | 7.504.568.320 (aproximadamente 7,5 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unica publicada, 5,74 GB) |
| Idiomas soportados | japones (ja) y chino (zh); la tarea es traduccion ja -> zh simplificado |
| Licencia | CC BY-NC-SA 4.0 (modelo ajustado); el base tencent/Hy-MT3-7B es Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base tencent/Hy-MT3-7B, un transformer denso de aproximadamente 7,5 mil millones de parametros. La model card no detalla la arquitectura interna del base (numero de capas, dimensiones, mecanismo de atencion ni tipo de tokenizador), por lo que esos datos se consideran no disponibles. Tampoco se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO durante el ajuste.

Lo que si documenta el autor es el enfoque del ajuste: entrenamiento con textos que contienen codigos de control propios de RPG Maker y con texto de juegos para adultos, con el objetivo de que el modelo aprenda a preservar las secuencias especiales (barras invertidas, letras y parentesis) al traducir. El formato de prompt es parte integral del diseno: incluye un bloque de contexto previo (hasta 3-5 lineas en formato `japones/chino`), un glosario de terminos y una instruccion explicita de traducir solo el texto, cerrando con el token especial `<|extra_0|>`. La model card insiste en que para obtener calidad aceptable es imprescindible aportar glosario y contexto. La innovacion destacable no es arquitectonica sino de flujo de trabajo: la gestion de codigos de control y el uso de contexto y terminologia como parte del prompt.

## Capacidades

- Traduccion japones -> chino simplificado de texto de videojuegos, con enfasis en dialogos de RPG Maker y galgame.
- Preservacion de codigos de control y secuencias especiales (`\C[n]`, `\V[n]`, combinaciones con barras invertidas y parentesis) dentro del texto traducido.
- Uso de contexto previo multi-turno (lineas anteriores en formato japones/chino) para mantener coherencia en dialogos consecutivos.
- Uso de glosario de terminos para fijar la traduccion de nombres propios y vocabulario recurrente.
- Capacidad conversacional segun los tags del repositorio, aunque la funcion principal es la traduccion.
- Soporte de inferencia local mediante llama.cpp y servidores compatibles con la API de completado (endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Localizacion de juegos RPG Maker: el modelo traduce los dialogos de los ficheros de datos del juego preservando los codigos de control que el motor interpreta, de modo que el texto traducido no rompe la ejecucion. Es adecuado porque fue entrenado especificamente con ese tipo de secuencias.
- Traduccion de novelas visuales (galgame): con el bloque de contexto previo de 3-5 lineas, mantiene la coherencia de voces y registro entre lineas consecutivas de una misma escena.
- Traduccion por lotes en pipelines de localizacion: al ejecutarse con llama.cpp y exponer una API compatible con completado, se puede integrar en scripts que recorran los ficheros de texto del juego y apliquen el prompt documentado de forma automatizada.
- Fijacion de terminologia con glosario: en proyectos con nombres de personajes y lugares recurrentes, el glosario del prompt garantiza que terminos como nombres propios se traduzcan siempre igual, algo critico en juegos largos.
- Revision asistida de traducciones existentes: el modelo puede usarse para generar una primera version que un traductor humano revise, reduciendo el coste inicial en proyectos de voluntariado o comunidades de fan translation.
- Despliegue local en equipos de desarrollo: al ser un GGUF Q6_K de 5,74 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada de gran capacidad, lo que facilita pruebas iterativas durante el desarrollo de un parche de traduccion.
- Traduccion de contenido de juegos para adultos: el autor indica que el ajuste incluye este tipo de texto, por lo que cubre un registro que los modelos genericos suelen rechazar o suavizar.

## Benchmarks y rendimiento

La unica evaluacion publicada es una puntuacion subjetiva de "sabor a traduccion automatica" (机翻味) sobre 12 segmentos de dialogo de juego, en una escala donde 5 significa completamente escrito por una persona. El propio autor advierte que la puntuacion es "puro entretenimiento" y que la valoracion la hizo el mismo ("mi cerebro"), por lo que no constituye un benchmark reproducible.

| Version | Puntuacion (12 segmentos, escala 1-5) |
|---|---|
| mt2v3d10 | 3,78 |
| mt2v4 | 3,93 |
| mt3v1 | 4,12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 5,74 GB; se recomienda al menos 7-8 GB de VRAM para cargar el modelo completo en GPU con margen para el contexto.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070/4080/4090; en el ambito profesional, A100 o H100 si se necesita alto throughput, aunque el modelo es pequeno para esas tarjetas.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con completado), Ollama y otros frontends que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha, por lo que no se recomiendan sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xuhuo 7B · mt3 · v1 | 7,5 B | no disponible | ja, zh | CC BY-NC-SA 4.0 | GGUF Q6_K | Ajuste especializado en RPG Maker y galgame |
| tencent/Hy-MT3-7B (base) | 7,5 B | no disponible | no disponible | Apache-2.0 | no disponible | Modelo de traduccion generico de Tencent; sin ajuste para codigos de control de RPG Maker |
| Modelos de traduccion genericos de 7B (p. ej. variantes NLLB o M2M) | variable | variable | multilingue | variable | safetensors, GGUF | Cobertura mas amplia de idiomas pero sin entrenamiento especifico en codigos de control de RPG Maker |

La comparacion con alternativas de la misma categoria se limita a lo anterior porque la informacion disponible no incluye datos de rendimiento de otros modelos de traduccion especializados en localizacion de juegos.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial del modelo ajustado; ademas exige atribucion y compartir las obras derivadas bajo la misma licencia. El autor pide ademas indicar "traduccion por IA" en el producto final.
- El modelo base es Apache-2.0, pero la licencia del ajuste prevalece para este artefacto.
- La calidad depende criticamente de aportar contexto previo y glosario; sin ellos, el propio autor advierte que la calidad no sera buena.
- Los parametros de muestreo son delicados: temperatura 1,3, top_p 0,8, top_k 50, min_p 0,05 y los tres penalizadores (repeticion, frecuencia y presencia) a cero. Activar los penalizadores degrada la calidad de forma notable segun el autor.
- Riesgo de perdida o corrupcion de codigos de control: el autor pide a la comunidad que reporte casos con el texto original, la traduccion, el contexto y los parametros usados, lo que indica que el problema no esta totalmente resuelto.
- Riesgo de alucinacion y de anadir explicaciones no solicitadas: el prompt incluye una instruccion explicita de no anadir texto extra, lo que sugiere que el modelo puede hacerlo si no se le indica.
- Cobertura limitada a japones -> chino simplificado; no se documenta soporte de otras direcciones ni de otros idiomas.
- Longitud de contexto no documentada; el uso de contexto previo esta limitado a 3-5 lineas segun las recomendaciones del autor.
- Entrenado con contenido de juegos para adultos; puede producir o reproducir lenguaje de ese registro.
- Sesgos conocidos: no documentados en la informacion disponible.
- Solo se publica una cuantizacion (Q6_K); no hay versiones de menor precision para equipos con poca memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XuhuoRenxian/Xuhuo_7b_mt3_v1
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
