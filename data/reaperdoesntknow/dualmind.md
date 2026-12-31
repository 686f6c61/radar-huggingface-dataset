# reaperdoesntknow/DualMind

## Resumen
DualMind es un modelo de generacion de texto de aproximadamente 2,03 mil millones de parametros (1,7B efectivos) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC. Se basa en la familia Qwen3 y propone una arquitectura de "doble modalidad mental": un unico conjunto de pesos que genera tres fases diferenciadas por tokens de rol etiquetados como explore, examine y response. La primera fase explora libremente, la segunda critica de forma adversarial la salida anterior y la tercera sintetiza una respuesta final limpia.

El modelo se entrena mediante SFT con TRL sobre datos de inferencia logica reestructurados en ese bucle cognitivo, partiendo de una cadena de destilacion que arranca en Qwen3-1.7B. Su relevancia actual radica en que ofrece un mecanismo estructural de autocorreccion sin necesidad de invocar varios modelos o arquitecturas distintas, lo que reduce coste de inferencia y complejidad de despliegue en entornos edge.

Su ventana de contexto de 40.960 tokens y su licencia Apache 2.0 lo hacen utilizable en produccion, aunque la documentacion disponible es escasa en cuanto a evaluaciones cuantitativas y cobertura idiomatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | ~2.031.739.904 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la model card (el repo incluye safetensors en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: hidden size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV (GQA), precision BF16 en entrenamiento sobre H100.

## Arquitectura y entrenamiento
DualMind es un transformer causal decoder-only derivado de Qwen3, con 28 capas, hidden size de 2048 y atencion con query grouping (16 cabezas Q frente a 8 KV). El modelo no introduce modulos nuevos: la "doble cognicion" se implementa mediante condicionamiento por tokens de rol que segmentan la generacion en tres bloques secuenciales (explore, examine y response), de modo que las tres fases comparten exactamente los mismos pesos.

El entrenamiento se realizo mediante SFT con TRL en una H100 de Colab, en BF16, durante 512 pasos con learning rate 5e-6. El dataset principal citado es KK04/LogicInference_OA, cuyos problemas de inferencia logica se transformaron al formato DualMind: las frases de derivacion se asignaron al bloque explore, las de verificacion al bloque examine y la respuesta final al bloque response. La segmentacion se hizo a nivel de frase con deteccion de disparadores ("check", "verify", "however", "but wait", etc.) y un fallback posicional 70/30 cuando no se detectaba transicion. La model card menciona tambien el dataset zai-org/LongWriter-6k entre las etiquetas del Hub, aunque no detalla su peso en el entrenamiento.

La cadena de destilacion documentada es: Qwen3-1.7B (base) -> DiStil-Qwen3-1.7B-uncensored (SFT sin censura) -> Disctil-Qwen3-1.7B (refinamiento DISC) -> DualMind. El autor indica que una siguiente iteracion se esta entrenando con Crownelius/Opus-4.6-Reasoning-3300x (2.160 muestras de razonamiento con columnas thinking y solution ya separadas), lo que eliminaria la segmentacion heuristica.

## Capacidades
- Razonamiento en multiples pasos con estructura explicita de exploracion, critica y sintesis.
- Autocorreccion estructural: el bloque examine revisa de forma adversarial la derivacion previa antes de producir la respuesta.
- Generacion de texto conversacional en formato de roles (por ejemplo, prefijos de usuario seguidos de la etiqueta explore).
- Resolucion de problemas de inferencia logica, el dominio principal del dataset de entrenamiento.
- Generacion de codigo y matematicas: no documentada de forma especifica en la model card, aunque el modelo base Qwen3 las soporta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso encadenado: parcialmente cubierto por el bucle explore/examine/response, sin API de agentes documentada.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Capacidad especial: etiquetas think heredadas del linaje Qwen3 (no documentadas explicitamente para este fine-tune).
- Vision y audio: no disponibles.
- Estrategia de decodificacion recomendada por el autor: temperatura 0,6, top_p 0,9, repetition_penalty 1,15, max_new_tokens 1024.

## Casos de uso
- Verificacion de demostraciones matematicas: el modelo puede recibir un enunciado y completar el bucle explore/examine/response, donde el bloque examine actua como revisor adversarial de la derivacion. Es adecuado porque la correccion de errores queda integrada en la propia generacion.
- Tutoria educativa con traza de razonamiento: en lugar de devolver solo la solucion, expone la exploracion y la revision, lo que permite al estudiante inspeccionar donde se cometio y corrigio un error.
- Razonamiento logico en entornos edge: con ~1,7B de parametros efectivos y pesos BF16, puede ejecutarse en GPUs de consumo o incluso en portatiles con cuantizacion, cubriendo tareas de inferencia logica sin depender de la nube.
- Generacion de respuestas con control de calidad interno en pipelines de datos: el bloque examine puede aprovecharse para marcar derivaciones dudosas antes de pasar la salida a un revisor humano.
- Prototipado de agentes de un solo modelo: el bucle de tres fases emula la discusion entre varios modelos sin orquestacion externa, simplificando arquitecturas de agentes.
- Experimentacion en investigacion sobre auto-critica: el formato de tres bloques facilita el analisis de la tasa de correccion entre explore y response en estudios de razonamiento.
- Destilacion y generacion de datos sinteticos de CoT: el modelo puede producir trazas estructuradas reutilizables como datos de entrenamiento para modelos mas pequenos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos. Tampoco se documentan metricas de latencia o throughput.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 4,1 GB de pesos mas overhead de activaciones y cache KV; el tamano del repo es de 4,1 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,3 a 1,5 GB para pesos, mas overhead segun longitud de contexto.
- GPU recomendadas: el modelo cabe en GPUs de consumo. Para BF16 cabe en RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti; para cuantizacion 4 bits cabe en GPUs con 6 a 8 GB o superior, como RTX 3060.
- GPU de datacenter: A100, H100 y L40S ofrecen holgura, especialmente con contextos de 40.960 tokens donde la cache KV crece mucho.
- Cache KV con 40.960 tokens: con 28 capas, 8 cabezas KV y hidden size 2048, conviene tener VRAM adicional si se usan ventanas muy largas.
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (el tag lo indica), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la documentacion.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DualMind | ~2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Bucle de tres fases explore/examine/response |
| Qwen3-1.7B | 1,7B | 32.768 (base Qwen3) | Apache 2.0 | Modelo base sin fine-tune de doble cognicion |
| DiStil-Qwen3-1.7B-uncensored | 1,7B | no disponible | Apache 2.0 | Modelo base de DualMind, con SFT sin censura |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community | Mayor tamano, contexto mas largo, licencia restrictiva |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real de DualMind frente a estas alternativas; la comparativa es solo estructural.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la model card; el linaje incluye un fine-tune etiquetado como uncensored, lo que puede implicar menor filtrado de contenido sensible, algo relevante para despliegue en produccion.
- Riesgo de alucinacion: el mecanismo examine reduce, pero no elimina, los errores; sigue siendo un modelo de 1,7B con capacidad de razonamiento limitada.
- Uso de tokens de rol: la generacion depende de que el prompt introduzca la etiqueta explore para arrancar el bucle; fuera de ese formato el comportamiento puede degradarse.
- Cobertura idiomatica: no documentada; el entrenamiento principal es en ingles.
- Contexto largos: aunque soporta 40.960 tokens, no se ha publicado evaluacion de degradacion con ventanas extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 y de los datasets empleados.
- Madurez del proyecto: el autor esta entrenando ya una nueva iteracion; este modelo debe considerarse una version de investigacion.
- Entrenamiento acotado: 512 pasos de SFT, lo que limita la profundidad del ajuste respecto a modelos entrenados a mayor escala.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas; se recomienda evaluacion propia antes de adoptarlo en produccion.
- Etiquetas think heredadas de Qwen3: si aparecen en las salidas, pueden interferir con el formato decide del bucle DualMind.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Perfil del autor y experimentos de colision: https://huggingface.co/reaperdoesntknow
- Modelo base directo: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset KK04/LogicInference_OA: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset Crownelius/Opus-4.6-Reasoning-3300x: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Dataset zai-org/LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
