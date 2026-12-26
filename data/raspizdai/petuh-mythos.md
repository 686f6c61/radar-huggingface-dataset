# RaspizdAI/petuh-mythos

## Resumen

petuh-mythos es un modelo de generacion de texto en ruso de 69,67 millones de parametros desarrollado por RaspizdAI y publicado el 26 de diciembre de 2026. Se trata de un GPT decoder-only entrenado desde cero (8 capas, dimension de modelo 512, 8 cabezas de atencion, FFN de 2048, embeddings ligados y positional embeddings aprendidos) con una ventana de contexto de 1488 tokens y un tokenizador BPE de nivel de byte con un vocabulario de 3456 entradas (3353 en uso).

La particularidad de esta publicacion es que no es el modelo interno completo: de los 69.670.000 parametros del checkpoint publico, solo 27.705.856 estan activos y 41.964.144 son pesos congelados a cero que no participan en el forward pass. Ademas, los autores han incrustado en los propios pesos un mecanismo de guardrail conductual que intercepta cualquier peticion fuera del ambito soportado y devuelve una negativa fija en ruso.

Su relevancia practica es limitada y muy acotada: sirve como demostracion de generacion restringida y como objeto de investigacion sobre modelos pequenos entrenados en un dominio estrecho, no como modelo de proposito general. La huella es minima (unos 278 MB en fp32 y 45-78 MB en GGUF), lo que permite ejecutarlo en CPU y en hardware de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (8 capas, d_model 512, 8 cabezas, FFN 2048, embeddings ligados, positional embeddings aprendidos) |
| Parametros totales | 69.670.000 |
| Parametros activos | 27.705.856 (41.964.144 congelados a cero y eliminados del forward pass; no es MoE) |
| Longitud de contexto | 1488 tokens |
| Tipos de cuantizacion | fp32 (safetensors de referencia); GGUF Q8_0, Q5_0, Q5_K_M, Q4_0, Q4_K_M y f32 segun el repositorio GGUF |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) y GGUF |
| Tokenizador | BPE de nivel de byte, vocabulario 3456 (3353 en uso) |
| Tokens especiales | `<|user|>`, `<|assistant|>`, `<|end|>`, `<|pad|>` |
| Modelo base | Ninguno; entrenado desde cero |
| Fecha de publicacion | 2026-12-26 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer GPT clasico de 8 capas con dimension de modelo 512, 8 cabezas de atencion y capa feed-forward de 2048, sin ninguna innovacion arquitectonica destacable (ni atencion lineal, ni SSM, ni mezcla de expertos). Los embeddings de entrada y salida estan ligados y las posiciones se codifican mediante positional embeddings aprendidos. Un detalle tecnico relevante es que la mayor parte del parametraje nominal (41,96 M de 69,67 M) corresponde a pesos puestos a cero antes de la publicacion, de modo que la capacidad efectiva es la de un modelo de unos 27,7 M de parametros activos.

El entrenamiento se realizo en dos fases: preentrenamiento desde cero y posteriormente continuacion/SFT desde el checkpoint. Se empleo un corpus ruso propio (v3) compuesto por dialogos sinteticos no cuantificados publicamente (la model card redacta los volumenes) y 11.939 ejemplos SFT procedentes de `IlyaGusev/ru_turbo_alpaca` (licencia CC-BY-4.0), todos formateados con la plantilla `<|user|>...<|assistant|>...<|end|>`. El optimizador combinado fue Muon (lr 0.005) junto con AdamW (5e-4), en precision fp16, con 100 pasos de warmup y lotes de 8 secuencias de 1488 tokens. El calculo total fue de aproximadamente 1,3 horas de GPU en una Tesla T4 (unos 75 minutos de tiempo real) hasta el paso 1500, con una val_loss de 1.446.

No consta el uso de RLHF ni de DPO. Los guardrails no son un filtro externo en tiempo de inferencia, sino un comportamiento aprendido e incrustado en los pesos, lo que implica que la negativa fija forma parte de la distribucion del modelo.

## Capacidades

- Generacion de texto en ruso dentro de un dominio deliberadamente estrecho.
- Saludos e identidad («кто ты») en ruso.
- Aritmetica basica de suma, resta, multiplicacion y division, y comparaciones, dentro del rango de entrenamiento 1..999.
- Markdown basico: listas, negrita, encabezados, tablas, enlaces, bloques de codigo y citas.
- «Hello world» en Python, sin ninguna otra capacidad de programacion.
- Un conjunto reducido de hechos simples (el sol, el agua, Moscu, 33 letras del alfabeto ruso, 7 dias de la semana).
- Seguimiento de instrucciones simples y prompts de roleplay.
- Negativa fija para todo lo que quede fuera del ambito soportado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No mantiene memoria de dialogo: un prompt, una respuesta.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Demostracion de generacion restringida: util como ejemplo didactico de como incrustar un ambito soportado y una negativa fija en los propios pesos mediante SFT, para estudiar el comportamiento de guardrails a nivel de parametros.
- Investigacion sobre modelos diminutos en ruso: punto de partida reproducible (codigo de modelado `petuh_modeling.py`, script `monitor_petuh.py`, configuracion de entrenamiento documentada) para experimentos de scaling o de tokenizacion con un vocabulario BPE de 3456 entradas.
- Pruebas de aritmetica acotada en pipelines de evaluacion: dado que el rango 1..999 esta en la distribucion de entrenamiento, sirve como banco de pruebas controlado para medir tasas de acierto de un modelo de 27,7 M de parametros activos en operaciones `+ - * /`.
- Inferencia en CPU y dispositivos de borde: las variantes GGUF Q4_K_M (~45 MB) y Q5_K_M (~55 MB) permiten desplegar el modelo en entornos sin GPU, por ejemplo en pruebas de integracion de pipelines llama.cpp con requisitos de VRAM de unos 0,2 GB.
- Evaluacion de plantillas de chat crudas: el formato `<|user|>...<|assistant|>...<|end|>` con token de parada `<|end|>` hace de este modelo un caso sencillo para validar un parser de plantilla propio sin capas de chat complejas.
- Generacion de fragmentos de markdown en pruebas sinteticas: puede producir listas, tablas y bloques de codigo basicos en ruso, suficiente para tests de renderizado o de extraccion de estructuras en documentos de ejemplo.
- Objeto de estudio de degradacion por poda de pesos: comparar el comportamiento del checkpoint publico (27,7 M activos) con el modelo interno descrito por el autor permite analizar el impacto de eliminar parametros antes de la liberacion.

## Benchmarks y rendimiento

| Benchmark | petuh-mythos |
|---|---|
| Suite interna (14 prompts) | 13/14 (93%) |
| Conjunto interno personalizado (24 prompts) | 21/24 (88%) |

Metodologia declarada por el autor: muestreo con temperatura 0,7, prompts fuera del corpus de entrenamiento, fecha 2026-12-26. Reproducible mediante `monitor_petuh.py` (RUN SUITE).

Ambas metricas proceden de evaluaciones internas propias, no de benchmarks publicos estandarizados. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de referencia. El autor reconoce ademas errores aritmeticos concretos incluso dentro del ambito soportado (menciona el caso de «сколько будет 7+5?»).

Rendimiento reportado en entrenamiento: aproximadamente 36.000 tokens/s en una Tesla T4 con lote 8 x 1488 en fp16. No consta la latencia de inferencia individual.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB en fp32 (safetensors, incluyendo los parametros eliminados); ~0,3 GB en GGUF Q8_0; ~0,2 GB en GGUF Q5_K_M y Q4_K_M.
- GPU recomendadas: el autor reporta el entrenamiento en una Tesla T4, pero por tamano el modelo cabe en practicamente cualquier GPU, incluida la gama de entrada. No se especifican A100, H100 ni RTX 4090 porque el modelo queda muy por debajo de sus capacidades.
- Cabe en GPU de consumo: si, en cualquier GPU consumer; tambien en CPU.
- Opciones de despliegue: llama.cpp y Ollama mediante las variantes GGUF publicadas en el repositorio `RaspizdAI/petuh-mythos-GGUF`; transformers con `trust_remote_code=True` para el checkpoint safetensors (requiere `petuh_modeling.py`). vLLM y TGI no estan confirmados como soportados.
- Latencia y throughput: throughput de entrenamiento de ~36.000 tokens/s en T4 (lote 8 x 1488, fp16). No se han publicado cifras de latencia o throughput de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento |
|---|---|---|---|---|---|
| petuh-mythos | 69,67 M totales / 27,7 M activos | 1488 tokens | ru | Apache 2.0 | Suite interna propia: 93% y 88% |
| Modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables en la documentación consultada; la model card no incluye comparativa con otros modelos. Cualquier comparación directa con modelos rusos pequenos o con GPT de dimension equivalente requeriria ejecutar evaluaciones propias, dado que las metricas declaradas (93% y 88%) provienen de suites internas no estandarizadas.

## Limitaciones y advertencias

- Ambito de conocimiento deliberadamente estrecho: fuera de el, el modelo devuelve unicamente la negativa fija «Извините но как языковая модель я не могу вам с этим помочь.», porque los guardrails son, en palabras del autor, demasiado fuertes.
- No generaliza a parafraseos: el rendimiento cae cuando los prompts se reformulan fuera de las plantillas vistas.
- Errores aritmeticos documentados dentro del rango supuestamente soportado (el autor cita el caso de «сколько будет 7+5?»).
- Sin memoria de dialogo: no hay estado conversacional multi-turno; un prompt producira una respuesta aislada.
- Capacidades de programacion practicamente nulas: solo «hello world» en Python.
- Capacidad de codigo redactada: no se puede inferir del checkpoint cuantos datos de entrenamiento eran sinteticos, ya que los volumenes aparecen censurados en la model card.
- Riesgo de alucinacion en los pocos ambitos soportados: al tratarse de un modelo de 27,7 M de parametros activos entrenado con ~1,3 horas de GPU en una T4, la cobertura factual es minima y cualquier respuesta fuera de los hechos enumerados debe considerarse no fiable.
- Diferencia entre parametraje nominal y efectivo: los 69,67 M de parametros declarados no son capacidad real; solo 27,7 M participan en el forward pass.
- Licencia Apache 2.0, que permite uso comercial, pero el propio autor declara que la publicacion esta destinada unicamente a investigacion y demostracion de generacion restringida.
- El modelo no esta habilitado para inferencia en el Hub (`inference: false`), por lo que no se puede probar mediante la API de Hugging Face.
- Soporte unicamente de ruso: no hay esperto de rendimiento en castellano ni en ingles.
- Requiere `trust_remote_code=True` para cargar el checkpoint safetensors, con la implicacion de seguridad que ello conlleva al ejecutar codigo del repositorio.
- Sin informacion sobre sesgos especificos ni evaluaciones de seguridad independientes; las unicas mediciones son internas y realizadas por el propio autor.
- Estado del repositorio en el momento de la consulta: 0 descargas y 0 likes, sin historial de uso comunitario que confirme la reproducibilidad de los resultados declarados.

## Enlaces

- Hugging Face (pesos principales): https://huggingface.co/RaspizdAI/petuh-mythos
- Variantes GGUF: https://huggingface.co/RaspizdAI/petuh-mythos-GGUF
- Dataset SFT: https://huggingface.co/datasets/RaspizdAI/petuh-mythos-sft
- Version en ruso de la model card: README-ru.md dentro del repositorio del modelo
- Dataset de terceros utilizado en SFT: IlyaGusev/ru_turbo_alpaca (licencia CC-BY-4.0)
- Paper, blog oficial, repositorio de codigo independiente y demo: no disponibles en la informacion proporcionada
