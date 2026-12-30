# turkishai/antalia-mini

## Resumen

Antalia Mini es un modelo de texto a voz (text-to-speech) en turco, identificado en Hugging Face como `cloud0day3/antalia-mini`. La ficha que aquí se documenta, `turkishai/antalia-mini`, es un espejo (mirror) del repositorio original publicado por Turkish AI: según la model card, los pesos son idénticos a los del modelo base y Turkish AI no ha entrenado el modelo, sino que ha añadido una tarjeta de prueba en turco, una imagen y documentación de verificación. Se distribuye bajo licencia Apache 2.0 y está orientado al idioma turco (`tr`).

La model card del espejo se centra en la lectura de cantidades monetarias en turco (por ejemplo, «10,05 TL» frente a «10,50 TL»), un caso propenso a errores donde la pérdida del cero tras la coma altera el importe. El autor del espejo indica que ha verificado los resúmenes (hashes) de dos ficheros de pesos acústicos y dos ficheros de vocoder, así como el contenido en SafeTensors, pero que no ha generado audio. El repositorio no incluye paquete de ejecución ni audios de ejemplo.

El dato más llamativo es que el tamaño del repositorio figura como 0,0 GB, que no hay descargas ni valoraciones registradas y que la model card no aporta número de parámetros ni arquitectura. Por tanto, la mayor parte de las especificaciones técnicas debe marcarse como no disponible y la evaluación real del modelo queda pendiente de revisar el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la tarjeta menciona dos ficheros de pesos acusticos y dos ficheros de vocoder, sin detallar el tipo de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (confirmado en la tarjeta como contenido verificado) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura más allá de la estructura de ficheros indicada en la tarjeta: dos ficheros de pesos acústicos y dos ficheros de vocoder, con pesos en formato SafeTensors. No se especifica si el modelo emplea un transformer, un modelo acústico autorregresivo o no autorregresivo, ni qué vocoder utiliza. Tampoco hay datos sobre número de parámetros, longitud de secuencia, frecuencia de muestreo ni formato de audio de salida.

Respecto al entrenamiento, la tarjeta no aporta número de horas o tokens de datos, composición del corpus, ni si hubo ajuste con RLHF, DPO o similares. El único dato relevante es que `turkishai/antalia-mini` es una réplica del modelo `cloud0day3/antalia-mini` con pesos sin modificar, según la propia model card; los detalles de entrenamiento deben consultarse en el repositorio original.

## Capacidades

- Síntesis de voz en turco a partir de texto (pipeline `text-to-speech`).
- Lectura de cantidades monetarias, con especial atención a la parte decimal: la tarjeta propone como prueba «Ödenecek tutar 10,05 TL.» y la variante «10,50 TL» para comprobar si se distingue «beş kuruş» de «elli kuruş».
- Generación de audio con salida gestionada por el módulo de vocoder incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica al tipo de modelo.
- Capacidades multilingües: solo turco (`tr`).
- Capacidades especiales (modo de pensamiento, visión, audio de entrada, clonación de voz): no disponible.

## Casos de uso

- Sistemas de lectura de importes en comercio electrónico: el modelo está orientado a convertir cifras como «10,05 TL» o «10,50 TL» en locuciones turcas inteligibles, un caso crítico donde un error de decimales cambia el importe percibido por el cliente.
- Atención telefónica y avisos automáticos: locución de recordatorios de pago, saldos y estados de cuenta en turco, con verificación humana previa de las cifras antes de desplegar en producción.
- Integración en puntos de venta o terminales de facturación: generación de la locución del total a cobrar a partir del texto de la transacción, siempre que se valide primero la precisión en decimales.
- Asistentes de lectura para accesibilidad: síntesis de texto turco para usuarios con discapacidad visual, probando primero la inteligibilidad de números y fechas.
- Evaluación comparativa de TTS turco: el espejo propone usarlo como caso de prueba junto al conjunto de datos `mihuai/turkish-tts-eval`, con el objetivo de medir la inteligibilidad de números y cantidades.
- Prototipado de interfaces de voz: generación de audios de prueba para demos o maquetas en turco, sin uso en producción hasta validar el rendimiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del espejo no incluye métricas objetivas de inteligibilidad, MOS, WER ni latencia; únicamente propone un experimento de escucha con las frases «10,05 TL» y «10,50 TL».

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio figura como 0,0 GB y no se indican parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, aunque por tratarse de un modelo de TTS de pequeño tamaño aparente (repo de 0,0 GB) es plausible que quepa en GPU de consumo; no hay confirmación en la documentación.
- Opciones de despliegue: la tarjeta señala que este espejo no incluye paquete de ejecución y remite a las instrucciones del repositorio original `cloud0day3/antalia-mini`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disposición |
|---|---|---|---|---|---|---|
| turkishai/antalia-mini (espejo) | TTS | no disponible | no disponible | tr | Apache 2.0 | Espejo sin descargas ni valoraciones |
| cloud0day3/antalia-mini (original) | TTS | no disponible | no disponible | tr | Apache 2.0 | Modelo base referenciado |
| Otras alternativas de TTS en turco | TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de alternativas concretas en la información proporcionada que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un espejo no entrenado por Turkish AI: no debe atribuirse a Turkish AI la autoría del modelo ni esperarse mejoras sobre el original.
- El repositorio no incluye paquete de ejecución ni audios de ejemplo; es necesario consultar el repositorio original para instalar y ejecutar el modelo.
- La tarjeta no ha verificado la salida de audio: solo se han comprobado los resúmenes y el contenido en SafeTensors.
- Riesgo específico de errores al leer cantidades monetarias: la tarjeta advierte de que la pérdida del cero tras la coma puede cambiar la percepción del importe, por lo que conviene validarla con audición de un tercero antes de producción.
- Riesgo de alucinación o pronunciación incorrecta en otras cifras, fechas o nombres: no disponible.
- Idioma limitado al turco; no se declara soporte para otros idiomas.
- Licencia Apache 2.0 en este espejo; la tarjeta pide revisar las condiciones de la versión original y las restricciones de uso del conjunto `mihuai/turkish-tts-eval`.
- No hay métricas de sesgo ni evaluación de calidad publicadas.
- Los datos de descargas y valoraciones son nulos (0 descargas, 0 likes), por lo que el uso real del repositorio no está contrastado.

## Enlaces

- Repositorio del espejo: https://huggingface.co/turkishai/antalia-mini
- Modelo base original: https://huggingface.co/cloud0day3/antalia-mini
- README original (commit referenciado): https://huggingface.co/cloud0day3/antalia-mini/blob/83e793c5d487c9f3e9ffc911786090acb536ec9a/README.md
- Licencia (Apache 2.0): https://huggingface.co/turkishai/antalia-mini/blob/main/LICENSE
- Aviso (NOTICE): https://huggingface.co/turkishai/antalia-mini/blob/main/NOTICE
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/antalia-mini.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Índice de tarjetas: https://turkishai-blog.static.hf.space/modeller.html
- Conjunto de evaluación TTS turco: https://huggingface.co/datasets/mihuai/turkish-tts-eval
