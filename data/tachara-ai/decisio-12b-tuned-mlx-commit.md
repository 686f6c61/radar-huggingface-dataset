# tachara-ai/Decisio-12b-tuned-mlx-commit

## Resumen

Decisio-12b-tuned-mlx-commit es una version cuantizada a 6 bits en formato MLX del modelo tachara-ai/Decisio-12b-tuned-commit, un ajuste fino de google/gemma-4-12B-it orientado a la toma de decisiones tipada. En lugar de generar texto libre, el modelo responde a preguntas con un estado dado emitiendo una probabilidad para cada opcion posible (si/no, eleccion multiple o puntuaciones), lo que lo convierte en un componente especializado para sistemas de decision automatizados. El repositorio esta pensado para Apple Silicon y se sirve mediante la libreria decisio (version 0.34.0 o superior).

El modelo conserva los 11.907.350.272 parametros del Gemma 4 12B original, cuantizados con cuantizacion afin de MLX a 6 bits por peso en grupos de 64, lo que reduce el peso de los pesos a 9,7 GB. La licencia es Apache 2.0, heredada del modelo base de Google. Existen dos variantes de los mismos pesos (calibrated y commit) que solo difieren en el fichero `decision_config.json`; esta es la variante commit, que aplica una regla de compromiso sobre las probabilidades si/no.

Su relevancia actual radica en que ofrece un formato de inferencia eficiente en memoria para equipos Apple (un Mac de 32 GB puede ejecutarlo) manteniendo una fidelidad alta respecto a los pesos bf16 originales: el 95,5 % de las respuestas principales coinciden y la precision cae solo 0,4 puntos. Es, por tanto, una opcion practica para desplegar un modelo de decision de 12B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino para decision tipada |
| Parametros totales | 11.907.350.272 (11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32k tokens de estado (probado en el motor MLX de decisio) |
| Tipos de cuantizacion | MLX affine, 6 bits por peso en grupos de 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 9,7 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer de 12B parametros, sobre el que se aplico un ajuste fino supervisado para convertirlo en un modelo de decision. El adaptador se fusiono en el modelo base en fp32 y se redondeo una sola vez a bf16 (de forma estocastica, semilla 0) antes de la conversion a MLX. La cuantizacion la realizo mlx-lm 0.32.2, no la propia libreria decisio. El fichero `decision_config.json` documenta cada fichero por sha256 y `SHA256SUMS` lista los artefactos del repositorio.

No se revela la composicion del dataset de entrenamiento. El autor indica que no se usaron items de evaluacion del Decision Index ni de JevBench en entrenamiento ni en la seleccion de checkpoints, y que los datos se descontaminaron contra los conjuntos de test publicos de ambos benchmarks. El entrenamiento incluyo los splits oficiales de entrenamiento de algunos benchmarks publicos bajo sus licencias, sin usar items de test. Las temperaturas por tipo de pregunta y banda de eleccion se ajustaron por minima log loss sobre la lectura directa del modelo bf16 y se mantienen sin cambios en esta version.

La innovacion principal no esta en la arquitectura sino en el formato de salida: el modelo emite probabilidades calibradas por opcion y aplica una regla de compromiso si/no (una probabilidad estrictamente entre 0,20 y 0,80 se reporta en el borde de esa banda de su propio lado: 0,80 por encima de 0,5 y 0,20 en o por debajo). La respuesta nunca cambia; lo que cambia es su calibracion.

## Capacidades

- Decision tipada: responde preguntas con un estado dado emitiendo una probabilidad por cada opcion (si/no, eleccion multiple, puntuacion).
- Calibracion de probabilidades con temperaturas ajustadas por tipo de pregunta y banda de eleccion.
- Regla de compromiso si/no que acota las probabilidades dudosas a los bordes de la banda 0,20-0,80.
- Soporte de decisiones sobre numeros con aritmetica exacta en la rama `calculator` del repositorio (requiere decisio 0.50.2 o superior).
- Servicio mediante el motor MLX de decisio con diseno de prompt, lectura de letras de opcion y temperaturas propias.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada (el modelo base Gemma 4 es multimodal, pero el ajuste fino se orienta a decision).

## Casos de uso

- Enrutamiento de decisiones en produccion: dado un estado (por ejemplo, el contexto de una incidencia), el modelo devuelve la probabilidad de cada accion posible, lo que permite umbrales de automatizacion y escalado a revision humana.
- Clasificacion binaria calibrada: la regla de compromiso si/no hace que las salidas dudosas se reporten en 0,20 o 0,80, util para sistemas que necesitan decisiones con incertidumbre explicita en lugar de probabilidades intermedias poco fiables.
- Decisiones sobre numeros con la rama `calculator`: escenarios donde la eleccion depende de comparaciones o calculos exactos (por ejemplo, aprobar o rechazar segun umbrales numericos), evitando errores aritmeticos del modelo.
- Evaluacion de riesgo en pipelines de datos: el modelo puntua opciones con probabilidades que pueden registrarse y auditarse, facilitando la trazabilidad de cada decision en un sistema de registro.
- Despliegue local en estaciones de trabajo Apple: con 12,0 GB de pico a 8k tokens de estado en un M5 Pro de 64 GB y cabida en un Mac de 32 GB, permite ejecutar el modelo en portatiles sin GPU dedicada.
- Prototipado rapido de sistemas de decision: la integracion con decisio (`uv run python -m decisio.serve.vllm_engine --backend mlx`) permite levantar un servidor con los valores por defecto del repositorio sin configuracion adicional.
- Comparacion de variantes calibrated frente a commit: al compartir pesos y diferir solo en `decision_config.json`, sirve para evaluar el efecto de la regla de compromiso sobre la calibracion en un mismo entorno.

## Benchmarks y rendimiento

El autor reporta una evaluacion sobre 1.894 preguntas no vistas en entrenamiento, comparando esta version de 6 bits con el repositorio bf16 servido por decisio con los mismos ajustes:

| Metrica | Resultado (6 bits vs bf16) |
|---|---|
| Coincidencia de respuesta principal | 95,5 % |
| Coincidencia en preguntas si/no | 99,1 % |
| Coincidencia en eleccion multiple | 94,6 % |
| Coincidencia en puntuacion | 94,9 % |
| Precision | 69,5 % vs 69,9 % (-0,4 puntos; intervalo pareado del 90 %: -1,1 a +0,2) |

En una comprobacion de 100 preguntas, la mayor diferencia en una probabilidad fue de 0,27 y 96 de 100 respuestas principales coincidieron. Un arranque nuevo del servidor responde identicamente a una muestra de 150 preguntas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria de los pesos: 10,8 GB medidos en el motor MLX de decisio en un Apple M5 Pro con 64 GB, sin uso de swap.
- Pico de memoria: 12,0 GB con 8k tokens de estado, 13,3 GB con 16k, 15,6 GB con 32k (13,5 GB con diez preguntas a 32k).
- Cabe en un Mac de 32 GB; el autor lo confirma explicitamente.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato MLX, que esta pensado para Apple Silicon.
- Despliegue: motor MLX de decisio (`uv run python -m decisio.serve.vllm_engine --backend mlx --base tachara-ai/Decisio-12b-tuned-mlx-commit`), con decisio 0.34.0 o superior. mlx-lm por si solo carga los pesos pero no aplica el diseno de prompt, la lectura de letras de opcion, las temperaturas ni la regla de compromiso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Decisio-12b-tuned-mlx-commit | 11,9B | hasta 32k de estado | 6 bits MLX | Apache 2.0 | Variante commit, regla si/no |
| Decisio-12b-tuned-mlx-calibrated | 11,9B | hasta 32k de estado | 6 bits MLX | Apache 2.0 | Mismos pesos, solo difiere `decision_config.json` |
| Decisio-12b-tuned-mlx8-calibrated / mlx8-commit | 11,9B | hasta 32k de estado | 8 bits MLX | Apache 2.0 | Mas cercano a bf16, mayor peso |
| Decisio-12b-tuned-commit (bf16) | 11,9B | no disponible | bf16 | Apache 2.0 | Referencia de fidelidad y precision (69,9 %) |

No se dispone de datos de benchmarks comparativos con otros modelos de decision de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en decision tipada; no es un generador de texto general ni un asistente conversacional.
- La cuantizacion a 6 bits introduce diferencias respecto a bf16: hasta 0,27 en una probabilidad y un 4,5 % de respuestas principales distintas en la evaluacion del autor.
- La regla de compromiso modifica la calibracion reportada, no la respuesta; los consumidores deben saber que las probabilidades entre 0,20 y 0,80 se colapsan a los bordes de la banda.
- No se revela la composicion del dataset de entrenamiento, lo que limita la evaluacion de sesgos y de contaminacion mas alla de lo declarado por el autor.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas de entrenamiento.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en GPU NVIDIA sin conversion.
- La rama principal no incluye soporte de aritmetica exacta; para decisiones sobre numeros hay que usar la rama `calculator` con decisio 0.50.2 o superior.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial esta permitido, pero se deben conservar `LICENSE` y `NOTICE`.
- Riesgo de alucinacion y sesgos del modelo base Gemma 4 no cuantificados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx-commit
- Repositorio de pesos bf16: https://huggingface.co/tachara-ai/Decisio-12b-tuned-commit
- Variante calibrated: https://huggingface.co/tachara-ai/Decisio-12b-tuned-mlx-calibrated
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de la rama calculator: https://github.com/aminry/decisio/blob/v0.50.2/docs/calculator.md
- Repositorio decisio: https://github.com/aminry/decisio
