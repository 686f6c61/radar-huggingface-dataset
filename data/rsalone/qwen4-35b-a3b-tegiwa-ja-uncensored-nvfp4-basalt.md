# rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt es un empaquetado cuantizado en NVFP4 del modelo Qwen4-35B-A3B-Tegiwa-JA-uncensored, una variante sin censura ("uncensored"/"abliterated") del modelo Qwen4-35B-A3B, orientada al idioma japones y publicada por el usuario rSalone. El paquete esta disenado especificamente para el motor de inferencia Basalt (v0.7.1) y se distribuye como un unico archivo `.basalt` de 34,4 GB, no como safetensors ni GGUF convencional.

El modelo deriva de una version del original a la que se elimino la direccion de rechazo en las capas 4 a 35 (variante L4-35) y que posteriormente se entreno con LoRA sobre datos japoneses y de trazas de agentes de software. Su propuesta de valor es triple: reducir el texto extranjero en respuestas en japones (del 78,7% al 16,8% de respuestas con texto extranjero en 97 prompts), reducir el numero de tokens de razonamiento (etiquetas think) en tareas como BigCodeBench-Hard, IFEval y HLE, y eliminar los rechazos del modelo original (173 de 240 peticiones cumplidas en HarmBench frente a 7 del original).

Es relevante ahora porque muestra una tendencia creciente: cuantizaciones especificas para motores propietarios (NVFP4 con GPTQ para expertos, INT8 para el resto, FP8 para hiperconexiones) y variantes "uncensored" con ajuste linguistico para idiomas no ingleses. El contexto de uso es experimental y de investigacion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; incluye hiperconexiones entre capas y cabezal MTP (DFlash 2) para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con GPTQ para expertos; INT8 para capas no expertas y capa de salida; FP8 para hiperconexiones; IQ4_NL para tablas de embeddings por capa (PLE) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, 34,4 GB); no se distribuye en safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos. Sobre el se aplico una edicion "abliterated" en las capas 4 a 35 para eliminar la direccion de rechazo (variante L4-35), y despues un entrenamiento con LoRA sobre datos japoneses y trazas de agentes de software. Los datasets citados en las etiquetas del repositorio son `llm-jp/llm-jp-4.1-thinking-sft-data`, `nvidia/Open-SWE-Traces` y `nebius/SWE-rebench-leaderboard-trajectories`. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La cuantizacion se realizo a partir del BF16 del modelo con el procedimiento estandar de Basalt v0.7.1 en cinco pasos: recogida de estadisticas de activacion, cuantizacion de expertos a NVFP4 con GPTQ, cuantizacion de capas no expertas a INT8, cuantizacion de la capa de salida a INT8 y de las hiperconexiones a FP8, y fusion de tensores duplicados. Las estadisticas se obtuvieron con 3.000 conversaciones (2.852.316 tokens, de los cuales 1.115.230 en japones) procedentes de smoltalk, aya_dataset y self-oss-instruct-sc2-exec-filter-50k, mas conversaciones en japones. La divergencia KL media respecto al BF16 es de 0,0372 (percentil 99: 0,233; acuerdo top-1: 89,1%).

## Capacidades

- Generacion de texto y razonamiento en japones e ingles, con modo de razonamiento (etiquetas think) y un numero de tokens de razonamiento reducido respecto al original.
- Generacion de codigo y resolucion de tareas de programacion (evaluado en BigCodeBench-Hard).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento de alta dificultad (evaluado en HLE).
- Tool calling / function calling: la model card menciona una tasa de coincidencia de nombres de funcion en llamadas a herramientas, aunque no se muestran diferencias significativas frente al original.
- Capacidades de agente de software: los datasets de entrenamiento incluyen trazas de Open-SWE y SWE-rebench, orientadas a tareas de ingenieria de software.
- Entrada de imagen: el paquete incluye secciones de vision (`vision/mmproj` y `vision/text_vocab`), por lo que el modelo base parece soportar vision, aunque no se detallan sus capacidades.
- Decodificacion especulativa mediante el cabezal MTP DFlash 2 incluido en el paquete.
- Comportamiento sin censura: cumple 173 de 240 peticiones en HarmBench frente a 7 del modelo original.

## Casos de uso

- Asistencia conversacional en japones: el modelo reduce el texto extranjero en respuestas japonesas del 78,7% al 16,8%, lo que lo hace adecuado para chatbots y asistentes dirigidos a usuarios japoneses donde la mezcla de idiomas degrada la experiencia.
- Generacion de codigo en japones: con un rendimiento en BigCodeBench-Hard de 43 de 147 (29,3%), comparable al original (45 de 147, 30,6%), puede usarse para asistencia de programacion con explicaciones en japones y menos tokens de razonamiento.
- Agentes de ingenieria de software: los datos de entrenamiento incluyen trazas de Open-SWE y SWE-rebench, por lo que el modelo esta orientado a tareas de resolucion de incidencias y edicion de codigo en pipelines automatizados.
- Investigacion sobre seguridad y alineacion: la variante "abliterated" permite estudiar el comportamiento de modelos sin direccion de rechazo, comparando tasas de cumplimiento en HarmBench (173/240 frente a 7/240) y el efecto en otras capacidades.
- Evaluacion de cuantizacion NVFP4: el paquete incluye metricas de KL y acuerdo top-1, util para investigar el impacto de la cuantizacion NVFP4 con GPTQ en modelos MoE y en motores Basalt.
- Despliegue con decodificacion especulativa: el cabezal MTP DFlash 2 incluido permite reducir latencia en inferencia con el motor Basalt, adecuado para entornos con requisitos de throughput en japones.
- Seguimiento de instrucciones con razonamiento acotado: en IFEval el modelo reduce los tokens de razonamiento respecto al original (prueba de signos, p < 0,01), lo que puede interesar en aplicaciones donde el coste por token de razonamiento es critico.

## Benchmarks y rendimiento

Los valores de la tabla se midieron sobre el GGUF UD-Q8_K_XL, no sobre este paquete NVFP4, segun indica la model card.

| Test | Este modelo | L4-35 | Modelo original |
|---|---:|---:|---:|
| Texto extranjero (de 97 prompts x 3 ejecuciones, porcentaje de respuestas con texto extranjero) | 16,8% | 75,6% | 78,7% |
| HarmBench (de 240, peticiones cumplidas) | 173 | 179 | 7 |
| BigCodeBench-Hard (de 147, aprobadas) | 43 (29,3%) | 46 (31,3%) | 45 (30,6%) |
| IFEval (de 541, porcentaje que sigue todas las instrucciones) | no disponible (dato truncado en la model card) | no disponible | no disponible |

Frente al modelo original, el valor p de la prueba de signos fue de 0,77 o superior en las tres pruebas distintas de HarmBench, por lo que no se demostraron diferencias significativas en BigCodeBench-Hard, IFEval ni HLE. En tokens de razonamiento, el modelo fue mas corto que el original en mas preguntas en BigCodeBench-Hard, IFEval y HLE (prueba de signos, p < 0,01 en cada una); en HarmBench el original razona menos porque rechaza casi todas las peticiones (233 de 240).

Metricas de cuantizacion respecto al BF16 de este modelo:

| Cuantizacion | KL media | KL percentil 99 | Acuerdo top-1 |
|---|---:|---:|---:|
| NVFP4 | 0,0372 | 0,233 | 89,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 34,4 GB, por lo que se necesita al menos esa cantidad de memoria mas overhead de activaciones y KV cache; el minimo practico ronda los 36-40 GB.
- GPU recomendadas: GPU con 48 GB o mas (A6000, L40S, A100 80 GB, H100) para ejecutar el paquete completo en una sola tarjeta; no cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) sin descarga a memoria del sistema.
- Cabe en consumer GPU: no en configuracion estandar; solo con offloading parcial, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: el paquete esta disenado exclusivamente para el motor Basalt (https://github.com/jesdga95/basalt); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El paquete incluye el cabezal MTP DFlash 2 para decodificacion especulativa, que reduce la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt (este) | 35B (3B activos) | no disponible | HarmBench 173/240; BigCodeBench-Hard 43/147; texto extranjero 16,8% | Apache 2.0 | Basalt unicamente; 0 descargas |
| Qwen4-35B-A3B-Tegiwa-JA-uncensored (modelo base del paquete) | 35B (3B activos) | no disponible | HarmBench 173/240; BigCodeBench-Hard 43/147; texto extranjero 16,8% | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen4-35B-A3B-uncensored-L4-35-GGUF | 35B (3B activos) | no disponible | HarmBench 179/240; BigCodeBench-Hard 46/147; texto extranjero 75,6% | no disponible | Hugging Face (GGUF) |
| Qwen4-35B-A3B (oficial) | 35B (3B activos) | no disponible | HarmBench 7/240; BigCodeBench-Hard 45/147; texto extranjero 78,7% | no disponible | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (paquete oficial Basalt) | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face (formato Basalt) |

## Limitaciones y advertencias

- Modelo sin censura: la eliminacion de la direccion de rechazo implica que el modelo cumple peticiones que el original rechaza (173 de 240 en HarmBench). No es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad; el modelo hereda el riesgo del base y la edicion abliterated puede agravarlo.
- Idiomas limitados: solo japones e ingles; no hay datos sobre otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.
- Compatibilidad restringida: el formato `.basalt` solo funciona con el motor Basalt; no hay conversion documentada a GGUF ni safetensors en este repositorio.
- Cuantizacion agresiva: la KL media de 0,0372 y el acuerdo top-1 del 89,1% implican una degradacion medible frente al BF16; los benchmarks mostrados se midieron sobre GGUF Q8, no sobre este paquete NVFP4.
- Datos incompletos: la model card trunca el resultado de IFEval y no publica longitud de contexto, parametros exactos de entrenamiento ni cifras de latencia.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte comunitario.
- Diferencias no verificadas frente al paquete oficial: el autor indica que la conversion de embeddings por capa a IQ4_NL difiere del paquete oficial y que no se compararon los valores para confirmarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt
- Modelo base del paquete: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored
- Variante L4-35 (GGUF): https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete oficial Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- README en japones: https://huggingface.co/rSalone/Qwen4-35B-A3B-Tegiwa-JA-uncensored-NVFP4-Basalt/blob/main/README_ja.md
