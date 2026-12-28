# nitpicky-app/nitpicky-rewriter-4b

## Resumen

Nitpicky rewriter 4B es un modelo de reescritura de texto afinado a partir de Qwen3.5-4B (Apache 2.0) por el proyecto nitpicky-app, desarrollador de una herramienta gratuita y de codigo abierto de correccion gramatical para Windows, Chrome y Edge. Su proposito es reescribir pasajes a peticion del usuario conservando la voz del autor, y se distribuye como un unico fichero GGUF de 8 bits que la aplicacion de escritorio descarga y ejecuta localmente con llama.cpp.

El modelo cuenta con 4.205.751.296 parametros y un repositorio de 4,5 GB. Es la variante "grande" de la familia: segun el autor, es aproximadamente cuatro veces mas lenta que la version de 2B, con algunas reescrituras utilizables adicionales (82,4 % frente a 80,0 % en pasajes de desarrollo). Soporta unico idioma: ingles.

Su relevancia radica en que ejemplifica un caso de uso muy concreto: modelos pequenos, cuantizados y ejecutables en local dentro de una aplicacion de productividad, con un pipeline de verificacion propio (nombres, numeros, negacion, afirmaciones anadidas y frases genericas de IA) que filtra las salidas antes de mostrarlas al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de 8 bits (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (licencia Apache 2.0) y se ha afinado para la tarea de reescritura de pasajes. La model card no detalla la arquitectura interna del modelo base ni el numero de tokens de entrenamiento; unicamente indica que se trata de un fine-tuning sobre un transformer de 4B y que se distribuye en formato GGUF de 8 bits para su ejecucion con llama.cpp.

Los datos de entrenamiento proceden de pasajes de Project Gutenberg, Wikinews, Tatoeba y Stack Exchange (CC BY-SA); esta ultima fuente es la razon por la que los pesos se comparten bajo CC BY-SA 4.0. Muchas de las reescrituras objetivo fueron generadas por Smaug-Humanizer (Apache 2.0) y filtradas posteriormente; la pagina de ese modelo no identifica el modelo que genero su propio texto de entrenamiento. Tras la fase supervisada se realizo entrenamiento de preferencias (preference training) sobre pares de salidas del propio modelo. En el repositorio del proyecto, DATA_LICENSES.md documenta cada fuente y sus terminos.

## Capacidades

- Reescritura de texto en ingles: reformula un pasaje a peticion del escritor manteniendo su voz.
- Generacion de multiples versiones alternativas de una misma reescritura (la aplicacion solicita hasta cuatro y elige la mejor que pasa sus comprobaciones).
- Conversacional: el tag `conversational` indica soporte de formato de chat.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp.
- Filtrado integrado en la aplicacion mediante comprobaciones de nombres, numeros, negacion, afirmaciones anadidas y frases genericas de IA.
- Capacidades no disponibles o no documentadas en la informacion proporcionada: tool calling, uso como agente, razonamiento multi-paso explicito, vision, audio, matematicas y generacion de codigo.

## Casos de uso

- Correccion y pulido de textos en el escritorio: la aplicacion Windows de Nitpicky descarga el GGUF y lo ejecuta con llama.cpp para reescribir parrafos seleccionados por el usuario, sin enviar el texto a la nube.
- Extension de navegador (Chrome y Edge): reescritura de textos introducidos en formularios o editores web, aprovechando la misma distribucion GGUF y el mismo pipeline de comprobaciones.
- Revision de articulos y notas personales: el modelo propone versiones alternativas del pasaje y el usuario elige la que conserva mejor su voz.
- Flujos editoriales con verificacion automatica: las comprobaciones de nombres, cifras y negacion permiten descartar reescrituras que alteran datos antes de mostrarlas.
- Procesamiento local con privacidad: al ejecutarse en el equipo del usuario, es adecuado para textos que no deben salir del dispositivo.
- Integracion en herramientas de terceros: el formato GGUF y la compatibilidad con endpoints permiten servirlo con llama.cpp u otros motores compatibles para tareas de reescritura por lotes.

## Benchmarks y rendimiento

El autor publica metricas especificas de la tarea, medidas sobre 250 pasajes de desarrollo:

| Metrica | 2B | 4B |
|---|---|---|
| Reescrituras utilizables con hasta cuatro versiones | 80,0 % | 82,4 % |
| Reescrituras utilizables con una version y un reintento | 72,8 % | 75,6 % |
| Reescrituras con cambio de significado (dos jueces de IA, 920 pasajes, una version) | 6,8 % y 7,6 % | Aproximadamente lo mismo (5,6 % y 6,6 % en una muestra menor) |
| Tamano | 2,0 GB | 4,5 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los jueces empleados fueron modelos de lenguaje, no personas, por lo que estas cifras deben considerarse aproximadas; ademas, los pasajes se usaron para seleccionar los modelos, por lo que cabe esperar un rendimiento algo inferior en texto nuevo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el unico peso publicado es un GGUF de 8 bits de aproximadamente 4,5 GB, por lo que la inferencia completa necesita al menos esa cantidad de memoria mas la del contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano del fichero (4,5 GB en 8 bits), es previsible que quepa en GPU de consumo con 8 GB o mas de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (motor usado por la aplicacion de Nitpicky) y, segun el tag `endpoints_compatible`, despliegue como endpoint compatible.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que la version 4B es aproximadamente cuatro veces mas lenta que la de 2B.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Uso previsto | Rendimiento en tarea |
|---|---|---|---|---|---|---|
| nitpicky-rewriter-4B | 4,2B | GGUF 8-bit | Ingles | CC BY-SA 4.0 | Reescritura de pasajes | 82,4 % utilizables (4 versiones) |
| nitpicky-rewriter-2B | No disponible | GGUF | Ingles | No disponible | Reescritura de pasajes | 80,0 % utilizables (4 versiones) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Apache 2.0 | Uso general | No disponible para esta tarea |
| Smaug-Humanizer | No disponible | No disponible | No disponible | Apache 2.0 | Humanizacion de texto (generador de datos de entrenamiento) | No disponible |

## Limitaciones y advertencias

- Solo ingles y limitado a un pasaje cada vez; no pensado para documentos largos ni otros idiomas.
- Puede omitir detalles o cambiar lo que afirma una frase; el propio autor recomienda leer siempre la reescritura antes de usarla.
- Sin las comprobaciones de la aplicacion (nombres, numeros, negacion, afirmaciones anadidas, frases genericas de IA) pasan mas alteraciones de significado.
- Las metricas provienen de jueces automaticos sobre pasajes usados en la seleccion de modelos; se espera un rendimiento ligeramente menor en texto nuevo.
- La licencia CC BY-SA 4.0 (por el uso de datos de Stack Exchange) implica obligaciones de atribucion y de compartir bajo la misma licencia, lo que condiciona el uso comercial y la redistribucion de pesos.
- La pagina de Smaug-Humanizer no indica que modelo genero su texto de entrenamiento, lo que anade incertidumbre sobre la procedencia de parte de los datos.
- No hay informacion publicada sobre sesgos, contexto maximo ni comportamiento en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitpicky-app/nitpicky-rewriter-4b
- Repositorio del proyecto Nitpicky: https://github.com/nitpicky-app/nitpicky
- Prompt y comprobaciones de la aplicacion: https://github.com/nitpicky-app/nitpicky/blob/main/extension/public/writing-tools.js
- Licencias de los datos: https://github.com/nitpicky-app/nitpicky/blob/main/DATA_LICENSES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Smaug-Humanizer: https://huggingface.co/abacusai/Smaug-Humanizer
