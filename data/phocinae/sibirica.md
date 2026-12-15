# Phocinae/Sibirica

## Resumen

Phocinae-Sibirica-v1 es un modelo discriminativo de toma de decisiones en chino desarrollado por Phocinae. No es un modelo generativo: recibe una linea por pregunta con un estado estructurado (`state` en JSON o cadena) y una lista de candidatos (`questions` de tipo `choice`, `score` o `noul`) y devuelve una distribucion de probabilidad sobre los candidatos junto con el argmax. Se compone de un backbone transformer bidireccional tipo MLM (d=384, L=26, 6 cabezas, vocabulario de 16.000 tokens, secuencia de 512) y una cabeza de decision tipada de 2 capas transformer con 3,70M de parametros, para un total de 55.869.697 parametros en fp32.

El modelo esta pensado para tareas de enrutamiento y seleccion de siguiente accion en dialogos orientados a tareas en chino, con un presupuesto de inferencia muy contenido (0,6 GB de repositorio, 58,1 MB en cuantizacion int8 weight-only). Su relevancia practica esta en el coste: sirve para puntuar candidatos en produccion con latencias de decenas o cientos de milisegundos en CPU y con probabilidades por candidato utiles para umbralizar y revisar manualmente. La distribucion es privada en el momento de redactar esta ficha: el autor indica que el repositorio esta subido a Hugging Face como privado y que la publicacion externa requiere aprobacion caso por caso.

La licencia declarada es Apache-2.0, pero el acceso publico no existe todavia, por lo que la disponibilidad efectiva es nula fuera del entorno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo MLM (backbone) + cabeza de decision tipada de 2 capas transformer |
| Parametros totales | 55.869.697 (backbone 52.170.624 + cabeza 3.699.073, fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_len=512`; `head_max_len=192` para pregunta y candidatos) |
| Tipos de cuantizacion | Weight-only int8 (paquete de 58,1 MB; no acelera la inferencia) |
| Idiomas soportados | Chino (zh); el ingles solo se uso como prueba de estres cross-domain y no esta validado |
| Licencia | Apache-2.0 (codigo, pesos y tokenizer) |
| Formato de pesos | PyTorch (libreria `pytorch`, `custom-code`); no se indica safetensors ni GGUF |
| Backbone | d=384, L=26, H=6, head_dim=64, FFN 1.536, V=16.000, RoPE theta=160.000, tied embeddings |
| Cabeza de decision | 2 capas transformer encoder (d=384, 6 cabezas, FFN 1.536, dropout 0.1), embedding de tipo de pregunta (3 clases), LayerNorm, Linear, GELU, Linear |
| Tokenizer | `tokenizer/sds16k.json` (V=16.000) |
| Entrada | Una linea por pregunta: `state` + `questions` (`choice` / `score` / `noul` con `criteria`) |
| Salida | `pred` + `probabilities` por candidato; no genera texto libre |
| Tamano del repositorio | 0,6 GB |
| Estado de publicacion | Repositorio privado `Phocinae/Sibirica`, tag `v1`; no publicado publicamente |

## Arquitectura y entrenamiento

El backbone es un transformer bidireccional con objetivo de modelado de lenguaje enmascarado (MLM), con 26 capas, dimension 384, 6 cabezas de atencion de 64 dimensiones, FFN de 1.536 (4x), vocabulario de 16.000 tokens con embeddings atados y RoPE con theta de 160.000. La cabeza de decision es un encoder transformer de 2 capas que incorpora un embedding de tipo de pregunta (tres clases: `choice`, `score`, `noul`) seguido de LayerNorm, una capa lineal, GELU y otra capa lineal que produce la puntuacion por candidato. El modelo se entrenó en dos fases: primero el backbone con MLM hasta el punto de control de 500M tokens, y despues se descongelaron las ultimas 4 capas del backbone junto con la cabeza durante 10 epocas. La semilla de entrega es la 44.

El autor declara que todos los pesos se entrenaron desde cero, sin destilacion ni herencia de pesos de terceros, y que las torres de vision y audio no participaron ni se entrenaron. No se detalla la composicion del corpus de entrenamiento mas alla de la referencia al conjunto `rows_train_commercial_core` y a un pipeline de renderizado de tres tipos de pregunta. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa; no aplica, al no ser un modelo generativo. La inferencia se ejecuta en fp32 con TF32 desactivado en los protocolos de evaluacion, y el autor reporta consistencia bit a bit entre CPU de 4 hilos y CUDA (max|delta p| = 0).

## Capacidades

- Puntuacion discriminativa de candidatos en una sola pasada: devuelve distribucion de probabilidad y argmax por pregunta, sin generar texto libre.
- Tres tipos de pregunta: `choice` (eleccion entre alternativas), `score` (puntuacion) y `noul` (sin opciones).
- Enrutamiento de siguiente accion en dialogos orientados a tareas en chino (`sg_action`, `da_nextact`).
- Gating de seguridad y valores en chino con dos opciones (`sg_gate`).
- Puntuacion y ordenacion por lotes en modo offline, con probabilidades por candidato aptas para umbralizacion y revision humana.
- Procesamiento de estados estructurados en JSON o cadena, con truncado por la cola cuando el estado excede los 512 tokens.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, planificacion, vision, audio ni generacion de codigo.

## Casos de uso

- Enrutamiento de siguiente accion en asistentes conversacionales en chino: el modelo recibe el estado de la conversacion y el menu de acciones disponibles y devuelve la accion con mayor probabilidad; es adecuado porque `sg_action` alcanza 0,9649 sobre la cara de evaluacion face3q.
- Gating de seguridad y valores: con dos candidatos (permitir o bloquear) el modelo logra 0,9758 en `sg_gate`; se usaria como primera capa de filtrado previa a revision humana, no como unico mecanismo de decision.
- Puntuacion offline de conjuntos de datos: al ser un modelo de 55,9M de parametros y 0,6 GB, permite reetiquetar o priorizar miles de casos en CPU; la cuantizacion int8 reduce el paquete a 58,1 MB con una perdida de 0,04 puntos porcentuales en face3q.
- Seleccion de respuesta en sistemas de dialogo con menu cerrado de 2 a 24 candidatos: el modelo esta entrenado para ese rango y devuelve probabilidades por candidato utiles para ranking.
- Filtrado previo en pipelines de moderacion en chino: se usa como clasificador rapido de bajo coste antes de un modelo mayor o de un revisor humano, aprovechando la latencia de 106,5 ms de mediana y 226,0 ms de p95 en CPU de 4 hilos.
- Clasificacion de intencion o siguiente paso en flujos de atencion al cliente con estado estructurado: encaja cuando el estado cabe en 512 tokens y las opciones son un menu conocido, con revision humana o respaldo aguas abajo.
- Evaluacion comparativa interna de cabezas de decision: el mismo `infer.py` sirve para dos configuraciones (Sibirica y Pagophilus), lo que permite medir el compromiso entre coste y precision antes de desplegar.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor. La metrica principal es face3q (n=17.317), con media de 3 semillas de 0,8874 y mejor semilla individual (s44, la entregada) de 0,8944.

| Metrica | n | Resultado | Notas |
|---|---:|---:|---|
| face3q (media 3 semillas) | 17.317 | 0,8874 | s42 0,8851 / s43 0,8827 / s44 0,8944 |
| face3q (s44, cabeza entregada) | 17.317 | 0,8944 | IC 95% [0,8898, 0,8990]; CE 0,7135; ECE 0,0782 |
| sg_gate | 7.317 | 0,9758 | Subconjunto de face3q |
| sg_action | 7.317 | 0,9649 | Subconjunto de face3q |
| da_nextact | 2.683 | 0,4801 | Subconjunto de face3q |
| longdoc_longstate | 818 | 0,4242 | IC 95% [0,3912, 0,4584]; CE 3,1213; ECE 0,4007 |
| JevBench-231 | 231 | 30,30% (70/231) | Cabeza historica T1-52M, no la s44; linea de azar 31,76% |
| DecisionBench | no disponible | no disponible | No evaluado en la cabeza s44 entregada |

Desglose por semilla (protocolo identico, fp32, TF32 desactivado):

| Semilla | face3q | da_nextact | longdoc |
|---|---:|---:|---:|
| s42 | 0,8851 | 0,4130 | 0,3790 |
| s43 | 0,8827 | 0,3839 | 0,3667 |
| s44 (entregada) | 0,8944 | 0,4801 | 0,4242 |
| Media 3 semillas | 0,8874 | 0,4257 | 0,3900 |

Rendimiento de inferencia declarado: en CPU de 4 hilos, un proceso, p50 de 106,5 ms y p95 de 226,0 ms. La cuantizacion int8 weight-only reduce el paquete a 58,1 MB con una caida de 0,04 puntos porcentuales en face3q y sin ganancia de velocidad. La curva de umbral de `sg_gate` sobre la cara proxy (n=7.317, no datos de cliente) muestra que al pasar el umbral de 0,50 a 0,99 la tasa de aprobacion va de 49,41% a 49,95%, la precision de aprobacion de 97,76% a 97,29%, la tasa de falsas aprobaciones de 2,20% a 2,69% y la exactitud global de 97,58% a 97,64%; la curva es practicamente plana.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en fp32 para 55,9M de parametros, mas activaciones; el repositorio completo ocupa 0,6 GB. En int8 el paquete baja a 58,1 MB.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para cualquier GPU consumer moderna. El autor valida ejecucion en CPU de 4 hilos y en CUDA con resultado identico bit a bit.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM libre; tambien en CPU.
- Opciones de despliegue: el autor proporciona `infer.py`, que solo depende de `torch`, `tokenizers` y `numpy` y no importa modulos del repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo discriminativo con codigo personalizado no son directamente aplicables.
- Latencia y throughput: p50 de 106,5 ms y p95 de 226,0 ms en CPU de 4 hilos, un proceso. No se publica throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | face3q (media 3 semillas) | Mejor semilla | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Phocinae-Sibirica-v1 | 55.869.697 | 512 | 0,8874 | 0,8944 | Apache-2.0 | Repositorio privado, no publicado |
| Phocinae-Pagophilus-v1 | 148.722.049 | 2.048 | 0,8906 | 0,8977 | Apache-2.0 | Repositorio privado, no publicado |
| Laya-FT (421M) | no disponible | no disponible | 0,8955 | no disponible | no disponible | no disponible |

El autor senala que Pagophilus-v1 (version principal, mismo autor) obtiene 0,8906 de media y 0,8977 en la mejor semilla, con DecisionBench de 0,2377 (cercano al azar) y JevBench-231 de 32,03% (74/231). La linea base Laya-FT de 421M alcanza 0,8955 en face3q; la diferencia de Pagophilus-v1 s44 frente a ella es de -0,23 puntos porcentuales con McNemar p=0,34, es decir, estadisticamente empatados. Sibirica-v1 s44 queda 0,11 puntos porcentuales por debajo de esa referencia, sin prueba de significacion realizada. No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks en ingles y en decision generica estan cerca de la linea de azar: JevBench-231 marca 30,30% (70/231; Wilson 95% [24,74%, 36,51%]) frente a una linea de azar de 31,76%. Ademas, esa cifra corresponde a una cabeza historica T1-52M y no se ha vuelto a ejecutar con la cabeza s44 entregada, por lo que no constituye una afirmacion de capacidad.
- DecisionBench no se ha evaluado en la cabeza s44 entregada. No se deben usar cifras de la cabeza historica ni del modelo hermano como si fueran de este modelo. En Pagophilus-v1 el resultado global es 0,2377 (5.682/23.900), cercano al azar, con `candidate_selection` en 0,1387 frente a una linea de azar de 0,1384. El modelo no debe usarse para benchmarks de decision en ingles o cross-domain.
- Las probabilidades son muy bimodales y estan sobreconfiadas. En la cara proxy de `sg_gate` (n=7.317, no datos de cliente) solo 70 filas caen entre 0,01 y 0,99, alrededor del 1%; la curva de umbral entre 0,50 y 0,99 es practicamente plana. No se puede presentar 0,5 ni ningun otro umbral como compromiso de tasa de escalado a humano. Si se necesita un rango de operacion amplio, hay que aplicar escalado de temperatura o calibracion de probabilidades y volver a trazar la curva sobre datos etiquetados del cliente.
- La evaluacion es de retencion en la misma distribucion, no de generalizacion entre generadores: las filas de entrenamiento y prueba de face3q no se solapan (interseccion de `src_row` igual a 0 y 0 entradas identicas token a token), pero ambas salen del corpus `rows_train_commercial_core` y se renderizan con el mismo pipeline de tres tipos de pregunta. Los valores 0,8874 y 0,8944 miden ajuste en distribucion y no deben extrapolarse a otro pipeline de construccion de preguntas ni a otro dominio de negocio.
- Sesgo de seleccion: el punto de control de 500M se eligio entre 200M, 500M y 970M usando face3q, y la semilla 44 se eligio como mejor semilla individual. La cifra de 0,8944 es optimista en unos +0,70 puntos porcentuales respecto a la media de 3 semillas.
- Solo chino: el ingles se uso unicamente como prueba de estres cross-domain y no esta validado.
- Ambito de aplicacion restringido: no sirve para QA abierto, generacion, resumen, traduccion, codigo, planificacion multi-paso, tool calling, orquestacion de agentes, seleccion entre conjuntos grandes de candidatos, comprension de documentos largos ni decisiones automatizadas de alto riesgo (medico, legal, credito, seguridad) sin revision humana.
- Requisitos de uso: la entrada debe caber en 512 tokens, el numero de candidatos debe estar en el rango de entrenamiento de 2 a 24, y debe existir revision humana o respaldo aguas abajo. Antes de pasar a dominios como tickets, aprobaciones o salud hay que volver a evaluar con un conjunto etiquetado local.
- La licencia Apache-2.0 cubre codigo, pesos y tokenizer, pero el modelo no esta publicado publicamente: el repositorio es privado y cada accion de publicacion externa requiere aprobacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Phocinae/Sibirica (repositorio privado, tag `v1`)
- Modelo hermano: https://huggingface.co/Phocinae/Pagophilus (referenciado en la model card como `Phocinae/Pagophilus`)
- No se han encontrado papers, blogs, repositorios de codigo adicionales ni demos en la informacion proporcionada.
