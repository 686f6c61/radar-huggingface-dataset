# wellwineo/toodles-compact-32

## Resumen

Toodles Compact 32 es un modelo especializado en function calling y tool use desarrollado por wellwineo, diseÃ±ado para recibir comandos cortos en inglÃ©s o ruso junto con una lista de herramientas y proponer una llamada estructurada, seÃ±alar argumentos faltantes con el estado `incomplete` o devolver `no_call`. No ejecuta herramientas: solo genera la propuesta de llamada.

El modelo destaca por su tamaÃ±o extremadamente reducido: los 14 ficheros de pesos suman 1.932.027 bytes, lo que lo sitÃºa en la categorÃ­a de modelos compactos aptos para ejecuciÃ³n local en navegador y en Apple Silicon mediante MLX. Su interÃ©s radica en que permite aÃ±adir descripciones de herramientas en tiempo de ejecuciÃ³n sin reentrenamiento, con soporte para hasta 24 palabras de entrada y entre 1 y 32 herramientas, cada una con cero a tres campos requeridos de tipo `integer`, `boolean` o `string`.

El modelo se publica como release "strict" con pesos separados para inglÃ©s y ruso, y forma parte de un proyecto de investigaciÃ³n con demo en navegador que combina el modelo con un backend NumPy y reconocimiento de voz Vosk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HÃ­brida: router con caracterÃ­sticas lÃ©xicas, clasificadores aprendidos y reglas por idioma, mÃ¡s un Transformer con pesos compartidos entre pasadas para extraer valores de argumentos |
| Parametros totales | no disponible (los 14 ficheros de pesos suman 1.932.027 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 palabras de entrada maximo |
| Tipos de cuantizacion | Matrices del decoder almacenadas en cÃ³digo de 5 bits y expandidas a FP32 en carga |
| Idiomas soportados | InglÃ©s (en) y ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | MLX, con runtime Python y NumPy incluido en `compact32.zip` |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Un router que puntÃºa cada comando y esquema frente a una opciÃ³n de rechazo aprendida, comparando descripciones en competencia mediante caracterÃ­sticas lÃ©xicas, clasificadores aprendidos y reglas especÃ­ficas por idioma. Y un Transformer con pesos compartidos entre pasadas que localiza los valores de los argumentos en la transcripciÃ³n. Las matrices del decoder se almacenan con cÃ³digos de 5 bits y se expanden a FP32 durante la carga. El clasificador final de acciones otorga peso extra a los negativos difÃ­ciles.

El entrenamiento utilizÃ³ comandos sintÃ©ticos y ejemplos normalizados de MASSIVE 1.1 (FitzGerald et al., 2022), mapeados a esquemas de herramientas especÃ­ficos del proyecto; MASSIVE incluye texto localizado de SLURP (Bastianelli et al., 2020). Las caracterÃ­sticas estÃ¡ticas de palabra se basan en multilingual MiniLM, el vocabulario MiniLM en inglÃ©s y multilingual E5-small, aunque la inferencia no requiere descargar esos modelos. No se menciona uso de RLHF ni DPO.

## Capacidades

- GeneraciÃ³n de llamadas estructuradas a funciones a partir de comandos cortos en inglÃ©s y ruso.
- AÃ±adir descripciones de herramientas en tiempo de ejecuciÃ³n sin reentrenamiento, con hasta 32 herramientas por peticiÃ³n.
- DetecciÃ³n de argumentos faltantes mediante el estado `incomplete`.
- Rechazo explÃ­cito con `no_call` cuando el comando no corresponde a ninguna herramienta disponible.
- ExtracciÃ³n de valores de argumentos de tipo `integer`, `boolean` y `string` (esta Ãºltima orientada a palabras individuales).
- IntegraciÃ³n con reconocimiento de voz externo: admite transcripciones completas que se actualizan y corrigen, sustituyendo cada predicciÃ³n por la anterior.
- EjecuciÃ³n local en Apple Silicon vÃ­a MLX y en navegador con backend NumPy.

## Casos de uso

- Control por voz de dispositivos del hogar: el modelo recibe la transcripciÃ³n de un asistente y propone llamadas como ajustar brillo o volumen, con la ventaja de reemplazar el borrador conforme llegan correcciones de la transcripciÃ³n.
- Asistentes en navegador sin backend: la demo oficial ejecuta Compact 32 localmente con NumPy y Vosk, demostrando que el modelo cabe en un entorno cliente sin servidor.
- Enrutamiento de comandos en aplicaciones mÃ³viles o de escritorio: con 1,9 MB de pesos, puede embeberse en aplicaciones ligeras para mapear comandos cortos a acciones de la interfaz.
- InvestigaciÃ³n en function calling de bajo coste: su licencia de investigaciÃ³n y su pequeÃ±o tamaÃ±o facilitan experimentos rÃ¡pidos con nuevos catÃ¡logos de herramientas (hasta 64 herramientas nuevas por fila de evaluaciÃ³n).
- DetecciÃ³n de comandos incompletos en formularios conversacionales: el estado `incomplete` permite pedir al usuario los argumentos que faltan antes de ejecutar una acciÃ³n.
- Filtrado previo de peticiones en pipelines de agentes: el modelo puede actuar como primera etapa que decide `no_call` frente a gran nÃºmero de peticiones irrelevantes, con una tasa de falsas llamadas del 6,03% en inglÃ©s y 6,25% en ruso.
- NormalizaciÃ³n de temporizadores en inglÃ©s: la demo en navegador normaliza peticiones de temporizador basadas en minutos para enrutarlas cuando la herramienta espera segundos.

## Benchmarks y rendimiento

Cada fila cubre cuatro catÃ¡logos sintÃ©ticos con 64 herramientas nuevas y diez herramientas por peticiÃ³n. Una llamada exacta exige funciÃ³n, valores y tipos correctos; una falsa llamada es una propuesta vÃ¡lida segÃºn el esquema sobre una peticiÃ³n que deberÃ­a rechazarse.

| Sistema | Llamadas exactas (â†‘) | Falsas llamadas (â†“) |
|---|---:|---:|
| Compact 32 EN | 225/512 (43,9%) | 54/896 (6,03%) |
| Compact 32 RU | 266/512 (52,0%) | 56/896 (6,25%) |
| TACT EN | 219/512 (42,8%) | 816/896 (91,07%) |

En una submuestra manual del conjunto de test de MASSIVE 1.1 con esquemas nuevos, Compact 32 obtuvo 19/64 llamadas exactas en inglÃ©s y 7/64 en ruso, frente a 28/64 de TACT en inglÃ©s. La diferencia en inglÃ©s frente a TACT es inconcluyente: el intervalo de confianza del 95% por bootstrap emparejado abarca de âˆ’9,18 a +10,74 puntos porcentuales. TACT se evaluÃ³ tal cual se distribuye, sin modelo de rechazo aÃ±adido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explÃ­cita; los pesos suman 1,9 MB y se expanden a FP32 al cargar, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: el runtime de referencia usa MLX, probado en Apple Silicon con Python 3.12; la demo en navegador funciona con backend NumPy sobre CPU.
- Cabe en GPU de consumo: sÃ­, el tamaÃ±o del artefacto (1,9 MB comprimido, 2.201.293 bytes descomprimido) lo permite en prÃ¡cticamente cualquier equipo.
- Opciones de despliegue: runtime Python propio con MLX y NumPy incluido en `compact32.zip`; en navegador con NumPy y Vosk para voz.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Llamadas exactas EN | Falsas llamadas EN | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Toodles Compact 32 | Function calling EN/RU | 225/512 (43,9%) | 54/896 (6,03%) | no disponible | Hugging Face, MLX |
| TACT (Glimmer-X) | Function calling EN | 219/512 (42,8%) | 816/896 (91,07%) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la informaciÃ³n proporcionada.

## Limitaciones y advertencias

- El modelo a menudo rechaza comandos vÃ¡lidos: en la submuestra de MASSIVE 1.1 con esquemas nuevos solo acertÃ³ 19/64 en inglÃ©s y 7/64 en ruso.
- Sustituir una herramienta similar puede provocar un rechazo aunque la herramienta solicitada siga estando disponible.
- La extracciÃ³n de argumentos de tipo `string` se limita a palabras individuales.
- La entrada estÃ¡ limitada a 24 palabras y el nÃºmero de herramientas a 1â€“32 por peticiÃ³n, con cero a tres campos requeridos por herramienta.
- El modelo nunca ejecuta herramientas: se debe validar los argumentos y confirmar acciones con consecuencias despuÃ©s de que termine el enunciado.
- Solo soporta inglÃ©s y ruso; no hay evidencia de otras lenguas.
- La licencia no estÃ¡ disponible en la informaciÃ³n consultada, por lo que el uso comercial debe considerarse no verificado.
- Los benchmarks son de texto; la integraciÃ³n de voz depende de un sistema externo cuya calidad afecta al resultado.
- Los resultados en inglÃ©s frente a TACT son inconcluyentes y parte de los catÃ¡logos influyÃ³ en la elecciÃ³n de la release, lo que puede introducir sesgo de selecciÃ³n.

## Enlaces

- Hugging Face: https://huggingface.co/wellwineo/toodles-compact-32
- Demo en vivo: https://toodles-5sx.pages.dev/
- CÃ³digo fuente: https://github.com/wellWINeo/toodles
- MÃ©todos y resultados de benchmarks: https://github.com/wellWINeo/toodles/blob/main/docs/benchmarks.md
- Modelo TACT comparado: https://huggingface.co/Glimmer-X/TACT-tiny-function-calling-model
- MASSIVE 1.1: https://github.com/alexa/massive
- Paper de MASSIVE (FitzGerald et al., 2022): https://arxiv.org/abs/2204.08582
- Paper de SLURP (Bastianelli et al., 2020): https://aclanthology.org/2020.emnlp-main.588/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Multilingual MiniLM: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Vocabulario MiniLM EN: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Multilingual E5-small: https://huggingface.co/intfloat/multilingual-e5-small
