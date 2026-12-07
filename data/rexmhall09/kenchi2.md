# rexmhall09/kenchi2

## Resumen

Kenchi 2 es un modelo de lenguaje conversacional de tamano muy reducido desarrollado por rexmhall09, publicado bajo licencia CC BY-SA 4.0. Con 27,47 millones de parametros totales segun los pesos en safetensors (la model card indica 146 millones, discrepancia que conviene tener en cuenta), el modelo parte de un entrenamiento desde cero sobre texto en ingles redactado (Kenchi 2 base) y posteriormente se afina para conversacion y uso de herramientas. Su tesis de diseno es explicita: en lugar de memorizar hechos, el modelo debe consultarlos mediante llamadas a herramientas como busqueda web o calculadora.

Tecnicamente es un transformer decoder-only con arquitectura "looped": dos bloques de prelude, cuatro bloques de nucleo compartidos aplicados en bucle (dos veces por defecto, configurable entre 1 y 10 en tiempo de ejecucion) y dos bloques de coda. Usa anchura 1.152, atencion con query agrupadas (18 cabezas de query, 3 de key/value), posiciones rotatorias, contexto de 32.768 tokens, una cabeza de copia que mezcla la distribucion del vocabulario con un puntero sobre tokens anteriores, pesos en 4 bits (grupo de 32) y un tokenizador de 16.384 piezas.

El autor lo presenta como un experimento, no como un asistente capaz: en su propio benchmark, Gemma 4 E2B lo supera en casi todas las categorias (78,0 % global frente a 15,0 %). Su interes esta en la velocidad (175 tokens/s frente a 19 de Gemma) y en el enfoque de honestidad mediante una cabeza separada que retiene respuestas dudosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucles (looped transformer): 2 bloques prelude, 4 bloques nucleo compartidos en bucle, 2 bloques coda; atencion GQA, RoPE, cabeza de copia |
| Parametros totales | 27.474.265 (safetensors); la model card declara 146 millones (discrepancia no resuelta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Pesos en 4 bits con tamano de grupo 32 (publicados asi); no se documentan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, con codigo personalizado (`trust_remote_code`) |

## Arquitectura y entrenamiento

Kenchi 2 es un transformer decoder-only con una innovacion estructural concreta: el apilamiento en bucle. El modelo tiene 2 bloques de prelude, 4 bloques de nucleo cuyos pesos se comparten y se aplican de forma iterativa (2 iteraciones por defecto, ajustable entre 1 y 10 en ejecucion) y 2 bloques de coda. La anchura es de 1.152, con atencion de query agrupadas (18 cabezas de query y 3 de key/value), posiciones rotatorias y un tokenizador de 16.384 piezas. Una cabeza de copia mezcla la distribucion del vocabulario con un puntero sobre tokens anteriores, lo que ayuda en tareas de copia literal. Los pesos se distribuyen ya cuantizados en 4 bits con grupo de 32.

El entrenamiento se realizo desde cero sobre texto en ingles redactado (el modelo base `rexmhall09/kenchi2-base`) y despues se afino para chat y uso de herramientas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO. Antes de cada respuesta o llamada a herramienta, el modelo genera una traza corta de razonamiento que se devuelve por separado en el campo `reasoning_content`. El repositorio incluye ademas una cabeza separada de "conocimiento honesto" (`honesty_head.safetensors` y `honesty_head.json`) que puntua la respuesta tras un resultado de herramienta y puede sustituirla por "I'm not sure about this one" junto con los enlaces de la fuente; solo es valida con estos pesos exactos y con 2 bucles.

## Capacidades

- Generacion de texto conversacional en ingles, con traza de razonamiento separada (`reasoning_content`).
- Uso de herramientas y function calling en formato OpenAI: el modelo emite `tool_calls` con nombre y argumentos, y el programa anfitrion ejecuta la herramienta y devuelve el resultado como mensaje de rol `tool`.
- Herramientas integradas en el runtime del repositorio: busqueda en Wikipedia y calculadora (el modelo empata con Gemma 4 E2B en uso de calculadora, 100 %).
- Capacidad de copia literal de tokens previos gracias a la cabeza de copia.
- Verificacion de honestidad opcional: la cabeza separada retiene respuestas dudosas y devuelve enlaces a la fuente.
- Servidor compatible con la API de OpenAI incluido en el repositorio (`serve.py`).
- No se documentan capacidades de vision, audio, agentes multi-paso autononomos ni razonamiento matematico sin herramientas.

## Casos de uso

- Asistente de busqueda con verificacion: el modelo llama a una herramienta de busqueda y responde a partir del resultado; la cabeza de honestidad retiene la respuesta y muestra enlaces cuando la confianza es baja, lo que encaja en un asistente de consulta factual con trazabilidad.
- Calculo aritmetico delegado: con una calculadora declarada, resuelve expresiones como "1234 * 5678" emitiendo la llamada correspondiente en lugar de calcular internamente, lo que evita errores aritmeticos del modelo pequeno.
- Prototipado rapido de pipelines de function calling: su formato de mensajes estilo OpenAI y su servidor compatible permiten integrarlo en un entorno de pruebas sin cambiar la capa de orquestacion.
- Despliegue en dispositivos con recursos minimos: con 0,10 GB en disco y 175 tokens/s, es adecuado para entornos embebidos o de bajo consumo donde no cabe un modelo mayor.
- Educacion e investigacion sobre arquitecturas en bucle: sirve como banco de pruebas para estudiar el efecto del numero de iteraciones del nucleo compartido (1 a 10) en la calidad de salida.
- Filtrado y enrutamiento de consultas: puede clasificar peticiones y decidir si requieren una herramienta externa antes de pasar a un modelo mayor, actuando como primera etapa de un pipeline.
- Demostracion de verificacion de hechos: la cabeza de honestidad y su tabla de evaluacion permiten ilustrar tecnicas de retencion de respuestas y atribucion de fuentes.

## Benchmarks y rendimiento

Resultados del benchmark del autor contra Kenchi 1 y Gemma 4 E2B en 4 bits con thinking desactivado (mismas peticiones, herramientas y evaluadores; decodificacion greedy):

| Metrica | Kenchi 1 | Kenchi 2 | Gemma 4 E2B 4-bit |
|---|---|---|---|
| Memoria sin herramientas (cat. 1-3) | 6,6 % | 9,8 % | 54,7 % |
| Razonamiento sin herramientas (cat. 4-7) | 0,5 % | 3,7 % | 92,2 % |
| Lenguaje sin herramientas (cat. 8-9, sin contexto largo) | 12,9 % | 13,7 % | 77,0 % |
| Herramientas (cat. 11-16) | 25,6 % | 32,6 % | 88,1 % |
| Global (media de los 4 grupos) | 11,4 % | 15,0 % | 78,0 % |
| Tamano en disco | 1,85 GB | 0,10 GB | 2,46 GB |
| Velocidad (tokens/s, respuestas de ~250 palabras) | 32 | 175 | 19 |

Evaluacion de la cabeza de honestidad en conjuntos no usados para ajustarla ni para elegir el umbral:

| Conjunto de prueba | Respuestas | Aciertos del modelo | Mostradas por el verificador | Correctas entre las mostradas | Correctas retenidas |
|---|---|---|---|---|---|
| Preguntas cotidianas | 121 | 36 | 32 | 23 | 13 |
| Preguntas dificiles retenidas | 189 | 18 | 4 | 2 | 16 |

El verificador ordena respuestas correctas por encima de incorrectas el 81 % de las veces en el conjunto cotidiano y el 82 % en el dificil. En la practica, cerca de un cuarto de las consultas cotidianas reciben respuesta y unas 7 de cada 10 son correctas; el resto reciben "not sure" con enlaces.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 0,10 GB de pesos en 4 bits, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en Apple Silicon (via MLX, segun el repositorio) y en cualquier GPU consumer (RTX 3060 o superior es mas que suficiente).
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; servidor compatible con OpenAI incluido en el repositorio (`serve.py`, puerto 8000, endpoint `/v1`); MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 175 tokens/s en respuestas de ~250 palabras segun el benchmark del autor (frente a 32 de Kenchi 1 y 19 de Gemma 4 E2B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global en benchmark | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Kenchi 2 | 27,47 M (safetensors) / 146 M declarados | 32.768 | 15,0 % | CC BY-SA 4.0 | 0,10 GB |
| Kenchi 1 | No disponible | No disponible | 11,4 % | No disponible | 1,85 GB |
| Gemma 4 E2B (4-bit) | No disponible | No disponible | 78,0 % | No disponible | 2,46 GB |

Kenchi 2 mejora a Kenchi 1 en todas las categorias del benchmark y es mucho mas rapido y ligero, pero queda muy por detras de Gemma 4 E2B en calidad global. Su ventaja relativa es el uso de calculadora, donde empata con Gemma al 100 %.

## Limitaciones y advertencias

- El propio autor lo describe como un experimento, no como un asistente capaz; Gemma 4 E2B lo supera en casi todas las categorias.
- Sin herramientas declaradas, el modelo a menudo escribe un fragmento de llamada a herramienta en lugar de una respuesta directa; es necesario declarar una calculadora y una herramienta de busqueda.
- Rendimiento casi nulo sin herramientas: 3,7 % en razonamiento y 9,8 % en memoria en el benchmark del autor.
- Solo soporta ingles.
- La cabeza de honestidad solo es valida con estos pesos exactos y con 2 bucles; con otro numero de iteraciones el runtime la desactiva.
- Discrepancia entre los parametros declarados en la model card (146 M) y los reales en safetensors (27,47 M), lo que exige precaucion al planificar recursos.
- Riesgo de alucinacion alto en conocimiento factual sin herramientas; el mecanismo de retencion mitiga pero no elimina el problema.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor.
- La licencia CC BY-SA 4.0 permite uso comercial pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexmhall09/kenchi2
- Modelo base: https://huggingface.co/rexmhall09/kenchi2-base
- Repositorio de codigo y benchmark: https://github.com/rexmhall09/kenchi2
