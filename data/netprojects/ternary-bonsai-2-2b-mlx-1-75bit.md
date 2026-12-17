# netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-2B-mlx-1.75bit es un repack cuantizado a 1,75 bits del modelo prism-ml/Ternary-Bonsai-2-2B-mlx-2bit, publicado por el usuario netprojects (NetProjects) para Apple Silicon mediante la herramienta mlx-ternary-pack. El modelo subyacente es ternario: cada peso empaquetado toma valores -1, 0 o +1 multiplicados por una escala por grupo, y esta variante reorganiza esos pesos para almacenar 5 pesos por byte (1,75 bits por peso contando la escala fp16 de grupo), lo que reduce el tamaño de los ficheros de pesos alrededor de un 20 % respecto al build original de 2 bits.

La operacion es sin perdida: no se recuantiza nada, los pesos empaquetados son exactamente los originales y el autor reporta que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos. El pipeline declarado es image-text-to-text, por lo que el modelo conserva la torre de vision del original sin cambios. El repo ocupa 1,1 GB y contiene 150 capas empaquetadas.

Es relevante porque permite ejecutar un modelo multimodal ternario de 2B en Macs con memoria unificada limitada, con dos modos de carga (small, con pesos empaquetados en memoria, y fast, desempaquetado a 2 bits al cargar) y un servidor compatible con la API de OpenAI. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (pesos -1, 0, +1 con escala por grupo), torre de vision incluida; arquitectura base no detallada en la informacion disponible |
| Parametros totales | 2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria de 1,75 bits por peso (5 pesos por byte + escala fp16 de grupo); el modelo base usa codigos de 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado con mlx-ternary-pack), libreria mlx |
| Tamano del repo | 1,1 GB (1,11 GB en ficheros de pesos; el original 2-bit ocupa 1,20 GB) |
| Capas empaquetadas | 150 |
| Modelo base | prism-ml/Ternary-Bonsai-2-2B-mlx-2bit (revision 1c6cbae2) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer ternario de 2B parametros en el que cada peso empaquetado se representa como un valor ternario (-1, 0 o +1) multiplicado por una escala por grupo. El build original de MLX almacena esos pesos como codigos de 2 bits; este repack los reorganiza en un formato de 5 pesos por byte, lo que da 1,75 bits por peso incluyendo la escala fp16 de grupo. No hay recuantizacion: los pesos empaquetados son identicos a los del modelo base y el autor verifico que los primeros 32 tokens greedy coinciden en ambos modos.

El entrenamiento, la composicion del dataset y el proceso de alineacion (RLHF, DPO u otros) corresponden al modelo original de PrismML y no se detallan en la informacion disponible. La innovacion tecnica de esta variante es exclusivamente el empaquetado: la herramienta mlx-ternary-pack anade el loader necesario, ya que mlx-lm y mlx-vlm estandar no pueden cargar esta carpeta por si solos. El modo small mantiene los pesos empaquetados en memoria (menos memoria, decodificacion al 90-95 % de la velocidad del 2-bit original) y el modo fast desempaqueta a 2 bits al cargar (velocidad y memoria del original).

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con torre de vision sin cambios respecto al modelo base).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, sin datos especificos publicados en esta ficha.
- Soporte multilingue: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Uso como agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Servidor local compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Dos modos de ejecucion (small y fast) sobre los mismos ficheros de pesos.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx-ternary-pack chat` sobre Apple Silicon, con pesos empaquetados en memoria en modo small para minimizar el consumo de memoria unificada en equipos con 8-16 GB.
- Descripcion y analisis de imagenes en local: mediante `mlx-ternary-pack vlm-generate` se puede pasar una imagen y un prompt para obtener descripciones o respuestas sobre el contenido, sin enviar datos a la nube.
- Servidor compatible con OpenAI para prototipos: `mlx-ternary-pack server --port 8080` expone el modelo con una API compatible, lo que permite conectarlo a clientes y frameworks existentes que hablan el protocolo de OpenAI.
- Evaluacion de cuantizacion ternaria en investigacion: al ser un repack sin perdida, sirve para comparar el rendimiento de pesos ternarios de 1,75 bits frente a 2 bits en tareas de generacion, manteniendo identicos los pesos.
- Integracion en aplicaciones de escritorio para macOS: el formato MLX y el tamano de 1,1 GB permiten empaquetar el modelo dentro de una app nativa de Apple Silicon con requisitos de memoria reducidos.
- Experimentacion con modelos multimodales de bajo coste: util para probar pipelines de vision-lenguaje en hardware de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los numeros de calidad del modelo original aplican sin cambios y que los primeros 32 tokens greedy coinciden con el modelo base en ambos modos, pero no se incluyen tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma oficial; el repo de pesos ocupa 1,1 GB y el modelo tiene 2B parametros, por lo que en modo small el peso en memoria es del orden de 0,5 GB para los pesos ternarios mas escalas y overhead, y en modo fast del orden de 1,2 GB, segun el propio autor.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), por el uso de MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8 GB o superior; no es compatible con GPU NVIDIA o AMD por depender de MLX.
- Opciones de despliegue: mlx-ternary-pack (generate, chat, server compatible con OpenAI, vlm-generate); mlx-lm y mlx-vlm estandar no pueden cargar la carpeta sin el loader de mlx-ternary-pack.
- Latencia y throughput: no disponibles; el autor indica que el modo small decodifica al 90-95 % de la velocidad del 2-bit original y el modo fast iguala la velocidad del original.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-mlx-1.75bit | 2B | Ternaria 1,75 bits | no disponible | Apache 2.0 | Apple Silicon (MLX) |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 2B | Ternaria 2 bits | no disponible | Apache 2.0 | Apple Silicon (MLX) |
| Modelos MLX de 2B en 4 bits (p. ej. Qwen2.5-VL-3B-Instruct-4bit) | ~3B | 4 bits | no disponible | variable | Apple Silicon (MLX) |

Frente al 2-bit original, este repack reduce los ficheros de pesos de 1,20 GB a 1,11 GB (un 20 % menos) sin cambios en los pesos ni en la calidad, a cambio de requerir mlx-ternary-pack como loader. Frente a cuantizaciones de 4 bits de modelos de tamano similar, ofrece menor huella de memoria pero con la incertidumbre de calidad propia de la cuantizacion ternaria, que no se cuantifica en benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Requiere Apple Silicon y la libreria mlx-ternary-pack; no funciona con mlx-lm o mlx-vlm estandar ni en GPU NVIDIA/AMD.
- La cuantizacion ternaria de 1,75 bits implica una perdida de precision potencialmente significativa frente a modelos en fp16 o 4 bits; no hay benchmarks publicados en esta ficha para evaluarla.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados, longitud de contexto y sesgos conocidos no estan documentados en la informacion proporcionada.
- El autor declara que los numeros de calidad del modelo original aplican sin cambios, pero no se aportan mediciones propias.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; se conservan los ficheros de licencia y aviso del modelo original.
- El recuento de parametros de 2B procede del nombre del modelo y no esta verificado; no debe inferirse VRAM exacta a partir de el.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-2B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Repositorio de la herramienta: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor: https://netprojects.com
