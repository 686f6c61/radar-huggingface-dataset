# SEAS-AI/LION-4B-V1.0

## Resumen

LION-4B-V1.0 (Lightweight Input-to-Option Network) es un modelo de decision de texto desarrollado por SEAS-AI. A diferencia de un modelo generativo, recibe un estado, una instruccion y un conjunto finito de alternativas, y devuelve una probabilidad para cada alternativa. No realiza generacion autorregresiva: utiliza el backbone de texto Qwen3.5-4B junto con una cabeza de lectura compacta de opciones y puertas aprendidas (gates).

La relevancia de este checkpoint radica en su especializacion: en lugar de generar respuestas libres, esta disenado para tareas de seleccion y puntuacion ordenada, evaluables mediante el benchmark JevBench y el Decision Index. El release V1.0 empaqueta el checkpoint original con una interfaz dedicada para JevBench, manteniendo sin cambios los pesos, el tokenizador y la implementacion de inferencia del nucleo del modelo.

El modelo esta publicado bajo licencia Apache-2.0, con pesos en safetensors y codigo de inferencia personalizado que debe ejecutarse desde el propio repositorio en un host Linux con GPU NVIDIA compatible con BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-4B con cabeza de lectura de opciones y puertas aprendidas (no autorregresiva) |
| Parametros totales | No disponible (base de 4B segun el identificador del modelo base) |
| Parametros activos | No aplica |
| Longitud de contexto | 32.768 tokens de prompt (incluyendo formato); presupuesto de lote de 8.192 tokens; entrenamiento hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (componentes del runtime bajo MIT) |
| Formato de pesos | safetensors, con codigo personalizado de inferencia |

## Arquitectura y entrenamiento

LION se construye sobre el backbone de texto Qwen3.5-4B al que se anaden una cabeza de lectura de opciones compacta y puertas aprendidas. El modelo procesa cada pregunta de forma independiente y produce una probabilidad por alternativa, sin decodificacion autoregresiva. La configuracion por defecto de inferencia es de dos pasadas: las capas del decodificador 12 a 23 se ejecutan dos veces y el resto una sola vez, con temperatura 1.0 y sin promediado por orden de candidatos. El motor de Decision Index expone tambien inferencia de una sola pasada.

En cuanto al entrenamiento, la model card indica que se utilizaron hasta 8.192 tokens, pero no detalla el numero total de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La lectura de opciones admite directamente hasta 255 candidatos; para conjuntos mayores se emplea eliminacion por grupos con tamano de grupo 16, se conservan 2 y semilla 0. Si un prompt necesario no cabe, el motor rechaza la peticion completa en lugar de truncar la entrada.

## Capacidades

- Seleccion entre alternativas: devuelve una probabilidad para cada opcion de un conjunto finito dado un estado y una instruccion.
- Puntuacion ordenada (ordered score): admite preguntas de tipo choice, noul y ordered score segun la documentacion de JevBench.
- Decision Index: integracion directa mediante `lion_engine:LIONEngine` para choice y noul.
- Procesamiento de hasta 255 candidatos directos y conjuntos mayores mediante eliminacion por grupos.
- Manejo de prompts de hasta 32.768 tokens, con ejecucion individual de los que superan el presupuesto de lote de 8.192 tokens.
- Integracion con JevBench via CLI oficial usando `remote_inproc` en `http://127.0.0.1:8777`; la ruta `/run` tambien gestiona choices con etiquetas y sin criterios.
- No soporta generacion de texto autorregresiva, tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Seleccion de respuestas en evaluacion de modelos: dado un prompt de evaluacion y un conjunto de respuestas candidatas, LION devuelve una probabilidad por candidata, lo que permite puntuar opciones de forma consistente sin generacion libre.
- Evaluacion de preferencias en pipelines de RL o filtrado de datos: el modelo puede actuar como juez de ranking ordenado (ordered score) para priorizar respuestas generadas por otros modelos.
- Enrutamiento de decisiones en sistemas multi-etapa: ante un estado y una instruccion, el modelo puntua alternativas discretas de accion, util como componente de seleccion en un pipeline de agentes sin que el propio modelo genere texto.
- Benchmarking reproducible con JevBench y Decision Index: las instrucciones de integracion y los hashes de release permiten reproducir los resultados publicados del run Decision Index Public 0.3.
- Clasificacion entre muchas etiquetas: gracias a la eliminacion por grupos para conjuntos de mas de 255 candidatos, puede puntuar listas extensas de etiquetas en tareas de clasificacion de texto.
- Servicio local de puntuacion de decisiones: el servidor `serve_jevbench.py` expone endpoints HTTP en loopback para integrar el modelo en herramientas locales de evaluacion o analisis.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia el run Decision Index Public 0.3 en el dataset SEAS-AI/LION-decision-index-results para reproducibilidad, pero advierte de que la puntuacion publica no debe interpretarse como una estimacion independiente de generalizacion. Los resultados oficiales de JevBench y la puntuacion privada de Decision Index Full los determinan los mantenedores de cada benchmark.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 8,4 GB y la inferencia se documenta en BF16, lo que es coherente con un modelo de backbone de ~4B parametros.
- GPU recomendada segun el autor: NVIDIA con soporte BF16; se empleo una RTX 4090 de 24 GiB.
- Host: Linux con GPU NVIDIA compatible con BF16.
- Entorno de ejecucion: entorno virtual propio del repositorio (`.venv`), con dependencias definidas en INFERENCE.md y el servidor `serve_jevbench.py`.
- Opciones de despliegue: servidor local en loopback (puerto 8777) y motor `lion_engine:LIONEngine`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LION-4B-V1.0 (SEAS-AI) | Puntuacion de opciones sobre backbone Qwen3.5-4B | 32.768 tokens de prompt | Apache-2.0 | Hugging Face, runtime propio |
| Qwen3.5-4B (base) | Generacion autorregresiva | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Modelos de enrutamiento o clasificacion tipo cross-encoder | Puntuacion de alternativas | No disponible | No disponible | No disponible |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada para establecer una comparativa numerica.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generacion de texto libre, chat ni agentes autorregresivos.
- Requiere el motor de inferencia incluido en el repositorio; no funciona con cargadores estandar de transformers sin el codigo personalizado.
- La longitud de entrenamiento fue de hasta 8.192 tokens; la precision en entradas mas largas no esta establecida, aunque el limite de prompt es de 32.768 tokens.
- Los prompts que no caben se rechazan completamente: el motor nunca trunca la entrada, lo que puede provocar fallos en produccion con entradas demasiado largas.
- La puntuacion publica del Decision Index no constituye una estimacion independiente de generalizacion, segun advierte el propio autor.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de robustez.
- El servidor solo escucha en loopback; no se documenta configuracion para exposicion en red ni seguridad adicional.
- Licencia Apache-2.0 en los pesos con componentes MIT en el runtime: conviene revisar NOTICE.md y la carpeta LICENSES antes de redistribuir.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un release muy reciente (creado el 2026-12-21).

## Enlaces

- Hugging Face: https://huggingface.co/SEAS-AI/LION-4B-V1.0
- Dataset de resultados: https://huggingface.co/datasets/SEAS-AI/LION-decision-index-results/blob/d2f9560bed5ceb62add5ddef0101028deaf064a6/runs/LION/scores.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ficheros citados en la model card: version.json, LION.release.json, INFERENCE.md, JEVBENCH.md, SUBMISSION.md, NOTICE.md, LICENSES/ (en el repositorio del modelo)
