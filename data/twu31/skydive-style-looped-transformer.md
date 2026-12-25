# Twu31/Skydive-Style-Looped-Transformer

## Resumen

Skydive-Style-Looped-Transformer, tambien conocido como TinyLoop, es un modelo de vision para localizacion de elementos de interfaz (GUI grounding) y propuesta de acciones en agentes de escritorio. Lo desarrolla Twu31 dentro del proyecto SkyWiggle, un agente de escritorio para Windows y macOS, y se publica en Hugging Face bajo licencia Apache 2.0.

El modelo combina un controlador de 114.414 parametros que elige entre 30 intenciones con cinco pequenas redes de vision que aportan evidencia de pantalla y coordenadas. El nucleo es un bloque Transformer de 4.872 parametros que se aplica dos veces con los mismos pesos (looped transformer) sobre 45 tokens. El checkpoint completo, `model.safetensors`, ocupa 1.023.332 bytes y contiene los seis componentes, con un total de 252.065 parametros segun los metadatos del Hub.

Su relevancia actual radica en el escenario de computer-use en CPU: sin GPU ni key de API, propone objetivos en un mediano de 66 microsegundos en Intel Core i5 y 83 microsegundos en Apple M5 cuando la pantalla no cambia, y 7,11 ms y 5,22 ms respectivamente cuando la imagen cambia. Se entrena por destilacion de conocimiento offline a partir de un profesor Qwen4-35B-A3B cuantizado a INT4, pero la inferencia no requiere cargar los pesos del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos (looped transformer, dos pasadas) mas cinco redes de vision para evidencia de pantalla y coordenadas |
| Parametros totales | 252.065 (checkpoint completo); controlador de 114.414; bloque Transformer de 4.872 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia fija de 45 tokens por pasada) |
| Tipos de cuantizacion | no disponible (inferencia en FP32 sobre CPU) |
| Idiomas soportados | no disponible en la ficha del Hub; la model card demuestra instrucciones en ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.023.332 bytes) |

## Arquitectura y entrenamiento

La politica visual recibe un objetivo en lenguaje natural y, en cada paso posterior, solo los pixeles nuevos de la pantalla. La decision se descompone en un controlador que selecciona entre 30 intenciones y cinco redes de vision que aportan evidencia de pagina y coordenadas. El controlador aplica un unico bloque Transformer de 4.872 parametros dos veces con los mismos pesos: la primera pasada actualiza los 45 tokens y la segunda permite que el token de contexto atienda a los tokens actualizados para elegir la siguiente intencion. Esta profundidad fija de dos pasadas es independiente del numero de pasos de la sesion, que puede ser largo sin cambiar la red.

El entrenamiento se basa en destilacion offline: se cuantizo el profesor Qwen4-35B-A3B a INT4 con tamano de grupo 32 (repositorio `Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency`) y se uso para entrenar TinyLoop. El bloque Transformer compartido se transfirio al controlador visual. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Vision para interfaz: localizacion de controles y elementos de pantalla a partir de pixeles.
- Propuesta de acciones discretas: puntos de clic, desplazamientos, tecla Escape, parada y finalizacion.
- Politica multi-paso: una instruccion inicial puede guiar hasta diez decisiones consecutivas en el simulador.
- Desplazamiento y cambio de panel: busca un valor en un panel, lee el dato y lo aplica en otro.
- Navegacion de menus y cierre de dialogos con variaciones de fuente y posicion de ventana.
- Computer-use en CPU sin GPU, sin key de API y sin runtime de 35B.
- Etiquetas think: la model card no menciona ninguna etiqueta de razonamiento.
- Soporte de tool calling, audio y generacion de texto libre: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio en CPU: SkyWiggle usa el modelo para proponer puntos, scrolls y Escape en Windows y macOS sin GPU; los propios autores miden 66 microsegundos por propuesta cuando la pantalla no cambia.
- Agentes de computer-use con preprocesado ligero: las cinco redes de vision suministran evidencia de pantalla de forma separada, lo que permite reutilizar el checkpoint en pipelines de vision existentes.
- Reconocimiento de datos en paneles con scroll: un flujo del tipo "encuentra el numero amarillo a la derecha y pulsa la tecla correspondiente" se resuelve en 54 de 54 sesiones del simulador con hasta ocho desplazamientos.
- Guiado paso a paso de dialogos de escritorio: tareas como abrir About desde el menu Help y cerrarlo se completan en 18 de 18 variaciones con cambios de fuente (11 a 16 px) y posicion de ventana.
- Ejecucion de acciones en tiempo real en portatiles: las latencias de 5,22 a 7,11 ms con pantalla cambiante, y de decenas de microsegundos con pantalla estable, encajan en bucles de control a 100 ms.
- Demos y pruebas de investigacion en NumPy: el controlador se puede inspeccionar directamente en NumPy para estudiar transformers con pesos compartidos sin servidores ni APIs.
- Pruebas de integracion en entornos automatizados: los simuladores `workflow.py` y `menus.py` permiten validar la politica con controles sinteticos antes de llevarla al escritorio.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Encontrar numero amarillo a la derecha y pulsar tecla a la izquierda | 54/54 sesiones completas |
| Abrir About desde menu Help y cerrar | 18/18 sesiones completas |
| Abrir selector de archivo desde menu File y cancelar | 15/18 sesiones completas |
| Latencia mediana, misma pantalla, Intel Core i5 | 66 microsegundos |
| Latencia mediana, misma pantalla, Apple M5 | 83 microsegundos |
| Latencia mediana, imagen cambiada, Intel Core i5 | 7,11 ms |
| Latencia mediana, imagen cambiada, Apple M5 | 5,22 ms |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; las cifras anteriores corresponden a simuladores sinteticos y medidas de escritorio publicadas por los autores.

## Requisitos de hardware

- VRAM estimada: 0 GB; el checkpoint completo es de 1.023.332 bytes y se ejecuta en FP32 sobre CPU.
- GPU recomendadas: ninguna requerida. Las medidas publicadas se hicieron en Intel Core i5 y Apple M5.
- GPU de consumo: el modelo no necesita GPU; funciona tambien en equipos de gama baja.
- Opciones de despliegue: aplicaciones de escritorio SkyWiggle para Windows y macOS (GitHub Releases) y ejecucion directa del checkpoint en Python; el controlador se puede inspeccionar en NumPy.
- Latencia y throughput: 66 microsegundos por propuesta mediana en i5 y 83 microsegundos en M5 con pantalla estable; 7,11 ms y 5,22 ms respectivamente con imagen cambiada. El repositorio incluye una reproduccion de pedidos espaciados unos 200 ms y un benchmark Python independiente sobre seis imagenes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el profesor Qwen4-35B-A3B cuantizado a INT4 se uso solo como fuente de destilacion, no como alternativa en inferencia; la model card no compara TinyLoop con otros modelos de GUI grounding.

## Limitaciones y advertencias

- Las cifras de exactitud provienen de simuladores sinteticos con controles generados; las capturas reales de escritorio pueden degradar el rendimiento.
- En la tarea de cancelar el selector de archivo fallan 3 de 18 sesiones, con el segundo punto posando sobre View; el modelo puede errar la eleccion de control.
- La ventana de contexto del controlador es fija en 45 tokens; las sesiones largas dependen de la recomputacion por frame, no de contexto extendido.
- Los idiomas soportados no estan declarados en el Hub; las demos cubren solo ingles y chino, por lo que el comportamiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales (aviso de copyright y licencia, indicacion de cambios); no se declaran restricciones adicionales.
- El modelo solo propone intenciones y coordenadas; la ejecucion real y los permisos del escritorio los gestiona SkyWiggle, que incluye mecanismos de toma manual.
- No se documentan sesgos, datos de entrenamiento ni evaluacion de alucinacion fuera de los simuladores; conviene validar en el entorno objetivo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Skydive-Style-Looped-Transformer
- Repositorio SkyWiggle: https://github.com/twu3202/SkyWiggle
- Resultados de escritorio: https://github.com/twu3202/SkyWiggle/blob/v0.3.3/docs/desktop/results.md
- Aplicaciones Windows y macOS: https://github.com/twu3202/SkyWiggle/releases/latest
- Profesor INT4: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/199fc3d80034e295a5ea8746db6d7e1e70c42e03
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Pesos: https://huggingface.co/Twu31/Skydive-Style-Looped-Transformer/blob/main/model.safetensors
