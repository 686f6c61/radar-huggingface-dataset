# Vikas25S/speakbetter-tutor-0.8b-GGUF

## Resumen

SpeakBetter Tutor 0.8B es un ajuste fino del modelo Qwen/Qwen3.5-0.8B orientado a la practica de ingles hablado en entornos laborales. Lo desarrolla el usuario Vikas25S y se distribuye en formato GGUF para ejecucion en dispositivo (on-device). El modelo genera respuestas en dos lineas: `Fix:`, con la frase del alumno corregida (o "OK" si no hay errores), y `Say:`, con la respuesta hablada sugerida.

El ajuste se realizo sobre 5.313 conversaciones sinteticas generadas con Qwen3.5-9B, con el vocabulario restringido a ingles e hindi. Con 0,8B parametros, el objetivo es ofrecer una alternativa ligera (entre 281 MB y 357 MB en las cuantizaciones publicadas) que pueda ejecutarse sin GPU dedicada, lo que resulta relevante para aplicaciones de aprendizaje de idiomas offline y privadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B; detalles del ajuste no disponibles) |
| Parametros totales | 0,8B (segun el nombre del modelo y su base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (357 MB) e IQ3_M (281 MB) publicados; la base sin ajustar se evalua en Q4_K_M (533 MB) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de 0,8B parametros. El autor no documenta en la model card si el ajuste se realizo mediante SFT, DPO u otra tecnica, ni el numero de tokens de entrenamiento empleados. Si se indica que el dataset consiste en 5.313 conversaciones sinteticas generadas con Qwen3.5-9B y que el vocabulario efectivo se recorto a ingles e hindi.

El formato de salida se estructuro en dos lineas por turno (`Fix:` y `Say:`), lo que convierte la tarea de tutorizacion en una generacion acotada y facil de parsear. El autor reporta una evaluacion sobre 200 turnos sinteticos reservados: el modelo ajustado a tamano completo detecto el 94 % de los errores y corrigio exactamente igual que los datos del profesor (no revisados por humanos) en el 81 % de los casos.

## Capacidades

- Deteccion y correccion de errores en frases de ingles hablado en contexto laboral, emitida en la linea `Fix:`.
- Sugerencia de respuesta hablada en la linea `Say:`.
- Comprension de turnos de practica en ingles con soporte parcial de hindi (explicaciones o traduccion del significado).
- Ejecucion on-device mediante GGUF y cuantizacion de 3 y 4 bits.
- Funcionamiento con prompts largos en la base sin ajustar; el modelo ajustado reduce el tamano del artefacto (357 MB frente a 533 MB en Q4_K_M).
- No se documenta soporte de tool calling, function calling, modo agente ni capacidades de vision o audio.

## Casos de uso

- Practica de ingles laboral offline en movil: el modelo cabe en 281-357 MB y puede empaquetarse en una app nativa con llama.cpp, sin conexion ni envio de datos a servidores.
- Correccion de frases antes de reuniones: el usuario escribe lo que quiere decir y el modelo devuelve la version corregida (`Fix:`) y una alternativa lista para pronunciar (`Say:`).
- Simulacion de conversaciones de entrevista de trabajo en ingles: el sistema encadena turnos alternando preguntas del entrevistador y respuestas del alumno, con correccion inmediata por turno.
- Aplicacion de refuerzo de vocabulario tecnico en contexto: dado un parrafo o frase del alumno con terminos de su sector, el modelo sugiere formulaciones mas naturales sin salir del idioma.
- Punto de entrada de bajo coste para prototipos de tutoria: con 0,8B parametros y licencia Apache 2.0, sirve como baseline para validar el formato `Fix:`/`Say:` antes de escalar a modelos mayores.
- Evaluaciones internas de robustez de correccion gramatical: el propio autor utiliza un conjunto de 22 frases en ingles y 10 en hindi con puntuacion por palabras clave, replicable con el checkpoint GGUF.
- Soporte de estudio asistido en hindi: para hablantes nativos de hindi que quieren mantener la explicacion de significado en su idioma mientras practican produccion en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en un test de 22 frases en ingles y 10 en hindi, con temperatura 0 y puntuacion por palabras clave:

| Modelo y cuantizacion | Tamano | Errores detectados | Falsas correcciones | Significado en hindi conservado |
|---|---|---|---|---|
| Qwen3.5-0.8B base Q4_K_M (prompt largo) | 533 MB | 11/19 | 0/7 | 7/10 |
| SpeakBetter Tutor Q4_K_M | 357 MB | 15/19 | 0/7 | 9/10 |
| SpeakBetter Tutor IQ3_M | 281 MB | 15/19 | 0/7 | 7/10 |

En la evaluacion ampliada sobre 200 turnos sinteticos reservados, el modelo ajustado completo detecto el 94 % de los errores y coincidio exactamente con los datos del profesor en el 81 % de las correcciones. No hay resultados publicados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: entre 281 MB (IQ3_M) y 357 MB (Q4_K_M) solo para los pesos; con overhead de contexto y KV cache, aproximadamente 0,6-1 GB de memoria total en configuraciones tipicas.
- GPU recomendadas: no requiere GPU dedicada. Puede ejecutarse en CPU en portatiles y moviles; en caso de usar GPU, cualquier tarjeta consumer sirve (RTX 3060 o superior, GPUs integradas con al menos 1 GB de VRAM).
- Cabe en cualquier GPU consumer, incluidos portatiles con graficos integrados y telefonos de gama media-alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, bindings GGUF para Python (llama-cpp-python), bibliotecas moviles (llama.cpp en Android/iOS). vLLM y TGI admiten formatos GGUF solo de forma limitada.
- Latencia y throughput: no disponibles. Dado el tamano, es razonable esperar decenas de tokens por segundo en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Distribucion |
|---|---|---|---|---|---|
| SpeakBetter Tutor 0.8B GGUF | 0,8B | No disponible | 15/19 errores detectados, 0/7 falsas correcciones (test propio) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-0.8B (base sin ajustar) | 0,8B | No disponible | 11/19 errores detectados, 0/7 falsas correcciones (test propio) | No disponible en la informacion recibida | Repositorio de Hugging Face |
| Alternativas de tutoria de ingles ajustadas sobre 0,8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada por el autor es frente al modelo base Qwen3.5-0.8B, donde el ajuste muestra una mejora de 11/19 a 15/19 en deteccion de errores y de 7/10 a 9/10 en conservacion del significado en hindi, con el mismo numero de falsas correcciones (0/7).

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos y no revisados por humanos: el autor indica explicitamente que los datos del profesor no fueron verificados por personas.
- Hindi debil: solo 96 turnos en hindi entraron en el entrenamiento; el propio autor advierte que la calidad en hindi es inferior.
- Correcciones incompletas o erroneas: el 94 % de deteccion en la evaluacion reservada implica que un 6 % de errores pasan inadvertidos; ademas, solo el 81 % de las correcciones coincide exactamente con la referencia.
- Riesgo de alucinacion: el modelo puede inventar correcciones gramaticales o de vocabulario no ajustadas a la intencion del alumno.
- Evaluacion reducida: el test publicado de 22+10 frases es pequeno y puntuado por palabras clave, lo que limita la fiabilidad estadistica de las cifras.
- Contexto no documentado: no se especifica la longitud de contexto, lo que dificulta dimensionar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene confirmar los terminos del modelo base Qwen3.5-0.8B, no detallados aqui.
- Advertencia de entorno: con 0,8B parametros y datos sinteticos en dominios acotados, el modelo puede degradarse fuera de tareas de correccion de ingles hablado laboral.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vikas25S/speakbetter-tutor-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Enlaces adicionales (papers, blogs, demos, repos): no disponibles en la informacion proporcionada.
