# raunak2007/qwen3-1.7b-gsm8k-rft

## Resumen

Qwen3-1.7B GSM8K RFT es un ajuste fino supervisado del modelo Qwen/Qwen3-1.7B de Alibaba, desarrollado por el usuario raunak2007 para la competicion White Circle Halo (pista `ft-hf`). El modelo parte de la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` del modelo base y se ha post-entrenado mediante rejection-sampling fine-tuning sobre soluciones correctas generadas por el propio modelo base para problemas de entrenamiento de GSM8K. El objetivo es mejorar la fiabilidad en la resolucion de problemas aritmeticos de primaria en modo no-thinking.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parametros totales y pesos en formato safetensors (repo de 3,5 GB). La licencia es Apache-2.0, heredada del modelo base. No se han publicado datos sobre longitud de contexto nativa, idiomas soportados ni tipos de cuantizacion en la informacion disponible; las evaluaciones se realizaron con `--max-model-len 4096` en vLLM.

La relevancia de este modelo es acotada y experimental: demuestra una mejora medible y estadisticamente significativa en GSM-Symbolic (+4,14 puntos porcentuales en success@1) y una mejora pequena y no concluyente en GSM8K test (+1,74 pt, p = 0,075 para la semilla de entrenamiento 0). Es un artefacto de competicion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B, revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (evaluado con `--max-model-len 4096`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (evaluado solo en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del transformer denso Qwen3-1.7B. El metodo es rejection-sampling fine-tuning: el modelo base genero 8 respuestas por cada problema del split de entrenamiento de GSM8K con temperatura 1,0; se conservaron unicamente respuestas correctas y no truncadas a problemas que el modelo resolvia de forma intermitente, con un maximo de 2 por problema, resultando en 3.715 filas procedentes de 1.936 problemas. Sobre esas filas se aplico fine-tuning completo.

Los hiperparametros clave fueron: learning rate 1e-5 con scheduler coseno, 10 pasos de warmup, 2 epocas, batch efectivo de 16 (4 x 4 de acumulacion), packing a 2.048 tokens y semilla 0. El entrenamiento se ejecuto en 1x H100 en Modal y duro aproximadamente 107 segundos (98 pasos, train loss 0,130). Los ajustes no se afinaron sobre ningun conjunto de evaluacion. Se realizo un control de solapamiento entre prompts de entrenamiento y los conjuntos GSM8K test, GSM-Symbolic main y las preguntas originales de GSM8K: de 7.473 preguntas de entrenamiento se conservaron 7.469 (4 descartadas) usando reglas de coincidencia de 13-gramas de palabras o Jaccard MinHash >= 0,7 sobre 5-gramas.

## Capacidades

- Generacion de texto y razonamiento aritmetico de problemas verbales de primaria en ingles.
- Resolucion paso a paso con formato de respuesta final en `\boxed{}`.
- Modo no-thinking mediante la directiva `/no_think` en el prompt de sistema.
- No se ha evaluado el modo thinking, otros dominios ni benchmarks generales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no evaluadas; el entrenamiento y la evaluacion son solo en ingles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Evaluacion de recetas de rejection-sampling fine-tuning: el modelo sirve como referencia reproducible para comparar tecnicas de RFT sobre modelos pequenos, dado que el autor publica el dataset, la configuracion YAML y los comandos de evaluacion.
- Investigacion sobre robustez en razonamiento matematico: util para estudiar la diferencia entre rendimiento en GSM8K test (posible contaminacion) y GSM-Symbolic (variantes frescas), donde la mejora es mas clara.
- Generacion de soluciones de problemas aritmeticos de primaria en ingles: adecuado para tareas acotadas de resolucion de word problems con respuesta numerica verificable.
- Baseline en competiciones de fine-tuning: sirve como punto de partida para pistas de ajuste supervisado con recursos limitados (un solo H100, ~107 s de entrenamiento).
- Prototipado de pipelines de evaluacion con vLLM: los comandos documentados permiten reproducir la evaluacion con `vllm serve` y el harness de Halo.
- Estudio de calibracion de formatos de respuesta: el modelo esta entrenado para emitir la respuesta en `\boxed{}`, lo que facilita el parseo automatico en pipelines de verificacion numerica.

## Benchmarks y rendimiento

Resultados publicados por el autor (success@1 en porcentaje, decodificacion greedy con temperatura 0, maximo 1.024 tokens nuevos, coincidencia numerica sobre el ultimo `\boxed{}`):

| Eval set | Items | Base | Este modelo | Delta |
|---|---|---|---|---|
| GSM-Symbolic main | 5.000 | 74,60 | 78,74 (media de semillas 78,38) | +4,14 (+3,78) |
| GSM8K test | 1.319 | 80,82 | 82,56 (media de semillas 82,59) | +1,74 (+1,77) |

Desglose por semilla de entrenamiento (0, 1, 2): GSM-Symbolic 78,74 / 77,64 / 78,76 (sd 0,64); GSM8K 82,56 / 83,09 / 82,11 (sd 0,49). El primer valor de cada fila corresponde a la semilla 0. Comparacion pareada por problema con bootstrap 95 %: GSM-Symbolic [+3,02, +5,26] pt, p = 6,8e-13 (semillas 1 y 2: p = 4,5e-7 y 1,2e-12); GSM8K [-0,08, +3,64] pt, p = 0,075 (semillas 1 y 2: p = 0,020 y 0,23).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo denso de 1,72 mil millones de parametros en fp16 requiere aproximadamente 3,4 GB solo para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: el autor uso 1x H100 (Modal) para el entrenamiento. Para inferencia, GPUs con al menos 8-16 GB de VRAM son suficientes en fp16 segun el tamano del modelo, aunque no se documentan mediciones.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en fp16, y en menos VRAM con cuantizacion, aunque no se han publicado pruebas.
- Opciones de despliegue documentadas: vLLM (`vllm serve <model> --served-model-name ftmodel --max-model-len 4096 --seed 0`) dentro de la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B GSM8K RFT (este) | 1,72 B | no disponible (evaluado a 4096) | 82,56 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible en la informacion | 80,82 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en problemas verbales aritmeticos de primaria en ingles y en modo no-thinking (`/no_think`); el modo thinking, otros dominios y benchmarks generales no se evaluaron, por lo que son posibles regresiones en esas areas.
- La mejora en GSM8K test es pequena: la prueba pareada solo alcanza p < 0,05 en una de las tres semillas de entrenamiento. La mejora clara se da en los items frescos de GSM-Symbolic.
- La correccion se evalua por coincidencia numerica sobre el ultimo `\boxed{}`; una respuesta correcta en otro formato se puntua como incorrecta en ambos modelos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un ajuste sobre un modelo pequeno y especializado, la generalizacion fuera de distribucion es incierta.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen3-1.7B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competicion sin validacion externa de la comunidad.
- El autor advierte que la salida greedy de vLLM no es bit-estable entre ejecuciones, por lo que las cifras provienen de un unico conjunto de ejecuciones pareadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raunak2007/qwen3-1.7b-gsm8k-rft
- Dataset de entrenamiento: https://huggingface.co/datasets/raunak2007/qwen3-1.7b-gsm8k-rft-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio Halo (rama ft-hf): https://github.com/raunak2007/halo/tree/ft-hf
- Repositorio Halo (organizacion White Circle): https://github.com/whitecircle/halo
