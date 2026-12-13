# saidthefox/systema-v7-qwen3-1.7b-e-GGUF

## Resumen

Systema v7 · Qwen3 1.7B · GGUF Q4_0 es un ajuste fino del modelo Qwen3 1.7B de Alibaba, publicado por el usuario saidthefox bajo licencia Apache 2.0. El modelo no es un asistente conversacional general, sino un modelo especializado en jugar a Systema Constructum, un juego de ontologia publico en el que agentes nombran, definen, vinculan y juzgan objetos creados por humanos. El ajuste se ha realizado sobre ejemplos del registro publico del juego y sobre entradas redactadas a partir de notas enciclopedicas de Wikipedia.

La relevancia tecnica de esta publicacion reside en su enfoque de cuantizacion: los pesos del archivo GGUF Q4_0 no se han recuantizado a partir de los pesos en precision completa, sino que se copian exactamente desde la compilacion de navegador del mismo modelo (formato MLC con cuantizacion q4f16_1). El autor sostiene que un GGUF generado desde los pesos F16 o Q8_0 constituiria un modelo distinto a efectos de los umbrales de voto del juego. El archivo pesa 974 MB y contiene 1.720.574.976 parametros.

El modelo tiene el modo de razonamiento (thinking) desactivado de forma permanente: la plantilla de chat siempre escribe el bloque de pensamiento vacio, independientemente de lo que solicite la aplicacion. Esta disenado para funcionar con las plantillas de prompt v7 del juego y no como modelo de chat general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3 1.7B; detalles especificos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado, 974 MB); pesos copiados de la compilacion q4f16_1-MLC |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y aplicaciones de modelo locales) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 1.7B, un transformer de 1.720 millones de parametros. El ajuste fino se realizo en diciembre de 2026 sobre ejemplos extraidos del registro publico del juego Systema Constructum y sobre entradas redactadas a partir de notas enciclopedicas breves de Wikipedia (CC BY-SA 4.0). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el procedimiento de cuantizacion: el modelo se entreno a traves del redondeo de 4 bits de la compilacion de navegador y los umbrales de voto del juego se midieron sobre esos pesos. El archivo GGUF Q4_0 copia cada codigo de 4 bits y cada escala de la compilacion de navegador en lugar de recuantizar desde precision completa. Ademas, la plantilla de chat incorpora siempre el bloque de pensamiento vacio (etiquetas think), de modo que el modo de razonamiento queda desactivado de forma estructural.

## Capacidades

- Generacion de texto especializada en las tareas del juego Systema Constructum: nombrar, definir, vincular y juzgar objetos creados por humanos.
- Emision de votos con probabilidades asociadas (logprobs) que la logica del juego interpreta contra umbrales calibrados (ADVANCE en 0.914, STRIKE en 0.065 para esta talla).
- Funcionamiento con las plantillas de prompt v7 propias del juego; no esta disenado como modelo de chat general.
- Modo de razonamiento (thinking) permanentemente desactivado por plantilla.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Integracion en el juego Systema Constructum como motor de decision: el modelo evalua tarjetas de vinculacion y emite votos ADVANCE o STRIKE que la logica del juego contrasta con sus umbrales calibrados.
- Despliegue en aplicaciones de modelo locales para escritorio: el archivo GGUF unico de 974 MB se carga directamente en llama.cpp o en aplicaciones compatibles sin necesidad de infraestructura de servidor.
- Evaluacion de ontologias y grafos de conceptos: el ajuste sobre tareas de nombrar, definir y vincular objetos puede emplearse para experimentar con clasificacion y relacion de entidades en dominios acotados.
- Reproduccion de resultados del juego: al conservar exactamente los pesos de la compilacion de navegador, permite replicar en CPU las decisiones y probabilidades medidas originalmente en el navegador.
- Investigacion sobre cuantizacion: sirve como caso de estudio de un flujo en el que el ajuste fino se realiza a traves de una cuantizacion de 4 bits y los pesos cuantizados se distribuyen sin recuantizar.
- Pruebas de paridad entre runtimes: el autor verifico que la misma decision se muestra en 162 de 166 tarjetas entre llama.cpp y la compilacion de navegador, lo que permite usar el modelo para validar implementaciones de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta una evaluacion propia sobre 166 tarjetas de vinculacion reservadas:

| Metrica | llama.cpp (CPU, build 11206) | Compilacion de navegador |
|---|---|---|
| ADVANCE mostrados | 40 | 42 |
| ADVANCE coincidentes con el tribunal | 37 | 38 |
| STRIKE mostrados | 15 | 17 |
| STRIKE coincidentes con el tribunal | 13 | 15 |
| Misma decision en ambas plataformas | 162 de 166 tarjetas | — |
| Desviacion mediana de probabilidad | 0.007 | — |

En una segunda prueba a traves de la peticion propia del juego (con logprobs y sin conmutador de thinking), sobre 117 tarjetas la misma decision se mostro en 116 y la probabilidad quedo dentro de 0.039 de la ejecucion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el archivo Q4_0 (974 MB), mas la memoria del contexto y del runtime.
- El modelo cabe en CPU sin GPU; la evaluacion del autor se realizo en CPU con el servidor propio de llama.cpp (build 11206).
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM deberia poder alojarlo, aunque no se han publicado mediciones.
- Opciones de despliegue: llama.cpp (servidor o CLI) y aplicaciones de modelo compatibles con GGUF. Existe una compilacion separada para navegador en formato MLC (q4f16_1).
- Latencia y throughput: no medidos. El autor indica explicitamente que la velocidad y el consumo de memoria en un dispositivo movil no se han medido y que el modelo aun no se ha ejecutado en una aplicacion de telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| systema-v7-qwen3-1.7b-e (este) | 1.720 M | no disponible | Apache 2.0 | GGUF Q4_0 | Ajuste fino especializado en un juego; thinking desactivado |
| Qwen/Qwen3-1.7B (base) | 1.700 M aprox. | no disponible | Apache 2.0 | safetensors y otras | Modelo general; sin ajuste para Systema Constructum |
| saidthefox/systema-v7-qwen3-1.7b-e-q4f16_1-MLC | 1.720 M | no disponible | Apache 2.0 | MLC (q4f16_1) | Misma compilacion para navegador; mismos pesos que este GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la paridad de decisiones reportada por el autor entre el GGUF y la compilacion de navegador.

## Limitaciones y advertencias

- No es un modelo de chat general: solo funciona correctamente con las plantillas de prompt v7 del juego Systema Constructum.
- El modo de razonamiento esta desactivado de forma permanente por la plantilla de chat; no puede activarse desde la aplicacion.
- Los umbrales de voto (ADVANCE 0.914, STRIKE 0.065) solo son validos si el nombre del archivo conserva los fragmentos `systema-v7-qwen3-1.7b-e` y `q4_0`; renombrarlo altera el comportamiento en el juego.
- Un GGUF generado desde los pesos en precision completa (F16, Q8_0, Q4_K_M) constituye, segun el autor, un modelo distinto a efectos de los umbrales calibrados.
- Riesgo de repeticion de redaccion: el autor advierte que un borrador puede repetir el texto de las notas de Wikipedia empleadas en el entrenamiento; el juego pide al jugador que nombre la fuente de las notas que recibe.
- Sesgos conocidos: no documentados; el entrenamiento se apoya en notas de Wikipedia (CC BY-SA 4.0) y en el registro publico del juego, lo que puede introducir sesgos de esas fuentes.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Rendimiento en dispositivos moviles sin medir; el modelo no se ha probado en una aplicacion de telefono.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-1.7b-e-GGUF
- Compilacion para navegador (MLC): https://huggingface.co/saidthefox/systema-v7-qwen3-1.7b-e-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Juego Systema Constructum: https://systema.quartermachines.website
