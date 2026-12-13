# Timmor/oulipo-bot-ministral-3-3b

## Resumen

Oulipo-bot (Ministral 3 3B) es un ajuste fino del modelo mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollado por Timmor para la competicion White Circle Halo (pista ft-mistral). El modelo esta especializado en escritura con restricciones oulipianas exactas, en frances e ingles: lipogramas (una letra nunca aparece), acrosticos (las iniciales de cada linea forman una palabra), tautogramas (todas las palabras de tres o mas letras empiezan por la misma letra) y recuentos exactos de palabras. Un mismo prompt puede combinar hasta tres de estas restricciones.

Arquitectonicamente hereda la estructura multimodal de Ministral 3 3B (transformador con torre de vision intacta), con 3.849.090.048 parametros en bf16. El entrenamiento consistio en un SFT con LoRA de rango 32 sobre 7.067 conversaciones generadas por el propio modelo base mediante decodificacion restringida, seguido de tres rondas de GRPO offline con LoRA, todas fusionadas en los pesos finales. El resultado es un modelo que mejora sustancialmente la tasa de cumplimiento estricto de restricciones respecto al base, manteniendo capacidades generales razonablemente intactas.

Es relevante para quienes trabajan en generacion de texto con restricciones duras, en evaluacion de adherencia a instrucciones o en aplicaciones creativas y educativas donde el cumplimiento literal de reglas formales es el criterio principal. La licencia Apache 2.0 y el formato estandar de transformers facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (image-text-to-text), base Ministral 3 3B Instruct |
| Parametros totales | 3.849.090.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el modelo base admite cuantizaciones habituales de la familia Mistral, pero no se documentan en la informacion proporcionada) |
| Idiomas soportados | Frances, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 3B Instruct, un transformador multimodal con torre de vision que se mantiene sin cambios tras el ajuste fino. Sobre esa base se aplico un SFT con LoRA de rango 32 durante 2 epocas sobre 7.067 conversaciones generadas por el propio modelo base bajo decodificacion restringida y filtradas por un verificador de restricciones. A continuacion se ejecutaron tres rondas de GRPO offline, tambien con LoRA de rango 32, todas fusionadas en los pesos finales en bf16.

La primera ronda de GRPO uso 1.200 grupos de 8 muestras del modelo SFT, puntuadas por el verificador con una recompensa densa. La segunda reescribio el 60% de las peticiones y aumento el peso de los conjuntos de restricciones debiles, deteniendose en el paso 103 de 147. La tercera ronda empleo 1.200 grupos de 16 muestras, sustituyo grupos sin muestra valida por muestras de decodificacion restringida, incorporo un juez abierto (Qwen/Qwen3-32B-AWQ) para puntuar la calidad de escritura y reetiqueto a posteriori los grupos de recuento de palabras que se quedaban cerca de la longitud objetivo. Todo el entrenamiento se ejecuto con Halo 1.3.0 sobre una H100 en Modal.

## Capacidades

- Generacion de textos cortos en frances e ingles bajo restricciones oulipianas exactas: lipogramas, acrosticos, tautogramas y recuentos exactos de palabras.
- Combinacion de hasta tres restricciones en un mismo prompt.
- Generacion de texto general y conversacion multi-turno, heredadas del modelo base.
- Tool calling y function calling (100% de coincidencia exacta en 200 peticiones segun la model card).
- Razonamiento matematico basico (GSM8K 78.0 en 5-shot).
- Capacidades multimodales de entrada (image-text-to-text) por la torre de vision del modelo base, aunque el ajuste no las modifica ni las evalua.
- Seguimiento de instrucciones con y sin system prompt, incluyendo formulaciones no vistas en entrenamiento.

## Casos de uso

- Generacion de lipogramas para talleres de escritura creativa: el modelo produce textos sin una letra concreta, util para ejercicios de estilo y para demostraciones de escritura restringida en el aula.
- Creacion de trabalenguas y material fonetico para practica del habla: segun la model card, las peticiones cotidianas de trabalenguas pasan el 40.0% de las veces frente al 1.7% del base.
- Ejercicios de lipograma en entornos educativos: los lipogramas de aula pasan el 9.2% frente al 0.0% del base, lo que lo hace util como generador de material didactico con verificacion.
- Generacion de acrosticos y textos con iniciales fijas para actividades de aula o contenido personalizado, aunque la model card senala que los acrosticos de nombres propios no mejoran respecto al base.
- Control de longitud exacta en copys y pies de foto: el modelo acierta dentro de una palabra del objetivo el 41.7% de las veces frente al 31.2% del base, adecuado para borradores que luego se revisan.
- Evaluacion de adherencia a instrucciones: sirve como modelo de referencia para comparar verificadores de restricciones o para estudiar tecnicas de GRPO con recompensas densas.
- Integracion en pipelines de generacion creativa con validacion automatica: al ser compatible con transformers y con tool calling, puede encadenarse con un verificador externo que filtre las salidas que no cumplen las restricciones.

## Benchmarks y rendimiento

Tasa de aprobacion estricta (media ± desviacion tipica sobre semillas), 1.200 tareas nuevas, una muestra por tarea a temperatura 0.7 y top-p 0.95:

| Metrica | Base | Este modelo |
|---|---|---|
| Todas las tareas | 3.7 ± 0.2 | 22.3 ± 0.9 |
| 1 restriccion | 9.2 | 41.0 |
| 2 restricciones | 0.0 | 14.4 |
| 3 restricciones | 0.0 | 0.8 |
| Tareas con lipograma (sin letra prohibida) | 0.2% | 34.7% |
| Formulaciones no vistas, con system prompt | 4.4 | 19.2 |
| Formulaciones no vistas, sin system prompt | 4.6 | 18.5 |

Evaluacion general con lm-evaluation-harness 0.4.13 y plantilla de chat:

| Benchmark | Base | Este modelo |
|---|---|---|
| IFEval, prompt-level strict | 51.9 | 55.5 |
| GSM8K, 5-shot, extraccion flexible | 76.5 | 78.0 |
| MMLU | 64.1 | 62.3 |
| Tool calls, 200 peticiones, coincidencia exacta | 100 | 100 |

En la evaluacion con el backend de transformers del propio repositorio (el que usa la imagen de Halo) sobre una H100, el base obtiene 4.83 ± 0.51 y este modelo 23.42 ± 0.24 sobre las mismas tareas. En las 2.000 tareas de las semillas 8 a 12, nunca usadas antes, la ultima ronda supera a la anterior en 2.7 puntos (test de signos sobre tareas, p = 0.002).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para comodidad.
- GPU recomendadas: H100 (usada en el entrenamiento y en la evaluacion del backend de transformers), A100 40/80 GB, y GPU de consumo de gama alta con 16-24 GB.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y con cuantizacion en 8 bits o 4 bits en tarjetas de 8-12 GB (no se documentan cuantizaciones oficiales en la informacion disponible).
- Opciones de despliegue: transformers (formato nativo del repositorio), vLLM (usado para las muestras de la model card) y, por herencia del modelo base, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oulipo-bot (Ministral 3 3B) | 3.849.090.048 | No disponible | Escritura con restricciones oulipianas | Apache 2.0 | Hugging Face (Timmor/oulipo-bot-ministral-3-3b) |
| Ministral 3 3B Instruct (base) | 3.849.090.048 | No disponible | Instruct general multimodal | Apache 2.0 (segun el modelo base) | Hugging Face (mistralai/Ministral-3-3B-Instruct-2512-BF16) |
| Qwen3-32B-AWQ | 32.000 millones (aproximado, no confirmado en la informacion) | No disponible | Instruct general, usado como juez en el entrenamiento | No disponible | Hugging Face (Qwen/Qwen3-32B-AWQ) |

La comparacion con alternativas especializadas en escritura restringida no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de aprobacion limitada: aproximadamente una de cada cinco tareas de evaluacion pasa. Los recuentos exactos de palabras por si solos pasan el 11.7% en frances y el 13.3% en ingles, y los conjuntos de tres restricciones casi nunca pasan (0.8%).
- Calidad del texto: la model card advierte que los textos que pasan pueden presentar problemas de calidad; el juez abierto se introdujo precisamente para penalizar textos que cumplen repitiendo palabras.
- Acrosticos de nombres propios: no mejoran respecto al base y, cuando se piden al menos 30 palabras, el modelo se queda corto con mas frecuencia que el base.
- Reetiquetado a posteriori: no aumento los recuentos exactos de palabras.
- Idiomas: solo frances e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion: no se documenta explicitamente, pero es inherente a un modelo de 3.000 millones de parametros en tareas generativas abiertas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones; conviene revisar la model card del base y del dataset Timmor/oulipo-bot-data.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar conversaciones largas o documentos extensos.
- Uso en produccion: dado el bajo porcentaje de cumplimiento estricto, se recomienda encadenar un verificador externo y no confiar en el modelo como unico filtro de restricciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Timmor/oulipo-bot-ministral-3-3b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/Timmor/oulipo-bot-data
- Writeup en Space: https://huggingface.co/spaces/Timmor/oulipo-bot
- Codigo Halo (repositorio del autor): https://github.com/Timmor77/halo
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
- Juez usado en el entrenamiento: https://huggingface.co/Qwen/Qwen3-32B-AWQ
