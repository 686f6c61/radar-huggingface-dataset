# pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP

## Resumen

Agent-Venus-125BA6B-oQ4h-Vision-MTP es una conversion cuantizada del modelo Agent-Venus-125BA6B de inclusionAI, realizada por el usuario pastashrimps para su uso con oMLX sobre Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con 125.000 millones de parametros totales y 6.000 millones activos por token, que procesa entradas de imagen y texto y cuenta con capacidades de uso de herramientas (tool calling) y prediccion multi-token (MTP) nativa.

El problema que resuelve esta conversion es permitir ejecutar un modelo de razonamiento y vision de 125B en memoria unificada de equipos con Apple Silicon, sin recurrir a GPUs dedicadas y sin perder capas, expertos ni la torre de vision del modelo original. El repositorio ocupa 107,6 GB en disco, con pesos convertidos de BF16 a formatos oQ4h y Trellis V2 en 20 shards de safetensors.

Es relevante ahora porque la cuantizacion a 4 bits de un MoE de este tamano, combinada con decodificacion especulativa mediante una capa draft propia, permite obtener tasas de decodificacion de 136,8 tokens por segundo en un M5 Ultra con 256 GiB de memoria unificada, manteniendo un rendimiento competitivo en tareas de razonamiento matematico (95,91% en GSM8K) y de uso de herramientas. Su contexto configurado alcanza las 262.144 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de vision y capa draft para prediccion multi-token |
| Parametros totales | 125.000 millones (125BA6B) |
| Parametros activos | 6.000 millones por token |
| Longitud de contexto | 262.144 posiciones configuradas; probado hasta 65.014 tokens de prompt |
| Tipos de cuantizacion | 4 bits (oQ4h, formato Trellis V2); torre de vision en BF16; cabeza draft cuantizada (opcional BF16) |
| Idiomas soportados | Ingles y chino (segun la model card); el tag de idiomas solo lista en y zh |
| Licencia | qwen-community-1.0 (registrada como "other") |
| Formato de pesos | safetensors (20 shards); libreria mlx (oMLX) |
| Tamano del repositorio | 107,6 GB en disco; 30 archivos de carga suman 107.607.948.697 bytes (100,22 GiB) |
| Modelo base | inclusionAI/Agent-Venus-125BA6B |
| Pipeline | image-text-to-text |
| Descargas y likes | 91 descargas, 1 like |
| Fecha de creacion | 2026-12-28 |

Nota: los parametros se indican segun la model card; el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 125.000 millones de parametros totales y 6.000 millones activos por token. Incluye una torre de vision que procesa imagenes (pipeline image-text-to-text) y una capa draft propia para prediccion multi-token (MTP), que permite decodificacion especulativa nativa. La conversion para oMLX conserva todas las capas y expertos, la torre de vision, la plantilla de chat original y la capa draft del modelo.

La cuantizacion transforma los 163 shards originales en BF16 a 20 shards de safetensors, con una reduccion de almacenamiento del 70,1% (de 360,00 GB a 107,58 GB). Los expertos enrutados y el bloque PLE (embedding por posicion) permanecen en memoria unificada. La model card no detalla la composicion del dataset de entrenamiento seguro ni si hubo RLHF o DPO; esos datos corresponden al informe tecnico del equipo Venus (arXiv:2612.39625), que describe sus propios checkpoints y no se ha verificado para esta conversion.

## Capacidades

- Generacion de texto y razonamiento: verificada en GSM8K con 1.265 aciertos de 1.319 preguntas (95,91%) sin ejemplos, con thinking desactivado y MTP activado.
- Vision: procesamiento de imagen y texto (image-text-to-text). Verificada lectura de cabeceras en grafico; no se probo video ni control de escritorio.
- Tool calling y function calling: seguimiento de una secuencia de ocho llamadas con recibo correcto en 10 de 10 ejecuciones con la cabeza incluida y profundidad por defecto.
- Agentes y razonamiento multi-paso: admite plantilla de chat con modo thinking y nivel configurable (por defecto `xhigh`, con opcion `medium`).
- Decodificacion especulativa: capa draft nativa (Lightning MTP) con maximo adaptativo recomendado de 3.
- Capacidades multilingues: ingles y chino segun los metadatos; no se documentan otras lenguas.
- Reparacion de codigo: en tareas de correccion de dos archivos Python evaluadas sobre 162 entradas enteras, resolvio consistentemente 4 de 5 tareas con thinking desactivado; la restante (calculo de impuestos) se resolvio con `xhigh`.
- Prompt largo: contexto de 262.144 posiciones; probado hasta 65.014 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 posiciones de contexto, aunque las pruebas del autor se limitaron a 65.014 tokens; su ventana amplia permite mantener historial extenso y documentacion adjunta en una misma sesion.
- Agentes de uso de herramientas: la verificacion de una secuencia de ocho llamadas con recibo correcto en 10 de 10 ejecuciones indica que es adecuado para pipelines de agentes que encadenan function calling y deben conservar el estado de la transaccion.
- Automatizacion de reparacion de codigo en CI/CD: la prueba de correccion de expresiones Python en dos archivos con 162 entradas y MTP activado muestra utilidad para tareas acotadas de arreglo de codigo, con la precaucion de revisar aritmetica de porcentajes dado el fallo en la tarea de impuestos.
- Razonamiento matematico asistido: el 95,91% en GSM8K sin ejemplos lo hace apto para resolucion de problemas aritmeticos de nivel escolar en entornos locales con Apple Silicon.
- Analisis de imagenes y documentos visuales: con la torre de vision activa y Trust Remote Code desactivado, puede leer textos en imagenes; las pruebas del autor son basicas (lectura de dos cabeceras en un grafico) y no cubren OCR complejo ni video.
- Asistente local en Apple Silicon: presupuesto de memoria de 102,58 GiB pico ejecutando Venus solo en un M5 Ultra de 256 GiB, con 136,8 tokens/s de decodificacion y 215 ms de mediana hasta el primer token, lo que permite uso interactivo en estacion de trabajo Mac.
- Extraccion de datos de inventarios largos: el config admite prompts largos; el autor realizo pruebas de recuperacion hasta 65.014 tokens, con la advertencia de que un fallo de split de filas provoco un numero erroneo (792351 en lugar de 792), lo que obliga a validar los resultados.

## Benchmarks y rendimiento

| Benchmark / prueba | Resultado | Condiciones |
|---|---|---|
| GSM8K (split test completo, 1.319 preguntas) | 1.265/1.319 correctas (95,91%) | Un intento por pregunta, sin ejemplos, thinking desactivado, MTP activado; 52 enteros erroneos y 2 respuestas decimales contadas como fallos |
| Reparacion de dos archivos Python (5 tareas, 162 entradas enteras) | 4/5 consistentes | Thinking desactivado; la tarea fallida (impuestos, 75% en lugar de 7,5%) se resolvio con `xhigh`, 4 de 4 repeticiones correctas con profundidad por defecto |
| Secuencia de 8 llamadas a herramientas | 10/10 ejecuciones con recibo correcto | Cabeza incluida, profundidad por defecto |
| Lectura de imagen (grafico Agent-Venus) | Lee ambas cabeceras | Prueba basica; no se probo video ni control de escritorio |
| Recuperacion en prompt largo | Probado hasta 65.014 tokens | Un fallo por corte accidental de fila en la entrada, corregido y repetido |
| Velocidad (Victoria sola, 30 tareas, M5 Ultra 256 GiB) | 29,28 s de tiempo total; mediana 215 ms al primer token; 136,8 tok/s de decodificacion; 1.013/1.082 drafts aceptados; 102,58 GiB pico de Metal | Ejecuciones en caliente sobre prompts cortos y repetitivos |
| Velocidad (Victoria con 5 workers Nano 95B en paralelo) | 106,73 s; mediana 320 ms; 58,7 tok/s; 1.012/1.083 drafts aceptados; 158,22 GiB pico | Los workers compartian un modelo Nano 95B; la memoria incluye todo lo cargado |
| GSM8K (ejecucion separada) | Mediana de 4,14 s por respuesta; 18,6 tokens/s de salida extremo a extremo | Incluye prefill y overhead HTTP local, con la Mac realizando otras tareas |
| Cabeza draft BF16 frente a cuantizada | 27 aciertos en 32 lotes con workers activos en ambas; 123,88 s frente a 123,25 s | Diferencia insuficiente para considerarla victoria de velocidad; BF16 cuesta 3,45 GiB adicionales |

No se realizaron comparaciones de calidad frente al modelo base BF16 completo: el autor indica que no puede dar delta de calidad frente al original y que los resultados del equipo Venus corresponden a sus propios checkpoints. No se han publicado resultados completos de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 102,58 GiB pico de Metal con Venus solo; 158,22 GiB pico con Venus y cinco workers Nano 95B. El presupuesto debe incluir sistema operativo, aplicaciones, KV cache y prefill; el tamano de archivo (100,22 GiB en 30 archivos) no determina por si solo si la carga cabe.
- Equipo de referencia: Apple M5 Ultra con 256 GiB de memoria unificada. No se han probado otros equipos ni GPUs.
- No hay datos de VRAM para GPU CUDA (A100, H100, RTX 4090) ni de adaptacion a consumidor en ese ecosistema; esta version esta pensada para Apple Silicon con MLX.
- Entorno de despliegue: oMLX 0.8.9 con parche local y motor MLX VLM; el cargador necesita soporte de `qwen4_exp` y oQ4h Trellis V2. No se ha probado con cargadores MLX genericos ni con builds sin modificar. El repositorio no contiene codigo Python propio.
- Configuracion de carga: vision activada, Trust Remote Code desactivado, Lightning MTP activado con maximo adaptativo en 3.
- Latencia y throughput: 136,8 tok/s de decodificacion y 215 ms de mediana al primer token en Venus solo; 58,7 tok/s y 320 ms con cinco workers compitiendo; 18,6 tokens/s extremo a extremo en la ejecucion de GSM8K.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / Plataforma | Rendimiento conocido |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-oQ4h-Vision-MTP (esta version) | 125B / 6B | 262.144 configurado; probado hasta 65.014 | qwen-community-1.0 | safetensors, MLX Apple Silicon, 4 bits | GSM8K 95,91% (sin ejemplos, thinking desactivado); 136,8 tok/s en M5 Ultra |
| inclusionAI/Agent-Venus-125BA6B (base) | 125B / 6B | No disponible en esta ficha | No disponible en esta ficha | BF16, 163 shards, 360,00 GB | Resultados del equipo Venus en arXiv:2612.39625; no se ejecuto el BF16 por el autor |
| Nano 95B (usado como worker paralelo en las pruebas) | 95B | No disponible | No disponible | No disponible | No disponible |
| Otras alternativas de 125B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone del modelo base y del modelo Nano 95B citado en las pruebas de velocidad; no hay datos comparativos de rendimiento entre ellos ni de otras alternativas.

## Limitaciones y advertencias

- No se ha realizado una comparacion de calidad frente al modelo base BF16: el autor no puede dar un delta de calidad frente al original, y los resultados publicados en arXiv:2612.39625 corresponden a los checkpoints del equipo Venus, no a esta conversion.
- Riesgo de alucinacion en entradas mal formadas: en una prueba de recuperacion con una fila de inventario partida, el modelo concatено digitos de la linea siguiente y devolvio 792351 en lugar de 792; es necesario validar entradas y salidas en tareas de extraccion.
- Precaucion aritmetica en porcentajes: con thinking desactivado, fallo en un calculo de impuestos (uso 75% en lugar de 7,5%); se recomienda activar thinking (`xhigh` o `medium`) para tareas numericas delicadas.
- Cobertura de vision no verificada: las pruebas de imagen son basicas (lectura de dos cabeceras); no se ha probado video, control de escritorio, OCR complejo ni imagenes adversas.
- Cobertura multilingue limitada: solo ingles y chino segun los metadatos; no se documenta soporte de castellano ni de otras lenguas.
- Dependencia de un entorno concreto: requiere oMLX 0.8.9 con parche local y soporte de `qwen4_exp` y oQ4h Trellis V2; no se ha probado con cargadores MLX genericos ni con builds sin modificar.
- Restricciones de licencia: licencia qwen-community-1.0 (registrada como "other"); deben revisarse las condiciones del archivo LICENSE vinculado antes de uso comercial.
- Recuento de parametros no verificado: los 125B/6B provienen de la model card y no deben usarse para inferir el tamano de los pesos ni la memoria.
- Requisitos de memoria elevados: el pico medido es de 102,58 GiB con Venus solo y de 158,22 GiB con workers paralelos; el archivo de 100,22 GiB de carga no basta para decidir si una carga cabe.
- Rendimiento dependiente de la carga concurrente: la decodificacion cae de 136,8 tok/s a 58,7 tok/s con cinco workers paralelos.
- Cabeza draft cuantizada elegida por defecto: la version BF16 cuesta 3,45 GiB mas y no mostro ganancia de velocidad apreciable (123,88 s frente a 123,25 s en 32 lotes).
- La cuantizacion a 4 bits de un MoE puede degradar el comportamiento en tareas no cubiertas por las pruebas del autor; no hay evaluacion exhaustiva publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/tree/9a2d2b8b7ced6bb795341d32ec644393eb913ff1
- README del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/9a2d2b8b7ced6bb795341d32ec644393eb913ff1/README.md
- Licencia: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/LICENSE
- Checksums SHA256: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/SHA256SUMS
- Detalles de evaluacion: https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/EVALUATION.md
- Datos de pruebas (trials.csv): https://huggingface.co/pastashrimps/Agent-Venus-125BA6B-oQ4h-Vision-MTP/blob/main/details/trials.csv
- Grafico de vision del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/9a2d2b8b7ced6bb795341d32ec644393eb913ff1/assets/agent-venus-overview.png
- Informe arXiv: https://arxiv.org/abs/2612.39625
- oMLX 0.8.9: https://github.com/jundot/omlx/releases/tag/v0.8.9
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Conjunto GSM8K: https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
