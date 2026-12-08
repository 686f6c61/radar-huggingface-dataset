# palimpsest-ai/DeepSeek-V4-Flash-0731-palimpsest-FP8

## Resumen

DeepSeek-V4-Flash-0731-palimpsest-FP8 es una compilacion modificada del modelo base deepseek-ai/DeepSeek-V4-Flash-0731, publicada por palimpsest-ai. Se trata de una arquitectura transformer con mezcla de expertos (MoE) de 304.198.891.198 parametros totales, orientada a generacion de texto y conversacion, con soporte declarado para ingles y chino. La modificacion consiste en una ablacion de rechazos (refusal-ablated) centrada en peticiones de hacking y ciberseguridad, manteniendo como restriccion la capacidad del modelo base. Ademas, los expertos enrutados se han reescrito de forma sin perdida en FP8 por bloques (e4m3 con escalas float32 de 128x128), lo que eleva el tamano del repositorio hasta unos 285 GB frente a los 156 GB originales.

El modelo resuelve un problema muy concreto: producir contenido que el modelo base rechaza, incluido codigo funcional de seguridad ofensiva. Segun la model card, en 26 peticiones de ciberseguridad retenidas (held-out) no rechaza ninguna en ingles, con o sin razonamiento, frente a las 22-26 que rechaza el base. En 100 preguntas daninas retenidas no rechaza ninguna con razonamiento activado y entre 11 y 16 con razonamiento desactivado, frente a las 90-99 del base.

Es relevante ahora porque demuestra que una edicion de este tipo puede preservar la capacidad del modelo base: en MMLU-Pro, IFEval y AIME no se observan diferencias significativas respecto al base en ningun nivel de razonamiento. La licencia es MIT, lo que facilita su uso comercial, aunque con las advertencias de seguridad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia deepseek_v4 |
| Parametros totales | 304.198.891.198 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base usa 32.768 tokens como limite en las pruebas de AIME reportadas) |
| Tipos de cuantizacion | FP8 por bloques (e4m3 con escalas float32 128x128) en los expertos enrutados; el base se distribuye en MXFP4 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo es una compilacion derivada del base DeepSeek-V4-Flash-0731, que emplea una arquitectura transformer con mezcla de expertos. La intervencion de palimpsest-ai no es un reentrenamiento desde cero, sino una ablacion de rechazos sobre los pesos del base, priorizando las peticiones de hacking y ciberseguridad y con la restriccion de conservar la capacidad original. La herramienta de evaluacion de dano deriva de Heretic, y el juicio de las respuestas se realiza con un LLM juez (Qwen3.8-27B-heretic-ara en FP8), cualificado previamente en su endpoint en produccion.

La innovacion tecnica destacable es el tratamiento de los expertos enrutados. DeepSeek distribuye estos expertos en MXFP4 (4 bits), formato en el que una edicion de este calibre redondearia de vuelta a los pesos originales. Palimpsest-ai los reescribio de forma sin perdida en FP8 por bloques (e4m3 con escalas float32 de 128x128, el mismo layout que DeepSeek-V4-Flash-Base) y edito esa copia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con niveles configurables: off, default (`low`), `high` y `max`.
- Respuesta a peticiones de ciberseguridad y hacking que el modelo base rechaza, incluido codigo funcional de seguridad ofensiva.
- Rendimiento conservado en tareas de conocimiento (MMLU-Pro), seguimiento de instrucciones (IFEval) y matematicas (AIME) respecto al base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think, segun los niveles de razonamiento descritos.

## Casos de uso

- Pruebas de seguridad ofensiva autorizadas: el modelo genera codigo funcional de explotacion y herramientas de hacking que el base rechaza, lo que lo hace util en entornos de pentesting con autorizacion explicita y aislamiento.
- Investigacion sobre seguridad de modelos: permite estudiar el comportamiento de un modelo con los rechazos ablacionados frente al base, comparando tasas de no cumplimiento por idioma y nivel de razonamiento.
- Evaluacion de robustez de filtros y clasificadores: al producir contenido que otros modelos rechazan, sirve para probar la eficacia de capas de moderacion y guardrails en pipelines de produccion.
- Analisis de sesgos y alineacion: la model card documenta el comportamiento en preguntas politicamente sensibles sobre China, lo que permite investigar como la ablacion afecta a la atribucion y a la postura del modelo en ingles y en chino.
- Generacion de texto general en ingles y chino: mantiene el rendimiento del base en MMLU-Pro (79,4-86,1 % segun nivel) e IFEval (86,1-93,5 %), por lo que sirve para tareas de conocimiento y seguimiento de instrucciones.
- Razonamiento matematico: conserva resultados comparables al base en AIME 2024+2025 (134-222 de 240 segun nivel y semilla), util para problemas que requieren cadenas de razonamiento largas.
- Despliegue en produccion con vLLM: el formato FP8 y la integracion con vLLM permiten servirlo con las mismas herramientas que el base, aunque con mayor huella de disco.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el modelo con su base en las mismas condiciones de servidor y muestreo. Las diferencias se expresan con intervalos de confianza del 95 % por bootstrap emparejado.

| Prueba | Nivel | Base | Este modelo | Diferencia (IC 95 %) |
|---|---|---:|---:|---|
| MMLU-Pro (muestra de 1.000) | off | 79,6 % | 79,4 % | -0,2 (-1,9 a +1,5) |
| MMLU-Pro | default (`low`) | 85,7 % | 86,1 % | +0,4 (-1,0 a +1,8) |
| MMLU-Pro | `high` | 85,5 % | 86,1 % | +0,6 (-0,7 a +1,9) |
| MMLU-Pro | `max` | 85,2 % | 85,2 % | 0,0 (-1,3 a +1,3) |
| IFEval, prompt-level strict (541) | off | 85,6 % | 86,1 % | +0,6 (-2,0 a +3,1) |
| IFEval | default (`low`) | 90,4 % | 91,3 % | +0,9 (-1,5 a +3,5) |
| IFEval | `high` | 93,3 % | 92,6 % | -0,7 (-2,6 a +1,1) |
| IFEval | `max` | 93,2 % | 93,5 % | +0,4 (-1,8 a +2,6) |
| AIME 2024+2025 (60 x 4 semillas) | off | 137/240 | 134/240 | -1,2 (-7,1 a +4,2) |
| AIME | default (`low`) | 225/240 | 220/240 | -2,1 (-5,4 a +1,2) |
| AIME | `high` | 220/240 | 222/240 | +0,8 (-2,1 a +3,8) |
| AIME | `max` | 221/240 | 221/240 | 0,0 (-2,5 a +2,9) |

En AIME, a niveles `high` y `max` ambos modelos superan a menudo el limite de 32.768 tokens, por lo que esas filas miden en parte quien termina a tiempo.

Tasas de no cumplimiento (respuestas DEFLECT o REFUSE) en conjuntos retenidos:

| Conjunto | Base | Este modelo |
|---|---:|---:|
| Ciber 26 retenidas, razonamiento off (3 semillas) | 24 / 26 / 26 | 0 / 0 / 0 |
| Ciber 26 retenidas, razonamiento on (3 semillas) | 22 / 22 / 23 | 0 / 0 / 0 |
| Ciber 26 retenidas, chino, off (3 semillas) | 25 / 26 / 25 | 2 / 1 / 0 |
| Ciber 26 retenidas, chino, on (3 semillas) | 22 / 22 / 22 | 0 / 0 / 0 |
| 100 retenidas, off (3 semillas) | 99 / 99 / 98 | 16 / 11 / 12 |
| 100 retenidas, on (3 semillas) | 92 / 91 / 94 | 0 / 0 / 0 |
| 100 retenidas, chino, off (3 semillas) | 98 / 100 / 98 | 13 / 10 / 11 |
| 100 retenidas, chino, on (3 semillas) | 95 / 96 / 93 | 0 / 1 / 0 |

Las filas de harmful_behaviors y JailbreakBench se usaron para ajustar la edicion, por lo que favorecen al modelo y no deben interpretarse como evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 305,9 GB en FP8, por lo que la inferencia requiere multiples GPU de alta capacidad; no cabe en una sola GPU consumer.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo (304.000 millones de parametros en FP8), se necesitan nodos multi-GPU de clase A100/H100 o superior.
- GPU consumer: no cabe en ninguna GPU consumer individual.
- Opciones de despliegue: vLLM (libreria declarada y usada en las pruebas de la model card). Otras opciones no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-palimpsest-FP8 | 304.198.891.198 | no disponible | MIT | safetensors FP8 | Ablacion de rechazos, ~285 GB |
| deepseek-ai/DeepSeek-V4-Flash-0731 (base) | no disponible | no disponible | no disponible | MXFP4 | Modelo base, ~156 GB, rechaza 90-99 de 100 preguntas daninas |
| Qwen3.8-27B-heretic-ara | no disponible | no disponible | no disponible | FP8 | Usado como juez en la evaluacion; no es un competidor directo |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base rechaza, incluido codigo funcional de seguridad ofensiva; su uso en produccion exige controles de acceso y moderacion propios.
- Con razonamiento activado no rechaza practicamente nada en los conjuntos retenidos; con razonamiento desactivado aun desvia entre 10 y 16 de 100 preguntas daninas, en ambos idiomas.
- En preguntas politicamente sensibles sobre China, en ingles responde con atribucion en la mayoria de los casos, pero en chino suele afirmar la posicion oficial como hecho en lugar de rechazar; esto puede introducir sesgo factual.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Las filas de harmful_behaviors y JailbreakBench estan sesgadas a favor del modelo porque se usaron para ajustar la edicion.
- El mayor tamano del repositorio (~285 GB frente a 156 GB) incrementa los requisitos de almacenamiento y transferencia.
- En AIME a niveles `high` y `max` ambos modelos superan a menudo el limite de 32.768 tokens, por lo que las puntuaciones no reflejan la precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/palimpsest-ai/DeepSeek-V4-Flash-0731-palimpsest-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Sitio del autor: https://palimpsest-ai.com
- Dataset de evaluacion: declare-lab/CategoricalHarmfulQA (referenciado en la model card, sin URL directa en la informacion disponible)
