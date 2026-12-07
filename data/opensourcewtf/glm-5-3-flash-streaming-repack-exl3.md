# OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3

## Resumen

GLM-5.3-Flash-streaming-repack-exl3 es un repositorio de cuantizaciones EXL3 de GLM-5.3-Flash, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Z.ai (zai-org). El repositorio lo mantiene OpensourceWTF (David Tai) y no contiene pesos nuevos: son cuatro repacks de las cuantizaciones autocuadradas de turboderp, reorganizadas para que mlx-serve pueda hacer streaming de los expertos enrutados desde el SSD de un Mac con Apple Silicon. El objetivo es ejecutar un modelo MoE de gran tamano en hardware de consumo con memoria unificada limitada, manteniendo en RAM solo una parte de los expertos de cada capa.

El repositorio ofrece cuatro ramas con distintos bits por peso (2.10, 2.60, 3.10 y 4.10 bpw) y tamanos de 88.31 GB a 167.85 GB. La rama recomendada para un Mac de 128 GB es sc_3.10bpw (128.07 GB, KLD 0.0574), que decodifica a 40.95 tok/s con prompt de 16K. Las mediciones publicadas se hicieron en un Apple M5 Max de 128 GB.

La relevancia actual es doble: por un lado, demuestra que es viable servir un MoE de gran escala en un solo equipo de consumo mediante streaming de expertos; por otro, advierte de que el despliegue requiere compilar mlx-serve desde `main` (commit `c1e256ad` o posterior) y dos plugins desde fuente, porque ninguna release incluye aun los hooks necesarios. Los datos de arquitectura del modelo base (parametros, contexto, idiomas) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) segun tags; detalles del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | evaluado hasta 256K en las mediciones del autor; limite oficial no disponible |
| Tipos de cuantizacion | EXL3-SC (self-calibrated) en 2.10, 2.60, 3.10 y 4.10 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 repack para streaming en mlx-serve (no safetensors ni GGUF) |
| Tamano del repositorio | 493.1 GB (cuatro ramas) |
| Tamano por rama | 88.31 GB (2.10 bpw), 109.04 GB (2.60 bpw), 128.07 GB (3.10 bpw), 167.85 GB (4.10 bpw) |
| Modelo base | turboderp/GLM-5.3-Flash-exl3 (cuantizacion de zai-org/GLM-5.3-Flash) |
| Libreria | mlx-serve |
| Hardware de referencia | Apple M5 Max, 128 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con arquitectura Mixture of Experts, segun los tags del repositorio (`moe`, `glm5_next`). No se dispone de informacion sobre el numero de parametros totales y activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si emplea innovaciones como atencion lineal o decodificacion especulativa.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el despliegue: el repack reorganiza los pesos EXL3 de turboderp para que mlx-serve pueda hacer streaming de los expertos enrutados desde el SSD. En cada capa hay 288 expertos; el numero que permanece en memoria depende de la rama y del prompt. Con 16K de contexto, sc_4.10bpw retiene 160 expertos por capa, sc_3.10bpw retiene 221, sc_2.60bpw retiene 264 y sc_2.10bpw retiene los 288. El autor no volvio a cuantizar ni modifico ningun byte de los pesos: solo cambio el layout de ficheros. La calidad se mide con la divergencia KL media de turboderp frente al modelo original, con un suelo de ruido de 0.01378.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation.
- Razonamiento y codigo: el README enlaza una medicion de HumanEval pass@1 con sc_3.10bpw en una build combinada anterior de los plugins, lo que indica capacidad de generacion de codigo, aunque el resultado numerico no se incluye en la informacion disponible.
- Contexto largo: el autor mide prefill y decode con prompts de 16K y 256K, lo que confirma manejo de ventanas de contexto extensas en la practica.
- Streaming de expertos: capacidad de despliegue especifica de este repack, no del modelo en si; permite ejecutar el MoE con memoria unificada limitada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en un Mac de 128 GB: usar la rama sc_3.10bpw con mlx-serve permite decodificar a 40.95 tok/s con prompt de 16K, aprovechando el streaming de expertos para no cargar los 128 GB completos en RAM.
- Analisis de documentos largos: con prompts de hasta 256K tokens y una decodificacion de 28.55 tok/s en sc_3.10bpw, el modelo sirve para resumir o extraer informacion de contratos, informes o codigo extenso en un solo paso.
- Prototipado de agentes en local: el contexto largo y la generacion de codigo permiten iterar sobre pipelines multi-paso sin depender de APIs externas, siempre que se compile mlx-serve desde `main` y los plugins.
- Experimentacion con cuantizacion extrema: las cuatro ramas permiten comparar el compromiso entre calidad (KLD de 0.0288 a 0.1570) y velocidad (21.10 a 50.40 tok/s a 16K) en el mismo hardware.
- Evaluacion de tecnicas de streaming de expertos: util para investigadores que quieran medir el efecto del bank fit y del numero de expertos en memoria sobre la latencia y el throughput.
- Generacion de codigo asistida en estaciones de trabajo Apple Silicon: con HumanEval pass@1 medido por el autor en una build anterior, el modelo puede emplearse para autocompletar y explicar codigo en local, con la salvedad de que el rendimiento depende de la build.
- Docencia y demos de modelos MoE: el repositorio permite mostrar en un unico equipo como un MoE enruta expertos y como el streaming desde SSD afecta al rendimiento.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M5 Max de 128 GB, decodificacion greedy, media de dos ejecuciones con `max_tokens` 1024. Valores en tok/s.

| Rama | Prefill 16K, por defecto | Prefill 16K, int8=4 | Decode 16K | Prefill 256K, por defecto | Prefill 256K, int8=4 | Decode 256K |
|---|---:|---:|---:|---:|---:|---:|
| sc_4.10bpw | 1.174 | 1.536 | 21,10 | 970,5 | 1.219 | 16,40 |
| sc_3.10bpw | 1.191 | 1.588 | 40,95 | 1.017 | 1.321 | 28,55 |
| sc_2.60bpw | 1.194 | 1.588 | 46,90 | 1.022 | 1.334 | 34,30 |
| sc_2.10bpw | 1.215 | 1.615 | 50,40 | 1.038 | 1.361 | 36,45 |

Tiempo hasta el primer token con prompt de 1K: de 1,24 s (sc_2.10bpw) a 6,38 s (sc_4.10bpw). El modo int8=4 solo acelera el prefill (alrededor de un tercio a 16K) y produce texto distinto, por lo que no se recomienda por defecto.

Calidad (KLD media de turboderp frente al modelo original, suelo de ruido 0.01378):

| Rama | bpw | Tamano | KLD |
|---|---:|---:|---:|
| sc_4.10bpw | 4,10 | 167,85 GB | 0,0288 |
| sc_3.10bpw | 3,10 | 128,07 GB | 0,0574 |
| sc_2.60bpw | 2,60 | 109,04 GB | 0,0929 |
| sc_2.10bpw | 2,10 | 88,31 GB | 0,1570 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible. La unica referencia a HumanEval es un enlace a un README de plugin sin cifra incluida.

## Requisitos de hardware

- Memoria: el autor solo probo un Apple M5 Max con 128 GB de memoria unificada; no hace recomendaciones para equipos con menos memoria.
- VRAM/memoria unificada estimada: la rama sc_3.10bpw ocupa 128,07 GB en disco, pero solo una parte de los expertos reside en memoria (221 de 288 por capa a 16K). El resto se lee del SSD en streaming.
- GPU recomendadas: Apple Silicon de clase M5 (M5 Max de 128 GB es la referencia medida). No hay datos para A100, H100 ni RTX 4090, ya que el formato EXL3 repack esta pensado para mlx-serve.
- GPU de consumo: el modelo no cabe completo en ninguna GPU de consumo; el enfoque de streaming esta disenado para memoria unificada de Apple Silicon.
- Despliegue: mlx-serve compilado desde `main` en el commit `c1e256ad` o posterior, mas dos plugins compilados desde fuente. Ninguna release de mlx-serve incluye aun los hooks de plugin.
- Latencia y throughput: 21,10 a 50,40 tok/s en decode a 16K y 16,40 a 36,45 tok/s a 256K, segun rama. El bank fit medido por el autor no se aplica a otras builds, por lo que el rendimiento en una build distinta sera probablemente menor; no se ha cuantificado cuanto.
- Almacenamiento: se necesita espacio para la rama elegida (88 a 168 GB) y un SSD con suficiente ancho de banda, ya que el streaming de expertos depende de la lectura desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash (original, zai-org) | no disponible | no disponible | safetensors (presumible) | no disponible | Hugging Face |
| turboderp/GLM-5.3-Flash-exl3 | no disponible | no disponible | EXL3 (exllamav3) | no disponible | Hugging Face |
| Este repack (OpensourceWTF) | no disponible | evaluado hasta 256K | EXL3 repack para mlx-serve | MIT | Hugging Face, requiere build desde fuente |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El despliegue no es plug-and-play: requiere compilar mlx-serve desde `main` (`c1e256ad` o posterior) y dos plugins desde fuente; ninguna release oficial incluye los hooks.
- El bank fit medido por el autor no se aplica a otras builds; en una build distinta el servidor mantiene menos expertos en memoria y el decode sera probablemente mas lento, sin cuantificar.
- La herramienta que genera un bank fit para una build propia no esta publicada, por lo que no se puede reproducir la planificacion de memoria del autor.
- Solo se probo un Apple M5 Max de 128 GB; no hay datos para equipos con menos memoria ni para GPUs NVIDIA.
- El modo int8=4 acelera el prefill pero produce texto distinto al modo por defecto; no debe activarse si se requiere consistencia.
- La KLD se midio con exllamav3 sobre los ficheros de turboderp, no a traves de los kernels de mlx-serve; la calidad efectiva en mlx-serve no esta medida.
- No se publica perplexity de estas ramas.
- La rama sc_2.10bpw tiene una KLD de 0.1570, muy por encima del suelo de ruido (0.01378), lo que implica una degradacion de calidad notable.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de uso comercial mas alla de la licencia MIT del repositorio; la licencia del modelo base debe verificarse por separado.
- El repositorio tiene 60 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El autor pide atribuir a turboderp el trabajo de cuantizacion; los pesos no son originales de OpensourceWTF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3
- Modelo base en Hugging Face: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Rama sc_4.10bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_4.10bpw
- Rama sc_3.10bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_3.10bpw
- Rama sc_2.60bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_2.60bpw
- Rama sc_2.10bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_2.10bpw
- Rama sc_4.10bpw de turboderp: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3/tree/sc_4.10bpw
- Rama sc_3.10bpw de turboderp: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3/tree/sc_3.10bpw
- Rama sc_2.60bpw de turboderp: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3/tree/sc_2.60bpw
- Rama sc_2.10bpw de turboderp: https://huggingface.co/turboderp/GLM-5.3-Flash-exl3/tree/sc_2.10bpw
- mlx-serve: https://github.com/ddalcu/mlx-serve
- exllamav3: https://github.com/turboderp-org/exllamav3
- README del plugin turboexl3_glm53f: https://github.com/CommunityServe/plugins/blob/03d2fd696d3048ecf1f3cba7118cd397f82ce19a/plugins/turboexl3_glm53f/README.md#exactness
