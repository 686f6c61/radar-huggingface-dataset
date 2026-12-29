# zayn12123/phone-settings-qwen3-1.7b-litertlm

## Resumen

`zayn12123/phone-settings-qwen3-1.7b-litertlm` es un modelo de lenguaje de 1,7 mil millones de parametros derivado de Qwen/Qwen3-1.7B mediante ajuste fino con LoRA, orientado a la ejecucion en dispositivo (on-device) en telefonos Android. Su proposito no es conversar, sino traducir una peticion escrita en ingles o hinglish (mezcla de hindi e ingles) a un unico ajuste de configuracion de un telefono Samsung con One UI y a su nuevo valor. La aplicacion anfitriona le proporciona la peticion y las doce opciones de ajuste que ha recuperado en su busqueda, y el modelo responde con `setting=value`, con `none` o con una pregunta de aclaracion cuando la peticion es ambigua.

El modelo se publica en formato LiteRT-LM (un unico archivo `settings-1.7B-int8.litertlm` de 1,74 GB, cuantizado a 8 bits) para la version 0.19 o superior de LiteRT-LM, lo que lo hace directamente desplegable en Android sin servidores externos ni conexion a la nube. Su relevancia radica en que demuestra un flujo de trabajo muy concreto y de bajo coste: restringir un modelo base pequeno a una tarea cerrada (57 ajustes del sistema) y evaluarlo con un conjunto de pruebas fijado mediante sumas de verificacion antes de entrenar. Licencia Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-1.7B); detalles de capas no disponibles |
| Parametros totales | 1.700 millones (base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (unico archivo publicado, `settings-1.7B-int8.litertlm`) |
| Idiomas soportados | Ingles (en) e hindi (hi), con peticiones en hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), 1,74 GB |
| Tamano del repo | 1,7 GB |
| Libreria | litert-lm (version 0.19 o superior) |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se ajusta con LoRA sobre 19.372 peticiones sinteticas generadas por otros modelos de IA, sin uso de datos personales. Tras el ajuste, los pesos LoRA se fusionan con el modelo base y se convierten a 8 bits para su ejecucion en LiteRT-LM. El autor indica que esta es la tercera iteracion del entrenamiento: las dos anteriores no superaron sus propias pruebas nuevas, por lo que una aprobacion por suerte en tres intentos es mas probable que en un solo intento.

La tarea esta muy acotada: el modelo conoce unicamente los 57 ajustes sobre los que se entreno y opera siempre recibiendo como entrada la peticion del usuario junto con doce ajustes candidatos devueltos por la busqueda de la aplicacion. La evaluacion del autor mide la estabilidad de la respuesta pidiendo al modelo dos veces la misma consulta con los ajustes candidatos en orden inverso: si devuelve dos respuestas distintas, se cuenta como una peticion de aclaracion. Un evaluador unico etiqueto las respuestas correctas y la mayoria de las peticiones de prueba en hinglish fueron escritas por una IA.

## Capacidades

- Seleccion de ajustes de configuracion de Samsung One UI: dado un texto, devuelve `setting=value` para uno de los 57 ajustes aprendidos.
- Deteccion de peticiones ajenas a la configuracion: responde `none` cuando la consulta no corresponde a ningun ajuste.
- Peticion de aclaracion: cuando la peticion es ambigua o el modelo ofrece respuestas inconsistentes entre dos pasadas, devuelve una pregunta.
- Soporte de ingles y hinglish (hindi transliterado junto con ingles).
- Generacion de texto autoregresiva como unico modo de salida (no es un modelo conversacional ni multimodal).
- Inferencia en dispositivo sobre Android mediante LiteRT-LM, sin red.
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes de voz o texto en ajustes del sistema Android: una app captura una orden como "pon el volumen de la alarma bajo", consulta previamente un indice local de ajustes y pasa las doce opciones al modelo; este devuelve `alarm_volume=low` en una sola inferencia, lo que permite actuar sobre el dispositivo sin salir a la nube.
- Integracion con la busqueda de One UI: la barra de busqueda de ajustes puede usar el modelo como desambiguador entre los resultados encontrados, aprovechando que la tarea queda limitada a los candidatos ya recuperados.
- Traduccion de ordenes en hinglish para usuarios de India con interfaz en ingles: el modelo obtiene 48 aciertos sobre 50 peticiones en hinglish en la evaluacion del autor, frente a 39 de Qwen3 4B sin ajustar y 9 de Qwen3 1.7B sin ajustar.
- Automatizacion del hogar y ajustes por voz en off-line: util para escenarios sin conectividad, como aviones o zonas sin cobertura, porque el archivo de 1,74 GB se ejecuta localmente.
- Prototipado de asistentes de linea de comandos o de shell para entornos acotados: sirve como ejemplo de como un modelo pequeno puede mapear lenguaje natural a pares clave-valor concretos sin necesidad de servidor.
- Sistemas de accesibilidad para personas con movilidad reducida: sustituye la navegacion manual por menus por una frase en lenguaje natural que se traduce en un unico ajuste de sistema.
- Incorporacion de un modelo pequeno dentro de aplicaciones Android con LiteRT-LM como dependencia, evitando el consumo de red y la exposicion de datos a terceros.

## Benchmarks y rendimiento

El conjunto de pruebas del autor incluye 180 peticiones nuevas que no aparecieron en el entrenamiento y cuyas sumas de verificacion se fijaron antes de evaluar: 50 claras, 50 vagas, 50 en hinglish sobre un ajuste y 30 ajenas a la configuracion.

| | Aciertos de 150 | Claras de 50 | Vagas de 50 | Hinglish de 50 | Cambios incorrectos | Ajenas rechazadas de 30 |
|---|---|---|---|---|---|---|
| Comportamiento necesario, fijado de antemano | 135 | 42 | 42 | 42 | como maximo 7 | 28 |
| **Este modelo** | **141** | 49 | 44 | 48 | **4** | 28 |
| Qwen3 4B sin ajustar, instruccion larga | 115 | 50 | 26 | 39 | 12 | 27 |
| Qwen3 1.7B sin ajustar | 38 | 27 | 2 | 9 | 2 | 27 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las mediciones se realizaron en un ordenador y no se han medido en un telefono.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: el unico archivo publicado ocupa 1,74 GB en INT8; se desconoce el consumo adicional de activaciones y del entorno de ejecucion.
- GPU recomendadas: no disponible. El destino declarado es la ejecucion en dispositivo Android con LiteRT-LM, no un servidor con GPU.
- Cabe en GPU de consumo en principio, dado su tamano inferior a 2 GB en INT8, pero no hay datos publicados de inferencia en GPU.
- Opciones de despliegue: LiteRT-LM 0.19 o superior sobre Android. No disponible para vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos en formatos compatibles con esas herramientas.
- Latencia y throughput: no disponibles. La evaluacion se hizo en ordenador y no se ha medido en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aciertos en la evaluacion del autor (de 150) | Licencia | Disposicion |
|---|---|---|---|---|---|
| Este modelo | 1,7 B (ajustado con LoRA) | No disponible | 141 | Apache 2.0 | LiteRT-LM (Android) |
| Qwen/Qwen3-1.7B sin ajustar | 1,7 B | No disponible en la informacion proporcionada | 38 | Apache 2.0 | Transformers, GGUF y otros |
| Qwen/Qwen3-4B sin ajustar con instruccion larga | 4 B | No disponible en la informacion proporcionada | 115 | Apache 2.0 | Transformers y otros |

La comparacion es directa porque el autor evaluo ambos modelos base en el mismo conjunto de pruebas bajo el mismo protocolo. El ajuste fino a una tarea cerrada compensa la diferencia de tamano frente a Qwen3-4B en las categorias vagas y en hinglish.

## Limitaciones y advertencias

- Puede elegir el ajuste correcto y equivocar la direccion: "alarm volume high" bajo el volumen de la alarma. Los cuatro cambios incorrectos de la evaluacion fueron de este tipo. El autor recomienda mostrar el cambio y pedir confirmacion antes de aplicarlo.
- Puede confundir peticiones ajenas a la configuracion con un ajuste: "turn the lights down to seven" se convirtio en el brillo de la pantalla. Rechazo 28 de 30 peticiones ajenas, justo el umbral fijado.
- Solo conoce los 57 ajustes con los que se entreno; cualquier opcion fuera de ese catalogo quedara fuera de su alcance.
- Es la tercera iteracion de entrenamiento; las dos anteriores no pasaron sus pruebas, por lo que un aprobado por azar es mas probable.
- Un solo evaluador determino las respuestas correctas y la mayoria de las peticiones de prueba en hinglish fueron escritas por una IA, lo que introduce sesgo en la medicion.
- Las puntuaciones se obtuvieron en un ordenador; no hay medicion en telefono.
- No es un modelo conversacional y no ejecuta por si mismo cambios en el dispositivo: solo devuelve el par ajuste-valor, `none` o una pregunta.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el autor declara que el modelo no esta realizado ni respaldado por Samsung, Alibaba ni Google, y recomienda incluir la licencia original del modelo base en la redistribucion.
- Sesgos inherentes al modelo base Qwen3-1.7B y al conjunto sintetico de entrenamiento, no evaluados por el autor.
- Riesgo de alucinacion en peticiones fuera de dominio o en variantes en hindi distintas del hinglish con el que fue ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zayn12123/phone-settings-qwen3-1.7b-litertlm
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
