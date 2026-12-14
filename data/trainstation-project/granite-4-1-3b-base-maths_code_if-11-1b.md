# trainstation-project/granite-4.1-3b-base-maths_code_if-11.1B

## Resumen

granite-4.1-3b-base-maths_code_if-11.1B es un ajuste fino supervisado del modelo base ibm-granite/granite-4.1-3b-base, desarrollado por el proyecto trainstation-project. El modelo se entrena sobre 11.100 millones de tokens de trazas de razonamiento procedentes de tres dominios (matematicas, codigo e instrucciones) en una unica ejecucion supervisada, sin refuerzo por aprendizaje (RL). El objetivo es dotar a un modelo de 3.400 millones de parametros de capacidades de razonamiento explicito antes de responder, manteniendo el formato estandar de Hugging Face del modelo base.

La relevancia del modelo reside en su receta de entrenamiento: cada dominio recibe el presupuesto de tokens de una ejecucion monodominio independiente (5.030 millones para matematicas, 5.030 millones para codigo y 1.030 millones para seguimiento de instrucciones), mezclados en cada lote con proporciones fijas. Esto permite comparar el rendimiento multdominio frente a los ajustes monodominio equivalentes sin cambiar el tamano del modelo. El contexto de entrenamiento es de 32.768 tokens, aunque el autor recomienda servir el modelo con hasta 131.072 tokens de contexto porque las respuestas de matematicas y codigo pueden requerir decenas de miles de tokens.

El modelo emplea la arquitectura Granite 4.x con embeddings atados (tied embeddings) y 3.402.836.480 parametros totales. Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y bf16, y es compatible con transformers y vLLM. El repositorio ocupa 6,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Granite 4.x), embeddings atados |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en entrenamiento; servible hasta 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.1-3b-base, un transformer denso de 3,40B parametros con embeddings atados, y entrena todos los pesos sin adaptadores (full fine-tuning). Los datos consisten en tres conjuntos de trazas de razonamiento, cada uno formateado como una conversacion con el razonamiento y la respuesta en el ultimo turno del asistente. El conjunto de matematicas contiene 143.756 ejemplos (1,68B tokens, 3,0 pasadas), el de codigo 212.118 ejemplos (1,64B tokens, 3,1 pasadas) y el de instrucciones 620.288 ejemplos (0,515B tokens, 2,0 pasadas). En total se entrena sobre 11,10B tokens.

Cada ejemplo se renderiza con la plantilla de chat de ibm-granite/granite-4.2-3b, con turnos delimitados por los tokens especiales de inicio y fin de mensaje, razonamiento dentro de etiquetas think antes de la respuesta y sin token BOS. La perdida cubre solo el ultimo turno del asistente (razonamiento, respuesta y token de fin de mensaje), y los ejemplos tienen como maximo 32.768 tokens. Los documentos se muestrean aleatoriamente de los tres dominios con probabilidades que producen las proporciones de tokens indicadas (45,4% matematicas, 45,4% codigo, 9,3% instrucciones) y se empaquetan en filas de 32.768 tokens; cada paso procesa 32 filas (1.048.576 tokens) repartidas en 8 GPUs.

La optimizacion usa AdamW con betas (0,9; 0,95), eps 1e-8 y weight decay 0,01, tasa de aprendizaje de 1e-5 con calentamiento lineal de 60 pasos y decaimiento coseno hasta 1e-6, recorte de gradiente por norma global 1,0 y autocast bf16 sobre pesos fp32. Se ejecutaron 10.582 pasos sobre 8 AMD Instinct MI355X durante aproximadamente 18 horas, con el entrenador TorchTitan adaptado al modelo Granite nativo. No se aplico RLHF ni DPO; el entrenamiento es puramente supervisado.

## Capacidades

- Generacion de texto con razonamiento explicito previo a la respuesta, delimitado por etiquetas think.
- Razonamiento matematico de competicion: resuelve problemas de AIME con cadenas de razonamiento largas.
- Generacion de codigo y resolucion de problemas de programacion competitiva (evaluado en LiveCodeBench v6).
- Seguimiento de instrucciones verificables (IFEval, IFBench) con modo de razonamiento activado.
- Conversacion multi-turno mediante la plantilla de chat de Granite 4.2, con turnos de inicio y fin de mensaje.
- Compatibilidad con el parser de razonamiento deepseek_r1 en vLLM para separar el razonamiento de la respuesta final.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de nivel competicion: el modelo genera cadenas de razonamiento de decenas de miles de tokens antes de dar la respuesta, adecuado para tutoria automatica o generacion de soluciones detalladas en plataformas educativas, siempre con contexto de servicio amplio (hasta 131.072 tokens).
- Generacion de codigo en pipelines de evaluacion: con un rendimiento de 39,4 en LiveCodeBench v6 pass@1, puede emplearse para producir soluciones candidatas en entornos de programacion competitiva o para generar tests y parches en herramientas internas de desarrollo.
- Evaluacion de modelos de razonamiento en investigacion: al ser un ajuste multdominio con presupuestos de tokens documentados por dominio, sirve como punto de comparacion reproducible frente a ajustes monodominio en estudios de mezcla de datos.
- Asistente de razonamiento paso a paso en entornos educativos: el formato de etiquetas think permite mostrar al usuario el proceso de resolucion, util en herramientas de aprendizaje de matematicas y programacion.
- Servicio de inferencia con vLLM: el autor documenta el comando de despliegue con `--max-model-len 131072 --reasoning-parser deepseek_r1`, lo que facilita montar un endpoint compatible con la API de OpenAI para aplicaciones de razonamiento.
- Generacion de datos sinteticos de razonamiento: las trazas largas y estructuradas del modelo pueden reutilizarse para construir conjuntos de entrenamiento de razonamiento en matematicas y codigo, con revision humana posterior.
- Seguimiento de instrucciones con formato estricto: con 83,5 en IFEval (prompt-level strict), puede emplearse en tareas de extraccion o transformacion de texto donde se exige cumplir restricciones de formato verificables.

## Benchmarks y rendimiento

Evaluacion con cinco muestras por problema y media sobre las muestras.

| Benchmark | Resultado | Configuracion |
|---|---|---|
| AIME 2025, pass@1 | 60,7 | contexto 131.072, sin limite de salida, temperatura 1,0, top-p 0,95 |
| AIME 2026, pass@1 | 66,7 | misma configuracion |
| LiveCodeBench v6, pass@1 | 39,4 | misma configuracion |
| IFEval, prompt-level strict | 83,5 | thinking activado, 32.768 tokens nuevos, temperatura 0,6, top-p 0,95 |
| IFBench, prompt-level loose | 42,2 | misma configuracion |

El autor advierte que AIME tiene 30 problemas por ano, por lo que la dispersion entre las cinco muestras es de 5 a 7 puntos. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,8 GB solo para pesos, mas cache KV; con contexto de 131.072 tokens la cache KV crece de forma significativa y requiere GPUs con 40-80 GB.
- GPU recomendadas: A100 80 GB o H100 para contexto completo de 131.072 tokens; en GPUs de 24 GB (RTX 4090) el modelo cabe en cuantizacion de 8 o 4 bits, pero el contexto util se reduce drasticamente.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion, limitando la longitud de contexto; no se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: vLLM (comando documentado por el autor con `--max-model-len 131072 --reasoning-parser deepseek_r1`) y transformers. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Entrenamiento de referencia: 8 AMD Instinct MI355X durante unas 18 horas para 11,10B tokens.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-3b-base-maths_code_if-11.1B | 3,40B | 32.768 en entrenamiento; 131.072 en servicio | AIME 2025 60,7; LiveCodeBench v6 39,4; IFEval 83,5 | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.1-3b-base | 3,40B | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-3b | No disponible en la informacion | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- En aproximadamente el 2% de las muestras de IFBench el razonamiento se alarga en exceso y la respuesta comienza con etiquetas de cierre de razonamiento sueltas, lo que puede romper parsers estrictos.
- Las puntuaciones de seguimiento de instrucciones quedan 3 o 4 puntos por debajo de un modelo entrenado solo con los datos de instrucciones y un lote menor; matematicas y codigo igualan a sus equivalentes monodominio.
- Riesgo de alucinacion no documentado de forma especifica, pero inherente a un modelo de 3,40B parametros entrenado sin RL.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue fuera del ingles.
- Las respuestas de matematicas y codigo pueden requerir decenas de miles de tokens; servir el modelo con contexto corto truncara el razonamiento y degradara la calidad.
- Sin soporte documentado de tool calling ni de agentes multi-paso; no debe asumirse su disponibilidad en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre sesgos ni sobre el rendimiento en dominios fuera de matematicas, codigo e instrucciones.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trainstation-project/granite-4.1-3b-base-maths_code_if-11.1B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Modelo de referencia para plantilla de chat y parser: https://huggingface.co/ibm-granite/granite-4.2-3b
- Entrenador TorchTitan del proyecto: https://github.com/trainstation-project/torchtitan
