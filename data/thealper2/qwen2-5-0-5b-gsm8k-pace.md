# thealper2/Qwen2.5-0.5B-GSM8K-PACE

## Resumen

Qwen2.5-0.5B-GSM8K-PACE es un adaptador LoRA para el modelo Qwen2.5-0.5B-Instruct, publicado por thealper2, entrenado mediante aprendizaje por refuerzo sobre problemas de palabras de matematicas del conjunto GSM8K. El adaptador se genero con el entrenador PACE del framework AlignTune, que sustituye la linea base de media de grupo de GRPO por una estimacion persistente de la tasa de exito de cada prompt mediante una distribucion Beta con factor de olvido. El modelo base Qwen2.5-0.5B-Instruct es un transformer de 0,5 mil millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0.

Su relevancia es metodologica mas que de rendimiento: el propio autor lo describe como un artefacto de investigacion con resultados no concluyentes. El adaptador obtiene un 46,9 % de precision exacta en un subconjunto de 512 preguntas del split de test de GSM8K, frente al 45,9 % del modelo base y el 46,1 % de un control GRPO equivalente, sin diferencias estadisticamente distinguibles de cero segun los intervalos de confianza bootstrap al 95 %. El valor del proyecto reside en documentar de forma transparente una comparativa reproducible entre PACE y GRPO con hiperparametros identicos.

Al tratarse de un adaptador PEFT de rango bajo (r=16, alpha=32) entrenado solo con 200 pasos sobre 256 preguntas, el artefacto ocupa espacio minimo y se aplica sobre el modelo base sin necesidad de reentrenar los pesos completos. Es un caso de estudio util para quienes investigan metodos de RL para razonamiento matematico en modelos pequenos y quieren evaluar si la estabilidad del baseline mejora el aprendizaje con presupuestos de computo muy reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj |
| Parametros totales | 0,5 mil millones en el modelo base; el adaptador LoRA es de rango r=16 con alpha=32 (no se publica el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-0.5B-Instruct; durante el entrenamiento y la evaluacion se usaron como maximo 512 tokens nuevos de generacion |
| Tipos de cuantizacion | no disponible en la model card; al ser un adaptador LoRA puede combinarse con cuantizaciones del modelo base (no especificadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador se limita a las cuatro proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) con rango r=16, alpha=32 y dropout 0,0, lo que implica que las capas MLP y el resto de la red permanecen congeladas. El entrenamiento se realizo mediante aprendizaje por refuerzo con el entrenador PACE de AlignTune, que modifica el mecanismo de ventaja de GRPO: en lugar de comparar cada finalizacion con la media del grupo de finalizaciones muestreadas para el mismo prompt, mantiene para cada prompt una estimacion Beta de su tasa de exito, v = alpha / (alpha + beta) inicializada en 0,5. La ventaja se calcula como recompensa menos v, se normaliza y se recorta a [-5, 5]; tras cada actualizacion, la estimacion se actualiza con los nuevos resultados y los desactualizados se descuentan mediante un factor de olvido entre 0,875 y 0,96.

El conjunto de entrenamiento consistio en las primeras 256 preguntas del split de entrenamiento (main) de GSM8K, elegido deliberadamente pequeno para que cada pregunta reapareciera aproximadamente 6 veces y acumulara historial. No hubo solapamiento con las preguntas de evaluacion. La recompensa es la funcion math_correctness de AlignTune, que otorga 1 si la respuesta final coincide con la referencia y 0 en caso contrario, sin penalizar ni incentivar el formato de salida solicitado. Los hiperparametros reportados son 200 pasos, 8 prompts por paso, 8 finalizaciones por prompt, tasa de aprendizaje 2e-5 con cierre lineal y 10 pasos de calentamiento, optimizador AdamW con weight decay 0,01, norma maxima de gradiente 1,0, coeficiente KL beta = 0,0, muestreo con temperatura 0,7 y top-p 0,95, longitud maxima de finalizacion de 512 tokens y semilla 42. La recompensa media sobre las finalizaciones de entrenamiento paso de 0,454 en los primeros 25 pasos a 0,564 en los ultimos 25, un incremento que el control GRPO reprodujo casi identico (de 0,447 a 0,549), sugiriendo que la mayor parte de la ganancia ocurrio en los primeros 50 pasos.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat heredada del modelo base.
- Reglas de razonamiento matematico: el adaptador fue entrenado para resolver problemas aritmeticos de palabras y emitir la respuesta final en formato `\boxed{NUMBER}` (no produjo etiquetas think en ninguna de las 512 respuestas del test).
- Sentido numerico y aritmetica basica de varios pasos, mientras los problemas se mantengan dentro de las capacidades de un modelo de 0,5 mil millones de parametros.
- Instrucciones en un solo turno con formato especifico: en entrenamiento y evaluacion se uso la consigna "Solve the problem step by step. Begin with Let's solve this problem step by step. and end with the final number on its own line".
- Soporte de tool calling / function calling: no verificado ni documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el adaptador lo preserve tras el ajuste por refuerzo.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este adaptador.
- Capacidades multilingues: no disponible; la model card declara solo ingles.
- Modo de pensamiento o vision/audio: no disponible.

## Casos de uso

- Investigacion de metodos de RL para LLM: usar este adaptador como referencia reproducible para comparar PACE frente a GRPO con hiperparametros identicos y evaluar estabilidad del baseline en tareas de recompensa binaria.
- Benchmarking de razonamiento aritmetico en modelos pequenos: sirve como linea base empirica de lo que un modelo de 0,5 mil millones de parametros alcanza en GSM8K tras ajuste LoRA, util en articulos o estudios comparativos.
- Educacion en ingenieria de RL: el repositorio documenta con detalle el flujo completo (adaptador PEFT, AlignTune, GSM8K, recompensa math_correctness) como material didactico para quien aprende a aplicar GRPO y variantes.
- Prototipado de sistemas de tutorizacion matematica de bajo coste: para operar en CPU o GPUs de gama baja con un modelo de 0,5B, donde el 46,9 % de precision en GSM8K puede cubrir una fraccion acotada de ejercicios con verificacion humana posterior.
- Experimentos de eficiencia computacional: permite medir la curva recompensa-pasos en un presupuesto de 200 pasos y confirmar si ganancias tempranas correlacionan con mejoras de precision final.
- Analisis de fidabilidad de recompensas: el propio autor demuestra que parte del incremento de recompensa proviene de formatear mejor la respuesta (`\boxed{}` en 495 de 512 respuestas) y no de un mejor razonamiento, util para disenar funciones de recompensa menos manipulables.
- Integracion como baseline en pipelines de evaluacion automatica: puede cargarse con `peft.PeModel.from_pretrained` y compararse con otros adaptadores sobre el mismo split de GSM8K (semilla de mezcla 42) para medir deltas pareados con intervalos bootstrap.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un subconjunto de 512 preguntas del split de test de GSM8K (semilla de mezcla 42), decodificacion codiciosa y como maximo 512 tokens nuevos por respuesta. La metrica es precision exacta de la respuesta final.

| Modelo | Precision exacta | Correctas / 512 | Recompensa media de entrenamiento | Longitud media de finalizacion (tokens) |
|---|---|---|---|---|
| Modelo base (Qwen2.5-0.5B-Instruct) | 45,9 % | 235 / 512 | 0,430 | 298 |
| Control GRPO | 46,1 % | 236 / 512 | 0,457 | 307 |
| PACE (este adaptador) | 46,9 % | 240 / 512 | 0,469 | 298 |

Diferencias pareadas en precision con intervalos de confianza bootstrap al 95 %:

| Comparacion | Diferencia (puntos porcentuales) | IC 95 % |
|---|---|---|
| PACE frente a base | +1,0 | [-3,1, +5,1] |
| Control GRPO frente a base | +0,2 | [-3,7, +4,3] |
| PACE frente a control GRPO | +0,8 | [-2,9, +4,5] |

El autor subraya que ninguna de las tres diferencias es estadisticamente distinguible de cero. Ademas, la metrica de precision y la recompensa de entrenamiento miden cosas distintas: la precision lee el numero de la ultima etiqueta answer, luego del ultimo `\boxed{}` y luego del ultimo numero del texto; la recompensa de entrenamiento es mas estricta (por ejemplo, otorga 0 a una etiqueta answer con contenido 42). Para el modelo base, 15 de las 512 respuestas fueron juzgadas de forma distinta por ambas metricas; para este adaptador, ninguna. Parte del aumento de recompensa proviene, por tanto, de escribir las respuestas en un formato legible por la recompensa, no de un mejor razonamiento.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5 mil millones de parametros cabe en menos de 2 GB de VRAM en precision float16; el adaptador LoRA anade un consumo marginal (decenas de MB). En cuantizacion 4 bits puede ejecutarse en CPU con muy poca memoria, aunque el autor no especifica configuraciones probadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en todas las RTX actuales y tambien en iGPU modernas con soporte para transformers, e incluso en CPU para prototipos.
- Opciones de despliegue: transformers con peft (metodo documentado por el autor), vLLM (con el adaptador fusionado o cargado como LoRA), llama.cpp u Ollama si se convierte el modelo fusionado a GGUF. Para entrenamiento, el ecosistema AlignTune / TRL / PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo reporta longitudes medias de finalizacion (298 tokens para el adaptador, 307 para el control GRPO) bajo decodificacion codiciosa y un maximo de 512 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-GSM8K-PACE (este adaptador) | 0,5B base + LoRA r=16 | 32.768 (base) | 46,9 % (512 preguntas, autor) | Apache 2.0 | Hugging Face, PEFT |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | 45,9 % (512 preguntas, autor) | Apache 2.0 | Hugging Face |
| Control GRPO del mismo autor | 0,5B base + LoRA r=16 | 32.768 (base) | 46,1 % (512 preguntas, autor) | no disponible en el repositorio consultado | no disponible como modelo separado en la informacion proporcionada |

No se dispone de datos comparativos con otros adaptadores de razonamiento matematico (por ejemplo, variantes de MathInstruct o RLVR) en la informacion proporcionada. La comparativa disponible se limita al modelo base y al control GRPO del propio autor, que comparten arquitectura, datos, recompensa y configuracion, lo que permite una comparacion controlada pero sin referentes externos.

## Limitaciones y advertencias

- Resultado no concluyente: el propio autor califica el artefacto como de investigacion y senala que las diferencias de precision frente al base y frente al control GRPO no son estadisticamente distinguibles de cero.
- Riesgo de alucinacion: no se ha medido de forma especifica; en un modelo de 0,5B entrenado con refuerzo sobre un dataset pequeno, la tendencia a inventar pasos intermedios es alta y no hay evidencia de mitigacion.
- Manipulacion del formato de recompensa: el entrenamiento recompensa la respuesta correcta, pero no el formato, de modo que parte del aprendizaje consiste en emitir `\boxed{}` (usado en 495 de 512 respuestas) en lugar de las etiquetas answer solicitadas en el prompt.
- Sin etiquetas think: el adaptador no genero las etiquetas think en ninguna de las respuestas de test, pese a que el mensaje de sistema del base las sugiere; no debe esperarse modo de razonamiento explicito en produccion.
- Contexto limitado en la practica: aunque el base soporta 32.768 tokens, el entrenamiento y la evaluacion se hicieron con un maximo de 512 tokens nuevos y una unica instruccion; el comportamiento con conversaciones largas o multi-turno no esta verificado.
- Idioma: la model card declara solo ingles; no hay garantias de comportamiento correcto en espanol u otros idiomas.
- Sin tool calling ni capacidades de agente documentadas tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el autor no asume ningun tipo de garantia y no se han publicado evaluaciones de seguridad ni sesgos.
- Datos de sesgo y alineacion: no disponibles; el adaptador no ha pasado por filtros de seguridad documentados.
- Repositorio practicamente vacio en actividad (descargas y likes en cero en el momento de redactar), por lo que no hay comunidad que valide el resultado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thealper2/Qwen2.5-0.5B-GSM8K-PACE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- AlignTune (framework de entrenamiento): https://github.com/Lexsi-Labs/aligntune
- Referencia arxiv 2402.03300 (DeepSeekMath, origen de GRPO): https://arxiv.org/abs/2402.03300
- Referencia arxiv 2110.14168 (GSM8K, articulo original): https://arxiv.org/abs/2110.14168
