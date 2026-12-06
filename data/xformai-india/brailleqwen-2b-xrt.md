# XformAI-india/BrailleQwen-2B-xrt

## Resumen

BrailleQwen-2B-xrt es un paquete de pesos cuantizados del modelo ai4bharat/BrailleQwen-2B, publicado por XformAI-india para su runtime propietario XformAI (formato `.xrt`). El modelo subyacente resuelve una tarea concreta de vision-lenguaje: leer una imagen de Braille ingles y transcribirla a texto. Este repositorio no aporta pesos nuevos ni reentrenamiento, sino seis ficheros empaquetados a distintas anchuras (q16, q8, q6, q5, q4 y q3) generados el 2026-12-04 directamente desde el checkpoint original.

La relevancia practica del paquete esta en su orientacion a despliegue en dispositivo: el autor documenta la transcripcion de cinco imagenes de Braille no contratido generadas por ordenador, tanto en un portatil como en un telefono con SoC MediaTek Dimensity 1200, con velocidades de 3,8 a 18 tokens por segundo en CPU. El pack q8 ocupa 2233 MB y mantiene el 100 % de coincidencia en el siguiente token respecto al pack de 16 bits, mientras que q4 y q3 caen al 87,3 % y 83,3 % respectivamente.

El modelo base es BrailleQwen-2B, de ai4bharat, con aproximadamente 2000 millones de parametros y licencia Apache 2.0. Este repositorio hereda esa licencia y se limita a distribuir los pesos empaquetados; la model card no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base BrailleQwen-2B; el paquete no la detalla) |
| Parametros totales | aproximadamente 2000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (formato `.xrt` propietario) |
| Idiomas soportados | ingles (transcripcion de Braille ingles); soporte Indic no especificado |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime XformAI); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repositorio | 14,2 GB |
| Tarea | vision-lenguaje: imagen de Braille a texto |

Tabla de ficheros publicada por el autor:

| Fichero | Tamano | Coincidencia con pack de 16 bits | Imagenes de Braille leidas | "12 plus 30?" | CLI (tok/s) | App (tok/s) |
|---|---|---|---|---|---|---|
| `BrailleQwen-2B-q16.xrt` | 4110 MB | - | 5 de 5 | correcto | 3,8 | 3,7 |
| `BrailleQwen-2B-q8.xrt` | 2233 MB | 100 % | 5 de 5 | correcto | 10 | 12 |
| `BrailleQwen-2B-q6.xrt` | 1995 MB | 97,1 % | 5 de 5 | correcto | 9 | 12 |
| `BrailleQwen-2B-q5.xrt` | 1760 MB | 97,1 % | 5 de 5 | correcto | 9 | 12 |
| `BrailleQwen-2B-q4.xrt` | 1408 MB | 87,3 % | 5 de 5 | correcto | 12 | 18 |
| `BrailleQwen-2B-q3.xrt` | 1236 MB | 83,3 % | 5 de 5 | correcto | 12 | 18 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base BrailleQwen-2B en la documentacion proporcionada. Por el nombre y la tarea (lectura de imagenes de Braille) se trata de un modelo vision-lenguaje de aproximadamente 2000 millones de parametros, pero no se confirma el tipo de encoder visual, el mecanismo de atencion ni la longitud de contexto.

Tampoco se detallan los datos de entrenamiento del modelo base: numero de tokens, composicion del corpus, uso de RLHF o DPO, ni el proceso de alineacion. Lo unico documentado en este repositorio es el proceso de empaquetado: cada anchura `.xrt` se genero a partir del checkpoint original de ai4bharat/BrailleQwen-2B (no a partir de otro pack) el 2026-12-04, y los packs incorporan `tok.marks 0`, la regla propia del modelo para segmentar texto indico en palabras, que requiere un runtime compatible.

## Capacidades

- Transcripcion de imagenes de Braille ingles no contratido a texto plano.
- Procesamiento de vision-lenguaje multimodal: acepta una imagen junto con una instruccion en lenguaje natural.
- Generacion de texto y respuesta a preguntas de caracter general, segun la prueba "12 plus 30?" reportada por el autor.
- Instruccion recomendada por el autor: adjuntar la imagen y preguntar "Transcribe the Braille characters shown in this image."
- Comportamiento conversacional: una vez cargada una imagen en la conversacion, el modelo reutiliza su transcripcion en preguntas posteriores.
- Soporte de la regla de segmentacion `tok.marks 0` para texto indico, condicionado al runtime.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de material docente en Braille: fotografiar o escanear lineas de Braille generadas por ordenador (por ejemplo, apuntes impresos con impresora de Braille) y obtener texto editable para adaptar el material a otros formatos accesibles.
- Prototipos de accesibilidad en movil: el pack q4 o q3 (1408 MB y 1236 MB) permite ejecutar la transcripcion en un telefono de gama media como el Dimensity 1200 citado, con 12 a 18 tokens por segundo en la app, adecuado para pruebas de concepto de lectura asistida.
- Verificacion de etiquetas y carteles en Braille: comprobar que una etiqueta generada por ordenador coincide con el texto esperado antes de imprimirla, usando el pack q8 por su 100 % de coincidencia con el pack de 16 bits.
- Pipeline de control de calidad en impresion de Braille: integrar el pack q16 (4110 MB) en un equipo de escritorio para transcribir pruebas de impresion y detectar errores de generacion, priorizando fidelidad sobre velocidad.
- Investigacion en vision-lenguaje aplicada a escritura tactil: usar los distintos packs como referencia de degradacion por cuantizacion (de 100 % en q8 a 83,3 % en q3) para estudiar el impacto de la precision en tareas de OCR especializado.
- Asistencia a personas con discapacidad visual en entornos controlados: lectura en dispositivo de documentos Braille impresos por ordenador, siempre con validacion humana, dado que el autor no ha probado fotografias de Braille real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta pruebas cualitativas y de velocidad en dispositivo:

| Prueba | Resultado |
|---|---|
| Imagenes de Braille leidas (5 lineas limpias generadas por ordenador) | 5 de 5 en todos los packs |
| Pregunta aritmetica "12 plus 30?" | correcta en todos los packs |
| Coincidencia del siguiente token con el pack de 16 bits | 100 % (q8), 97,1 % (q6 y q5), 87,3 % (q4), 83,3 % (q3) |
| Velocidad en Dimensity 1200, CLI con 4 hilos | 3,8 a 12 tok/s |
| Velocidad en Dimensity 1200, app | 3,7 a 18 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: entre 1236 MB (q3) y 4110 MB (q16) solo para los pesos; el runtime anade overhead no especificado.
- GPU recomendadas: no disponibles. El autor solo documenta ejecucion en CPU de portatil y en el SoC MediaTek Dimensity 1200, con GPU del telefono activada y desactivada en una de las pruebas.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 6 GB o mas para q4 y q3, aunque no se aportan mediciones.
- Opciones de despliegue: exclusivamente el runtime XformAI (`.xrt`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos en safetensors ni GGUF.
- Latencia y throughput: 3,7 a 18 tokens por segundo en el Dimensity 1200 segun pack y modo (CLI o app); sin datos para escritorio o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| BrailleQwen-2B-xrt (este repo) | ~2B | no disponible | Braille a texto | Apache 2.0 | `.xrt` |
| ai4bharat/BrailleQwen-2B | ~2B | no disponible | Braille a texto | Apache 2.0 (segun modelo base) | pesos originales |
| Alternativas de OCR especializado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de transcripcion de Braille en la documentacion proporcionada.

## Limitaciones y advertencias

- Las pruebas se limitaron a cinco lineas limpias de Braille no contratido generadas por ordenador; no se probo ninguna fotografia de Braille real, por lo que el rendimiento en condiciones de iluminacion, relieve o desgaste es desconocido.
- Solo se evaluo Braille ingles; no hay datos sobre otros idiomas ni sobre Braille contratado.
- La cuantizacion degrada la fidelidad: q4 y q3 pierden un 12,7 % y un 16,7 % de coincidencia con el pack de 16 bits, lo que puede afectar a transcripciones largas.
- El formato `.xrt` es propietario y exige el runtime XformAI; los packs con `tok.marks 0` requieren una version de runtime que lo soporte, y runtimes antiguos solo garantizan el comportamiento en ingles y Braille.
- Riesgo de alucinacion no cuantificado: el modelo puede reutilizar una transcripcion previa en preguntas posteriores de la misma conversacion, lo que exige gestionar el contexto de forma explicita.
- No se documentan sesgos conocidos, restricciones adicionales de uso comercial (la licencia Apache 2.0 del modelo base se mantiene) ni resultados de benchmarks que permitan estimar el error en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/BrailleQwen-2B-xrt
- Modelo base: https://huggingface.co/ai4bharat/BrailleQwen-2B
