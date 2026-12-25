# remsby/remsby-cue-edge

## Resumen

Remsby Cue Edge es un clasificador de texto multilingue pequeno (188M parametros) desarrollado por remsby, la empresa detras de la aplicacion de recordatorios Remsby. Su proposito es muy concreto: dado un recordatorio del tipo "avisame cuando me paguen" y una notificacion entrante del movil, el modelo determina si esa notificacion indica que la condicion esperada se ha cumplido. La inferencia se ejecuta en el propio telefono mediante ONNX Runtime, sin enviar notificaciones a servidores externos.

El modelo parte de Horizon-Labs/multilingual-zeroshot-base (308M parametros, Apache-2.0), a su vez construido sobre jhu-clsp/mmBERT-base (MIT), un encoder tipo BERT multilingue. Sobre esa base se han realizado tres modificaciones principales: ajuste fino supervisado con pares de recordatorio y notificacion sinteticos, reduccion del vocabulario de 256.000 a 100.400 word pieces (con lo que el numero de parametros baja de 308M a 188M) y cuantizacion de los pesos a 4 bits en bloques de 32. El resultado se exporta a ONNX con una entrada de longitud variable de hasta 160 word pieces y una unica salida, `p_yes`.

Es relevante ahora porque demuestra un patron de despliegue en el borde (edge) con un caso de uso de alto valor practico: la deteccion de eventos en notificaciones del sistema con volumen alto de datos sensibles (banca, mensajeria), donde la privacidad exige que el procesamiento ocurra en el dispositivo. Ademas, publica pesos con licencia Apache-2.0 y el procedimiento completo de reduccion de vocabulario (`vocab_keep.json`), lo que lo hace inspeccionable y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT multilingue (mmBERT-base), derivado de Horizon-Labs/multilingual-zeroshot-base |
| Parametros totales | 188M (tras reduccion de vocabulario; base original: 308M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada variable de hasta 160 word pieces |
| Tipos de cuantizacion | Pesos almacenados a 4 bits en bloques de 32 (simetrico, `MatMulNBitsQuantizer` de ONNX Runtime); calculo en precision completa |
| Idiomas soportados | Ingles (en), ucraniano (uk), aleman (de), espanol (es) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, heredado de jhu-clsp/mmBERT-base via Horizon-Labs/multilingual-zeroshot-base. La tarea original de la base era la clasificacion zero-shot: dada una frase de texto y una afirmacion, decidir si la primera respalda la segunda. Remsby Cue Edge conserva esa interfaz de salida binaria (si/no) pero la reorienta a un dominio especifico: pares formados por la condicion de un recordatorio y una notificacion de aplicacion. Se entrenaron todas las capas sobre esos pares, dejando intactos los embeddings de word pieces.

La innovacion principal es la reduccion de vocabulario. El vocabulario original de 256.000 word pieces se recorto a 100.400: se contaron las piezas presentes en las notificaciones de entrenamiento y en 150.000 pares de frases por idioma del corpus OPUS-100, se conservaron las mas frecuentes hasta cubrir al menos el 99,1% del texto de cada idioma y el 98,8% de las notificaciones, y se anadieron las 256 piezas de byte y las especiales. Las palabras que requieren una pieza eliminada se descomponen en bytes, de modo que nada queda ilegible pero el modelado de esas palabras empeora. El fichero `vocab_keep.json` permite mapear las salidas del tokenizador original a la nueva tabla. El autor reporta que solo cambio el 0,5% de las respuestas respecto al modelo sin reducir.

Los datos de entrenamiento son exclusivamente sinteticos, generados por Gemma 4 26B (Apache-2.0). Para cada condicion de recordatorio se generaron ocho notificaciones verosimiles de apps reales (bancos, mensajeria, chats, tiendas, domotica), incluyendo tanto eventos cumplidos como "casi aciertos": eventos futuros, en progreso, fallidos, direccion opuesta, otra persona u objeto, anuncios, etapas anteriores o preguntas. Rondas posteriores usaron algunas notificaciones reales anonimizadas como referencia de estilo. Un segundo pase de Gemma, sin ver la etiqueta original, comprobo cada ejemplo; los desacuerdos se descartaron y el resto se entreno con la media de ambos juicios. Se eliminaron duplicados, notificaciones en idiomas no soportados y ejemplos demasiado cercanos al conjunto de prueba. No se usaron notificaciones reales de usuarios.

Finalmente, los pesos se almacenaron a 4 bits en bloques de 32 (cuantizacion simetrica) y se exportaron a ONNX con una unica salida `p_yes`. El autor estima que la cuantizacion cambio aproximadamente el 3% de las respuestas respecto al modelo en precision completa.

## Capacidades

- Clasificacion binaria de texto: devuelve la probabilidad `p_yes` de que una notificacion satisfaga la condicion expresada en un recordatorio.
- Distincion de matices semantico-pragmaticos: diferencia eventos cumplidos de eventos futuros, en curso, fallidos, de direccion opuesta (ingreso frente a gasto), sobre otra persona u objeto, anuncios y etapas intermedias.
- Multilingue en ingles, ucraniano, aleman, espanol y ruso, en un unico modelo.
- Inferencia en dispositivo con ONNX Runtime, sin dependencia de red.
- Entradas de longitud variable hasta 160 word pieces.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Automatizacion de recordatorios bancarios: el modelo detecta notificaciones de ingreso ("Revolut: +2.350 EUR de ACME Ltd") que cumplen una condicion como "cuando me paguen", descartando gastos, transferencias salientes y avisos promocionales de la misma aplicacion.
- Seguimiento de envios: clasifica notificaciones de mensajeria distinguiendo etapas (en camino, en reparto, entregado) para cerrar automaticamente recordatorios de "cuando llegue mi paquete".
- Aplicaciones de recordatorios en el borde: Remsby lo integra en el telefono con ONNX Runtime, de modo que las notificaciones, potencialmente sensibles, nunca salen del dispositivo.
- Clasificacion de notificaciones de chat y mensajeria: detecta mensajes de una persona concreta para cumplir recordatorios tipo "cuando me responda X", filtrando mensajes de otras personas y notificaciones grupales.
- Filtrado de notificaciones de tiendas y domotica: distingue avisos de entrega, estado de dispositivos o confirmaciones de pedido de anuncios y promociones que reutilizan las mismas palabras.
- Entrenamiento de pipelines de eventos sobre notificaciones: al exponer una probabilidad continua `p_yes`, permite fijar umbrales ajustables por aplicacion y combinar con reglas previas o posteriores.
- Evaluacion de incertidumbre en automatizaciones: la salida probabilistica permite mantener un tramo de confianza intermedia que pida confirmacion al usuario en lugar de actuar de forma automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta efectos internos de sus modificaciones: la reduccion de vocabulario cambio el 0,5% de las respuestas y la cuantizacion a 4 bits aproximadamente el 3%, en ambos casos respecto al modelo de referencia de la misma linea de ajuste.

## Requisitos de hardware

- Con 188M parametros almacenados a 4 bits en bloques de 32, el peso ronda los 0,1-0,2 GB, coherente con el tamano del repositorio (0,4 GB). Cabe ampliamente en cualquier GPU de consumo y en memoria unificada de movil.
- Orientado explicitamente a inferencia en telefono mediante ONNX Runtime; en GPU de escritorio, una RTX 4090 o incluso GPUs de gama de entrada ejecutarian la inferencia con latencias de pocos milisegundos por par, aunque no se publican cifras de latencia ni throughput.
- Despliegue: ONNX Runtime (objetivo declarado). No se mencionan artefactos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder clasificador pequeno.
- La longitud de entrada esta acotada a 160 word pieces, lo que limita el coste computacional por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia |
|---|---|---|---|---|---|
| Remsby Cue Edge | 188M (4 bits) | 160 word pieces | Clasificacion binaria de notificaciones | en, uk, de, es, ru | Apache-2.0 |
| Horizon-Labs/multilingual-zeroshot-base | 308M | No disponible | Clasificacion zero-shot generica | No disponible | Apache-2.0 |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder multilingue de proposito general | No disponible | MIT |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio estrecho: el modelo solo responde a la pregunta de si una notificacion cumple una condicion; no es un generador ni un clasificador de proposito general.
- Alucinacion: al ser un clasificador binario, el riesgo se manifiesta como falsos positivos (aceptar un "casi acierto" como evento cumplido) y falsos negativos, no como texto inventado. El entrenamiento incluye ejemplos adversos para mitigarlo, pero no hay metricas publicadas de precision ni recall.
- Datos sinteticos: el entrenamiento se baso integramente en notificaciones generadas por Gemma 4 26B, lo que puede dejar fuera formatos, idiomas o jergas reales no representados.
- Reduccion de vocabulario: las palabras que requieren piezas eliminadas se codifican por bytes y son mas dificiles de procesar, lo que puede degradar el rendimiento en terminos poco frecuentes o nombres propios.
- Cuantizacion a 4 bits: cambia aproximadamente el 3% de las respuestas, por lo que en aplicaciones criticas conviene calibrar umbrales sobre datos propios.
- Cobertura linguistica: solo cinco idiomas; el resto no estan soportados.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no se detectan restricciones adicionales de uso.
- Repositorio con 0 descargas y 2 likes en el momento de la ficha: soporte comunitario y mantenimiento aun por validar.

## Enlaces

- Hugging Face: https://huggingface.co/remsby/remsby-cue-edge
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base
- Modelo base de la base: https://huggingface.co/jhu-clsp/mmBERT-base
- Aplicacion Remsby: https://remsby.com
