# savealamb/Qwen3.5-4B-Trimmed-Q3_K_M

## Resumen
Qwen3.5-4B-Trimmed-Q3_K_M es una cuantizacion GGUF en formato Q3_K_M de Qwen/Qwen3.5-4B, publicada por el usuario savealamb. La model card indica que se trata de un derivado independiente en el que se ha eliminado el codificador de vision y la capa auxiliar de prediccion multi-token del modelo original, conservando unicamente el modelo de lenguaje, que se convirtio a F16 y luego se cuantizo a Q3_K_M.

El resultado es un archivo de 2,30 GB (tamano del repo 2,3 GB) con 4.205.751.296 parametros segun los metadatos del Hub. Esta pensado para generacion de texto local con llama.cpp o aplicaciones compatibles, con tokenizer y plantilla de chat embebidos, y un contexto inicial recomendado de 2.048 tokens.

Su relevancia practica es la de permitir ejecutar un modelo de la familia Qwen3.5 en equipos modestos, incluidos portatiles sin GPU dedicada, a costa de renunciar a la parte multimodal y a la capa de prediccion multi-token. La licencia Apache 2.0 y la disponibilidad de pesos GGUF facilitan su integracion en herramientas de desarrollo local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B, sin codificador de vision ni capa auxiliar de prediccion multi-token) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; se recomienda empezar con 2.048 tokens |
| Tipos de cuantizacion | Q3_K_M (archivo GGUF de 2,30 GB); el proceso partio de F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base. Lo que se especifica es que esta version es un derivado cuantizado: se omitio el codificador de vision y la capa auxiliar de prediccion multi-token, se convirtio el modelo de lenguaje a F16 y se cuantizo a Q3_K_M usando 20 fragmentos de calibracion de 512 tokens cada uno. Los metadatos de calibracion se eliminaron del archivo final.

No se indica que haya entrenamiento adicional ni edicion de comportamiento: el autor afirma que es el modelo original sin cambios de entrenamiento. La verificacion reportada incluye la conservacion de los 378 tensores, el tokenizer y la plantilla de chat byte a byte, la carga con validacion de tensores en llama.cpp build 12870 sobre CPU Linux y dos pruebas cortas (una aritmetica y otra de capitales) que pasaron. Tambien se publica el SHA-256 del archivo GGUF.

## Capacidades
- Generacion de texto conversacional con plantilla de chat embebida (comprobada con y sin mensaje de sistema).
- Razonamiento basico y matematicas elementales: la model card reporta dos pruebas cortas superadas (aritmetica y capitales).
- Respuesta a preguntas de opcion multiple, evaluada en un subconjunto de ARC-Challenge.
- Soporte de modo de razonamiento desactivable mediante el parametro `--reasoning off` en llama.cpp.
- Capacidades de vision: no disponibles en esta version (se omitio el codificador de vision).
- Prediccion multi-token auxiliar: no disponible (capa eliminada).
- Tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Generacion de texto local en portatiles sin GPU: el archivo de 2,30 GB cabe en memoria RAM convencional y se ejecuta con llama-cli o aplicaciones compatibles con llama.cpp, usando un contexto inicial de 2.048 tokens.
- Chat conversacional embebido en aplicaciones de escritorio: la plantilla de chat y el tokenizer estan embebidos, lo que simplifica la integracion sin dependencias externas de tokenizacion.
- Prototipado rapido de asistentes: util para validar prompts y flujos conversacionales antes de migrar a una cuantizacion mayor o al modelo base completo.
- Clasificacion y respuesta a preguntas de opcion multiple: la evaluacion en ARC-Challenge (88/100 en las primeras 100 preguntas) sugiere un uso viable en tareas de seleccion de respuesta unica con salida restringida a una letra.
- Entornos con restricciones de conectividad o privacidad: al ejecutarse en local con llama.cpp, no requiere enviar datos a servicios externos.
- Educacion y experimentacion: permite estudiar el efecto de la cuantizacion Q3_K_M frente a F16 en un modelo de ~4.200 millones de parametros.
- Inferencia en CPU: el autor verifico la carga y el formateo de chat en llama.cpp build 12870 sobre Linux CPU, lo que respalda su uso en servidores sin acelerador.

## Benchmarks y rendimiento
La unica evaluacion publicada en la model card es la siguiente:

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 100 preguntas, opcion multiple) | 88/100 | llama.cpp en CPU, thinking desactivado, respuestas restringidas a una letra |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que la prueba mide una tarea estrecha y que la cuantizacion puede alterar las respuestas. Tampoco hay mediciones de velocidad ni de consumo de bateria en telefono.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el archivo GGUF ocupa 2,30 GB; hay que anadir memoria para el runtime y la cache KV, por lo que se recomienda disponer de al menos 3-4 GB libres.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo verifico ejecucion en CPU Linux.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; por tamano del archivo, cualquier GPU con 4 GB o mas de VRAM podria alojarlo, pero no hay datos de rendimiento.
- Opciones de despliegue: llama.cpp (verificado en build 12870) y aplicaciones compatibles con GGUF; el tag `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput: no disponible; no se han publicado mediciones de velocidad.

## Comparativa con modelos similares
No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B (licencia Apache 2.0, pesos completos con codificador de vision y capa de prediccion multi-token), frente al cual esta version reduce el tamano a 2,30 GB en Q3_K_M a cambio de eliminar esas componentes. No hay datos de benchmarks ni de contexto para establecer comparaciones con otras alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.5-4B-Trimmed-Q3_K_M | 4.205.751.296 | no disponible (recomendado 2.048) | Apache 2.0 | GGUF Q3_K_M |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias
- La cuantizacion Q3_K_M es agresiva y puede degradar la calidad de las respuestas respecto al modelo en F16; el autor lo advierte explicitamente.
- Se han eliminado el codificador de vision y la capa auxiliar de prediccion multi-token, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- La unica evaluacion publicada es un subconjunto de 100 preguntas de ARC-Challenge con condiciones muy restringidas (thinking desactivado, respuesta de una letra); no es representativa del rendimiento general.
- No hay mediciones de velocidad, latencia ni consumo en movil.
- No se especifican los idiomas soportados ni el sesgo del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Contexto recomendado de 2.048 tokens; no se indica la longitud maxima real del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de atribucion y la licencia del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-Trimmed-Q3_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: http://www.apache.org/licenses/
