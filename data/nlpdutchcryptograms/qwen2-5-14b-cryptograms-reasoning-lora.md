# NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora

## Resumen

El modelo `qwen2.5-14b-cryptograms-reasoning-lora` es un adaptador LoRA (PEFT) desarrollado por NLPDutchCryptograms sobre la base de `Qwen/Qwen2.5-14B-Instruct`. Su proposito es resolver pistas de criptogramas (crucigramas cripticos) en neerlandes, generando una cadena de razonamiento en cuatro pasos fijos (Directe link, Woordspel, Constructie, Controle) antes de emitir la respuesta final en una linea que comienza por `Antwoord:`. El adaptador se entrena sobre el dataset DutchCryptograms-Reasoning y forma parte de un estudio academico del curso de NLP de la KU Leuven (2026-2027) que investiga si incluir pasos de razonamiento en los datos de entrenamiento mejora la resolucion de pistas cripticas.

El problema que aborda es el de los criptogramas neerlandeses, un tipo de crucigrama criptico en el que la pista combina juego de palabras, construccion morfologica y verificacion semantica. Es un dominio linguistico estrecho, con fuerte dependencia del neerlandes y de convenciones especificas del genero. El modelo base Qwen2.5-14B-Instruct aporta la arquitectura transformer densa y el conocimiento multilingue; el adaptador anade el formato de razonamiento y la tarea concreta.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador especializado de bajo coste (0,3 GB de repo) sobre un modelo de 14B; por otro, el resultado del estudio es un hallazgo negativo relevante: anadir razonamiento explicito al entrenamiento no mejoro el exact match en ninguno de los modelos base evaluados. El adaptador es, por tanto, mas interesante como pieza de un experimento controlado que como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA no declara numero de parametros en la informacion disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer denso de 14.000 millones de parametros. El adaptador es un LoRA de bajo rango entrenado con PEFT, con un unico objetivo: dado un prompt en neerlandes con la pista y su enumeracion, generar una razon de cuatro pasos fijos y terminar con una linea `Antwoord: <oplucion>`. El prompt de entrenamiento incluye un system message en neerlandes y la instruccion de terminar con esa linea; la model card insiste en que el prompt de inferencia debe coincidir con el de entrenamiento.

El entrenamiento forma parte de un estudio controlado: cada modelo base (Qwen2.5-1.5B, 3B y 14B) se afino dos veces con los mismos datos, prompt, hiperparametros y semilla, una vez con objetivo pista → respuesta y otra con pista → razonamiento → respuesta. La unica diferencia entre ambas condiciones es la presencia de los pasos de razonamiento en el texto objetivo. El adaptador que nos ocupa es la condicion con razonamiento sobre el 14B. El dataset es NLPDutchCryptograms/DutchCryptograms-Reasoning; el numero de tokens de entrenamiento, la composicion exacta del dataset y los detalles de hiperparametros (salvo la mencion a una variante con learning rate 1e-4) no se detallan en la informacion disponible. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en neerlandes orientada a la resolucion de pistas de criptogramas.
- Razonamiento estructurado en cuatro pasos fijos: Directe link, Woordspel, Constructie y Controle, seguido de la respuesta final.
- Salida en formato controlado: la respuesta se extrae de la ultima linea que empieza por `Antwoord:`.
- Resolucion de pistas con enumeracion, incluyendo el conteo del digrafo *ij* como una sola letra.
- Generacion con muestreo multiple (hasta 20 muestras por pista) para explorar candidatos, tal como se evalua con pass@20.
- No se declaran capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al neerlandes segun la model card; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Investigacion sobre razonamiento en modelos de lenguaje: el adaptador sirve como condicion experimental para comparar entrenamiento con y sin pasos de razonamiento, con un diseno controlado (mismos datos, prompt, hiperparametros y semilla).
- Evaluacion de adaptadores LoRA sobre modelos de 14B: util para medir el coste y el efecto de un ajuste fino de bajo rango en una tarea linguistica estrecha.
- Generacion de candidatos en un solucionador asistido de criptogramas: con 20 muestras por pista y temperature 0.7, top_p 0.95, se obtiene al menos una respuesta correcta en el 14 % de las pistas del test, lo que puede alimentar un ranking o verificador posterior.
- Estudio de errores en dominios cripticos: la model card remite a un analisis manual de 25 errores por adaptador, util para taxonomias de fallo en tareas de juego de palabras.
- Docencia y proyectos de NLP: el codigo, el dataset y los adaptadores de la serie (1.5B, 3B, 14B) permiten reproducir el experimento en un curso.
- Comparacion de estrategias de prompting y decodificacion: el adaptador permite medir exact match con decodificacion greedy frente a pass@20 con muestreo, aislando el efecto del razonamiento en el objetivo.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados). Test set de 100 pistas, no usado en entrenamiento ni en seleccion de checkpoint. Intervalos al 95 % por bootstrap.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-14B-Instruct sin ajuste | 4,0 [1,0; 8,0] | 20,0 | 9,0 [4,0; 15,0] |
| LoRA pista → respuesta | 4,0 [1,0; 8,0] | 32,0 | 12,0 [6,0; 19,0] |
| LoRA pista → razonamiento → respuesta (este adaptador) | 0,0 [0,0; 0,0] | 12,0 | 14,0 [7,0; 21,0] |

| Diferencia pareada (puntos porcentuales) | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | −4,0 [−8,0; −1,0] | +5,0 [−1,0; +12,0] |
| Adaptador con razonamiento − adaptador sin razonamiento | −4,0 [−8,0; −1,0] | +2,0 [−4,0; +8,0] |

En validacion (50 pistas, usadas para elegir checkpoint), aciertos con decodificacion greedy: modelo base 3/50; pista → respuesta 5/50; pista → razonamiento → respuesta 1/50. El autor senala que el intervalo [0,0; 0,0] no implica tasa cero: con 100 pistas, 0 aciertos es compatible con una tasa de hasta el 3,6 % (cota superior binomial exacta al 95 %).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en el repositorio; requiere cargar el modelo base Qwen2.5-14B-Instruct completo para inferencia.
- VRAM estimada para el modelo base en precision completa (fp16/bf16): aproximadamente 28 GB solo para pesos, mas memoria para KV cache y activaciones.
- Con cuantizacion de 8 bits, el modelo base se situa en torno a 14-16 GB de VRAM; con 4 bits, en torno a 8-10 GB, aunque estos valores no se declaran en la model card y dependen de la implementacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para fp16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo base en fp16 de forma ajustada o en 8 bits con holgura.
- En GPU de consumo con 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) seria necesario cuantizar el modelo base a 4 bits.
- Opciones de despliegue: transformers + peft (probado con transformers 5.20.2 y peft 0.21.3), accelerate; para servir el modelo base con mayor throughput, vLLM o TGI requeririan fusionar el adaptador en el modelo base o usar soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparacion mas directa la ofrece el propio estudio, con los mismos datos y protocolo:

| Sistema | Parametros | Contexto | Exact match (%) | pass@20 (%) | Licencia |
|---|---|---|---|---|
| Este adaptador (14B + LoRA razonamiento) | 14B + LoRA | No disponible | 0,0 | 14,0 | CC-BY-SA-4.0 |
| qwen2.5-14b-cryptograms-answer-lora | 14B + LoRA | No disponible | 4,0 | 12,0 | CC-BY-SA-4.0 |
| Qwen2.5-14B-Instruct sin ajuste | 14B | No disponible | 4,0 | 9,0 | No disponible en esta ficha |

En la serie del estudio existen tambien adaptadores equivalentes sobre Qwen2.5-1.5B-Instruct y Qwen2.5-3B-Instruct, y variantes con learning rate 1e-4, pero sus resultados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo: 0 % de exact match con decodificacion greedy en el test de 100 pistas; el autor lo describe como la puntuacion greedy mas baja de los tres sistemas de 14B evaluados.
- El razonamiento explicito no mejoro el exact match en ningun modelo base del estudio; en este caso lo empeoro de forma estadisticamente significativa frente al modelo base (−4,0 puntos, intervalo pareado que excluye cero).
- La tasa de respuestas con longitud correcta segun la enumeracion cae al 12 % (frente al 32 % del adaptador sin razonamiento y el 20 % del modelo base).
- El adaptador esta especializado en neerlandes y en el formato exacto de prompt de entrenamiento; desviarse del system message o de la instruccion de terminar con `Antwoord:` puede degradar la salida.
- Riesgo de alucinacion en un dominio donde las pistas admiten interpretaciones multiples y el modelo debe elegir una solucion verificable; el analisis de errores del autor documenta los tipos de fallo.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir-al-igual, lo que obliga a licenciar obras derivadas bajo la misma licencia; conviene revisar las condiciones del modelo base Qwen2.5-14B-Instruct, que no se detallan en esta ficha.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false` y proceden de un proyecto de curso, no de una evaluacion independiente.
- Sin datos publicados sobre sesgos, comportamiento fuera del dominio de criptogramas ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Codigo del estudio: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Analisis de errores: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code#error-analysis
- Adaptador pista → respuesta (14B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Adaptador pista → respuesta (14B, lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Adaptador razonamiento (14B, lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
- Adaptador pista → respuesta (3B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Adaptador razonamiento (3B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
- Adaptador pista → respuesta (1.5B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Adaptador razonamiento (1.5B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
