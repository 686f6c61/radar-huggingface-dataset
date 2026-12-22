# Rhyelr/rhytex2

## Resumen

rhytex2 es una familia de modelos de lenguaje conversacionales de tamano micro, desarrollada por Rhyelr y publicada en Hugging Face bajo licencia Apache 2.0. Se distribuye en seis variantes GGUF (5M, 10M, 15M, 20M, 25M y 50M parametros) pensadas para ejecutarse con Ollama y en entornos con recursos muy limitados. El modelo es puramente experimental: su objetivo no es competir con LLMs de gran escala, sino explorar hasta donde se puede llevar el entrenamiento de modelos conversacionales diminutos mediante un pipeline propio denominado Rhy-train.

La familia se construye de forma incremental: cada variante crece a partir del entrenamiento de la anterior, anadiendo capas (hasta 65 capas en la variante de 50M), mas tokens de entrenamiento (hasta aproximadamente 1B en el modelo de 50M) y rondas de reinforcement learning, mezcla de pesos y fine-tuning sobre ejemplos de chat. La variante mayor, rhytex2-50M, alcanza 50,1M de parametros con una longitud de contexto de 1.024 tokens y se distribuye en formato F16 GGUF. El idioma soportado es unicamente ingles.

Su relevancia radica en ser un caso de estudio reproducible de entrenamiento de LLMs a escala extrema, con documentacion detallada de datasets, tecnicas (weight-space programming, mezclas entre rondas) y resultados de evaluaciones internas que muestran tanto los avances como los limites de estos modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia de variantes crecidas por capas: hasta 65 capas en el modelo de 50M) |
| Parametros totales | 5M, 10M, 15M (15,4M), 20M (20,7M), 25M (25,2M) y 50M (50,1M) segun variante; el repo declara 10.098.944 parametros en metadatos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (5M, 10M); 1.024 tokens (15M, 20M, 25M, 50M) |
| Tipos de cuantizacion | GGUF en F16 para las variantes de 15M, 20M, 25M y 50M; cuantizacion de las variantes 5M y 10M no disponible |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama) |

## Arquitectura y entrenamiento

La familia rhytex2 sigue una estrategia de crecimiento progresivo: cada variante se obtiene a partir del entrenamiento de la anterior, ampliando el numero de capas (de 32 capas en el modelo de 25M a 65 capas en el de 50M) y anadiendo datos. El entrenamiento se realiza con el framework propio Rhy-train e incluye reinforcement learning, fine-tuning y tecnicas de weight-space programming (edicion directa de pesos). Varias variantes incorporan ademas una mezcla 50/50 con la ronda de entrenamiento previa (por ejemplo, el modelo de 15M mezcla con el de 13M del que crecio, y el de 25M con el de 20M).

Los volumenes de entrenamiento escalan con el tamano: aproximadamente 4M tokens para el modelo de 5M, 6M para el de 10M, 37M para el de 15M, 400M para el de 20M, 500M para el de 25M y 1B para el de 50M. Las fuentes de datos incluyen FineWeb y FineWeb-Edu (ODC-By), SmolTalk y everyday-conversations (Apache 2.0), SODA (CC BY 4.0), Synthetic-Persona-Chat (CC BY 4.0), OpenAssistant OASST2 (Apache 2.0), Simple English Wikipedia (CC BY-SA 3.0 y GFDL), databricks-dolly-15k (CC BY-SA 3.0), Tested-143k-Python-Alpaca (Apache 2.0), conversaciones generadas por Qwen3.5-4B y respuestas de chat escritas y evaluadas por Claude, ademas de aritmetica generada por script y ejemplos de chat propios del proyecto. Las etapas finales de entrenamiento de los modelos de 20M y superiores se ejecutaron en GPU.

## Capacidades

- Generacion de texto conversacional en ingles: saludos, agradecimientos y despedidas (12 de 12 aciertos en la variante de 50M segun las pruebas del autor).
- Mantenimiento de hilo conversacional en turnos cortos: 42 de 44 en mensajes 3 a 6 de una conversacion (variante de 50M).
- Recuerdo limitado de mensajes anteriores: 5 de 6 aciertos en la variante de 50M.
- Seguimiento basico de instrucciones: 3 de 6 aciertos en la variante de 50M.
- Aritmetica elemental muy limitada: 59 de 100 sumas simples correctas en los modelos de 20M y 25M; 0 de 10 en las pruebas internas de aritmetica de todas las variantes.
- Conocimiento factual minimo: 5 de 10 aciertos en la variante de 50M.
- Generacion de codigo muy limitada: 3 de 6 tareas Python muy pequenas resueltas por el modelo de 20M y 2 de 6 por el de 25M.
- Soporte de plantilla de chat integrada en el GGUF: formato `<|user|>pregunta<|end|><|bot|>` con `<|end|>` como token de fin de turno.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento de LLMs: la familia permite reproducir el ciclo completo (preentrenamiento, RL, fine-tuning, mezcla de pesos) con presupuestos de computo minimos, gracias a la documentacion detallada de datos y tecnicas del autor.
- Experimentos de investigacion sobre weight-space programming y mezclas de modelos: las variantes documentan explicitamente las mezclas 50/50 entre rondas de entrenamiento, lo que las convierte en un banco de pruebas para estudiar el efecto de estas tecnicas en modelos diminutos.
- Demostraciones de inferencia local en dispositivos con recursos extremadamente limitados: con 5M a 50M de parametros en GGUF F16, el modelo cabe en cualquier equipo y sirve para validar flujos con Ollama sin GPU.
- Evaluacion de tecnicas de mitigacion de repeticion en modelos pequenos: el autor documenta que sin repeat penalty de 1.3 los modelos entran en bucles, por lo que la familia es util para estudiar configuraciones de muestreo (temperature 0.7, top_p 0.9, top_k 40).
- Generacion de respuestas conversacionales muy cortas en ingles para pruebas de integracion de interfaces de chat: los modelos de 25M y 50M aciertan 12 de 12 en saludos, agradecimientos y despedidas, lo que permite usarlos como mock conversacional en tests de aplicaciones.
- Estudio de escalado de contexto: la familia ofrece variantes con contexto de 512 y 1.024 tokens, util para comparar el impacto de la longitud de contexto en modelos de menos de 50M de parametros.
- Analisis de calidad de datos de entrenamiento: al documentar el uso de FineWeb-Edu, SODA, OASST2 y datos sinteticos generados por Claude y Qwen3.5-4B, la familia sirve como referencia para estudiar la contribucion de cada fuente en modelos pequenos.

## Benchmarks y rendimiento

Resultados de las pruebas internas publicadas por el autor:

| Test | 5M | 10M | 15M | 20M | 25M | 50M |
|---|---|---|---|---|---|---|
| Conversacion (saludos, gracias, despedidas) | 5 de 12 | 6 de 12 | 10 de 12 | 10 de 12 | 12 de 12 | 12 de 12 |
| Mantener el hilo en mensajes 3 a 6 | 5 de 44 | 24 de 44 | 37 de 44 | 36 de 44 | 40 de 44 | 42 de 44 |
| Elegir la palabra correcta | 8 de 15 | 8 de 15 | 14 de 15 | 13 de 15 | 13 de 15 | 13 de 15 |
| Perdida de texto (menor es mejor) | 5,47 | 5,02 | 4,32 | 3,55 | 3,58 | 3,47 |
| Respuestas atascadas en repeticion (menor es mejor) | 0 de 16 | 0 de 16 | 0 de 16 | 1 de 16 | 3 de 16 | 0 de 16 |
| Instrucciones | 0 de 6 | 0 de 6 | 0 de 6 | 1 de 6 | 1 de 6 | 3 de 6 |
| Recuerda un mensaje anterior | 0 de 6 | 0 de 6 | 0 de 6 | 3 de 6 | 3 de 6 | 5 de 6 |
| Aritmetica | 0 de 10 | 0 de 10 | 0 de 10 | 0 de 10 | 0 de 10 | 0 de 10 |
| Datos factuales | 1 de 10 | 0 de 10 | 0 de 10 | 4 de 10 | 4 de 10 | 5 de 10 |

En un conjunto separado de 100 sumas simples excluidas del entrenamiento, los modelos de 20M y 25M obtienen 59 aciertos cada uno (el de 15M obtuvo 28 y el modelo anterior de 13M, 38). En 6 tareas Python muy pequenas, el modelo de 20M acierta 3 y el de 25M acierta 2, ambos con repeat penalty de 1.3 configurado en sus Modelfiles. El autor advierte que estas pruebas usan preguntas cortas y que en chat libre el rendimiento es inferior a las cifras, y que los ejemplos de entrenamiento incluyen formulaciones cercanas a las preguntas de conversacion. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; el repositorio completo ocupa 0,6 GB en disco, y el modelo de 50M en F16 ronda los 100 MB de pesos.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU en cualquier portatil o incluso en dispositivos embebidos. Cualquier GPU consumer (incluso integradas) es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: Ollama (`ollama run rhyel/rhytex2:50M`, tambien disponible para 5M, 10M, 15M, 20M y 25M); al ser GGUF, es compatible con llama.cpp y otros runners de GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (5M-50M parametros) se espera inferencia en milisegundos en CPU, pero no hay cifras publicadas.
- Configuracion de muestreo recomendada: repeat penalty 1.3, temperature 0.7, top_p 0.9, top_k 40 (las apps no leen estos ajustes del archivo, deben fijarse manualmente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rhytex2 (50M) | 50,1M | 1.024 | Ingles | Apache 2.0 | GGUF en Hugging Face y Ollama |
| SmolLM2-135M | 135M | 2.048 | Ingles | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-0.5B | 0,5B | 32.768 | Multilingue | Apache 2.0 | Hugging Face, GGUF, Ollama |
| TinyStories-33M | 33M | 512 | Ingles | MIT (segun variante) | Hugging Face |

La comparativa se basa en datos publicos de esos modelos; no se dispone de resultados de benchmarks comparativos directos entre rhytex2 y estas alternativas en la informacion proporcionada. rhytex2 se situa por debajo de SmolLM2-135M y Qwen2.5-0.5B en tamano y contexto, y es comparable en escala a TinyStories, aunque orientado a conversacion en lugar de generacion de cuentos.

## Limitaciones y advertencias

- El autor declara explicitamente que los modelos son experimentales y que ninguno es fiable para datos factuales, matematicas, codigo ni para recordar lo que se ha dicho.
- Todos los modelos responden a menudo fuera de tema; los resultados de las pruebas internas son optimistas porque los ejemplos de entrenamiento contienen formulaciones cercanas a las preguntas de evaluacion.
- Aritmetica: 0 de 10 en las pruebas internas en todas las variantes; solo 59 de 100 sumas simples en los modelos de 20M y 25M.
- Sin repeat penalty de 1.3 los modelos pueden entrar en bucles de repeticion; las aplicaciones no leen los ajustes de muestreo del GGUF y deben configurarse manualmente.
- Idioma: solo ingles; no hay soporte multilingue.
- Contexto muy corto (512 o 1.024 tokens), lo que limita conversaciones largas y el recuerdo de mensajes previos (5 de 6 aciertos en el mejor caso).
- Riesgo de alucinacion alto por el tamano y los datos de entrenamiento; los datos factuales se limitan a 5 de 10 aciertos en la variante de 50M.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para produccion por sus limitaciones de calidad.
- Algunos datos de entrenamiento tienen licencias CC BY-SA 3.0 y GFDL (Simple English Wikipedia, databricks-dolly-15k), lo que conviene revisar si se redistribuyen derivados.
- El repositorio declara 10.098.944 parametros en metadatos del Hub, en desacuerdo con el rango de 5M a 50M descrito en la model card; no hay aclaracion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Rhyelr/rhytex2
- Ollama: `ollama run rhyel/rhytex2:50M` (tambien 5M, 10M, 15M, 20M, 25M)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
