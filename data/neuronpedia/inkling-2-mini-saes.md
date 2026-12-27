# neuronpedia/inkling-2-mini-saes

## Resumen

Inkling 2 Mini SAEs es un conjunto de tres autoencoders dispersos (SAE, *sparse autoencoders*) entrenados por Neuronpedia sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo de tipo transformer con capas reutilizadas en bucle (*looped transformer*). Los SAE son herramientas de interpretabilidad mecanística: descomponen las activaciones internas del modelo en un espacio sobredimensionado de 32.768 características dispersas, lo que permite identificar qué "conceptos" representan las neuronas y manipularlos para dirigir el comportamiento del modelo.

El paquete es relevante porque cubre tres puntos concretos del recorrido de un transformer con 24 capas de pesos desplegadas en 48 capas "desenrolladas" (12 de ellas ejecutadas tres veces), incluyendo la lectura de la salida de bloque en la capa 35 (pesos de capa 11, tercera pasada) y las entradas MLP de las capas 24 y 36. La librería saelens (versión 6.57.1) es la vía estándar de carga, y Neuronpedia ofrece navegación y dirección (*steering*) de características en el navegador.

El repositorio ocupa 1,8 GB, se publica bajo licencia Apache 2.0, se entrenó sobre el conjunto de datos monology/pile-uncopyrighted y, en el momento de redactar esta ficha, acumula 243 descargas y 0 *likes*. Los datos de idiomas y la tarea de *pipeline* no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (SAE) tipo matryoshka entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini (transformer con capas en bucle) |
| Parametros totales | No disponible (el repo ocupa 1,8 GB y cada SAE tiene 32.768 características) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (herencia del modelo base, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compatibles con saelens (cargados con `SAE.from_pretrained`); el formato de fichero no se detalla en la información |

## Arquitectura y entrenamiento

Los tres SAE son autoencoders dispersos con 32.768 características cada uno, entrenados sobre el modelo thinkingmachines/Inkling-2-Mini. La arquitectura del modelo base es un transformer con 24 capas de pesos, de las cuales 12 se ejecutan tres veces, de modo que cada token atraviesa 48 capas "desenrolladas" numeradas de 0 a 47. El entrenamiento se realizó sobre el dataset monology/pile-uncopyrighted (split de prueba usado para evaluación con 131.072 tokens retenidos: 512 pasajes de 256 tokens), y el *scaling* de entrada se incorporó en los pesos del SAE en el momento de guardarlo, por lo que se deben pasar activaciones sin escalar.

El detalle técnico más relevante es la correspondencia entre capas desenrolladas y capas de pesos: `mlpin-matryoshka-32k/layer_24` lee la entrada MLP de la capa 24 (pesos de capa 12, segunda pasada), `residpost-matryoshka-32k/layer_35` lee la salida de bloque de la capa 35 (pesos de capa 11, tercera pasada) y `mlpin-matryoshka-32k/layer_36` lee la entrada MLP de la capa 36 (pesos de capa 12, tercera pasada). Como un *forward hook* normal sobre una capa en bucle se dispara tres veces por pasada, hay que seleccionar la llamada correcta. Para el *steering*, el autor recomienda empezar por la capa 35 y añadir `strength * sae.W_dec[feature]` a la salida de bloque en la tercera pasada; las direcciones del decodificador tienen longitud 1 y las pruebas usaron fuerzas en torno a 215.

## Capacidades

- Descomposición de activaciones internas en 32.768 características dispersas por SAE.
- Identificación de características interpretables y navegación de las mismas en la web de Neuronpedia (tres SAEs: capas 24, 35 y 36).
- Dirección (*steering*) del comportamiento del modelo mediante el decodificador del SAE, con resultados fiables en la capa 35.
- Evaluación cuantitativa de calidad de reconstrucción: varianza explicada, L0 (características activas por token), pérdida recuperada y número de características muertas.
- Integración con la librería saelens (`SAE.from_pretrained`, `sae.encode`, `sae.decode`) y con `transformers` para capturar activaciones del modelo base.
- Compatibilidad con el modelo de visión-texto `AutoModelForImageTextToText` de Inkling-2-Mini (según el ejemplo de captura de la model card).
- No se documentan capacidades de *tool calling*, agentes ni modo razonamiento, al tratarse de un artefacto de interpretabilidad y no de un modelo generativo.

## Casos de uso

- Investigación de interpretabilidad mecanística: localizar características correspondientes a conceptos concretos (hay un ejemplo publicado con una característica "burgers") y estudiar cómo se representa la información en las capas en bucle del modelo.
- Dirección del comportamiento en experimentos de seguridad: usar la capa 35 con fuerzas en torno a 215 para suprimir o amplificar rasgos de salida sin reentrenar el modelo base.
- Auditoría de modelos base antes de despliegue: medir varianza explicada (59,1 % / 66,7 % / 61,9 % en las capas 24, 35 y 36) y L0 (68,3 / 66,4 / 68,5) para decidir qué capas son aptas para monitorización.
- Análisis de representaciones de capas recurrentes: estudiar la diferencia entre las tres pasadas de una misma capa de pesos comparando SAEs en capas desenrolladas 24 (segunda pasada) y 36 (tercera pasada).
- Construcción de pipelines de vigilancia de características en producción: codificar activaciones con `sae.encode` y detectar activaciones anómalas de características concretas sobre lotes de texto.
- Docencia y experimentación con SAELens: cargar los tres SAE (2.359-3.660 características no activadas en una muestra de 131.072 tokens) y reproducir el entrenamiento y evaluación con los scripts incluidos en el repo.

## Benchmarks y rendimiento

Resultados publicado en la model card sobre 131.072 tokens retenidos (512 pasajes de 256 tokens del split de prueba de Pile):

| Metrica | Capa 24 (mlpin) | Capa 35 (residpost) | Capa 36 (mlpin) |
|---|---|---|---|
| Varianza explicada | 59,1 % | 66,7 % | 61,9 % |
| Caracteristicas activas por token (L0) | 68,3 | 66,4 | 68,5 |
| Perdida, modelo original | 1,8901 | 1,8901 | 1,8901 |
| Perdida con la reconstruccion del SAE | 1,8903 | 1,9033 | 1,8918 |
| Perdida con la activacion puesta a cero | 1,8940 | 2,0396 | 1,8948 |
| Perdida recuperada frente a poner a cero | 94,8 % | 91,1 % | 64,2 % |
| Perdida recuperada frente a la media | 96,2 % | 94,6 % | 71,6 % |
| Caracteristicas que nunca se activaron en la muestra | 3.614 | 2.359 | 3.660 |
| Caracteristicas muertas al final del entrenamiento | 16 | 4 | 25 |

La métrica de pérdida recuperada tiene poco significado en las capas 24 y 36 (según la propia model card, que se interrumpe en ese punto). No hay benchmarks de tipo MMLU, HumanEval o GSM8K en la información disponible: este artefacto no es un modelo generativo de propósito general.

## Requisitos de hardware

- Memoria de GPU para el modelo base en `transformers` con `bfloat16`: aproximadamente 53 GB, según la model card.
- VRAM para el modelo base en configuración de captura: ~53 GB en `bfloat16` (necesario para el ejemplo completo de `transformers` + `sae_lens`).
- Tamaño del repositorio de SAE: 1,8 GB (los tres SAEs juntos).
- GPUs recomendadas: no especificadas para los SAE; el modelo base en `bfloat16` no cabe en GPU de consumo (RTX 4090 con 24 GB sería insuficiente en ese formato, según los 53 GB declarados). No se detalla la VRAM necesaria para inferencia cuantizada en el ejemplo del modelo base.
- Despliegue recomendado: `sae_lens==6.57.1` junto con `transformers==5.27.1`, cargando con `SAE.from_pretrained(..., device="cuda")`.
- Latencia y throughput: no disponibles.
- No se menciona `vLLM`, `llama.cpp`, `Ollama` ni `TGI` en la información proporcionada.

## Comparativa con modelos similares

No se dispone de tabla comparativa con otros SAE en la información proporcionada. Datos de referencia del propio artefacto frente a un hipotético SAE estándar: el repositorio incluye tres SAE de 32.768 características con L0 en torno a 66-69, lo que supone una dispersión alta; no se ofrecen cifras de modelos competidores (como SAE de otras librerías u otros modelos) en la model card.

| Modelo | Caracteristicas | Capa leida | Varianza explicada | Licencia |
|---|---|---|---|---|
| inkling-2-mini-saes / layer 24 | 32.768 | MLP input (desenrollada 24) | 59,1 % | Apache 2.0 |
| inkling-2-mini-saes / layer 35 | 32.768 | Block output (desenrollada 35) | 66,7 % | Apache 2.0 |
| inkling-2-mini-saes / layer 36 | 32.768 | MLP input (desenrollada 36) | 61,9 % | Apache 2.0 |
| Otros SAE comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los dos SAE de entrada MLP (capas 24 y 36) no dirigen bien el modelo donde leen, según la model card; para *steering* hay que empezar por la capa 35.
- Las métricas de pérdida recuperada no son interpretables en las capas 24 y 36: los autores advierten que el hecho de poner a cero una entrada MLP apenas afecta a la pérdida.
- Alto número de características inactivas: entre 2.359 y 3.660 características nunca se activaron en la muestra de evaluación, y entre 4 y 25 quedaron muertas al final del entrenamiento; la cobertura de características puede ser incompleta.
- Requisito estricto de uso: pasar activaciones sin escalar (el escalado está plegado en los pesos del SAE) y no añadir token BOS (el modelo no lo tiene y los SAE se entrenaron sin él).
- Dificultad de enganche en capas en bucle: un *forward hook* normal se dispara tres veces por pasada; es imprescindible seleccionar índice de pasada correcto (el helper `locate` de la model card ilustra el mapeo).
- Dependencia de versiones muy concretas de librerías: `sae_lens==6.57.1` y `transformers==5.27.1`; otras versiones pueden romper la carga.
- El modelo base requiere ~53 GB de VRAM en `bfloat16`, lo que limita la evaluación a GPUs de datacenter o a cuantización no documentada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar también la licencia del modelo base thinkingmachines/Inkling-2-Mini, no documentada en esta información.
- No hay datos sobre sesgos, alucinación ni comportamiento multilingüe de este artefacto; al no ser un modelo generativo, esas limitaciones recaen en el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neuronpedia/inkling-2-mini-saes
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Neuronpedia (referencia general): https://www.neuronpedia.org
- Navegación de características: https://www.neuronpedia.org/inkling-2-mini#sparse-autoencoders
- Dirección con la característica "burgers": https://www.neuronpedia.org/inkling-2-mini/steer?saved=cmy0hwep70030nvbms5wm7ojk&source=35-residpost-matryoshka-32k&index=2193&strength=214.88
- Entrada de blog de la release: https://www.neuronpedia.org/blog/looped-transformers
- Jacobian Lens y J++ Lens para este modelo: https://huggingface.co/neuronpedia/jacobian-lens/tree/main/inkling-2-mini
- Características de la capa 24: https://www.neuronpedia.org/inkling-2-mini/24-mlpin-matryoshka-32k
- Características de la capa 35: https://www.neuronpedia.org/inkling-2-mini/35-residpost-matryoshka-32k
- Características de la capa 36: https://www.neuronpedia.org/inkling-2-mini/36-mlpin-matryoshka-32k
- Librería SAELens (código): https://github.com/decoderesearch/SAELens
- Dataset de entrenamiento: monology/pile-uncopyrighted (referenciado en las etiquetas del repositorio; sin URL directa en la información proporcionada)
