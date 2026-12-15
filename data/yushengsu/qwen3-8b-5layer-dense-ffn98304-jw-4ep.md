# yushengsu/Qwen3-8B-5layer-Dense-FFN98304-jw-4ep

## Resumen

Qwen3-8B-5layer-Dense-FFN98304-jw-4ep es un modelo borrador (draft model) para decodificacion especulativa sobre el modelo objetivo Qwen/Qwen3-8B, desarrollado por el usuario yushengsu y entrenado con el framework SpecForge en su variante DSpark. No es un modelo de proposito general: su unica funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida. Deriva del borrador denso publicado por jiapingW (FFN de 12288) y aplica un unico cambio: ampliar el tamano intermedio de la FFN a 98304 (8x), lo que multiplica los parametros hasta 6,41 B, todos activos.

La relevancia de esta variante radica en que explora el compromiso entre la capacidad del borrador y la tasa de aceptacion de tokens: un borrador mas grande puede predecir secuencias mas largas antes de que el modelo objetivo rechace, a costa de mayor coste computacional por paso de borrador. El repo incluye checkpoints intermedios por epoca (1ep a 4ep) y los cuatro checkpoints previos al final del entrenamiento, lo que permite elegir el punto con mejor longitud de aceptacion.

El modelo esta pensado para despliegue con SGLang en su modo DSPARK y se entreno en cuatro nodos con GPU GB300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas con FFN ampliada (tamano intermedio 98304 = 12288 x 8); atencion con 32 cabezas Q y 8 cabezas KV de 128 dimensiones; proyector fc 20480->4096 sobre las capas objetivo 1/9/17/25/33; cabeza Markov de rango 256; bloque 16; sin cabeza de confianza |
| Parametros totales | 6,41 B (todos activos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados de Qwen3-8B; no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador replica la configuracion de jiapingW (`draft_config.json`) con una unica modificacion: la FFN intermedia pasa de 12288 a 98304, elevando el total de 1,13 B a 6,41 B parametros. Mantiene 5 capas, atencion con 32 cabezas de consulta y 8 de clave/valor de 128 dimensiones, un proyector fc de 20480 a 4096 que consume activaciones de las capas 1, 9, 17, 25 y 33 del modelo objetivo, una cabeza Markov de rango 256 y bloques de 16 tokens, sin cabeza de confianza.

El entrenamiento sigue el `launch.yaml` de jiapingW: prompts de perfectblend regenerados con temperatura 0 y sin modo think, contexto de 8192, plantilla qwen3-instruct sin system prompt, funcion de perdida DSpark con 0,1 de entropia cruzada y 0,9 de L1, 512 anchors, `loss_decay_gamma` 7, AdamW con lr 6e-4 y decaimiento coseno con 4 % de warm-up, `max_grad_norm` 1, Liger y semilla 42. El batch global es de 144 muestras por paso de optimizador (16 rangos x 3 x 3), frente a las 128 de jiapingW, con 9.867 pasos por epoca y 4 epocas (39.456 pasos en total, decaimiento coseno hasta 0). Se entreno en cuatro nodos de 4x GB300.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen/Qwen3-8B.
- Prediccion multi-token por bloque (bloque de 16) mediante cabeza Markov de rango 256.
- Consumo de estados ocultos de las capas 1, 9, 17, 25 y 33 del modelo objetivo a traves del proyector fc.
- No es un modelo de chat ni de instrucciones: no genera respuestas finales por si mismo.
- No soporta tool calling, agentes ni razonamiento autonomo como modelo independiente.
- Capacidades multilingues no declaradas en la model card.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: el borrador propone bloques de hasta 16 tokens que el modelo objetivo verifica en un solo paso, reduciendo la latencia por token generado en cargas de generacion larga.
- Servido de alto rendimiento con SGLang DSPARK: el modelo esta disenado para el modo DSPARK de SGLang, de modo que se integra en despliegues existentes de Qwen3-8B sin cambios en la API.
- Ajuste fino del compromiso velocidad/aceptacion: los checkpoints por epoca (1ep a 4ep) y los cuatro previos al final permiten seleccionar el punto con mayor longitud de aceptacion media para una carga concreta.
- Investigacion sobre borradores densos grandes: permite estudiar como escala la tasa de aceptacion al multiplicar por 8 el tamano de la FFN del borrador, frente al borrador de 1,13 B de jiapingW.
- Evaluacion comparativa de recetas de entrenamiento: el cambio de batch global (144 frente a 128) y de epocas (4 frente a 6) sirve para comparar recetas de SpecForge sobre el mismo modelo objetivo.
- Generacion por lotes con requisitos de latencia estricta: en entornos con GPU GB300 o similares, el borrador de 6,41 B puede amortizarse cuando el modelo objetivo domina el coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el resultado de longitud de aceptacion corresponde al mejor de los ultimos cinco checkpoints (step36168, step36990, step37812, step38634 y 4ep), pero no incluye cifras numericas de aceptacion, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6,41 B parametros en safetensors, en FP16 serian aproximadamente 12,8 GB solo de pesos, mas activaciones y cache KV del modelo objetivo.
- GPU recomendadas: el entrenamiento se realizo en cuatro nodos de 4x GB300; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible; con cuantizacion a 8 bits o 4 bits podria caber en GPUs de 16-24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: SGLang en modo DSPARK (unica opcion mencionada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-5layer-Dense-FFN98304-jw-4ep (este) | 6,41 B densos | 8192 (entrenamiento) | Borrador especulativo para Qwen3-8B | Apache 2.0 | Hugging Face (0 descargas) |
| jiapingW/Qwen3-8b-dspark-SpecForge | 1,13 B densos | 8192 (entrenamiento) | Borrador especulativo para Qwen3-8B | no disponible | Hugging Face |
| Qwen/Qwen3-8B | 8 B | no disponible en esta ficha | Modelo objetivo | Apache 2.0 | Hugging Face |

El borrador de este repo multiplica por 5,7 el numero de parametros respecto al de jiapingW (6,41 B frente a 1,13 B) manteniendo la misma arquitectura salvo la FFN, con el objetivo de aumentar la longitud de aceptacion a costa de mayor coste por paso de borrador.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido junto a Qwen/Qwen3-8B y en un motor que soporte decodificacion especulativa DSPARK (SGLang).
- No se han publicado cifras de longitud de aceptacion ni de aceleracion, por lo que el beneficio real frente al borrador de 1,13 B no esta cuantificado en la informacion disponible.
- El contexto de entrenamiento es de 8192 tokens; no hay datos sobre comportamiento con contextos mayores.
- Los idiomas soportados no estan declarados; se asumen los del modelo objetivo, pero no esta verificado.
- El modelo se entreno con prompts sin modo think y plantilla qwen3-instruct sin system prompt; su comportamiento con otros formatos de prompt no esta documentado.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3-8B tiene sus propias condiciones que deben respetarse.
- Riesgo de alucinacion no aplica como modelo generador final, pero un borrador con baja tasa de aceptacion degrada el throughput en lugar de mejorarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yushengsu/Qwen3-8B-5layer-Dense-FFN98304-jw-4ep
- Borrador de referencia: https://huggingface.co/jiapingW/Qwen3-8b-dspark-SpecForge
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo y configuracion: https://github.com/yushengsu-thu/SpecForge/pull/22
