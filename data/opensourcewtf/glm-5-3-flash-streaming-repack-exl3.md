# OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3

## Resumen

GLM-5.3-Flash-streaming-repack-exl3 es un repositorio de cuantizaciones EXL3 de GLM-5.3-Flash (modelo de zai-org) reempaquetadas para su uso con mlx-serve sobre Apple Silicon. Lo publica OpensourceWTF (David Tai), que no cuantiza de nuevo: parte de las cuantizaciones autocalibradas EXL3-SC que turboderp genera con exllamav3 y publica en turboderp/GLM-5.3-Flash-exl3, y solo reorganiza los ficheros para que mlx-serve pueda hacer streaming de los expertos enrutados desde el SSD de un Mac de clase M5. El repositorio contiene cuatro ramas con distintos bits por peso (2.10, 2.60, 3.10 y 4.10 bpw) y un tamano total de 493,1 GB.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 288 expertos por capa, segun los datos de retencion de expertos en memoria que publica el autor. La innovacion del repositorio no esta en los pesos sino en el empaquetado: permite ejecutar un modelo de gran tamano en un equipo con memoria unificada limitada manteniendo en RAM solo una parte de los expertos y leyendo el resto desde disco. La rama recomendada para un Mac de 128 GB es sc_3.10bpw, con 128,07 GB de ficheros y una divergencia KL media de 0,0574 frente al modelo original.

La relevancia actual es que demuestra inferencia viable de un MoE de gran escala en hardware de consumo Apple, con velocidades de decodificacion de 16,40 a 50,40 tok/s segun rama y longitud de contexto. La contrapartida es que requiere compilar mlx-serve desde `main` (commit `c1e256ad` o posterior) y dos plugins desde fuente, ya que ninguna release incluye los hooks necesarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 288 expertos por capa (segun retencion en memoria publicada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (medido a 256K de prompt) |
| Tipos de cuantizacion | EXL3-SC autocalibrada en 2.10, 2.60, 3.10 y 4.10 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 reempaquetado para mlx-serve (streaming de expertos); no safetensors ni GGUF |
| Tamano del repositorio | 493,1 GB (suma de las cuatro ramas) |
| Tamano por rama | sc_4.10bpw: 167,85 GB; sc_3.10bpw: 128,07 GB; sc_2.60bpw: 109,04 GB; sc_2.10bpw: 88,31 GB |
| Libreria de inferencia | mlx-serve (con plugins turboexl3_glm53f) |
| Hardware objetivo | Apple Silicon, M5 Max con 128 GB de memoria unificada |
| Modelo base | turboderp/GLM-5.3-Flash-exl3 (cuantizacion de zai-org/GLM-5.3-Flash) |

## Arquitectura y entrenamiento

El modelo original GLM-5.3-Flash es un transformer MoE con 288 expertos enrutados por capa. El repositorio no aporta datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion no esta disponible en el material consultado. Lo que si documenta es el proceso de cuantizacion: turboderp aplica su serie EXL3-SC (self-calibrated) con exllamav3, que calibra los pesos por capa para minimizar la divergencia KL respecto al modelo original. Las cuatro ramas publicadas corresponden a 2.10, 2.60, 3.10 y 4.10 bpw, con una divergencia KL media de 0,1570, 0,0929, 0,0574 y 0,0288 respectivamente, medida por turboderp sobre una traza autogenerada de 28.154 tokens de entrada y 45.470 de salida, con un suelo de ruido de 0,01378.

La innovacion tecnica del reempaquetado es el streaming de expertos: mlx-serve mantiene en memoria solo un subconjunto de los 288 expertos de cada capa y lee el resto desde el SSD conforme el router los selecciona. En la rama sc_4.10bpw, a 16K de contexto, se retienen 160 expertos por capa en memoria; en sc_3.10bpw, 221; en sc_2.60bpw, 264; y en sc_2.10bpw, los 288. Esto explica la relacion inversa entre calidad y velocidad: las ramas mas comprimidas caben mas en RAM y leen menos de disco, de ahi que decodifiquen mas rapido pese a tener mayor KLD. El autor indica que el prefill con int8 opcional (`int8=4`) acelera el prefill aproximadamente un tercio a 16K, pero produce texto distinto, por lo que no es el modo por defecto.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y contexto de hasta 256K tokens.
- Razonamiento y generacion de codigo heredados del modelo base GLM-5.3-Flash (el repositorio no detalla capacidades especificas adicionales).
- Procesamiento de prompts largos: se han medido prefill y decodificacion a 16K y 256K de contexto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Inferencia en Apple Silicon con memoria unificada mediante streaming de expertos desde SSD.

## Casos de uso

- Inferencia local de un MoE de gran escala en un Mac de 128 GB: usar la rama sc_3.10bpw con mlx-serve permite ejecutar el modelo sin GPU dedicada, manteniendo 221 de los 288 expertos por capa en memoria y leyendo el resto del SSD, con 40,95 tok/s de decodificacion a 16K.
- Procesamiento de documentos largos: con contexto de 256K tokens, el modelo puede analizar contratos, informes o bases de codigo extensas en una sola pasada, a 28,55 tok/s de decodificacion en sc_3.10bpw.
- Prototipado e investigacion en entornos sin acceso a clústeres: la licencia MIT y el formato abierto permiten experimentar con cuantizaciones de distinta calidad (2.10 a 4.10 bpw) para estudiar el compromiso entre KLD y velocidad.
- Evaluacion comparativa de tecnicas de cuantizacion: las cuatro ramas con KLD documentada (0,0288 a 0,1570) sirven para medir el impacto de la compresion en tareas concretas sobre el mismo hardware.
- Generacion de codigo en local para desarrolladores con Mac: la rama sc_2.10bpw, que retiene los 288 expertos en memoria, ofrece 50,40 tok/s a 16K, adecuada para autocompletado interactivo sin depender de la nube.
- Despliegue de bajo coste en estaciones de trabajo Apple: al no requerir GPU dedicada, el modelo puede servir como backend de generacion de texto en un equipo de escritorio con 128 GB de memoria unificada.
- Analisis de trazas y textos autogenerados: el propio autor uso una traza de 28.154 tokens de entrada y 45.470 de salida para calibrar la cuantizacion, un escenario reproducible para tareas de dominio especifico.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Apple M5 Max con 128 GB, decodificacion greedy, `max_tokens` 1.024, media de dos ejecuciones (tok/s):

| Rama | Prefill 16K, defecto | Prefill 16K, int8=4 | Decode 16K | Prefill 256K, defecto | Prefill 256K, int8=4 | Decode 256K |
|---|---:|---:|---:|---:|---:|---:|
| sc_4.10bpw | 1.174 | 1.536 | 21,10 | 970,5 | 1.219 | 16,40 |
| sc_3.10bpw | 1.191 | 1.588 | 40,95 | 1.017 | 1.321 | 28,55 |
| sc_2.60bpw | 1.194 | 1.588 | 46,90 | 1.022 | 1.334 | 34,30 |
| sc_2.10bpw | 1.215 | 1.615 | 50,40 | 1.038 | 1.361 | 36,45 |

Tiempo hasta el primer token a 1K de prompt: de 1,24 s (sc_2.10bpw) a 6,38 s (sc_4.10bpw).

Calidad (KLD media de turboderp frente al modelo original, suelo de ruido 0,01378):

| Rama | bpw | Tamano | KLD |
|---|---:|---:|---:|
| sc_4.10bpw | 4,10 | 167,85 GB | 0,0288 |
| sc_3.10bpw | 3,10 | 128,07 GB | 0,0574 |
| sc_2.60bpw | 2,60 | 109,04 GB | 0,0929 |
| sc_2.10bpw | 2,10 | 88,31 GB | 0,1570 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, salvo una referencia del README del plugin turboexl3_glm53f a HumanEval pass@1 con sc_3.10bpw sobre una build combinada anterior (2026-11-11), cuyo valor no se incluye en el material consultado.

## Requisitos de hardware

- Memoria unificada: 128 GB es el unico configuracion medida (Apple M5 Max). El autor no ha probado Macs con menos memoria y no hace recomendaciones para ellas.
- VRAM estimada: no aplica en el sentido tradicional; el modelo usa memoria unificada y streaming desde SSD. La rama sc_3.10bpw ocupa 128,07 GB en disco y retiene 221 de 288 expertos por capa en memoria a 16K.
- GPU recomendadas: Apple Silicon de clase M5 Max con 128 GB. No hay datos para A100, H100 ni RTX 4090, ya que el formato EXL3 reempaquetado y mlx-serve estan orientados a Apple Silicon.
- Cabe en GPU de consumo: si, en un Mac con memoria unificada suficiente (128 GB medidos); no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: mlx-serve compilado desde `main` en el commit `c1e256ad` o posterior, mas los plugins turboexl3_glm53f y el segundo plugin citado, ambos desde fuente. No hay release de mlx-serve con los hooks necesarios.
- Latencia y throughput: 16,40 a 50,40 tok/s de decodificacion a 16K y 256K segun rama; prefill de 970,5 a 1.615 tok/s; TTFT de 1,24 a 6,38 s a 1K de prompt.
- Advertencia: el plan de memoria medido por el autor (bank fit) no se aplica a otras builds, por lo que en una build distinta el servidor retendra menos expertos en memoria y la decodificacion sera probablemente menor. El autor no ha publicado la herramienta que genera ese plan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-streaming-repack-exl3 (este) | no disponible (MoE, 288 expertos/capa) | 256K | EXL3-SC 2.10-4.10 bpw, reempaquetado para mlx-serve | MIT | Hugging Face, requiere mlx-serve desde fuente |
| turboderp/GLM-5.3-Flash-exl3 | mismo modelo base | no disponible | EXL3-SC 2.10-4.10 bpw para exllamav3 | no disponible en la informacion | Hugging Face, para exllamav3 |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | pesos originales | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en el material consultado, por lo que no es posible una comparacion cuantitativa de calidad o velocidad mas alla de la KLD frente al modelo original.

## Limitaciones y advertencias

- Requiere compilar mlx-serve desde `main` (commit `c1e256ad` o posterior) y dos plugins desde fuente; ninguna release oficial incluye los hooks necesarios.
- El plan de memoria (bank fit) medido por el autor no es portable a otras builds; en una build distinta se retienen menos expertos y la decodificacion sera probablemente menor, sin cuantificar.
- La herramienta que genera el bank fit para una build propia no esta publicada.
- Solo se ha medido en un Apple M5 Max con 128 GB; no hay datos para Macs con menos memoria ni para GPUs discretas.
- El modo int8 (`int8=4`) acelera el prefill pero produce texto distinto al modo por defecto; no es equivalente en calidad.
- La KLD la midio turboderp con exllamav3 sobre sus ficheros, no a traves de mlx-serve; el autor no ha medido KLD en su propio runtime.
- No se publica perplejidad de las ramas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base en el material consultado.
- La licencia MIT del repositorio cubre el reempaquetado; conviene verificar la licencia del modelo base zai-org/GLM-5.3-Flash antes de uso comercial.
- El repositorio pesa 493,1 GB en total; descargar una sola rama requiere entre 88,31 y 167,85 GB de disco.
- Solo 64 descargas y 2 likes en el momento de la consulta: ecosistema pequeno y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3
- Rama sc_4.10bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_4.10bpw
- Rama sc_3.10bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_3.10bpw
- Rama sc_2.60bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_2.60bpw
- Rama sc_2.10bpw: https://huggingface.co/OpensourceWTF/GLM-5.3-Flash-streaming-repack-exl3/tree/sc_2.10bpw
- Modelo base (cuantizaciones de turboderp): https://huggingface.co/turboderp/GLM-5.3-Flash-exl3
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- exllamav3: https://github.com/turboderp-org/exllamav3
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Plugin turboexl3_glm53f: https://github.com/CommunityServe/plugins/blob/03d2fd696d3048ecf1f3cba7118cd397f82ce19a/plugins/turboexl3_glm53f/README.md
