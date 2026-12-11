# rdji20/Llama-3.2-1B-Expectation

## Resumen

Llama-3.2-1B-Expectation es un experimento de investigacion publicado por el usuario rdji20 sobre el modelo base meta-llama/Llama-3.2-1B-Instruct. No es un modelo completo ni un fine-tuning convencional: el autor anade dos tokens especiales entrenados (`<user_synthetic>` y `</user_synthetic>`) que hacen que el modelo, tras cada respuesta, genere una prediccion oculta del siguiente mensaje que escribira el usuario. El objetivo es la simulacion de usuarios en conversaciones multi-turno, una pieza util para evaluar asistentes conversacionales sin necesidad de intervencion humana.

La innovacion tecnica es minima en terminos de pesos: solo se entrenan dos filas de la tabla de embeddings (4.096 numeros en total, 16 KB), mientras que el resto del modelo de Meta permanece congelado. El enfoque sigue la linea de investigacion de Minnow et al. (2025) sobre aprendizaje de nuevos tokens con el modelo congelado. El repositorio contiene unicamente esas filas y un cargador (`expectation.py`); el modelo base se descarga aparte desde el repositorio de Meta.

Es relevante ahora como ejemplo reproducible y de bajo coste de una tecnica emergente: modificar el comportamiento de un LLM sin reentrenarlo, anadiendo capacidad predictiva sobre el interlocutor. Los resultados son modestos: los tokens superan claramente al modelo sin entrenar, pero no superan a la heuristica trivial de copiar el mensaje anterior del usuario, que es lo que hace el 51% de las predicciones. Se trata, por tanto, de una release exploratoria, no de un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct) con dos tokens especiales entrenados |
| Parametros totales | 1.240 millones (modelo base) + 4.096 numeros entrenados (dos filas de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B, 128K tokens segun Meta) |
| Tipos de cuantizacion | No especificados; al ser un delta de 16 KB sobre el base, admite las cuantizaciones del modelo base (no probadas por el autor) |
| Idiomas soportados | Ingles (el entrenamiento usa WildChat-1M en ingles) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (delta de dos filas) + script `expectation.py`; el base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1.240 millones de parametros con atencion causal estandar. Sobre el se anaden dos tokens especiales que reutilizan dos slots reservados de Llama 3.2: `<user_synthetic>` (id 128100) y `</user_synthetic>` (id 128101). El tokenizer original los muestra como `<|reserved_special_token_...|>`. Las tablas de entrada y salida estan compartidas (tied embeddings), por lo que solo se actualizan dos filas de 2.048 dimensiones cada una.

El entrenamiento usa WildChat-1M (conversaciones en ingles), con split por usuario para evitar fuga entre train y test. Cada ejemplo es una conversacion hasta una respuesta del asistente, seguida del mensaje real del usuario como objetivo. Se usan 33.856 ejemplos, 1 epoca, batch 8, learning rate 1e-3 (4.232 pasos). La funcion de perdida es next-token loss estandar sobre `<user_synthetic>`, el mensaje del usuario, `</user_synthetic>` y `<|eot_id|>`. Solo las dos filas reciben actualizaciones; el resto del modelo permanece congelado. El formato de conversacion es el chat de Llama 3 sin mensaje de sistema y con la respuesta del asistente abierta (sin `<|eot_id|>` final).

## Capacidades

- Prediccion del siguiente turno del usuario: tras cada respuesta, el modelo genera una conjetura del mensaje que escribira el usuario, delimitada por los tokens especiales.
- Generacion de texto conversacional: hereda las capacidades del Llama 3.2 1B Instruct subyacente (respuestas, razonamiento basico, codigo sencillo).
- Soporte de tool calling: no disponible en la informacion proporcionada (el base Llama 3.2 1B Instruct lo soporta, pero no se ha validado con estos tokens).
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a un unico paso predictivo.
- Capacidades multilingues: limitadas al ingles en la tarea de prediccion; el base soporta varios idiomas, pero los tokens se entrenaron solo con datos en ingles.
- Capacidad especial: modo de "expectativa" que abre el token `<user_synthetic>` tras el 99% de las respuestas y lo cierra en el 84% de los casos; `anticipate` devuelve `None` cuando no se abre el token (aproximadamente el 1% de las respuestas).
- Ejecucion en portatil: probado en Apple silicon con `mps`.

## Casos de uso

- Simulacion de usuarios para evaluacion de asistentes: generar el siguiente mensaje de un usuario sintetico en conversaciones multi-turno permite construir bancos de pruebas automaticos de chatbots sin reclutar participantes humanos, aprovechando que el modelo predice el turno del usuario tras cada respuesta.
- Investigacion sobre aprendizaje de tokens con modelo congelado: sirve como reproduccion de bajo coste (16 KB de delta) del enfoque de Minnow et al. para estudiar como nuevos tokens pueden anadir funcionalidad sin reentrenar el modelo.
- Generacion de dialogos sinteticos para aumento de datos: encadenar respuestas del asistente con predicciones del usuario produce conversaciones plausibles para entrenar o ajustar modelos de dialogo, siempre que se filtre la calidad.
- Prototipado rapido en local: al caber en un portatil con `mps` y requerir solo la descarga del base 1B, permite experimentar con la tecnica en entornos sin GPU dedicada.
- Analisis de coherencia conversacional: comparar la prediccion del modelo con el mensaje real del usuario en logs existentes puede senalar turnos donde el asistente no ha entendido la intencion del usuario.
- Docencia y divulgacion: ejemplo didactico de como dos filas de embeddings modifican el comportamiento de un LLM, con codigo de carga y evaluacion incluidos en el repositorio.
- Baseline para investigacion en user simulation: punto de partida medible (F1 0,27; BERTScore 0,19) frente al que comparar tecnicas mas sofisticadas.

## Benchmarks y rendimiento

Evaluacion sobre 140 conversaciones de test reservadas, comparando la conjetura greedy con el mensaje real del usuario. "Modelo original" es el Llama 3.2 1B sin entrenar continuando la conversacion como usuario; "copiar" repite el mensaje anterior del usuario.

| Medida | Este modelo | Modelo original | Copiar mensaje anterior |
|---|---|---|---|
| Solapamiento de palabras (F1) | 0,27 | 0,11 | 0,36 |
| BERTScore (reescalado) | 0,19 | −0,07 | 0,29 |
| Juez LLM, escala de intencion 0-3 (140 ejemplos) | 1,40 | no evaluado | 1,53 |
| Valoracion humana, misma escala (50 ejemplos, un evaluador) | 1,58 | no evaluado | 1,76 |

Los tokens superan claramente al modelo sin entrenar, pero no superan a copiar el mensaje anterior; el 51% de las predicciones son precisamente una copia. El modelo abre el token de expectativa tras el 99% de las respuestas y lo cierra en el 84%. La version de 8B anticipa algo mejor en la mayoria de medidas.

## Requisitos de hardware

- VRAM estimada: el delta son 16 KB; el modelo base 1B en fp16 ocupa aproximadamente 2,5 GB, y en cuantizacion de 4 bits alrededor de 0,8 GB (estimacion estandar para 1.240 millones de parametros; el autor no publica cifras).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas; probado por el autor en Apple silicon con `mps`.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y portatiles con GPU integrada de Apple.
- Opciones de despliegue: el repositorio incluye `expectation.py` con las funciones `load` y `anticipate`, basadas en `transformers` y `safetensors`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Expectation | 1.240 M + 2 filas | Heredado del base | Prediccion del siguiente turno del usuario | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 M | 128K tokens | Asistente generalista | Llama 3.2 Community | Hugging Face |
| rdji20/Llama-3-8B-Expectation | 8.000 M aprox. | Heredado del base | Misma tecnica, mayor escala | Llama 3.2 Community | Hugging Face |

No se dispone de comparativas con otros modelos de user simulation en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles y dominios de WildChat; los usuarios y topicos de ese dataset condicionan las predicciones.
- Evaluacion pequena: 140 ejemplos y valoraciones humanas de 50 ejemplos por un unico evaluador.
- El 51% de las predicciones son una copia del mensaje anterior del usuario, lo que limita su utilidad practica frente a heuristicas triviales.
- No supera a la heuristica de copiar en F1, BERTScore ni en las escalas de intencion (juez LLM y humano).
- No debe usarse para tomar decisiones sobre usuarios reales; es una release de investigacion, no un producto.
- Restricciones de licencia: Llama 3.2 Community License, con la Acceptable Use Policy de Meta; el uso comercial esta sujeto a los terminos de Meta y requiere aceptar la licencia del modelo base.
- Riesgo de alucinacion: las conjeturas pueden ser plausibles pero incorrectas; no hay calibracion de confianza mas alla del cierre del token.
- El tokenizer estandar muestra los tokens como `<|reserved_special_token_...|>`, lo que puede confundir en inspecciones manuales.
- No se han validado integraciones con frameworks de despliegue (vLLM, TGI, llama.cpp) ni cuantizaciones del delta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdji20/Llama-3.2-1B-Expectation
- Version de 8B: https://huggingface.co/rdji20/Llama-3-8B-Expectation
- Repositorio de investigacion y write-ups: https://github.com/rdji20/synthetic-user-llm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Referencia metodologica: Minnow, Wang, Jiang, Linzen y Lake (2025) sobre aprendizaje de nuevos tokens con modelo congelado (citado en la model card; sin URL directa en la informacion disponible).
