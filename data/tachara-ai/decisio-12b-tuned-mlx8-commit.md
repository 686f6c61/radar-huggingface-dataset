# tachara-ai/Decisio-12b-tuned-mlx8-commit

## Resumen

Decisio-12b-tuned-mlx8-commit es una version cuantizada a 8 bits en formato MLX de Decisio-12b-tuned-commit, un ajuste fino de Gemma 4 12B instruct desarrollado por tachara-ai. El modelo no esta disenado como un generador de texto conversacional al uso, sino como un modelo de decision: recibe preguntas tipadas sobre un estado y devuelve una distribucion de probabilidad sobre cada opcion posible. La variante "commit" aplica una regla de compromiso sobre las probabilidades calibradas de las preguntas de tipo si/no.

El modelo se distribuye como pesos MLX con cuantizacion afina de 8 bits en grupos de 64, generados por mlx-lm 0.32.2 a partir de los pesos bf16 del repositorio original. Esta pensado para ejecutarse en Apple silicon mediante el motor MLX de la libreria decisio, que aplica el diseno de prompt, la lectura de letras de opcion, las temperaturas por tipo de pregunta y la regla de commit propias del modelo. Cargar los pesos con mlx-lm sin decisio no reproduce el comportamiento previsto.

Con 11.907.350.272 parametros (aproximadamente 11,9 mil millones) y un peso de 12,7 GB, el modelo ocupa 13,8 GB de memoria en el motor MLX de decisio y alcanza un pico de 14,9 GB con estados de 8k tokens, 16,2 GB con 16k y 18,6 GB con 32k. La model card indica que un Mac de 32 GB tiene espacio suficiente. La licencia es Apache 2.0, heredada del modelo base Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), ajustado como modelo de decision |
| Parametros totales | 11.907.350.272 (aprox. 11,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; se documentan estados de hasta 32k tokens en las mediciones de memoria |
| Tipos de cuantizacion | MLX affine, 8 bits por peso en grupos de 64; existe una version de 6 bits (Decisio-12b-tuned-mlx-calibrated y Decisio-12b-tuned-mlx-commit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base Gemma 4 de Google) |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 12,7 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 11,9 mil millones de parametros. Sobre esa base se aplico un ajuste fino con un adaptador que fue fusionado en el modelo base en fp32 y redondeado una sola vez a bf16 de forma estocastica (semilla 0) antes de la conversion a MLX. La cuantizacion final es afina de 8 bits en grupos de 64, realizada con mlx-lm 0.32.2. La model card indica que la conversion no es propia de decisio y que decision_config.json lista cada fichero por sha256, ademas de un fichero SHA256SUMS con los ficheros del repositorio.

El ajuste convierte el modelo en un clasificador de decisiones: dada una pregunta tipada sobre un estado, produce una probabilidad para cada opcion. Las temperaturas se ajustaron por minima perdida logaritmica por tipo de pregunta y banda de opciones sobre la lectura directa del modelo bf16, y se usan sin cambios en esta version cuantizada. La variante "commit" anade una regla de compromiso si/no: una probabilidad si/no estrictamente entre 0,20 y 0,80 se reporta en el borde de esa banda en su propio lado (0,80 por encima de un medio, 0,20 en o por debajo). La respuesta nunca cambia; lo que cambia es su calibracion. Los datos de entrenamiento no se divulgan, aunque la model card afirma que no se usaron elementos de evaluacion de Decision Index ni de JevBench y que los datos se descontaminaron contra los conjuntos de test publicos de ambos benchmarks. El entrenamiento incluyo splits oficiales de entrenamiento de algunos benchmarks publicos bajo sus licencias, sin usar elementos de test o evaluacion.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado con una probabilidad por cada opcion (tipo choice).
- Decisiones si/no con probabilidad calibrada y regla de compromiso (tipo yes/no).
- Puntuacion (tipo score) con precision medida del 98,1 % de coincidencia con bf16 en la respuesta principal.
- Lectura de letras de opcion mediante el diseno de prompt propio de decisio.
- Soporte de aritmetica exacta para decisiones sobre numeros en la rama `calculator` del repositorio (requiere decisio 0.50.2 o posterior).
- Servido mediante el motor MLX de decisio con backend `mlx`; la rama principal carga con cualquier version de decisio.
- No se documentan capacidades de generacion de texto libre, codigo, vision, audio, tool calling ni agentes multi-paso; el modelo esta especializado en decision.

## Casos de uso

- Enrutamiento de decisiones binarias en produccion: el modelo devuelve una probabilidad si/no calibrada con la regla de commit, adecuada para umbrales de negocio donde se necesita una probabilidad interpretable en lugar de una etiqueta dura.
- Clasificacion con opciones multiples: dado un estado y un conjunto de opciones tipadas, el modelo asigna una probabilidad a cada una, util para triaje o seleccion entre alternativas discretas.
- Puntuacion de alternativas: el tipo score permite ordenar opciones por probabilidad, por ejemplo para priorizar candidatos en un pipeline de recomendacion.
- Decisiones sobre numeros con aritmetica exacta: usando la rama `calculator`, se pueden plantear decisiones que requieren calculo exacto sobre valores numericos sin depender de la aritmetica aproximada del modelo.
- Evaluacion de calibracion en investigacion: la diferencia medida frente a bf16 (precision 69,8 % frente a 69,9 %, intervalo pareado del 90 % de -0,5 a +0,3 puntos) permite usar la version de 8 bits como sustituto de bf16 en experimentos de calibracion en Apple silicon.
- Despliegue local en Apple silicon: con 13,8 GB de pesos y un pico de 14,9 GB a 8k tokens, cabe en un Mac de 32 GB, lo que permite prototipar y servir decisiones sin GPU dedicada.
- Servicio con estado largo: a 32k tokens el pico es de 18,6 GB (16,4 GB con diez preguntas), adecuado para decisiones sobre estados extensos en un solo equipo.

## Benchmarks y rendimiento

La model card reporta una comparacion sobre 1.894 preguntas no vistas en entrenamiento, frente al repositorio bf16 servido por decisio con los mismos ajustes:

| Metrica | Resultado |
|---|---|
| Coincidencia de respuesta principal (global) | 97,9 % |
| Coincidencia en preguntas si/no | 99,7 % |
| Coincidencia en preguntas choice | 97,4 % |
| Coincidencia en preguntas score | 98,1 % |
| Precision (8 bits) | 69,8 % |
| Precision (bf16) | 69,9 % |
| Diferencia de precision | -0,1 puntos (intervalo pareado del 90 %: -0,5 a +0,3) |

En una comprobacion de 100 preguntas, la mayor diferencia de probabilidad frente a bf16 fue de 0,048 (media 0,0095) y las 100 respuestas principales coincidieron. Un arranque nuevo del servidor responde identicamente a una muestra de 150 preguntas. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria de pesos: 13,8 GB en el motor MLX de decisio.
- Pico de memoria medido en un Apple M5 Pro con 64 GB y sin swap: 14,9 GB a 8k tokens de estado, 16,2 GB a 16k y 18,6 GB a 32k (16,4 GB a 32k con diez preguntas).
- Cabe en un Mac de 32 GB segun la model card.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato; los pesos son MLX y estan pensados para Apple silicon.
- Opciones de despliegue: motor MLX de decisio (`python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-12b-tuned-mlx8-commit`), con decisio 0.34.0 o posterior; la rama `calculator` requiere decisio 0.50.2 o posterior. mlx-lm carga los pesos pero no aplica el diseno de prompt, la lectura de opciones, las temperaturas ni la regla de commit.
- Existe una version de 6 bits (Decisio-12b-tuned-mlx-calibrated y Decisio-12b-tuned-mlx-commit) que ocupa menos memoria y se aleja un poco mas de bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Decisio-12b-tuned-mlx8-commit | 11,9 mil millones | hasta 32k documentado en memoria | MLX 8 bits (grupos de 64) | Apache 2.0 | Variante commit con regla si/no |
| Decisio-12b-tuned-mlx8-calibrated | 11,9 mil millones | idem | MLX 8 bits | Apache 2.0 | Mismos pesos; solo difiere decision_config.json |
| Decisio-12b-tuned-mlx-commit | 11,9 mil millones | idem | MLX 6 bits | Apache 2.0 | Menos memoria, algo mas lejos de bf16 |
| Decisio-12b-tuned-commit (bf16) | 11,9 mil millones | idem | safetensors bf16 | Apache 2.0 | Referencia de calibracion y precision |

No se dispone de comparaciones con modelos de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decision: no es un generador de texto conversacional ni un asistente general; su uso previsto es responder preguntas tipadas con probabilidades por opcion.
- La cuantizacion a 8 bits introduce diferencias frente a bf16: la respuesta principal coincide en el 97,9 % de los casos y la mayor diferencia de probabilidad observada fue de 0,048, por lo que no es identica al modelo de referencia.
- Cargar los pesos con mlx-lm sin decisio no aplica el diseno de prompt, la lectura de letras de opcion, las temperaturas ni la regla de commit, lo que invalida el comportamiento calibrado.
- Los datos de entrenamiento no se divulgan, lo que limita la evaluacion de sesgos y de contaminacion por parte de terceros.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de decision, el riesgo principal es la calibracion incorrecta de probabilidades fuera de la distribucion de entrenamiento.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- La rama principal no incluye aritmetica exacta; para decisiones sobre numeros hay que usar la rama `calculator`, que requiere decisio 0.50.2 o posterior.
- Licencia Apache 2.0 heredada de Gemma 4; deben respetarse los terminos del modelo base de Google recogidos en LICENSE y NOTICE.
- Requiere hardware Apple silicon para el formato MLX; no es desplegable directamente en GPU NVIDIA sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx8-commit
- Repositorio base bf16: https://huggingface.co/tachara-ai/Decisio-12b-tuned-commit
- Variante calibrada 8 bits: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx8-calibrated
- Variante calibrada 6 bits: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx-calibrated
- Variante commit 6 bits: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx-commit
- Guia de aritmetica exacta (rama calculator): https://github.com/aminry/decisio/blob/v0.50.2/docs/calculator.md
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
