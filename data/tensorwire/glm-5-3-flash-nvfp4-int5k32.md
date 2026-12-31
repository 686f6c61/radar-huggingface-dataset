# tensorwire/GLM-5.3-Flash-nvfp4-int5k32

## Resumen

GLM-5.3-Flash-nvfp4-int5k32 es una cuantizacion del modelo multimodal GLM-5.3-Flash-NVFP4 de NVIDIA, realizada por el usuario tensorwire para su propio motor de inferencia, Tensorwire. El modelo original lo desarrolla Z.ai y es un modelo de imagen-texto a texto (pipeline `image-text-to-text`) con arquitectura `glm5_next`, que incluye 45 capas, torre de vision, cabeza de prediccion multi-token (MTP) y una mezcla de formatos de cuantizacion: NVFP4 para los expertos y capas feed-forward de las tres primeras capas, e int5k32 para el resto de lineales, router, output head y expertos de la capa draft.

El repositorio ocupa 189,19 GB y no publica el numero de parametros. La informacion disponible indica que la arquitectura es de tipo MoE (hay "expertos" y un "router"), pero no se especifica el total de parametros ni el numero de parametros activos. El contexto maximo, los idiomas soportados y los benchmarks tampoco figuran en la informacion proporcionada.

La relevancia de esta ficha es sobre todo practica: se trata de una cuantizacion de 5 bits (int5k32, 5,5 bits por peso) combinada con NVFP4 que solo puede cargarse con el motor Tensorwire. No es un GGUF para llama.cpp ni es cargable por transformers o vLLM en este layout, por lo que su utilidad fuera de ese motor es nula. Ademas, ni Z.ai ni NVIDIA han revisado los cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next; transformer con mezcla de expertos (MoE, inferida por la presencia de expertos y router), torre de vision y capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala FP8 E4M3 por grupo de 16 y escala FP32 por matriz) e int5k32 (5,5 bits por peso); F32, BF16 y F16 para tensores auxiliares |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (uno por capa: `L00000.safetensors` a `L00044.safetensors`, mas `skeleton.safetensors`, `vision.safetensors` y `mtp-draft-head/`) |
| Tamano del repositorio | 189,19 GB |
| Modelo base | nvidia/GLM-5.3-Flash-NVFP4 (revision 1d00738646cbb0c6d0a9eb403dac5f366f1473a7) |
| Libreria | tensorwire |

## Arquitectura y entrenamiento

La model card solo describe el layout y la cuantizacion, no el entrenamiento. La arquitectura `glm5_next` se compone de 45 capas, una torre de vision (`vision.safetensors`) y una cabeza de prediccion multi-token (`mtp-draft-head/`) con su propia copia del embedding y del output head, que el motor usa para proponer tokens (decodificacion especulativa interna). Hay evidencia de estructura MoE por la mencion a "expertos" y "router", pero no se indican el numero de expertos ni los parametros activos. No se publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion aplicada por tensorwire parte de `nvidia/GLM-5.3-Flash-NVFP4`. Los expertos y la parte feed-forward de las tres primeras capas conservan los codigos y escalas NVFP4 de NVIDIA, agrupando en un unico tensor los codigos y escalas de todos los expertos de una capa; se eliminan los `input_scale`. El resto de lineales, el router, el output head y los expertos de la capa draft se cuantizan a int5k32: cada fila se divide en grupos de 256 pesos, subdivididos en bloques de 32; cada peso es un entero de 5 bits, cada bloque tiene escala y minimo de 6 bits y cada grupo dos factores FP16. La torre de vision mantiene BF16. Los tensores de atencion `q_b_proj`, `kv_a_proj_with_mqa` y `kv_b_proj` se trocean por cabeza (`self_attn.heads.*`), y `q_b_proj` se multiplica por un factor fijo para adaptarse a la escala de atencion del motor; una parte de `kv_b_proj` se transpone.

## Capacidades

- Generacion de texto conversacional a partir de imagenes y texto (`image-text-to-text`), con plantilla de chat de Z.ai.
- Vision por imagen: torre de vision en BF16 que aporta representaciones visuales al modelo.
- Decodificacion especulativa mediante la capa MTP incluida en `mtp-draft-head/`.
- Razonamiento, codigo y matematicas: no verificable con la informacion disponible; los tags no lo especifican y no hay benchmarks asociados.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento: no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede recibir una imagen y una instruccion de texto y devolver una descripcion o extraccion de datos, siempre que el despliegue se haga con el motor Tensorwire.
- Asistente conversacional multimodal: via plantilla `chat_template.jinja` de Z.ai, se pueden mantener turnos con imagen y texto.
- Integracion en un pipeline propio con decodificacion especulativa: la capa MTP incluida permite acelerar la generacion dentro del motor Tensorwire.
- Pruebas de cuantizacion y del formato int5k32: util para investigar la calidad de la cuantizacion de 5 bits frente al modelo NVFP4 original.
- Hoja de ruta para reexportar a GGUF u otros formatos: el repositorio sirve de referencia del layout de capas y del troceado por cabeza de las matrices de atencion.
- Escenarios de investigacion sobre modelos MoE multimodales cuantizados: si se dispone del motor, se pueden auditar diferencias de respuesta frente al original, aunque no se documentan metricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente de que las puntuaciones de la tarjeta original pertenecen a los pesos originales en el software del fabricante, no a este repositorio.

## Requisitos de hardware

- El repositorio pesa 189,19 GB; la VRAM necesaria para cargar todos los pesos en un unico dispositivo es, como minimo, de ese orden (mas overhead del runtime).
- GPU recomendadas: no disponible. No se publica asignacion a modelos concretos como A100, H100 o RTX 4090.
- Consumer GPU: no disponible; el tamano del repositorio (189,19 GB) es claramente superior a la VRAM de cualquier GPU de consumo convencional.
- Opciones de despliegue: solo el motor Tensorwire. Llama.cpp (no es GGUF), transformers y vLLM no pueden cargar este layout como modelo; para esos, la model card remite al repositorio original `nvidia/GLM-5.3-Flash-NVFP4`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Licencia | Cargable en |
|---|---|---|---|---|---|
| tensorwire/GLM-5.3-Flash-nvfp4-int5k32 | GLM-5.3-Flash (imagen-texto) | NVFP4 + int5k32 mixto | no disponible | MIT | Solo motor Tensorwire |
| nvidia/GLM-5.3-Flash-NVFP4 | GLM-5.3-Flash (imagen-texto) | NVFP4 | no disponible | MIT | No disponible en la informacion |
| zai-org/GLM-5.3-Flash | GLM-5.3-Flash (imagen-texto) | No disponible | no disponible | MIT | No disponible en la informacion |

No se dispone de datos de parametros ni de rendimiento de los modelos anteriores en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia total del motor Tensorwire: transformers y vLLM no cargan este layout; llama.cpp no es compatible porque no es GGUF.
- Cuantizacion de 5 bits: la model card advierte de que los pesos int5k32 son cercanos a los originales, pero no iguales, y las respuestas pueden diferir.
- Sin revision por parte de los fabricantes: ni Z.ai ni NVIDIA han revisado los cambios de tensorwire.
- Faltan `processor_config.json` y, en general, no se publican parametros totales, activos, contexto, idiomas ni benchmarks.
- No hay informacion sobre sesgos, alucinacion o capacidad multilingue; aplican las advertencias de la tarjeta original, que no se detallan aqui.
- Licencia MIT, sin restricciones comerciales declaradas; el archivo `LICENSE` proviene de zai-org/GLM-5.3-Flash.
- El repositorio no tiene descargas ni "likes" y se creo el mismo dia de la consulta; es un artefacto sin validacion de la comunidad.
- El recuento de parametros no esta verificado; no se debe inferir el tamano del modelo ni la VRAM a partir de las etiquetas de tamano.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/tensorwire/GLM-5.3-Flash-nvfp4-int5k32
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4
- Repositorio de Z.ai (referencia para plantilla de chat y licencia): https://huggingface.co/zai-org/GLM-5.3-Flash
