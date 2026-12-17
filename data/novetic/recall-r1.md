# novetic/recall-r1

## Resumen

Novetic Recall R1 es un modelo experimental de seleccion de evidencia publicado por Novetic en diciembre de 2026 bajo licencia CC BY-SA 4.0. Su tarea no es la generacion de texto libre, sino elegir una unica frase de un pasaje que contenga la respuesta a una pregunta, combinando caracteristicas de solapamiento lexico entre pregunta y pasaje con una puntuacion lineal entrenada.

El modelo se presenta como una instantanea de investigacion con pesos en formato SafeTensors y un ejemplo ejecutable en CPU. Segun la model card, la frase seleccionada contenia la respuesta en 1.743 de 1.978 pasajes de desarrollo de SQuAD v1.1, frente a 1.547 si se tomaba siempre la primera frase.

Es relevante como pieza acotada y reproducible dentro de pipelines de recuperacion y question answering extractivo, no como un modelo generativo generalista. No se publican datos de arquitectura de red neuronal, numero de parametros, longitud de contexto ni idiomas soportados mas alla de la referencia a pasajes cortos en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se describe como puntuacion lineal entrenada sobre caracteristicas de solapamiento pregunta-pasaje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card recomienda pasajes cortos en ingles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card restringe el uso a pasajes cortos en ingles) |
| Licencia | cc-by-sa-4.0 para los parametros; Apache 2.0 para el codigo de Novetic |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un selector de evidencia que puntua frases candidatas mediante una combinacion lineal de caracteristicas de solapamiento con la pregunta. No se especifica el tipo de red, el numero de capas, la dimension de las representaciones ni el vocabulario empleado; tampoco se detalla si existe una fase de extraccion de caracteristicas neuronal o puramente estadistica.

El entrenamiento se deriva de SQuAD v1.1 (Rajpurkar, Zhang, Lopyrev y Liang), convirtiendo pasajes y preguntas de Wikipedia en pesos de caracteristicas bajo CC BY-SA 4.0. No se indica el numero de tokens, la composicion exacta del dataset, ni si hubo ajuste fino con RLHF o DPO. El paquete incluye parametros de inferencia en SafeTensors y un fichero SHA256SUMS para verificar integridad, y omite el estado del optimizador.

## Capacidades

- Seleccion de una frase candidata dentro de un pasaje para responder a una pregunta, mediante puntuacion lineal sobre caracteristicas de solapamiento.
- Evaluacion extractiva sobre pasajes cortos en ingles, orientada a question answering de tipo SQuAD.
- Ejecucion local en CPU con Python 3.12 y un ejemplo incluido en el repositorio.
- Verificacion de integridad de pesos mediante SHA256SUMS.
- No se documenta soporte de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling, function calling ni modo de pensamiento.
- No se documenta soporte multilingue; la model card limita el uso a pasajes cortos en ingles.

## Casos de uso

- Seleccion de evidencia en un pipeline de question answering extractivo: dado un pasaje recuperado y una pregunta, el modelo devuelve la frase con mayor probabilidad de contener la respuesta, reduciendo el texto que se pasa a un modulo posterior de extraccion o a un LLM.
- Preprocesado para resumen extractivo de pasajes cortos: al aislar la frase mas relevante se reduce el ruido antes de generar un resumen o una respuesta, aunque la model card advierte que la contencion de la respuesta no mide calidad de resumen.
- Filtrado de contexto en sistemas RAG: tras recuperar varios fragmentos, el selector puede priorizar la frase candidata de cada fragmento y descartar los que no presentan solapamiento suficiente con la pregunta.
- Evaluacion comparativa de heuristicas: sirve como linea base reproducible frente a reglas simples como "tomar la primera frase", con una mejora medida de 1.743 frente a 1.547 aciertos sobre 1.978 pasajes de SQuAD v1.1.
- Docencia e investigacion en recuperacion de informacion: el ejemplo local en CPU y los pesos en SafeTensors permiten reproducir el experimento en entornos sin GPU.
- Verificacion de integridad en entornos de investigacion: el uso de SHA256SUMS facilita comprobar que los pesos no han sido alterados antes de ejecutar el ejemplo.

## Benchmarks y rendimiento

| Metrica | Novetic Recall R1 | Linea base: primera frase |
|---|---|---|
| Pasajes de desarrollo de SQuAD v1.1 con la respuesta contenida en la frase seleccionada | 1.743 / 1.978 | 1.547 / 1.978 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El ejemplo esta disenado para ejecutarse en CPU y el repositorio ocupa 0,0 GB, pero no se publica el tamano de los pesos ni el consumo de memoria.
- GPU recomendadas: no disponible; no se requiere GPU para el ejemplo documentado.
- Cabe en GPU de consumo: no disponible como dato explicito; el ejemplo oficial funciona en CPU.
- Opciones de despliegue: ejecucion local con Python 3.12 en un entorno virtual limpio, instalando dependencias con `requirements.txt` y ejecutando `example.py`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La unica referencia de comparacion es la linea base de tomar la primera frase del pasaje, con 1.547 aciertos frente a 1.743 sobre los mismos 1.978 pasajes de SQuAD v1.1.

## Limitaciones y advertencias

- La propia model card advierte de que la contencion de la respuesta no mide la calidad del resumen ni la exactitud factual.
- Uso restringido a pasajes cortos en ingles; no hay datos sobre otros idiomas ni sobre pasajes largos.
- Es una instantanea de investigacion experimental; la model card indica que se requiere evaluacion independiente adicional antes de desplegarlo.
- No se documentan sesgos conocidos, pero el entrenamiento deriva de SQuAD v1.1 y de pasajes de Wikipedia, con los sesgos propios de esa fuente.
- Riesgo de alucinacion: no aplica en el sentido generativo, ya que el modelo selecciona una frase existente del pasaje; el riesgo es seleccionar una frase incorrecta cuando el solapamiento lexico engana.
- Restricciones de licencia: los parametros estan bajo CC BY-SA 4.0, lo que obliga a mantener los avisos de atribucion y a compartir bajo la misma licencia las obras derivadas; el codigo de Novetic usa Apache 2.0.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El repositorio figura con 0 descargas y 0 likes, sin pipeline declarado, lo que refleja su caracter de publicacion inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novetic/recall-r1
- SQuAD Explorer (Rajpurkar, Zhang, Lopyrev y Liang): https://rajpurkar.github.io/SQuAD-explorer/
- Fichero de licencia de pesos citado en la model card: WEIGHTS-LICENSE.txt (incluido en el repositorio del modelo)
