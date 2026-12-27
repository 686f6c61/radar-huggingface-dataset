# zoloziak/Qwen4-35B-A3B-HauhauCS-Aggressive-mlx-m2pro32

## Resumen

Qwen4-35B-A3B HauhauCS Aggressive MLX m2pro32 es una cuantizacion especifica en formato MLX del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, publicada por el usuario zoloziak. Se trata de un MoE de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con 256 expertos por capa, embedding n-gram y cabeza MTP. La particularidad del build es que no aplica una cuantizacion uniforme de 4 bits, sino una receta por clases de tensores pensada para un Apple M2 Pro con 32 GB de memoria unificada.

La receta asigna mas bits a las partes sensibles (atencion, router, experto compartido, cabeza MTP, embeddings y lm_head a 8 bits) y menos a los expertos dispersos (4 bits en gate_proj y up_proj, 5 bits en down_proj), dejando la torre de vision en BF16 sin cuantizar. El resultado son 36,2 GB de pesos con una media de 5,17 bits por parametro. El modelo base es una edicion "uncensored" agresiva que, segun su editor, consigue 0/465 rechazos en su conjunto de prueba.

Su relevancia es acotada pero concreta: permite ejecutar localmente un MoE de 35B en un portatil Apple Silicon de 32 GB de memoria unificada, paginando expertos frios desde SSD. No hay datos publicados de benchmarks, latencia ni retencion de capacidad, por lo que cualquier evaluacion de calidad queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con qwen4_moe (256 expertos por capa, n-gram embedding, cabeza MTP y torre de vision) |
| Parametros totales | 35B (segun denominacion; recuento sin verificar por el autor) |
| Parametros activos | aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Receta mixta: 4, 5, 8 bits y BF16 sin cuantizar segun la clase de tensor |
| Idiomas soportados | no disponible en la informacion del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, requiere mlx-vlm >= 0.8.6) |

Detalle de la receta de cuantizacion:

| Clase de tensor | Bits | Tamano de grupo |
|---|---|---|
| Expertos gate_proj / up_proj (switch_mlp) | 4 | 64 |
| Expertos down_proj (switch_mlp) | 5 | 64 |
| Shards de embedding n-gram | 4 | 32 |
| Experto compartido | 8 | 128 |
| Cabeza MTP, router, atencion, embeddings, lm_head | 8 | 64 |
| Torre de vision | BF16 sin cuantizar | — |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe: un transformer de mezcla de expertos con 256 expertos por capa de los cuales se activan 8 simultaneamente, segun indica la model card. Incorpora un experto compartido, un embedding de tipo n-gram, una cabeza MTP (multi-token prediction) y una torre de vision que se conserva en BF16 durante la cuantizacion. La model card de la cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La conversion a MLX fue realizada por zoloziak en un MacBook Pro con M2 Pro de 32 GB y verificada (recuento de patrones preflight, tamanos de shard y overrides de configuracion). La receta exacta esta en el fichero `recipe-m2pro32.json` del repositorio y los overrides por tensor en `config.json`. El modelo base, HauhauCS Aggressive, es una edicion "uncensored" cuyo editor no publica cifras de divergencia KL ni de retencion de capacidades, por lo que el coste de calibracion de esa edicion no esta medido.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre un MoE de 35B con unos 3B de parametros activos.
- Procesamiento de vision mediante la torre visual incluida en el modelo base, mantenida en BF16.
- Capacidad de prediccion multi-token via cabeza MTP.
- La model card cita evaluaciones pendientes de tareas de agente, formato de tool call y calibracion, lo que sugiere que se espera soporte de agentes y tool calling, aunque no hay resultados publicados que lo confirmen.
- Comportamiento "uncensored": segun el editor del modelo base, 0/465 rechazos en su conjunto de prueba.
- Idiomas: no disponible; la model card menciona una evaluacion en eslovaco como pendiente, sin indicar la cobertura linguistica real.

## Casos de uso

- Ejecucion local en portatil Apple Silicon: el modelo ocupa 36,2 GB con 5,17 bits por pesomedio y esta dimensionado para memoria unificada de 32 GB, paginando expertos frios desde SSD. Es un escenario de uso con hardware ya existente.
- Prototipado de agentes con tool calling en local: la arquitectura MoE con ~3B activos reduce el coste por token frente a un denso de 35B, lo que facilita iteraciones de desarrollo en maquina personal. El formato exacto de tool call no esta verificado para este quant.
- Investigacion sobre calibracion de ediciones "uncensored": el propio autor indica que esta cuantizacion forma parte de un torneo local que compara ediciones de Qwen4 en retencion de capacidad, lo que la hace util como artefacto de estudio de divergencia KL.
- Analisis de imagen en entornos privados: la torre de vision en BF16 permite inferencia multimodal sin salida de datos a servicios externos, dentro del limite de memoria del equipo.
- Evaluacion comparativa de recetas de cuantizacion: la receta no uniforme (4/5/8 bits) sirve como referencia reproducible para medir el impacto de asignar bits por sensibilidad del tensor.
- Generacion de texto sin filtros en contextos de investigacion linguistica: la edicion agresiva declara 0/465 rechazos, lo que puede interesar en estudios sobre moderacion y sesgo, siempre con revision etica previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion local (tareas de agente, calibracion, eslovaco, formato de tool call, tokens por segundo y paginacion en SSD) esta pendiente y que no se reclaman numeros hasta que se midan.

## Requisitos de hardware

- Memoria: 36,2 GB de pesos en disco; disenado para un Apple M2 Pro con 32 GB de memoria unificada, con paginacion de expertos frios desde SSD.
- Cuantizacion: media de 5,17 bits por parametro, con torre de vision en BF16.
- GPU soportadas: Apple Silicon con el runtime MLX. No aplica a GPU NVIDIA o AMD.
- Requisito de software: `mlx-vlm >= 0.8.6`, que incluye el codigo del modelo `qwen4_moe`.
- Despliegue: `python -m mlx_vlm.generate`; no hay indicacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor los lista como pendientes de medicion, junto con el comportamiento de paginacion en SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B HauhauCS Aggressive MLX m2pro32 (este) | 35B totales / ~3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, formato MLX |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 35B totales / ~3B activos | no disponible | 0/465 rechazos segun editor; sin cifras de retencion | Apache 2.0 (heredada) | Hugging Face, BF16 |
| Otras ediciones de Qwen4 mencionadas por el autor como parte del torneo local | no disponible | no disponible | pendiente de medicion | no disponible | no disponible |

No se dispone de datos suficientes para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- No hay benchmarks ni cifras de retencion de capacidad: el editor del modelo base no publica divergencia KL y el autor de la cuantizacion no ha medido todavia la calidad recurse.
- El recuento de parametros figura como "sin verificar" en la informacion del repositorio; los 35B y ~3B activos provienen de la denominacion y de la model card, no de un conteo validado.
- La edicion "agresiva" no filtra contenidos: los 0/465 rechazos implican riesgo de generar contenido sensible o inapropiado, algo relevante en cualquier despliegue de produccion.
- Riesgo de alucinacion: no evaluado en este quant; la cuantizacion de los expertos a 4 y 5 bits puede degradar la precision en tareas de razonamiento y matematicas, aunque no hay mediciones que lo confirmen.
- Cobertura linguistica desconocida; tampoco se documenta la longitud de contexto soportada.
- Dependencia exclusiva de MLX y Apple Silicon: no es portable a CUDA sin reconversion.
- Repositorio recien creado (26 de diciembre de 2026) con 0 descargas y 0 likes, sin validacion de la comunidad.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los terminos de la edicion HauhauCS por si anaden restricciones.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/zoloziak/Qwen4-35B-A3B-HauhauCS-Aggressive-mlx-m2pro32
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
