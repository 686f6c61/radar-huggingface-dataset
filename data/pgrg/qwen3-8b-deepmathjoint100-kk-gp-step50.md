# PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50

## Resumen

Qwen3-8B-DeepMathJoint100-KK-Gp-step50 es un ajuste fino (fine-tuning) experimental del modelo Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face. Se trata de un modelo de generacion de texto de 8.190.735.360 parametros, derivado directamente de la familia Qwen3 de Alibaba, orientado a tareas de razonamiento matematico y logica (en concreto, puzles de "Knights and Knaves" tras un entrenamiento con 100 pasos de Adam conjunto sobre DeepMath-Hard y 50 pasos adicionales en esta etapa).

El interes de esta publicacion es metodologico mas que de rendimiento: el autor documenta una tecnica de entrenamiento en la que solo los gradientes en la posicion del prompt contribuyen a la actualizacion de Adam (con alpha = 1). Es un experimento de investigacion sobre el ajuste de modelos de razonamiento con datos matematicos dificiles, mas que un modelo listo para produccion.

Al estar publicado bajo licencia Apache 2.0 y con pesos en formato safetensors (16,4 GB en el repositorio), es facilmente reproducible e integrable con la libreria transformers. Sin embargo, la model card es minima: no incluye benchmarks, idiomas declarados ni detalles sobre el dataset completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun el modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en BF16 (el modelo base admite cuantizacion estandar como 8-bit, 4-bit, GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponibles (la model card no declara idiomas; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con digests SHA256 en `checksums.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de aproximadamente 8,19 mil millones de parametros. Sobre esa base se realizo una etapa de ajuste fino con:

- Datos de entrenamiento: puzles de "Knights and Knaves" obtenidos tras 100 pasos de Adam conjunto sobre el dataset DeepMath-Hard.
- Pasos de entrenamiento en esta etapa: 50.
- Learning rate: 1e-6.
- Semilla de entrenamiento: 42.
- Precision de inferencia recomendada: BF16.

La innovacion tecnica destacada es que solo los gradientes en la posicion del prompt contribuyen a la actualizacion de Adam (con alpha = 1). Se trata de una variante de entrenamiento enfocada en la propagacion de senal desde el prompt, documentada por el autor de forma muy breve. La model card no proporciona informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o tecnicas de razonamiento adicionales.

## Capacidades

- Generacion de texto en ingles (segun el contenido de la model card y los datos de entrenamiento).
- Razonamiento matematico y logico, en particular resolucion de puzles de "Knights and Knaves" (caballeros y escuderos).
- Razonamiento multi-paso, herencia del modelo base Qwen3-8B.
- Capacidades generales de Qwen3-8B: generacion de codigo, matematicas, conversacion multi-turno y soporte de tool calling (segun el modelo base, no documentadas de forma especifica para este fine-tune).
- No hay evidencia en la informacion disponible de soporte de vision, audio o modo thinking explicito mas alla del heredado del modelo base.

## Casos de uso

- Investigacion en metodos de entrenamiento: reproducir y analizar el efecto de usar solo gradientes de la posicion del prompt durante la actualizacion de Adam, comparando con el ajuste fino estandar sobre Qwen3-8B.
- Evaluacion de razonamiento logico en puzles: aplicar el modelo a problemas de "Knights and Knaves" para estudiar si el ajuste con datos de DeepMath-Hard mejora la resolucion de este tipo de enunciados.
- Benchmark comparativo de fine-tunes matematicos: usarlo como checkpoint intermedio (step 50) en una curva de entrenamiento para medir el impacto de cada paso sobre tareas de razonamiento.
- Experimentos de seguridad y consistencia: al ser un fine-tune minimalista sobre Qwen3-8B, permite analizar si un ajuste corto (50 pasos, lr 1e-6) introduce o corrige sesgos en problemas de logica.
- Base para experimentos de decodificacion: al publicar los pesos en BF16 con safetensors, se puede cargar en transformers y probar estrategias de muestreo o prompting sobre un modelo ya especializado en logica.
- Docencia y formacion: como ejemplo practico de fine-tuning con la libreria transformers y de publicacion de checkpoints reproducibles (SHA256, datos de entrenamiento documentados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo de pesos, por lo que se recomienda al menos 24 GB de VRAM para inferencia con margen para el contexto y activaciones (p. ej., RTX 3090/4090 de 24 GB o A10G).
- En cuantizacion 8-bit: alrededor de 8-9 GB de pesos; posible en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) segun longitud de contexto.
- En cuantizacion 4-bit: alrededor de 4-5 GB de pesos; cabe en GPUs de 8-12 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S; para experimentacion: RTX 4090, RTX A6000.
- Opciones de despliegue: Hugging Face transformers (con `torch_dtype="auto"` y `use_safetensors=True`), vLLM, TGI y llama.cpp (previa conversion a GGUF). No se han publicado configuraciones probadas por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50 | 8,19 B | No disponible | Apache 2.0 | Hugging Face | Fine-tune experimental de Qwen3-8B, 0 descargas y 0 likes al momento de la ficha |
| Qwen/Qwen3-8B (modelo base) | 8,19 B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo oficial de Alibaba, ampliamente usado y con benchmarks publicados por el autor original |
| Otros fine-tunes matematicos sobre Qwen3-8B | No disponible | No disponible | Variable (mayoria Apache 2.0) | Hugging Face | No se dispone de datos concretos de comparacion en la informacion proporcionada |

No se dispone de datos de rendimiento del modelo para compararlo numericamente con alternativas; la comparativa se limita a la estructural.

## Limitaciones y advertencias

- Es un checkpoint experimental con 0 descargas y 0 likes; no hay evidencia externa de calidad ni validacion por terceros.
- La model card no documenta el dataset completo, el numero de tokens, ni los hiperparametros mas alla de los 50 pasos, lr 1e-6 y seed 42. La reproducibilidad total no esta garantizada.
- El ajuste se concentra en puzles de "Knights and Knaves" y DeepMath-Hard; puede degradar el rendimiento general del modelo base en otras tareas (riesgo de sobreajuste o perdida de capacidades conversacionales).
- No se declaran idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- No hay datos de sesgos ni de tasas de alucinacion; al ser un modelo de razonamiento logico, los errores en cadenas de inferencia son plausibles y no estan cuantificados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tambien debe cumplir su propia licencia y condiciones de uso.
- La tecnica de "solo gradientes de la posicion del prompt" no esta respaldada por un paper o documentacion tecnica en la informacion disponible; conviene tratarla como una hipotesis experimental.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-KK-Gp-step50
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
