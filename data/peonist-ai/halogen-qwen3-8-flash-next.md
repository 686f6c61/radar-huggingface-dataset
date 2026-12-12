# peonist-ai/halogen-qwen3.8-flash-next

## Resumen

halogen-qwen3.8-flash-next es un checkpoint cuantizado a 4 bits del modelo Qwen/Qwen3.8-Flash-Next, publicado por peonist-ai bajo licencia Apache 2.0. No se distribuye en safetensors ni en GGUF, sino en el formato propietario `.hgn` del motor de inferencia halogen-flash-server, un runtime dedicado exclusivamente a la familia Qwen3.8-Flash-Next sobre la APU AMD Strix Halo (arquitectura gfx1151). El modelo base es un transformer con mezcla de expertos (MoE) orientado a contexto largo, y el trabajo del autor consiste en comprimir sus pesos para que quepan y rindan en hardware integrado AMD.

La relevancia del proyecto es acotada pero clara: demuestra que un MoE de gran tamano puede servirse en local sobre una APU con memoria unificada de 128 GB, sin GPU discreta, mediante un motor escrito a medida para ese silicio. El repositorio ocupa 317,9 GB e incluye varias variantes del checkpoint, una tabla de lookup para decodificacion especulativa por n-gramas, una cabeza drafter, un modulo de vision opcional y los pesos de la version anterior.

Conviene subrayar que estos pesos no son portables: no cargan en transformers, vLLM ni llama.cpp, y el propio autor desactiva el widget de inferencia del Hub. Su unico consumidor valido es el contenedor halogen-flash-server, lo que limita su uso a quien disponga de una maquina Strix Halo y este dispuesto a operar un stack no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun los tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el repositorio se etiqueta como long-context, sin cifra publicada) |
| Tipos de cuantizacion | 4 bits en el checkpoint principal (v2); variante ht43 con expertos en menos bits; pesos densos de la cabeza drafter a 8 bits; soporte de GGUF IQ4_XS, IQ4_NL, IQ3_S y Q4_0 para expertos con capas densas Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` propietario de halogen; tambien acepta GGUF de llama.cpp repackado en RAM al arrancar |

## Arquitectura y entrenamiento

El modelo base, Qwen3.8-Flash-Next, es un transformer con mezcla de expertos desarrollado por el equipo Qwen. La model card del checkpoint cuantizado no documenta el numero de parametros, la composicion del dataset ni el proceso de alineacion (RLHF o DPO) del modelo original; esa informacion corresponderia a la model card de Qwen, que no forma parte de la informacion proporcionada. El autor de la cuantizacion no ha realizado entrenamiento adicional: la relacion declarada es `quantized` respecto al modelo base.

La innovacion tecnica del repositorio esta en el formato y el runtime, no en el modelo. El checkpoint v2 ocupa 62,1 GiB y se acompana de una tabla de lookup de 47,7 GiB para decodificacion especulativa por n-gramas, que debe descargarse junto a el. Existe ademas una cabeza drafter de 1,39 GiB (revision r2-ht4) que acelera la generacion sin alterar las respuestas; si falta, el propio checkpoint genera los borradores. La variante ht43 reduce unos 8 GiB de memoria a costa de una lectura de prompt algo mas lenta y un decode unos pocos por ciento mas lento con drafter. El motor puede abrir directamente un GGUF de llama.cpp y repackarlo sin perdida en RAM, caso en el que solo necesita el archivo mtp y el tokenizer.

## Capacidades

- Generacion de texto en el pipeline text-generation, con el checkpoint principal en formato `.hgn`.
- Razonamiento multi-turno sobre contextos largos, segun la etiqueta long-context del repositorio; la ventana concreta no esta publicada.
- Lectura de imagenes mediante el modulo opcional `qwen38-flash-next-vision.hgn` (0,84 GiB), activado con `HALOGEN_VISION_TOWER=1`. Sin ese archivo el servidor es solo texto y rechaza imagenes con un mensaje explicativo.
- Decodificacion especulativa por n-gramas y por cabeza drafter, orientada a reducir latencia en hardware integrado.
- Carga de GGUF de terceros (por ejemplo, el UD-IQ4_XS de unsloth) con repackado en RAM, siempre que los expertos usen IQ4_NL, IQ4_XS, IQ3_S o Q4_0 y las capas densas Q8_0.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE grande en una APU Strix Halo: el escenario natural del proyecto. Un equipo con 128 GB de memoria unificada monta el contenedor con los dispositivos `/dev/kfd` y `/dev/dri` y sirve el modelo por el puerto 8731 sin GPU discreta.
- Asistente de codigo en estacion de trabajo unica: el modelo se ejecuta junto al entorno de desarrollo en la misma maquina, con la tabla de n-gramas y el drafter reduciendo la latencia de decode en un hardware sin ancho de banda de HBM.
- Analisis de documentos extensos: la etiqueta long-context sugiere uso sobre corpus largos, aunque la ventana exacta debe verificarse contra la model card de Qwen antes de fijar politicas de troceado.
- Procesamiento de capturas y diagramas: con el modulo de vision activado, el servidor acepta imagenes, lo que permite extraer texto de pantallas o describir diagramas tecnicos en local sin enviar datos a la nube.
- Despliegue en entornos con requisito de soberania de datos: al ser Apache 2.0 y ejecutarse integramente en hardware propio, encaja en laboratorios o empresas que no pueden usar APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye v2, ht43 y el checkpoint w4b de la version 0.14 con sus sidecars de calidad y velocidad, lo que permite medir el compromiso entre memoria y calidad en el mismo silicio.
- Servicio de texto en segundo plano con GGUF de terceros: quien ya disponga de un GGUF valido puede usar solo el archivo mtp y el tokenizer, sin descargar el checkpoint `.hgn`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de velocidad (tokens por segundo), y remite al repositorio del servidor y al Discord del proyecto para las mediciones realizadas por los usuarios.

## Requisitos de hardware

- GPU: exclusivamente AMD Strix Halo, arquitectura gfx1151 (familia Radeon / Ryzen AI Max). No hay soporte para NVIDIA ni para otras GPU AMD.
- Memoria: el checkpoint v2 necesita unos 62 GiB residentes mas la tabla de lookup mapeada en memoria; la descarga conjunta ronda los 110 GiB. El autor advierte que, con los valores por defecto, el servidor ocupa la mayor parte de un host de 128 GB y deja pocos bloques contiguos grandes.
- Variante ht43: unos 8 GiB menos de memoria residente, con la misma tabla de lookup.
- Cabe en GPU de consumo: no en el sentido habitual; requiere una APU con memoria unificada de 128 GB, no una RTX 4090 ni similares.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.23.2` sobre Podman o Docker, con paso de `/dev/kfd`, `/dev/dri`, `--ipc=host` y `--ulimit memlock=-1:-1`. En Docker hay que sustituir `--group-add keep-groups` por `--group-add video --group-add render`.
- Convivencia: ejecutar otros contenedores o modelos en la misma maquina provoca competencia por la memoria restante; al agotarse, tanto el servidor como los procesos vecinos pueden quedarse minutos a CPU plena sin salida, situacion que el autor describe como no equivalente a un cierre inesperado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| halogen-qwen3.8-flash-next | no disponible (MoE) | no disponible | `.hgn`, GGUF aceptado | Apache 2.0 | AMD Strix Halo gfx1151 |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | segun modelo base | GPU discretas via transformers/vLLM |
| GGUF UD-IQ4_XS de unsloth | mismo modelo base | no disponible | GGUF | Apache 2.0 | llama.cpp en CPU, GPU o hibrido |

La comparacion con alternativas de la misma categoria queda limitada porque la informacion proporcionada solo cubre el modelo base y el GGUF de unsloth mencionado en la model card. No se dispone de datos de rendimiento de ninguno de los tres que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Los pesos en formato `.hgn` no cargan en transformers, vLLM ni llama.cpp; solo funcionan dentro del contenedor halogen-flash-server.
- Dependencia total de un unico proveedor de hardware: sin una APU AMD Strix Halo (gfx1151) el modelo no es utilizable.
- El consumo de memoria es extremo: el autor recomienda dedicar una maquina en exclusiva y advierte de bloqueos prolongados a CPU plena si se comparte con otras cargas.
- La cuantizacion a 4 bits y la variante ht43 degradan la calidad respecto al modelo base en un grado no documentado; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia del modelo base.
- Idiomas soportados no declarados; no debe asumirse cobertura multilingue sin verificar la model card de Qwen.
- La licencia Apache 2.0 del checkpoint no exime de comprobar las condiciones del modelo base Qwen3.8-Flash-Next para uso comercial.
- El proyecto tiene 0 descargas y 223 likes, con actualizaciones frecuentes que renombran archivos y cambian el checkpoint por defecto entre versiones (0.14, 0.15, 0.16, 0.20.6, 0.20.7); conviene fijar la version del servidor en produccion.
- El widget de inferencia del Hub esta desactivado de forma deliberada, por lo que no es posible probar el modelo desde el navegador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Servidor de inferencia: https://github.com/peonist-ai/halogen-flash-server
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.23.2
- Discord del proyecto: https://discord.gg/bcm6QknaV6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
