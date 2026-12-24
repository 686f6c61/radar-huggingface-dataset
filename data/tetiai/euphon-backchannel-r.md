# tetiai/euphon-backchannel-r

## Resumen

Euphon Backchannel-R es un modelo de clasificacion de texto de 61 millones de parametros desarrollado por TetiAI (Italia) y publicado bajo licencia Apache 2.0. Su funcion es elegir la reaccion de oyente (backchannel) que un agente de voz debe emitir tras lo que ha dicho el usuario: una de 14 etiquetas, desde un simple "mm-hm" hasta empatia, sorpresa o una risa breve, o bien `none` cuando es mejor permanecer en silencio. Es un fine-tuning de jhu-clsp/mmBERT-small, entrenado para leer la transcripcion en directo (procedente de cualquier reconocedor de voz) y devolver la reaccion adecuada.

El modelo cubre 98 idiomas y se distribuye en formatos ONNX y safetensors con un tamano de repositorio de 0,2 GB, lo que permite ejecutarlo en CPU o en GPU de gama baja dentro de pipelines de agentes conversacionales en tiempo real. Es relevante ahora porque cubre una pieza poco atendida de la conversacion full-duplex: la senalizacion de escucha activa que hace que un agente de voz suene natural y no como un turno pregunta-respuesta rigido.

Forma parte de la familia Euphon de TetiAI junto con Euphon VAD-R, que detecta *cuando* conviene reaccionar; Backchannel-R decide *que* reaccion emitir, y ambos pueden usarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de jhu-clsp/mmBERT-small) |
| Parametros totales | 60.963.086 (aprox. 61 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (fichero de 8 bits publicado); safetensors en precision completa |
| Idiomas soportados | 98 idiomas (multilingual, incluye en, es, pt, fr, de, it, nl, pl, ru, uk, tr, ar, fa, he, hi, ur, bn, ta, te, mr, zh, yue, ja, ko, vi, th, id, ms, tl, sw y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder transformer multilingue de la familia de BERT, y se ha ajustado (finetune) como clasificador de texto con la tarea de predecir la etiqueta de reaccion de oyente adecuada a partir de la transcripcion. La salida es una de 14 reacciones posibles o la etiqueta `none`. El pipeline declarado en el Hub es `text-classification` y la libreria asociada es `euphon-backchannel-r`.

Los datos de evaluacion proceden de un conjunto de test retenido con 98 idiomas y lineas y turnos no presentes en el entrenamiento; las etiquetas provienen de un etiquetado ciego separado, y para conversacion ordinaria se usaron juicios ciegos de un segundo modelo de mayor tamano. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto multilingue (98 idiomas) para seleccionar una de 14 reacciones de oyente o `none`.
- Deteccion de senales de escucha activa ("mm-hm", empatia, sorpresa, risa breve) a partir de la transcripcion acumulada de la conversacion.
- Integracion con cualquier reconocedor de voz: trabaja sobre texto, no sobre audio.
- Capacidad de abstenerse (`none`) cuando el silencio es la respuesta adecuada.
- Pensado para conversacion full-duplex y gestion de turnos (turn-taking).
- No dispone de generacion de texto libre, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades de vision ni audio directo.

## Casos de uso

- Agentes de voz en atencion al cliente: tras cada turno del usuario, el modelo clasifica el transcript y el agente emite la reaccion adecuada (empatia ante una queja, sorpresa ante una novedad) antes de su respuesta principal, mejorando la naturalidad percibida.
- Deteccion de escucha activa en asistentes conversacionales: insertar backchannels cortos durante explicaciones largas del usuario para simular atencion sin interrumpir el turno.
- Acoplamiento con Euphon VAD-R en sistemas full-duplex: VAD-R avisa de *cuando* reaccionar y Backchannel-R decide *que* decir, permitiendo coordinacion de turnos en tiempo real.
- Moderacion o triaje emocional de transcripciones: identificar lineas con contenido sensible ("mi padre esta en el hospital") para activar protocolos de empatia o escalado a un agente humano.
- Agentes de voz multilingues: al cubrir 98 idiomas con un unico modelo de 61 M de parametros, se evita desplegar clasificadores separados por idioma en productos internacionales.
- Prototipado y demos en navegador: el modelo es lo bastante ligero para ejecutarse en inferencia local o en el navegador (existe una demo en Hugging Face Spaces) al evaluar diseno conversacional.
- Investigacion en analisis de conversacion: etiquetado automatico de backchannels en corpus de transcripciones para estudios de interaccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre datos retenidos (98 idiomas, lineas y turnos no vistos en entrenamiento), medidos con el fichero de 8 bits y ajustes por defecto:

| Prueba retenida | Resultado |
|---|---|
| Noticias cotidianas nunca vistas con esas palabras ("mi padre esta en el hospital", "consegui el trabajo", "me queme la mano"), 2.002 lineas | 85,6 % obtiene una reaccion adecuada |
| Noticias cotidianas nunca vistas en ninguna forma, 842 lineas | 58,1 % |
| Lineas faciles de confundir (un nacimiento y una perdida, una boda y ...) | no disponible (dato cortado en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es un clasificador especifico y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por ser un encoder de 61 M de parametros; el fichero ONNX de 8 bits y el repositorio de 0,2 GB sugieren menos de 1 GB de memoria en inferencia.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU consumer (RTX 3060, RTX 4090, etc.) con margen amplio.
- Cabe en cualquier GPU consumer, integrada e incluso en navegador (demo en Hugging Face Spaces).
- Opciones de despliegue: inferencia directa con ONNX Runtime, transformada con la libreria `euphon-backchannel-r`, o servida dentro de un pipeline mayor de agente de voz. No se indica soporte explicito de vLLM, Ollama, llama.cpp o TGI (son herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un clasificador de 61 M de parametros se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de una comparativa con alternativas equivalentes en la informacion proporcionada. El modelo es un clasificador de backchannel especifico; su modelo base, jhu-clsp/mmBERT-small, seria la referencia directa de arquitectura, pero no se han incluido datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento cae notablemente cuando el contenido no se parece a nada visto en entrenamiento: 58,1 % en lineas nunca vistas en ninguna forma frente a 85,6 % en lineas novedosas pero con vocabulario familiar.
- Existen lineas facilmente confundibles (por ejemplo, un nacimiento frente a una perdida) donde el modelo puede equivocarse; el dato de esa prueba no esta disponible completo.
- Se trata de un clasificador de 61 M de parametros; no genera texto ni razona, por lo que debe combinarse con un modelo generativo para construir un agente completo.
- Depende de la calidad del reconocedor de voz: errores de transcripcion se propagan a la clasificacion.
- No se detallan sesgos conocidos ni riesgos de alucinacion en la informacion proporcionada; al ser un clasificador, el riesgo de alucinacion se limita a etiquetas erroneas o a reacciones improcedentes.
- La licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero no se detallan condiciones adicionales del autor.
- Aunque la model card declara 98 idiomas, no hay datos de rendimiento desagregados por idioma, por lo que la calidad puede variar entre ellos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/tetiai/euphon-backchannel-r)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/tetiai/euphon-backchannel-r)
- [Informe tecnico (Zenodo)](https://doi.org/10.5281/zenodo.25466381)
- [Modelo companion: Euphon VAD-R](https://huggingface.co/tetiai/euphon-vad-r)
- [Modelo base: jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [Licencia Apache 2.0](https://huggingface.co/tetiai/euphon-backchannel-r/blob/main/LICENSE)
