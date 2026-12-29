# Rx3a/recap-small

## Resumen

RECAP small 0.1 es un modelo de restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) para transcripciones de voz en ingles. Lo publica el usuario Rx3a en Hugging Face y se distribuye como un unico archivo ONNX de 15 MB que se ejecuta en CPU, sin necesidad de GPU. Su funcion es convertir texto en minusculas y sin puntuacion, tipico de la salida de un sistema ASR, en texto legible: la model card muestra la transformacion de "um so i was like you know what let's just go and see what happens" en "Um, so I was like, you know what? Let's just go and see what happens."

Tecnicamente es un modelo de clasificacion de tokens construido sobre google/electra-small-discriminator, con dos cabezas de salida: una para puntuacion (coma, punto, signo de interrogacion) y otra para mayusculas. Se entreno con 5,4 millones de palabras procedentes de 2.790 videos de YouTube-Commons bajo licencia Creative Commons Attribution, y se cuantizo a pesos de 8 bits para reducir el tamano del artefacto. El modelo no tiene descargas ni likes en el momento de redactar esta ficha y es de publicacion muy reciente (diciembre de 2026).

Es relevante porque cubre una tarea de posprocesado concreta y barata: un modelo de 15 MB que cabe en cualquier servidor o portatil, se ejecuta en CPU y ofrece una mejora medible frente a Edge-Punct-Casing, la alternativa de tamano similar (macro F1 de 68,68 frente a 60,18 en puntuacion y de 86,58 frente a 81,06 en mayusculas segun la model card). Para pipelines de transcripcion con presupuesto de computo ajustado resulta una pieza directamente integrable mediante el paquete `recap-punct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA-small (discriminador), transformer encoder con dos cabezas de clasificacion de tokens (puntuacion y mayusculas) |
| Parametros totales | no disponible (la model card solo indica que el archivo ONNX ocupa 15 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 8 bits (cuantizacion de 8 bits mencionada en la model card) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0; el modelo base ELECTRA-small es Apache 2.0 (texto en `ELECTRA-LICENSE.txt`) |
| Formato de pesos | ONNX (`model.onnx`), con SHA-256 `efe4699b094f41c7df08712a4f58026d9439012796a9abf850d4402a5136c858` |

## Arquitectura y entrenamiento

El modelo parte de google/electra-small-discriminator, un encoder transformer de la familia ELECTRA, y sustituye la cabeza original por dos salidas de clasificacion de tokens: una que asigna a cada token una etiqueta de puntuacion y otra que decide si el token va en mayuscula. No se documentan mecanismos adicionales como decodificacion especulativa, atencion lineal ni arquitecturas hibridas; la vista previa publicada se limita a la comparacion entre dos cabezas y una cuantizacion final a 8 bits.

El entrenamiento uso 5,4 millones de palabras extraidas de 2.790 videos de YouTube-Commons, todos marcados como Creative Commons Attribution. El autor indica que solo conservo transcripciones con puntuacion y mayusculas cuidadas, lo que representa aproximadamente el 2 % de las palabras en ingles del conjunto fuente. Se realizaron 4 epocas con los valores por defecto de `recap-punct train`, seguido de la cuantizacion de pesos a 8 bits. El archivo `sources.jsonl` del repositorio lista cada video con su canal y enlace. No se menciona el uso de RLHF, DPO ni otros tecnicas de alineacion.

## Capacidades

- Restauracion de puntuacion en transcripciones de voz: inserta comas, puntos y signos de interrogacion.
- Truecasing: convierte a mayuscula las iniciales de frase y los nombres propios detectables.
- Procesado de texto ASR en minusculas y sin puntuar, incluyendo disfluencias como "um" o "you know what".
- Clasificacion de tokens por token (pipeline `token-classification` en Hugging Face).
- Ejecucion en CPU sobre ONNX, sin dependencia de GPU.
- Soporte de textos largos mediante el paquete `recap-punct`, que trocea la entrada en fragmentos y recompone las etiquetas.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.
- No detecta ni corrige palabras erroneas procedentes del reconocimiento de voz.

## Casos de uso

- Postprocesado de subtitulos automaticos: insertar puntuacion y mayusculas en la salida de un ASR antes de publicar subtitulos en plataformas o archivos SRT, ejecutando el modelo en CPU junto al propio ASR para no anadir carga de GPU.
- Transcripcion de reuniones y actas: a partir del texto crudo de una reunion, producir un borrador legible para revision humana en el que las frases esten delimitadas por puntos y comas; el tamano de 15 MB permite desplegarlo en el mismo contenedor que el servicio de transcripcion.
- Limpieza de corpus para entrenamiento: normalizar transcripciones de audio para construir datasets de habla con puntuacion consistente antes de alimentar otros modelos de lenguaje.
- Accesibilidad y lectura de pantalla: mejorar la prosodia de los sintetizadores TTS cuando el texto de entrada procede de un ASR, ya que los signos de puntuacion influyen en las pausas generadas.
- Indexacion y busqueda de contenido audiovisual: al puntuar correctamente las transcripciones se mejora el troceado en frases y la relevancia de fragmentos recuperados en un motor de busqueda.
- Edicion y archivo de contenido de video: procesar por lotes las transcripciones de un canal de YouTube o de un archivo de podcasts para producir documentos con frases delimitadas y nombres propios capitalizados.
- Prototipos y aplicaciones offline: por ser un unico ONNX de 15 MB y ejecutarse en CPU, se puede integrar en aplicaciones de escritorio o en entornos sin GPU que necesiten puntuar transcripciones localmente.

## Benchmarks y rendimiento

Los unicos resultados publicados aparecen en la model card y se refieren a pasajes del conjunto de test SponSpeech (ingles), con metrica macro F1:

| Tarea | RECAP small 0.1 | Edge-Punct-Casing |
|---|---|---|
| Macro F1 de puntuacion | 68,68 | 60,18 |
| Macro F1 de mayusculas | 86,58 | 81,06 |
| Velocidad en texto largo | ~1,5 veces mas lento que Edge-Punct-Casing | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no corresponde aplicar dichos benchmarks a un modelo de clasificacion de tokens. El autor remite a `docs/results.md` del repositorio de `recap-punct` para los detalles y las limitaciones de las mediciones.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX de 15 MB se ejecuta en CPU. No hay datos de RAM pico publicados.
- GPU recomendadas: innecesarias para un modelo de este tamano; puede ejecutarse en cualquier CPU razonable o en la misma GPU que el ASR por sencillez operativa.
- Cabe en Consumer GPU: si, en cualquiera; tambien en CPU, que es el modo previsto por el autor.
- Opciones de despliegue: ONNX Runtime (formato suministrado), paquete Python `recap-punct` que descarga el modelo, trocea textos largos y reescribe las etiquetas. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de estas caracteristicas.
- Latencia y throughput: no disponible como cifras absolutas; como referencia relativa, en texto largo el autor indica que Edge-Punct-Casing es aproximadamente 1,5 veces mas rapido.

## Comparativa con modelos similares

| Modelo | Tamano / formato | Tarea | Puntuacion (macro F1) | Mayusculas (macro F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RECAP small 0.1 (Rx3a) | ONNX, 15 MB, pesos 8 bits | Puntuacion y truecasing en ASR | 68,68 | 86,58 | CC-BY-4.0 (base ELECTRA Apache 2.0) | Hugging Face: Rx3a/recap-small |
| Edge-Punct-Casing | 7,5 MB | Puntuacion y truecasing en ASR | 60,18 | 81,06 | no disponible | citado en la model card de RECAP |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa solo dispone de los dos modelos citados en la documentacion del autor; no hay datos en la informacion proporcionada sobre otros modelos de puntuacion para ASR en ingles.

## Limitaciones y advertencias

- Solo ingles; no cubre otros idiomas.
- No inserta signos de exclamacion, dos puntos, punto y coma ni guiones.
- Las comas son la marca con peor rendimiento segun el autor; puede cerrar una frase demasiado pronto y, en consecuencia, capitalizar mal la palabra siguiente.
- Buena parte de los videos de entrenamiento son clases o contenido guionizado, por lo que el habla coloquial espontanea puede funcionar peor.
- No ha sido probado con salida de ASR que contenga palabras incorrectas.
- En una revision de 30 muestras de entrenamiento, 6 presentaban defectos, como nombres de hablante dejados en el texto.
- Puede alterar el significado de una frase al colocar mal un signo; el autor recomienda revisar el texto antes de usos legales, medicos o sensibles.
- Restricciones de licencia: CC-BY-4.0 exige atribucion; el modelo base ELECTRA-small es Apache 2.0 y su texto se incluye en `ELECTRA-LICENSE.txt`. Conviene verificar el cumplimiento de la atribucion de los videos de YouTube-Commons antes de uso comercial en produccion.
- Modelo de publicacion reciente y con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de las cifras reportadas.
- No es generativo: no debe usarse para tareas de generacion, razonamiento, codigo ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Rx3a/recap-small
- Repositorio `recap-punct`: https://github.com/Rxd3/recap-punct
- Resultados detallados: https://github.com/Rxd3/recap-punct/blob/main/docs/results.md
- Modelo base: google/electra-small-discriminator (https://huggingface.co/google/electra-small-discriminator)
- Conjunto de datos: PleIAs/YouTube-Commons (https://huggingface.co/datasets/PleIAs/YouTube-Commons)
- Recursos adicionales del repo: `sources.jsonl` (listado de videos con canal y enlace) y `ELECTRA-LICENSE.txt` (licencia Apache 2.0 del modelo base)
