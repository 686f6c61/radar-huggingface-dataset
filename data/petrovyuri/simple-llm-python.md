# petrovyuri/simple-llm-python

## Resumen

SimpleLLM Python es un modelo de lenguaje de caracter educativo desarrollado por Yuri Petrov (usuario `petrovyuri`) dentro del curso "Matematica LLM" en la plataforma Stepik. Se trata de un transformer decoder-only de 6.677.504 parametros entrenado desde cero en PyTorch, con el objetivo pedagogico de mostrar el ciclo completo de construccion de un LLM: tokenizacion, atencion, entrenamiento y ajuste fino sobre tareas concretas.

El modelo esta especializado en generar pequenos programas en Python a partir de instrucciones breves en rusoo, como "Напиши игру Угадай число" (escribe un juego de adivinar un numero). La version final se obtuvo tras un ajuste fino con 56 ejemplos de instruccion generados a partir de 14 programas, seguido de 1600 pasos de entrenamiento adicionales en GPU y una ampliacion del vocabulario con seis tokens nuevos.

Su relevancia es fundamentalmente didactica: sirve como referencia reproducible de como un modelo de apenas 6,7 millones de parametros puede aprender a componer programas cortos a partir de piezas vistas durante el entrenamiento. No esta pensado para uso en produccion ni para tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 4 bloques, 4 cabezas de atencion por bloque |
| Parametros totales | 6.677.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 320 posiciones (48 reservadas para el enunciado de la tarea) |
| Tipos de cuantizacion | No disponible (pesos en FP32) |
| Idiomas soportados | Ruso, ingles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP32) |
| Dimension del vector | 64 |
| Dimension oculta FFN | 256 |
| Vocabulario | 50.257 tokens GPT-2 + 196 tokens especiales de tarea |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 4 bloques y 4 cabezas de atencion por bloque, dimension de modelo de 64 y capa FFN de 256. Utiliza el tokenizador de GPT-2 (50.257 tokens) al que se anaden 196 tokens especiales para representar tareas. Una particularidad tecnica destacable es el mecanismo de atencion por parrafos implementado en `paragraph_attention.py`: durante la generacion, cada token atiende al enunciado de la tarea y a los tokens previos de su propio parrafo, no al historial completo. El autor advierte que sustituir esta mascara por una mascara causal estandar cambia el resultado.

El entrenamiento se realizo en fases: primero continuacion de texto, despues respuesta a preguntas sobre un cuento ("el gato Barsik") y finalmente generacion de codigo Python. Para la version final se partio de una rama de entrenamiento con ejercicios de los modulos 18.11 y 18.14 del curso, se anadieron 56 ejemplos de instruccion (4 peticiones por cada uno de 14 programas) mas los ejercicios previos, se amplio el vocabulario en seis tokens y se ejecutaron 1600 pasos adicionales en GPU. No se transfirieron pesos de un experimento previo con MBPP. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto en ruso e ingles, orientada a la continuacion de enunciados y a la produccion de codigo Python.
- Generacion de programas Python cortos a partir de instrucciones breves (hasta 47 palabras), como juegos de adivinar numeros o comparaciones.
- Composicion de fragmentos de codigo vistos durante el entrenamiento en combinaciones nuevas: el autor reporta que la primera respuesta tras el ajuste fino paso 23 comprobaciones sin editar el codigo, correspondientes a una unica tarea (juego de adivinar un numero).
- Atencion condicionada al enunciado de la tarea mediante mascara de atencion por parrafos.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- El soporte multilingue es limitado: el vocabulario es GPT-2 pero el entrenamiento se centra en ruso y codigo Python.

## Casos de uso

- Docencia y aprendizaje de LLMs: el modelo y su codigo permiten a estudiantes reproducir el ciclo completo de entrenamiento (tokenizacion, atencion, ajuste fino) en un equipo domestico sin GPU dedicada, ya que funciona en CPU con Python 3.11.
- Demostracion de atencion por parrafos: sirve como ejemplo practico de como una mascara de atencion no causal condicionada al enunciado modifica la generacion, util en asignaturas de arquitecturas transformer.
- Generacion de codigo educativo en Python: puede producir programas cortos de tipo juego o comparacion de numeros, util como ejercicio de evaluacion de modelos pequenos en cursos.
- Verificacion reproducible de experimentos: el script `generate.py --check` compara el hash del texto generado con el resultado de referencia del autor, lo que permite validar entornos de ejecucion en laboratorios docentes.
- Estudio de ajuste fino con pocos ejemplos: el experimento documenta como 56 ejemplos de instruccion y 1600 pasos adicionales cambian el comportamiento de un modelo de 6,7 M de parametros, caso de estudio para investigacion sobre data efficiency.
- Base para experimentos de ampliacion de vocabulario: la adicion de 196 tokens especiales de tarea y seis tokens extra al vocabulario GPT-2 sirve como referencia para probar tecnicas de extension de tokenizador en modelos pequenos.
- Comparacion de pesos intermedios y finales: el repositorio incluye la carpeta `before/` con los pesos previos al ultimo ajuste, lo que permite comparar el efecto del ajuste fino en un mismo enunciado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta que la primera respuesta del modelo tras el ajuste fino paso 23 comprobaciones sin editar el codigo, todas ellas correspondientes a una misma tarea (juego de adivinar un numero): 20 casos de adivinacion de numeros distintos entre 1 y 20, y 3 casos que verifican ambas pistas, la victoria en el ultimo intento y la derrota. El propio autor advierte que se trata de un experimento con objetivo conocido y que no permite juzgar el rendimiento en programas nuevos arbitrarios.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (6,7 M de parametros x 4 bytes ≈ 27 MB de pesos, mas activaciones y cache de contexto de 320 posiciones).
- GPU recomendadas: no requiere GPU; funciona en CPU con Python 3.11. Cualquier GPU consumer (incluso integradas) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU domestica.
- Opciones de despliegue: el autor proporciona un script propio `generate.py` con dependencias en `requirements.txt` y descarga via `huggingface_hub==1.6.0`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el modelo requiere el script de generacion adjunto por su mascara de atencion personalizada.
- Latencia y throughput: no disponibles. El autor indica que las diferencias de computacion entre dispositivos pueden provocar divergencias en las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleLLM Python (este modelo) | 6,7 M | 320 posiciones | Educativo, generacion de codigo Python en ruso | No disponible | Hugging Face, repo de 0,1 GB |
| SimpleLLM Barsik (petrovyuri) | No disponible | No disponible | Educativo, respuesta a preguntas sobre un cuento | No disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 posiciones | Generacion de texto general en ingles | MIT (segun el repositorio original) | Hugging Face, ampliamente disponible |

La comparativa es limitada porque no existen muchos modelos publicos de 6,7 M de parametros orientados a generacion de codigo. GPT-2 small es el modelo de referencia mas cercano en filosofia (transformer decoder-only pequeno, tokenizador compartido) pero es 18 veces mayor y no esta especializado en codigo ni en ruso. SimpleLLM Barsik es el predecesor del mismo autor dentro del curso.

## Limitaciones y advertencias

- El enunciado de la tarea admite como maximo 47 palabras; el registro y la puntuacion no se tienen en cuenta y las palabras desconocidas se sustituyen por un unico token generico.
- Dos peticiones distintas pueden colapsar en la misma representacion interna, haciendo que el modelo confunda tareas.
- Puede repetirse, confundir la tarea solicitada o generar codigo con errores; el autor recomienda revisar siempre la salida antes de ejecutarla.
- Requiere el script de generacion adjunto: no funciona correctamente con un pipeline estandar de transformers por la mascara de atencion por parrafos.
- El rendimiento solo se ha validado en una tarea concreta (juego de adivinar un numero) y con objetivo conocido; no hay evidencia de generalizacion a programas nuevos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- El modelo esta entrenado principalmente en ruso y codigo Python; el soporte de ingles y de otros idiomas es marginal.
- No dispone de mecanismos de seguridad, filtrado de contenido ni alineacion; no debe desplegarse en produccion.
- Las diferencias de computacion entre dispositivos pueden alterar las respuestas, por lo que la reproducibilidad exacta no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/petrovyuri/simple-llm-python
- Demo en Hugging Face Space: https://huggingface.co/spaces/petrovyuri/simple-llm-python
- Demo estatica en el navegador: https://petrovyuri-simple-llm-python.static.hf.space/index.html
- Curso en Stepik: https://stepik.org/course/276236/promo
- Codigo de las lecciones (modulo 18): https://github.com/petrovyuri/llm_course/tree/main/module-18-python-code
- Repositorio del curso: https://github.com/petrovyuri/llm_course
- Interactivos del curso: https://petrovyuri.github.io/llm_course_interactive/
- Mapa de palabras GPT-2: https://petrovyuri.github.io/llm_course_interactive/m07/word-map/
- Modelo predecesor (Barsik): https://huggingface.co/petrovyuri/simple-llm-barsik
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
