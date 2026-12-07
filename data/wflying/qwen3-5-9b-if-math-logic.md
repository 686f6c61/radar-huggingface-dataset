# wflying/Qwen3.5-9B-IF-MATH-LOGIC

## Resumen

Qwen3.5-9B-IF-MATH-LOGIC es un modelo derivado de Qwen/Qwen3.5-9B desarrollado por el usuario wflying. Se trata de un ajuste fino orientado a tres tareas concretas: seguimiento de instrucciones, razonamiento matematico y razonamiento logico. El autor parte del modelo base denso multimodal de Qwen y aplica un pipeline de tres etapas: un ajuste supervisado (SFT) sobre datos no-thinking, seguido de dos fases consecutivas de aprendizaje por refuerzo con recompensas verificables (RLVR) mediante el algoritmo NGRPO.

La propuesta es relevante porque demuestra como un modelo de 9.653 millones de parametros puede superar en su conjunto de benchmarks objetivo a variantes mucho mayores, como Qwen3.5-35B-A3B, cuando se especializa con RLVR sobre datos verificables. Segun el autor, el modelo alcanza una media de 82,45 puntos en ocho benchmarks frente a los 64,92 del modelo base y los 68,96 de la variante de 35B-A3B, siempre bajo un setup de evaluacion no-thinking.

El modelo conserva la arquitectura multimodal del base (pipeline image-text-to-text, clase `Qwen3_5ForConditionalGeneration`) y se distribuye con licencia Apache 2.0. Esta pensado para inferencia en modo no-thinking, con temperatura 0,6 y top-p 0,95, y orientado a entornos donde priman las respuestas directas y verificables mas que las cadenas de razonamiento largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal condicional (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de entrenamiento | SFT + dos etapas de RLVR con NGRPO |
| Modo de evaluacion | No-thinking (`enable_thinking=False`) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3.5-9B original: un transformer denso multimodal de generacion condicional, con capacidad de entrada de imagen y texto. No se trata de un modelo MoE, por lo que todos los parametros se activan en cada pasada. El pipeline de Hugging Face lo clasifica como image-text-to-text, lo que indica que conserva las capacidades de vision del modelo base, aunque la model card no detalla el modulo visual ni la resolucion de imagen soportada.

El entrenamiento se estructura en tres etapas secuenciales. Primero, un ajuste supervisado sobre datos no-thinking relacionados con las tareas objetivo. Despues, una primera fase de RLVR centrada en matematicas con el dataset wflying/math-rlvr-15k (15.000 ejemplos de razonamiento matematico). Por ultimo, una segunda fase de RLVR sobre wflying/rl-if-math-logic-46k (45.980 ejemplos que mezclan seguimiento de instrucciones, matematicas y razonamiento logico y de tablas). Ambas fases de RLVR emplean NGRPO (Negative-enhanced Group Relative Policy Optimization), un algoritmo que introduce calibracion de ventajas para extraer senal de aprendizaje incluso en grupos de respuestas uniformemente incorrectas, y recorte asimetrico para controlar las actualizaciones de politica. El checkpoint liberado es el resultado de la segunda fase de RLVR.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking, con respuestas directas y concisas.
- Razonamiento matematico avanzado, incluyendo problemas de competicion (AIME, HMMT) y respuestas con formato `\boxed{}`.
- Seguimiento de instrucciones estricto, evaluado con IFEval e IFBench.
- Razonamiento logico y sobre tablas, evaluado con ZebralogicBench.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base Qwen3.5-9B.
- Conocimiento general y razonamiento cientifico (MMLU-redux, GPQA-diamond).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo de pensamiento explicito: el modelo esta entrenado y evaluado con `enable_thinking=False`, por lo que su uso previsto es no-thinking.

## Casos de uso

- Resolucion de problemas matematicos en produccion: el modelo puede integrarse en un servicio de respuesta automatica a consultas de algebra, calculo o competicion, devolviendo la respuesta final en formato `\boxed{}` y con un rendimiento reportado de 90,21 en AIME24 y 85 en AIME25.
- Generacion de contenido educativo y ejercicios resueltos: util para plataformas de aprendizaje que necesitan explicaciones paso a paso de problemas matematicos y logicos con alta tasa de acierto verificable.
- Validacion de instrucciones en pipelines de datos: gracias a sus resultados en IFEval (91,73) e IFBench (59,33), puede emplearse como modelo juez o generador de respuestas que deben cumplir restricciones de formato estrictas.
- Razonamiento sobre tablas y datos estructurados: su puntuacion de 93,3 en ZebralogicBench lo hace adecuado para tareas de extraccion, comparacion y deduccion sobre tablas en informes o hojas de calculo.
- Asistente tecnico con entrada de imagen: al conservar la capacidad image-text-to-text, puede procesar capturas de problemas escritos a mano o diagramas y resolver la cuestion planteada.
- Evaluacion comparativa interna de modelos: sirve como referencia especializada para medir la eficacia de tecnicas RLVR en equipos de investigacion que trabajan con modelos de 9B.
- Filtrado y verificacion de soluciones en entornos de correccion automatica: el modelo puede comprobar si una respuesta matematica o logica cumple los criterios verificables definidos por el sistema.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados con EvalScope en modo no-thinking, temperatura 0,6 y top-p 0,95:

| Modelo | Media | IFEval | IFBench | AIME24 | AIME25 | HMMT25 | ZebralogicBench | GPQA-diamond | MMLU-redux |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen3.5-35B-A3B | 68,96 | 86,1 | 37,3 | 63,5 | 55,6 | 47,1 | 86,4 | 82,8 | 92,9 |
| Qwen3.5-9B | 64,92 | 84,29 | 33,58 | 70,83 | 51,66 | 39,37 | 71,5 | 78,54 | 89,6 |
| Qwen3.5-9B-RL-IF-MATH-LOGIC | 82,45 | 91,73 | 59,33 | 90,21 | 85 | 73,54 | 93,3 | 76,52 | 89,95 |

Respecto al modelo base Qwen3.5-9B, el ajuste mejora la media en 17,53 puntos, con incrementos de 7,44 en IFEval, 25,75 en IFBench, 19,38 en AIME24, 33,34 en AIME25, 34,17 en HMMT25 y 21,80 en ZebralogicBench. MMLU-redux sube 0,35 puntos, mientras que GPQA-diamond baja 2,02 puntos. Frente a Qwen3.5-35B-A3B, la media es 13,49 puntos superior en este conjunto de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 19,3 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- Cuantizacion a 8 bits: alrededor de 10-11 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantizacion a 4 bits: alrededor de 6-7 GB de VRAM, viable en RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores.
- GPUs recomendadas para produccion: A100 40/80 GB, H100, L40S o RTX 4090 para despliegues de baja latencia en bf16.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas en bf16 ajustado, y en 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers con soporte Qwen3.5, vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no se distribuyen en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en 8 benchmarks | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen3.5-9B-RL-IF-MATH-LOGIC | 9,65B | No disponible | 82,45 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B (aprox.) | No disponible | 64,92 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B | 35B totales (MoE, aprox.) | No disponible | 68,96 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos incluidos por el autor en su evaluacion. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado en modo no-thinking; su comportamiento en modo thinking no esta documentado y podria degradarse.
- GPQA-diamond empeora 2,02 puntos respecto al base, lo que sugiere una posible perdida de rendimiento en razonamiento cientifico de nivel avanzado tras el ajuste.
- Los benchmarks reportados son autoinformados por el autor y no han sido verificados de forma independiente; las comparaciones solo aplican al setup de decodificacion indicado.
- No se documentan los idiomas soportados; el rendimiento fuera del ingles es desconocido.
- No se detalla la longitud de contexto efectiva del modelo ni si el ajuste la modifica respecto al base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios fuera de matematicas, logica y seguimiento de instrucciones.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen3.5-9B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales que conviene revisar.
- El repo tiene muy pocas descargas (55) y ningun like en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; habria que generarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wflying/Qwen3.5-9B-IF-MATH-LOGIC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset RLVR de matematicas: https://huggingface.co/datasets/wflying/math-rlvr-15k
- Dataset RLVR mixto: https://huggingface.co/datasets/wflying/rl-if-math-logic-46k
- Paper de NGRPO: https://arxiv.org/abs/2509.18851
- EvalScope: https://github.com/modelscope/evalscope
