# novetic/echo-a1

## Resumen

Novetic Echo a1 es un modelo de reconocimiento de voz muy pequeno publicado por Novetic como version de investigacion 1.0. Su tarea es acotada: recibe una grabacion corta en ingles con un unico digito hablado y devuelve un numero entre cero y nueve. No es un modelo de lenguaje ni un sistema de transcripcion general; es un clasificador de audio especializado.

Tecnicamente, la model card describe una red pequena que extrae caracteristicas espectrales de cuatro segmentos temporales para clasificar un digito aislado. El modelo se distribuye en formato safetensors con codigo de inferencia local propio (no usa Transformers ni un pipeline estandar), y requiere audio WAV mono, PCM de 16 bits a 8 kHz. Los metadatos del Hub indican 27.754 parametros de pesos, lo que lo situa en la categoria de modelos embebidos o de demostracion educativa.

Su relevancia es limitada pero clara: sirve como ejemplo reproducible de un pipeline completo de clasificacion de audio (entrenamiento, evaluacion y distribucion) sobre el Free Spoken Digit Dataset, con resultados documentados tanto con hablantes conocidos como en validacion cruzada por hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena con caracteristicas espectrales de cuatro segmentos temporales (detalle de capas no disponible) |
| Parametros totales | 27.754 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de audio, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles hablado (digitos aislados); otros idiomas no probados |
| Licencia | CC BY-SA 4.0 para los pesos; Apache 2.0 para el codigo de Novetic |
| Formato de pesos | safetensors; inferencia mediante codigo Python local (`model.py`) |
| Entrada | Audio WAV mono, PCM de 16 bits, 8 kHz |
| Salida | Un digito entero de 0 a 9 |

## Arquitectura y entrenamiento

La model card indica que se trata de una red pequena que utiliza caracteristicas espectrales extraidas de cuatro segmentos temporales de la grabacion para reconocer un unico digito hablado en ingles. No se especifican el tipo exacto de capas, el numero de capas ni las dimensiones internas; solo se confirma el total de 27.754 parametros.

El entrenamiento se realizo sobre el Free Spoken Digit Dataset (FSDD) de Zohar Jackson y colaboradores, con licencia CC BY-SA 4.0. Se usaron las grabaciones numeradas 5 a 49 para entrenamiento (2.700 ejemplos) y las numeradas 0 a 4 para test (300 ejemplos), con los mismos seis hablantes en ambos conjuntos. El codigo de entrenamiento procesa los datos directamente desde el ZIP del dataset, verifica la integridad de los datos y no sobrescribe pesos existentes. Las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU. No se menciona uso de RLHF, DPO ni tecnicas de aumentacion de datos.

## Capacidades

- Clasificacion de un unico digito hablado en ingles (0-9) a partir de una grabacion corta.
- Inferencia local sin servicio hospedado ni clave de API.
- Funcion `predict("digit.wav")` en Python como interfaz principal.
- No soporta transcripcion de frases ni audio continuo.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo de razonamiento ni capacidades multimodales mas alla del audio.
- No hay soporte multilingue documentado; el modelo asume ingles.

## Casos de uso

- Clasificacion de digitos en formularios telefonicos: el modelo puede procesar respuestas de un solo digito grabadas en llamadas de atencion al cliente, siempre que el audio se convierta a WAV mono de 16 bits a 8 kHz antes de la inferencia.
- Prototipado educativo de pipelines de audio: sirve como ejemplo completo y reproducible de entrenamiento, evaluacion y despliegue de un clasificador de voz sobre FSDD, con codigo y datos enlazados.
- Pruebas de integracion en sistemas embebidos: con 27.754 parametros, el modelo es viable en dispositivos con recursos muy limitados para tareas de reconocimiento de comandos numericos.
- Validacion de tecnicas de extraccion de caracteristicas espectrales: el diseno en cuatro segmentos temporales permite estudiar el impacto de la segmentacion en la precision de clasificacion.
- Benchmark interno de robustez por hablante: los resultados de validacion cruzada (217/300, 72,3%) permiten usar el modelo como referencia para comparar estrategias de generalizacion entre hablantes.
- Filtro de entrada en sistemas de menu por voz: puede utilizarse como primer nivel para detectar si una respuesta es un digito valido antes de pasar a un reconocedor de voz completo.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Test con hablantes conocidos (300 ejemplos) | 291/300 correctos (97%), macro F1 0,970 |
| Linea base "siempre predecir un digito" | 30/300 correctos |
| Validacion cruzada por hablante (6 reentrenamientos, 5 clips por digito del hablante excluido) | 217/300 correctos (72,3%); rango individual 25 a 46 de 50 |

Los resultados de validacion cruzada corresponden a la receta de entrenamiento, no a los pesos distribuidos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con 27.754 parametros, la inferencia cabe en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; las ejecuciones de referencia se hicieron en CPU con dos hilos de OpenBLAS y OpenMP.
- Cabe en cualquier GPU consumer y en hardware embebido.
- Opciones de despliegue: inferencia local mediante `model.py` y `requirements.txt` en un entorno Python 3.12 aislado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del entorno de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novetic Echo a1 | 27.754 | Clasificacion de digitos aislados en ingles | no aplica | CC BY-SA 4.0 (pesos), Apache 2.0 (codigo) | Hugging Face, inferencia local |
| Whisper (variantes pequenas) | millones | Transcripcion de voz multilingue | 30 s de audio | MIT (segun variante) | Hugging Face, Transformers |
| wav2vec 2.0 (variantes base) | millones | Reconocimiento de voz | variable | MIT (segun variante) | Hugging Face, Transformers |

No se dispone de comparativas directas publicadas para este modelo. Las alternativas de la tabla son categorias generales de reconocimiento de voz, no equivalentes en alcance ni tamano.

## Limitaciones y advertencias

- El modelo siempre devuelve un digito, incluso ante silencio o voz no relacionada; no detecta entradas invalidas.
- No puede transcribir frases ni audio continuo; solo digitos aislados.
- La evaluacion con hablantes nuevos es limitada: 72,3% en validacion cruzada por hablante frente al 97% con hablantes conocidos.
- Otros idiomas distintos del ingles no han sido probados.
- La licencia CC BY-SA 4.0 de los pesos obliga a mantener la atribucion al dataset FSDD y a compartir obras derivadas bajo la misma licencia.
- No hay demo hospedada ni pipeline de Transformers; el uso requiere revisar y ejecutar codigo local.
- El modelo es una version de investigacion 1.0; no hay garantias de mantenimiento ni soporte.
- El repo del Hub muestra un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o son muy pequenos; conviene verificar los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/echo-a1
- Archivos del modelo: https://huggingface.co/novetic/echo-a1/tree/main
- Notas de version: https://huggingface.co/novetic/echo-a1/blob/main/RELEASE_NOTES.md
- Free Spoken Digit Dataset: https://github.com/Jakobovski/free-spoken-digit-dataset/tree/26eb9aaf76e81b692f806f9140c2d2777410d7a1
- Descarga del dataset (ZIP): https://codeload.github.com/Jakobovski/free-spoken-digit-dataset/zip/26eb9aaf76e81b692f806f9140c2d2777410d7a1
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
