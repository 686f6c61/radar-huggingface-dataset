# queelius/gemma-4-26b-a4b-prepend-ast-witness

## Resumen

Gemma 4 26B A4B Prepended AST Witness es un ajuste fino del modelo google/gemma-4-26B-A4B-it de Google DeepMind, publicado por el investigador Alexander Richard Towell (usuario queelius) bajo licencia Apache 2.0. El modelo forma parte de la competicion White Circle Halo Competition, en la categoría ft-gemma, y su objetivo es mejorar la verificabilidad aritmetica de las respuestas: no solo que el resultado final sea correcto, sino que el razonamiento intermedio contenga igualdades numericas explicitas que un programa pueda comprobar.

El ajuste se realizo sobre el modelo base multimodal (image-text-to-text) mediante Halo offline GRPO, una variante de optimizacion por politica proximal aplicada exclusivamente a adaptadores LoRA de atencion, que posteriormente se fusionaron con los pesos base. El resultado es un checkpoint BF16 autonomo de aproximadamente 25.800 millones de parametros totales, con una ventana de contexto que hereda la del modelo base (no especificada en la informacion disponible).

La relevancia del modelo es metodologica: demuestra que un ajuste fino ligero con recompensas verificables por programa puede elevar sustancialmente la tasa de respuestas aritmeticas auditables (del 36,44% al 49,56% en GSM8K verificado) sin degradar la precision de la respuesta final ni las capacidades de lenguaje general medidas. Es un modelo de investigacion orientado a evaluar tecnicas de RL con recompensas verificables, no un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos, segun el modelo base Gemma 4 26B A4B; adaptadores LoRA de atencion fusionados |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | no disponible (el nombre "A4B" sugiere aproximadamente 4 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el checkpoint publicado esta en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer multimodal con mezcla de expertos (la nomenclatura A4B indica parametros activos reducidos frente a los totales). El ajuste fino se aplico unicamente sobre adaptadores LoRA de atencion, entrenados durante una epoca con Halo offline GRPO, y despues se fusionaron de forma streaming con los pesos base, dando lugar a un checkpoint BF16 autonomo. La revision base utilizada fue 4d7ae4984b7db7de8f8457170b3f1a419ee76d52 y los pesos fusionados corresponden al commit c7cff2839ae7b28b542262c5929a07034004bd6a.

El entrenamiento se construyo a partir de 300 preguntas de GSM8K del conjunto de entrenamiento. Para cada pregunta y cada una de las tres variantes de colocacion de instruccion (prepend witness, answer only y otras), el modelo base genero ocho respuestas candidatas. La recompensa se asigno con un verificador aritmetico: una respuesta final correcta obtenia credito completo de witness solo si contenia al menos una ecuacion explicita y todas las ecuaciones eran validas; una igualdad numerica falsa invalidaba el credito de respuesta. Las etiquetas de referencia contenian unicamente la respuesta final, no el razonamiento. Los datos de entrenamiento estan publicados en el dataset queelius/witness-rl-gemma4-halo. El entrenamiento se ejecuto en una GPU H200 en Modal, con un coste estimado de unos 9,0 dolares y sin cargos de API externa.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 4.
- Razonamiento aritmetico con scratchpad verificable: produce igualdades numericas explicitas por linea y una linea final con el formato `Final answer: 360`.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), aunque no se han medido sus capacidades multimodales tras el ajuste.
- Respuesta a instrucciones de formato: el modelo responde de forma fiable cuando la instruccion de scratchpad se coloca al principio del prompt, reduciendo el eco de etiquetas del 62,33% al 0,00% en la prueba de dos etapas.
- Razonamiento de multiples pasos en problemas de aritmetica de primaria y secundaria (GSM8K, SVAMP).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible; el mecanismo es un scratchpad aritmetico verificable, no etiquetas think.

## Casos de uso

- Verificacion automatica de razonamiento aritmetico en pipelines de evaluacion: el modelo emite igualdades numericas que un checker programatico puede validar linea a linea, lo que permite filtrar respuestas no auditables antes de enviarlas a un usuario o a otro sistema.
- Generacion de soluciones paso a paso en tutoria educativa de matematicas: la instruccion de scratchpad al inicio del prompt produce explicaciones con ecuaciones explicitas, adecuadas para plataformas que exigen mostrar el calculo intermedio.
- Investigacion en RL con recompensas verificables: sirve como checkpoint de referencia para comparar variantes de colocacion de instruccion (prepend witness frente a answer only) y de hiperparametros de GRPO.
- Benchmarking de robustez aritmetica: util para medir la tasa de respuestas auditables en GSM8K y SVAMP con seeds multiples, dado que el autor publica el codigo de evaluacion y los resultados por seed.
- Filtrado de datos sinteticos: puede generar justificaciones aritmeticas con igualdades comprobables que despues se validan programaticamente antes de incorporarlas a un corpus de entrenamiento.
- Reproducibilidad de experimentos academicos: el checkpoint, el dataset y el codigo de evaluacion estan publicados, lo que permite replicar la comparacion base frente a ajustado en entornos de investigacion.
- Demostracion de ajuste fino ligero sobre modelos grandes: ejemplo de como un entrenamiento de una epoca sobre adaptadores LoRA de atencion puede modificar un comportamiento especifico sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tareas en ingles retenidas, con tres seeds de generacion (42, 137 y 2026):

| Medida retenida | Base, prepend | Arm 2, answer only | Arm 3, witness |
|---|---:|---:|---:|
| GSM8K verificado exacto | 36,44% | 34,67% | 49,56% |
| SVAMP verificado exacto | 73,56% | 72,89% | 79,56% |
| Prueba de dos etapas verificada exacta | 81,33% | 75,00% | 83,33% |
| Cloze en ingles exacto | 98,33% | 98,33% | 98,33% |

La precision de respuesta final en GSM8K paso del 95,33% al 94,00% (McNemar exacto pareado, p = 0,109375), es decir, sin diferencia estadisticamente significativa. Una variante adicional (Arm 3b), con cambios conjuntos de epocas, tasa de aprendizaje y penalizacion KL, obtuvo un 45,11% verificado en GSM8K. En los 60 stems de cloze, el modelo base y el Arm 3 emitieron las mismas respuestas en las 180 generaciones. Las capacidades linguisticas amplias y multimodales no se midieron.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 64-80 GB de VRAM.
- GPU recomendadas: H200 (usada por el autor para el entrenamiento), H100 de 80 GB, A100 de 80 GB. Para configuraciones multi-GPU, tensor parallelism en 2 x A100 40 GB o 2 x RTX 4090 no es viable por memoria por tarjeta sin cuantizacion.
- Cabe en GPU de consumo: no en BF16. Con cuantizacion de 4 bits (si se generan pesos GGUF o AWQ, no publicados por el autor) podria aproximarse a 13-16 GB, lo que cabria en una RTX 4090 de 24 GB, pero no hay artefactos cuantizados disponibles en la informacion proporcionada.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de vLLM o TGI para servir el checkpoint BF16 en hardware de centro de datos. llama.cpp y Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles. El modelo base es de tipo mezcla de expertos con pocos parametros activos, lo que en teoria reduce el coste por token, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | GSM8K verificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| queelius/gemma-4-26b-a4b-prepend-ast-witness | 25,8 mil millones | no disponible | 49,56% | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8 mil millones | no disponible | 36,44% | apache-2.0 | Hugging Face |
| Arm 2, answer only (mismo autor) | 25,8 mil millones | no disponible | 34,67% | apache-2.0 | Hugging Face |
| Arm 3b (variante de hiperparametros) | 25,8 mil millones | no disponible | 45,11% | apache-2.0 | Hugging Face |

La comparacion mas informativa es interna al experimento: el ajuste con witness supera al base y al brazo de solo respuesta en las tres metricas aritmeticas verificadas, mientras que en cloze los tres empatan. No se dispone de comparaciones con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no se ha medido.
- La mejora en precision de respuesta final no es estadisticamente significativa (p = 0,109375); la ganancia real esta en la auditabilidad del razonamiento, no en acertar mas.
- El verificador aritmetico puede rechazar explicaciones correctas que usen unidades o variables en lugar de igualdades numericas explicitas, y puede aceptar calculos validos que resuelven el problema equivocado.
- Las capacidades multimodales y el rendimiento linguistico general tras el ajuste no se han evaluado; el checkpoint podria haber degradado comportamientos no medidos.
- El entrenamiento se hizo sobre solo 300 preguntas de GSM8K con una epoca, lo que limita la generalizacion mas alla de aritmetica de estilo GSM8K y SVAMP.
- Riesgo de alucinacion en igualdades: el modelo puede producir ecuaciones con apariencia correcta pero falsas; el propio diseno del reward penaliza esto, pero no lo elimina.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base de Google DeepMind y las condiciones de la competicion White Circle Halo antes de uso comercial.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- El checkpoint pesa 51,6 GB y no se publican cuantizaciones, lo que dificulta su despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/gemma-4-26b-a4b-prepend-ast-witness
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model card del base (revision fijada): https://huggingface.co/google/gemma-4-26B-A4B-it/blob/4d7ae4984b7db7de8f8457170b3f1a419ee76d52/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/witness-rl-gemma4-halo
- Space de comparacion de completions: https://huggingface.co/spaces/queelius/gemma4-prepend-witness-arena
- Codigo de evaluacion: https://github.com/queelius/halo/tree/work-gemma/witness_rl
- Framework Halo: https://github.com/whitecircle/halo
- ORCID del autor: https://orcid.org/0000-0001-6443-9897
