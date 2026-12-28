# NikitHamal/sakhiya-laya-bi

## Resumen

Sakhiya Laya Bilingual (`ne` + `en`) es un modelo compacto de texto a voz (TTS) desarrollado por Nikit Hamal que sintetiza voz en nepalí, inglés y combinaciones de cambio de código (code-switching) entre ambos idiomas. Con solo 4,5 millones de parámetros, el modelo ocupa 5,20 MB en formato ONNX INT8 y 4,85 MB en GGUF Q8_0, lo que lo hace apto para inferencia en CPU sin GPU dedicada.

El modelo se construye sobre la arquitectura Sakhiya Laya, un codificador-decodificador neuronal acoplado a un sintetizador fuente-filtro ligero denominado `LayaSF`, que genera audio mono a 24 kHz. Deriva de `tiny-voca` de Muhammed Nazeem y continúa el trabajo de Sakhiya Laya v2 y Laya EN, con pesos ajustados mediante entrenamiento adicional sobre voz generada por un modelo maestro propio de Sakhiya.

Su relevancia radica en cubrir un hueco poco atendido: TTS bilingüe nepalí-inglés con cambio de código natural y un tamaño extremadamente reducido, publicable en entornos con recursos muy limitados. La licencia, no obstante, restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador fuente-filtro `LayaSF` |
| Parametros totales | 4.555.181 (4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) e inglés (`en`), incluido code-switching |
| Licencia | Sakhiya Preview Model License v2.0 (solo uso no comercial) |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) y GGUF (`model.q8_0.gguf`) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 24.000 Hz (mono) |
| Tamano ONNX INT8 | 5,20 MB (2,04 MB codificador + 3,15 MB decodificador) |
| Tamano GGUF Q8_0 | 4,85 MB |
| Libreria | ONNX Runtime (o runtime nativo para GGUF) |
| Archivo de configuracion | `config.json` (tabla de fonemas y parametros DSP de LayaSF) |

## Arquitectura y entrenamiento

El modelo emplea un codificador-decodificador neuronal: el codificador `laya_enc` convierte la secuencia de fonemas y prosodia en una representacion intermedia, y el decodificador `laya_dec` produce parametros acusticos. La sintesis final la realiza `LayaSF`, un sintetizador fuente-filtro (DSP) ligero cuyos parametros residen en `config.json`, junto con la tabla de simbolos foneticos bilingue. La combinacion de una red neuronal pequena con un sintetizador fuente-filtro es lo que permite un tamano de apenas 4,5 M de parametros y una huella de pocos megabytes.

El entrenamiento parte de los pesos de `tiny-voca` (Muhammed Nazeem, Apache 2.0) y se continua en Sakhiya Laya v2 y Laya EN, cuyos pesos se modificaron mediante entrenamiento adicional sobre voz generada por el modelo maestro de Sakhiya (teacher-generated speech). La model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos estan marcados como no disponibles.

## Capacidades

- Sintesis de voz (text-to-speech) en nepalí, inglés y cambio de código nepalí-inglés.
- Generacion de audio mono a 24.000 Hz a partir de fonemas y prosodia.
- Codificacion y decodificacion de parametros acusticos mediante dos modulos ONNX independientes.
- Soporte de cuantizacion nativa: INT8 en ONNX y Q8_0 en GGUF para ejecucion en CPU.
- Inferencia en CPU sin requerir GPU, gracias a la combinacion de red pequena y sintetizador DSP fuente-filtro.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; no aplican a un modelo TTS de este tipo.

## Casos de uso

- Asistentes de voz embebidos en dispositivos: el modelo (5,20 MB INT8) cabe en memoria de microcontroladores y CPU de gama baja, por lo que puede integrarse en dispositivos con recursos limitados para locuciones bilingües sin GPU.
- Sistemas de navegacion y avisos en nepalí e inglés: la ventana de code-switching permite leer toponimos y consignas en ambos idiomas dentro de una misma frase, algo comun en Nepal.
- Lectura de contenido accesible: una red de 4,5 M de parametros permite sintetizar noticias o articulos en lote en servidores CPU, reduciendo el coste frente a modelos TTS grandes.
- Integracion en aplicaciones educativas o de aprendizaje de idiomas: el soporte de nepalí e inglés en un unico modelo simplifica la generacion de material bilingüe de practica.
- Prototipado de interfaces conversacionales por voz con ONNX Runtime: los dos ficheros ONNX mas `config.json` permiten integrarse con el runtime estandar sin infraestructura pesada, segun el documento `INTEGRATION.md`.
- Distribucion offline mediante GGUF Q8_0 y runtime nativo: aplicaciones de escritorio o moviles podrian ejecutar el modelo sin conexion con un archivo de 4,85 MB.
- Investigacion en TTS de bajo recurso: el modelo sirve de base de partida para experimentacion academica en sintesis bilingüe nepalí-inglés, dado su uso permitido en investigacion y su tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 MB en pesos (5,20 MB ONNX INT8 o 4,85 MB GGUF Q8_0); la memoria adicional la determinan los buffers de ONNX Runtime y el sintetizador DSP, cantidades no publicadas.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier equipo: al tratarse de un modelo de 4,5 M de parametros en pocos megabytes, funciona incluso en microcontroladores y CPU de gama baja.
- Opciones de despliegue: ONNX Runtime para los ficheros `laya_enc.int8.onnx` y `laya_dec.int8.onnx`, o runtime nativo para `model.q8_0.gguf`. La model card remite al documento `INTEGRATION.md` del repositorio `NikitHamal/Sakhiya` para la integracion de referencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Sakhiya Laya Bilingual | tiny-voca | Modelos TTS neuronales grandes (p. ej. XTTS, Bark) |
|---|---|---|---|
| Parametros | 4,5 M | No disponible en la informacion | Cientos de millones (orden de magnitud habitual) |
| Contexto / recursos | ~5 MB en disco (INT8/Q8_0) | No disponible en la informacion | Cientos de MB a varios GB |
| Idiomas | Nepalí e inglés + code-switching | No disponible en la informacion | Multilingue (castellano y otros) |
| Licencia | Sakhiya Preview Model License v2.0, solo no comercial | Apache 2.0 | Variadas, algunas permiten uso comercial |
| Despliegue | CPU via ONNX Runtime o GGUF | No disponible en la informacion | Requiere GPU en la practica |

La comparacion se limita a `tiny-voca`, su antecesor reconocido en la model card, y a la categoria general de TTS neuronales grandes; no hay datos de rendimiento en la informacion disponible para cuantificar la diferencia. La ventaja de Sakhiya Laya es el tamano extremo y el soporte nativo de nepalí e inglés con code-switching; la desventaja es la licencia no comercial.

## Limitaciones y advertencias

- Licencia: los pesos estan bajo la Sakhiya Preview Model License v2.0, que permite su uso solo para fines no comerciales (personal, educativo y de investigacion) y exige atribucion ("Voice by Sakhiya" y enlace a https://github.com/NikitHamal/Sakhiya); se prohiben la redistribucion de pesos modificados, el entrenamiento de otros modelos de voz a partir de los outputs o pesos y la suplantacion de identidad.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de texto generado, pero pueden aparecer artefactos de sintesis o errores de pronunciacion no documentados.
- Limitaciones de idioma: solo nepalí e inglés; no se documenta soporte de otros idiomas ni de dialectos.
- Restricciones de produccion: la licencia no comercial impide usos de pago o comerciales; el proyecto lleva la etiqueta "Preview", y el repositorio aparece con tamano 0.0 GB en el Hub, lo que sugiere que los pesos puede que no están efectivamente alojados en el espacio del repositorio y dependen del runtime o integracion referenciados en el GitHub.
- Datos de entrenamiento no documentados: no se conoce el volumen de tokens, la composicion del dataset ni el proceso de evaluacion.
- No hay benchmarks ni cifras de latencia o throughput publicadas, por lo que el rendimiento real debe medirse en cada despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-bi
- Repositorio en GitHub: https://github.com/NikitHamal/Sakhiya
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- tiny-voca (proyecto base): https://github.com/n4ze3m/tiny-voca
