# VittorioNevashedelo/fieldatlas-reader-qwen3-4b

## Resumen

Field Atlas reader es un ajuste fino mediante QLoRA del modelo denso Qwen3-4B-Instruct-2507, publicado por el usuario VittorioNevashedelo. Su proposito es actuar como lector extractivo offline dentro de Field Atlas, una aplicacion Android gratuita que responde preguntas a partir de fuentes guardadas en el propio telefono. El modelo recibe una pregunta junto con hasta ocho pasajes numerados y debe responder unicamente con la informacion contenida en esos pasajes, citando la fuente con marcadores del tipo `[S2]` al final de cada frase que la use, y admitir explicitamente cuando las fuentes no contienen la respuesta.

La relevancia del modelo reside en su especializacion extrema: no compite en capacidades generales, sino en fidelidad al contexto y en la tasa de rechazo correcto ante preguntas sin respuesta. El autor reporta un 81,7% de acierto en el conjunto de desarrollo y un 66,5% en un conjunto retenido de 400 preguntas, frente al 36,7% del modelo que usa actualmente la aplicacion (Qwen3.5 2B) con el mismo script de evaluacion. El ajuste se realizo en una sola RTX 3060 de 12 GB, lo que demuestra que la especializacion de un modelo de 4.000 millones de parametros es asequible con hardware de consumo.

El modelo se distribuye principalmente como GGUF cuantizado en Q4_K_M (2,49 GB), pensado para ejecutarse con llama.cpp en dispositivos con 6 GB de RAM. La licencia de los pesos es CC BY-SA 4.0, heredada del conjunto de datos de entrenamiento, mientras que el modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,0B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; la receta de entrenamiento usa max sequence 1536 y el ejemplo de despliegue emplea `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador QLoRA se entreno en 4 bits |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY-SA 4.0 (pesos); modelo base Apache-2.0 |
| Formato de pesos | GGUF (`q3-4b-reader2-Q4_K_M.gguf`, 2.497.278.944 bytes); scripts de entrenamiento y merge en Python |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros con licencia Apache-2.0. Sobre esa base se aplico un ajuste QLoRA en 4 bits con rango 32, alpha 32, dos epocas, learning rate 2e-4, longitud maxima de secuencia 1536 y batch de 1 con acumulacion de 16 pasos. El entrenamiento completo consto de 966 pasos y termino con una perdida final de 0,238, ejecutado integramente en una RTX 3060 de 12 GB.

La innovacion tecnica principal es el enmascaramiento de la perdida: solo se calcula sobre los tokens de la respuesta del asistente, mientras que los tokens del prompt (los ocho pasajes, que suponen mas del 95% de la secuencia) se marcan con -100. El autor documenta que una primera ejecucion sin este enmascaramiento alcanzaba un 61,7% en el conjunto de desarrollo, y que aplicarlo elevo el resultado hasta el 81,7%. Ademas, el prompt usado en entrenamiento es byte a byte identico al que envia el script de evaluacion `reader_bench.py`, con `enable_thinking=False`, lo que elimina desviaciones entre entrenamiento e inferencia. Los datos de entrenamiento proceden del conjunto `SAFWAAN/fieldatlas-reader-data` (9.497 ejemplos, CC BY-SA 4.0), sin incluir preguntas de los conjuntos de desarrollo ni retenido.

## Capacidades

- Generacion de respuestas extractivas: responde exclusivamente a partir de los pasajes proporcionados, sin incorporar conocimiento externo.
- Citacion de fuentes: cierra cada frase que usa un pasaje con su numero entre corchetes (`[S1]`, `[S2]`, etc.).
- Abstención explicita: devuelve la frase "The saved sources don't say." cuando los pasajes no contienen la respuesta.
- Control de alucinacion procedimental: esta ajustado para no anadir pasos de primeros auxilios que no aparezcan en los pasajes.
- Razonamiento multi-pasaje: maneja tareas de sintesis y comparacion entre varios de los ocho pasajes de entrada.
- Question answering y RAG: pipeline declarado `question-answering`, con soporte para recuperacion aumentada.
- Conversacional: etiquetado como `conversational` y compatible con endpoints.
- Sin modo thinking: la inferencia se realiza con `enable_thinking=False`.
- Capacidades multilingues: limitadas al ingles.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Lectura offline de documentacion personal en Android: la aplicacion Field Atlas guarda fuentes en el telefono y el modelo responde preguntas sobre ellas sin conexion, gracias a su tamano de 2,5 GB en Q4_K_M que cabe en dispositivos con 6 GB de RAM.
- Primeros auxilios y consultas de salud con trazabilidad: el ajuste evita anadir pasos no presentes en las fuentes y cita cada frase con el pasaje correspondiente, lo que permite auditar la respuesta; el conjunto de desarrollo reporta un 100% en la categoria de salud.
- Sistemas RAG con requisito de abstención: cuando la recuperacion no devuelve evidencia suficiente, el modelo admite el hueco en lugar de inventar, con un 100% de huecos admitidos en ambos conjuntos de evaluacion y un 0,0% de cifras inventadas.
- Asistentes de consulta documental en campo: tecnicos que trabajan sin cobertura pueden consultar manuales y guias guardadas localmente, con respuestas de aproximadamente 1,2 s en una RTX 3060 y varios segundos por respuesta en CPU.
- Verificacion de citas en pipelines editoriales: el formato `[Sn]` por frase facilita la comprobacion automatica de que cada afirmacion tiene respaldo en el corpus recuperado.
- Despliegue en servidores modestos: al ser un GGUF de 2,5 GB servido con `llama-server`, puede alojarse en instancias con poca VRAM o incluso en CPU, adecuado para prototipos y entornos de bajo coste.
- Evaluacion de calidad de recuperacion: al medir la tasa de rechazo correcto y de rechazos falsos, el modelo sirve como sonda para diagnosticar si el recuperador esta entregando pasajes utiles.

## Benchmarks y rendimiento

Resultados medidos con el script del autor (`tools/evaluation/reader_bench.py`), temperatura 0, thinking desactivado y GGUF Q4_K_M servido con llama.cpp:

| Conjunto | Correctas | Hechos clave encontrados | Huecos admitidos | Rechazos falsos | Cifras inventadas |
|---|---|---|---|---|---|
| dev, 60 preguntas | 81,7% (49/60) | 85,7% | 100% | 19,0% | 0,0% |
| heldout, 400 preguntas | 66,5% | 80,0% | 100% | 8,9% | 0,0% |

Desglose por categoria en dev: fact 100%, health 100%, insufficient 100%, explain 90%, biology 80%, travel 80%, synthesis 75%, compare 50%, crypto 33%.

Comparacion directa reportada por el autor: el modelo actual de la aplicacion, Qwen3.5 2B, obtiene un 36,7% en dev con el mismo script.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo Q4_K_M mas el overhead del contexto; con `-c 8192` conviene reservar entre 3,5 y 4,5 GB.
- GPU recomendadas: RTX 3060 12 GB (medicion del autor, 1,2 s por respuesta con el modelo completo en GPU); cualquier GPU con 4 GB o mas de VRAM deberia bastar para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM; el autor indica que el archivo de 2,5 GB cabe en un telefono de 6 GB junto con la aplicacion.
- Despliegue: llama.cpp mediante `llama-server -m q3-4b-reader2-Q4_K_M.gguf --port 8080 -c 8192`; el pipeline es compatible con endpoints. No se documentan recetas para vLLM, TGI u Ollama.
- Latencia: 1,2 s por respuesta en RTX 3060 con el modelo completo en GPU; en CPU el autor advierte de varios segundos por respuesta con `-c 4096`, sin cifras concretas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la misma prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Field Atlas reader (este modelo) | 4,0B denso | no disponible (entrenado a 1536) | 81,7% dev / 66,5% heldout | CC BY-SA 4.0 | GGUF en Hugging Face |
| Qwen3.5 2B (modelo actual de la app) | ~2B | no disponible | 36,7% dev | no disponible | no disponible |
| Qwen3-4B-Instruct-2507 (base) | 4,0B denso | no disponible | no evaluado con `reader_bench.py` | Apache-2.0 | Hugging Face |

No se dispone de datos de otros lectores extractivos comparables evaluados con el mismo script, por lo que la comparativa se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- Idiomas: solo ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Alcance restringido: esta disenado para responder a partir de pasajes numerados en un formato de prompt concreto; usarlo como modelo conversacional general producira resultados pobres.
- Brecha entre conjuntos: la caida del 81,7% en dev al 66,5% en heldout sugiere cierta sobreajuste al formato y a la distribucion del conjunto de desarrollo.
- Categorias debiles: compare (50%) y crypto (33%) en dev muestran peor rendimiento en tareas de comparacion y dominios especificos.
- Rechazos falsos: un 19,0% en dev y un 8,9% en heldout indica que en ocasiones declina responder aunque la informacion este presente.
- Riesgo de alucinacion: el autor reporta 0,0% de cifras inventadas en sus pruebas, pero la metrica depende del script del autor y no cubre todos los tipos de error; no hay evaluacion independiente.
- Licencia: CC BY-SA 4.0 sobre los pesos implica obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas; conviene revisar la compatibilidad antes de uso comercial propietario. El modelo base es Apache-2.0, pero la licencia del ajuste prevalece sobre los pesos publicados.
- Madurez: el repositorio tiene 215 descargas, 0 likes y fue creado y actualizado el mismo dia (24 de noviembre de 2026), sin validacion externa conocida.
- Contexto: la model card no declara la ventana de contexto nativa; el entrenamiento usa 1536 tokens y el ejemplo de despliegue 8192, pero no se garantiza el comportamiento mas alla de la longitud entrenada.
- Sin soporte documentado de tool calling ni de modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VittorioNevashedelo/fieldatlas-reader-qwen3-4b
- Repositorio de la aplicacion Field Atlas: https://github.com/0x94t3z/fieldatlas
- Documentacion del lector y script de evaluacion: https://github.com/0x94t3z/fieldatlas/tree/main/docs/fieldtest/reader
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/SAFWAAN/fieldatlas-reader-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
