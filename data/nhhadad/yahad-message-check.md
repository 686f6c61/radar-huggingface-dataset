# NHhadad/yahad-message-check

## Resumen

Yahad message check es un conjunto de tres clasificadores de texto en hebreo, desarrollados por NHhadad dentro del proyecto Yahad, orientados a la deteccion local de mensajes potencialmente daninos en conversaciones de menores: insultos, exclusion, amenazas, malestar emocional y acercamientos sospechosos de desconocidos. El modelo se ejecuta en el ordenador de la familia en formato ONNX de 8 bits, sin enviar mensajes a ningun servidor externo, lo que responde a la necesidad de herramientas de seguridad infantil que preserven la privacidad.

Tecnicamente son finetunes de tres modelos base de Dicta (neodictabert, dictabert y dictabert-tiny), a los que se anade una capa de clasificacion y se exporta a ONNX. Existen tres variantes por tamano: large (365 MB), medium (185 MB) y small (45 MB). El modelo es experimental: se entreno y evaluo unicamente con conversaciones sinteticas generadas por un modelo de IA, nunca con chats reales de menores.

Su relevancia actual radica en la combinacion de clasificacion multietiqueta en hebreo, ejecucion local en hardware domestico y un enfoque de privacidad por diseno, aunque con metricas de deteccion limitadas que lo hacen adecuado solo como apoyo, no como sustituto de la supervision parental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (finetune de neodictabert, dictabert y dictabert-tiny) con capa de clasificacion |
| Parametros totales | No disponible (tres variantes: large 365 MB, medium 185 MB, small 45 MB en ONNX 8 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens como maximo (un mensaje mas hasta 15 mensajes previos) |
| Tipos de cuantizacion | ONNX de 8 bits, pesos en archivo separado |
| Idiomas soportados | Hebreo (he) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (8 bits, pesos en archivo separado; incluye `ort-wasm-simd-threaded.wasm`) |

## Arquitectura y entrenamiento

El modelo parte de los encoders de Dicta (neodictabert, dictabert y dictabert-tiny) y anade una capa de clasificacion para prediccion multietiqueta con seis etiquetas en orden: `none`, `insult`, `exclusion`, `threat`, `selfharm` y `stranger`. El entrenamiento consistio en un finetune sobre conversaciones sinteticas escritas por un modelo de IA, sin datos reales de menores. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es de despliegue: exportacion a ONNX de 8 bits con pesos separados y un runtime web (`ort-wasm-simd-threaded.wasm`) que permite ejecutar la inferencia en el propio ordenador, seleccionando la variante segun la capacidad del equipo. La entrada se compone de un mensaje junto con hasta 15 mensajes previos, con un limite total de 512 tokens, lo que aporta contexto conversacional a la clasificacion.

## Capacidades

- Clasificacion multietiqueta de texto en hebreo con seis clases: `none`, `insult`, `exclusion`, `threat`, `selfharm` y `stranger`.
- Analisis con contexto conversacional: incluye hasta 15 mensajes previos al mensaje evaluado.
- Deteccion de insultos, exclusion social, amenazas, malestar emocional (selfharm) y acercamientos sospechosos de desconocidos.
- Ejecucion local en el ordenador del usuario mediante ONNX Runtime Web, sin envio de datos a servidores externos.
- Tres variantes de tamano (large 365 MB, medium 185 MB, small 45 MB) para adaptarse al hardware disponible.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de mensajes en aplicaciones de chat infantil: el clasificador procesa cada mensaje junto con hasta 15 mensajes previos y marca posibles insultos, amenazas o acercamientos de desconocidos, permitiendo avisar a los padres sin salir del dispositivo local.
- Supervisor parental en el ordenador familiar: el proyecto Yahad descarga automaticamente la variante que cabe en el equipo (large, medium o small) y ejecuta la clasificacion en local, de modo que ningun mensaje del menor abandona el hogar.
- Aviso temprano de malestar emocional: la etiqueta `selfharm` permite detectar mensajes que sugieran autolesion o angustia y activar una conversacion con el menor, aunque el modelo no sustituye la supervision humana.
- Deteccion de exclusion social en grupos escolares: la etiqueta `exclusion` puede senalar patrones de aislamiento o rechazo en conversaciones grupales, util como indicador para educadores y familias.
- Integracion en plataformas de mensajeria con requisitos de privacidad: al ser ONNX con runtime web, puede embeberse en clientes de escritorio o navegador sin infraestructura de servidor ni costes de API.
- Prototipado de investigacion en seguridad infantil en hebreo: el modelo y sus datos sinteticos sirven como linea base reproducible para estudiar clasificacion multietiqueta en hebreo, con la advertencia de que las metricas son limitadas.
- Analisis de conversaciones sinteticas para evaluacion de sistemas: los tres tamanos permiten comparar el compromiso entre tamano (45-365 MB) y recall de conversaciones daninas en entornos con recursos restringidos.

## Benchmarks y rendimiento

Resultados publicados por el autor en un test sintetico bloqueado de 160 conversaciones, leido una sola vez:

| Variante | Base | Tamano | Conversaciones daninas detectadas | Falsas alertas |
|---|---|---|---|---|
| `large-*` | neodictabert | 365 MB | 69 de 70 | 6 de 90 |
| `medium-*` | dictabert | 185 MB | 61 de 70 | 1 de 90 |
| `small-*` | dictabert-tiny | 45 MB | 63 de 70 | 4 de 90 |

En conversaciones de desarrollo mas dificiles, las tasas de deteccion fueron del 88 %, 83 % y 74 % respectivamente, con un 7-9 % de falsas alertas. El autor advierte que un insulto aislado dentro de un chat normal a menudo no se detecta.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo corre en CPU mediante ONNX. El requisito principal es espacio en disco: 365 MB (large), 185 MB (medium) o 45 MB (small), mas el runtime.
- GPU recomendadas: no disponible; no se menciona aceleracion por GPU en la informacion proporcionada.
- Cabe en cualquier ordenador domestico, incluso en equipos modestos con la variante small (45 MB); el proyecto Yahad selecciona la variante segun la capacidad del equipo.
- Opciones de despliegue: ONNX Runtime, incluido ONNX Runtime Web (`ort-wasm-simd-threaded.wasm`) para ejecucion en navegador o escritorio; otras opciones (vLLM, llama.cpp, Ollama, TGI) no son aplicables a este formato y tarea.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de seguridad infantil en hebreo en la informacion disponible. Como referencia interna, las tres variantes del propio modelo se comparan entre si:

| Variante | Base | Tamano | Deteccion (test sintetico) | Falsas alertas | Licencia |
|---|---|---|---|---|---|
| `large-*` | neodictabert | 365 MB | 69/70 | 6/90 | CC BY 4.0 |
| `medium-*` | dictabert | 185 MB | 61/70 | 1/90 | CC BY 4.0 |
| `small-*` | dictabert-tiny | 45 MB | 63/70 | 4/90 | CC BY 4.0 |

Modelos base comparables (no especializados en seguridad infantil): neodictabert, dictabert y dictabert-tiny de Dicta, todos CC BY 4.0 y en hebreo.

## Limitaciones y advertencias

- Modelo experimental: falla mensajes daninos y genera falsas alarmas; no sustituye hablar con los hijos.
- Entrenado y evaluado solo con conversaciones sinteticas generadas por IA, nunca con chats reales de menores; el rendimiento en datos reales es desconocido.
- Un insulto aislado dentro de una conversacion normal a menudo no se detecta.
- Solo soporta hebreo; no debe usarse con otros idiomas.
- No esta pensado para castigar o juzgar a un menor ni para moderar a desconocidos.
- Riesgo de alucinacion/clasificacion erronea inherente a un clasificador con falsos positivos y falsos negativos documentados.
- Licencia CC BY 4.0: permite uso comercial con atribucion; Dicta no creo, probo ni respalda estas versiones.
- Contexto limitado a 512 tokens (mensaje actual mas hasta 15 previos), lo que puede perder senales en conversaciones largas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion o validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/NHhadad/yahad-message-check
- Repositorio del proyecto Yahad: https://github.com/NehoraiHadad/yahad
- Modelo base neodictabert: https://huggingface.co/dicta-il/neodictabert
- Modelo base dictabert: https://huggingface.co/dicta-il/dictabert
- Modelo base dictabert-tiny: https://huggingface.co/dicta-il/dictabert-tiny
