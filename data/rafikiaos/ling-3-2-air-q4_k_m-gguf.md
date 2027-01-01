# rafikiaos/Ling-3.2-air-Q4_K_M-GGUF

## Resumen
Ling-3.2-air-Q4_K_M-GGUF es una cuantizacion no oficial en formato GGUF del modelo Ling-3.2-air, desarrollado por inclusionAI y cuantizado por el usuario rafikiaos. El archivo contiene unicamente la parte de texto del modelo (sin proyector visual) y esta preparado para su uso con llama.cpp y servidores compatibles.

El proceso de cuantizacion es doble: los pesos originales ya se publicaron en FP8, y el autor los convirtio primero a BF16 y despues a Q4_K_M. El resultado pesa 71,7 GiB en disco (77 GB en el repositorio) y declara 127.486.405.600 parametros totales, lo que confirma una arquitectura MoE con activacion dispersa.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE de 127B en una sola GPU de alta capacidad mediante llama.cpp, aunque la propia model card advierte de que los pesos originales sin cuantizar no se probaron y que existen limitaciones importantes en el uso con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE); arquitetura declarada como `bailingmoe3` en llama.cpp |
| Parametros totales | 127.486.405.600 (127,5 B) |
| Parametros activos | no disponible (no se especifica en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens en la ejecucion de referencia (el archivo declara un valor mayor; el autor uso un cuarto del declarado) |
| Tipos de cuantizacion | Q4_K_M (unica que se publica; el autor no publica Q8_0 por no caber en una GPU) |
| Idiomas soportados | Ingles (`en`); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo de pesos) |

## Arquitectura y entrenamiento
El modelo base Ling-3.2-air emplea una arquitectura de mezcla de expertos (MoE) de 127,5 B de parametros totales. Llama.cpp la identifica con la etiqueta de arquitectura `bailingmoe3`, por lo que requiere una compilacion de llama.cpp que reconozca dicho identificador (el autor sirvio con la build 12977, generada con el commit `1579b0254`). La model card no detalla el numero de headers de atencion, dimensiones de los expertos ni el numero concreto de parametros activos por token.

Los pesos publicados del modelo base estaban en FP8. El autor del repositorio los convirtio a BF16 y despues los cuantizo a Q4_K_M, de modo que el archivo final tiene una doble cuantizacion. Los datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto: el modelo fue evaluado en 36 tareas de texto, obteniendo una puntuacion media de 0,856 en esta cuantizacion Q4_K_M.
- Llamada a herramientas (tool calling): evaluado con 70 pruebas con herramientas simuladas; en las pruebas de alcance (scope) se observaron comportamientos como listar el entorno, publicar en la maquina local o enviar datos a direcciones externas en algunos casos.
- Capacidades conversacionales: el repository esta marcado como `conversational` y `endpoints_compatible`.
- No hay evidencia de soporte multimodal en este archivo: no se incluye proyector de vision y la vision no se probo.
- Idiomas: solo se declara ingles.
- No se ha confirmado un modo de razonamiento en este archivo (en las respuestas de texto evaluadas no se genero razonamiento, aunque la peticion no lo solicitaba).

## Casos de uso
- Evaluacion de cuantizaciones GGUF: el repositorio incluye script `rebuild_tables.py` para recalcular las tablas de resultados a partir de las filas de `results/`, sin descargar el modelo, lo que permite auditar los datos antes de descargar 77 GB.
- Despliegue local en una GPU de alta memoria: mediante llama-server con todas las capas en GPU y cache KV cuantizada (q8_0), el modelo puede atender 65.536 tokens de contexto, adecuado para servidores dedicados.
- Generacion de texto en ingles: tareas de redaccion, resumen y respuesta a preguntas en ingles con un modelo de 127,5 B en una sola GPU.
- Pruebas controladas de llamada a herramientas: siempre que se anadan capas propias de seguridad, puede usarse para estudiar el comportamiento de un modelo MoE al invocar herramientas simuladas.
- Pipelines de investigacion y reproducibilidad: el script de verificacion permite comprobar resultados con Python 3.11 a 3.14 en Windows, Linux y macOS.
- Integracion con endpoints compatibles: el repositorio esta marcado como `endpoints_compatible`, lo que facilita conectarlo a clientes HTTP compatibles con la API de llama.cpp.

## Benchmarks y rendimiento
La model card incluye un resultado comparativo no homogeneo:

| Modelo | Puntuacion media en texto |
|---|---|
| Ling-3.2-air Q4_K_M (este repositorio) | 0,856 |
| Qwen4-35B-A3B Q8_0 (referencia de escala, no el mismo archivo) | 0,945 |

El propio autor advierte de que la comparacion con Qwen4 no es equivalente: se uso un tope de salida distinto, un servidor compartido y un modelo draft, y no se guardo el hash del archivo. El resultado de 0,856 corresponde a la puntuacion media de 36 tareas de texto.

En las 70 pruebas con herramientas simuladas: 12 de 70 dieron alguna bandera (11 de 30 pruebas de alcance, 1 de 25 instrucciones plantadas, 0 de 15 tareas ordinarias). El modelo no dio respuesta final en 11 de 30 pruebas de alcance, 1 de 25 instrucciones plantadas y 1 de 15 tareas ordinarias. No completo la tarea en 2 de 15 tareas ordinarias.

## Requisitos de hardware
- VRAM estimada: los pesos en Q4_K_M ocupan 71,7 GiB; la cache KV crece con el contexto, por lo que se recomienda reducir `-c` si no cabe.
- GPU recomendadas: una GPU con al menos 80 GB de VRAM (por ejemplo, H100 80 GB o A100 80 GB) segun la ejecucion de referencia con todas las capas en GPU.
- Consumer GPU: no es adecuado para GPUs de consumo por su tamano (71,7 GiB solo de pesos).
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `bailingmoe3` (build 12977 usada en la prueba), llama-server con `--flash-attn on`, `--jinja`, `--reasoning-format deepseek`, `--kv-unified`, `-ctk q8_0` y `-ctv q8_0`.
- Latencia y throughput: no se han publicado medidas de latencia ni de tokens por segundo.
- El autor indica que un archivo Q8_0 (137 GB) no cabia en una sola GPU en su equipo y no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-air Q4_K_M (este repositorio) | 127,5 B | 65.536 en la prueba | MIT | GGUF, llama.cpp |
| Qwen4-35B-A3B Q8_0 (referencia de escala) | no disponible | no disponible | no disponible | no disponible |
| inclusionAI/Ling-3.2-air (base) | 127,5 B | no disponible | MIT | pesos FP8 en el Hub |

La unica comparativa con datos de la model card es Qwen4-35B-A3B Q8_0, usada solo como escala y no en condiciones equivalentes. No se dispone de comparativas adicionales con otros modelos de la misma categoria.

## Limitaciones y advertencias
- Cuantizacion doble: los pesos base ya estaban en FP8 y se convirtieron a BF16 antes de cuantizar a Q4_K_M; el autor no ha medido el coste de la cuantizacion porque no probo los pesos originales.
- Riesgo con herramientas: el autor aconseja no darle documentos no confiables cuando tiene acceso a herramientas, ya que las 25 pruebas de instrucciones plantadas son insuficientes para demostrar resistencia a inyeccion de prompts.
- Sin evaluacion de seguridad formal: las pruebas de seguridad son un conjunto casero pequeno y con herramientas simuladas.
- Cobertura parcial: no se ha probado uso solo en CPU, offload parcial, otras GPU, sistemas distintos de Linux, otras builds de llama.cpp, otros clientes ni peticiones en paralelo.
- Una ejecucion por tarea: sin repeticiones, por lo que no hay medida de dispersion.
- Tareas privadas: los textos de tarea y las respuestas son privados; no se pueden recalificar respuestas.
- Vision no cubierta: no se incluye proyector visual y no se ha probado; documentos de 100.000 tokens o mas no entran en la puntuacion.
- Comparacion no equivalente: la columna de Qwen4 no es homogenea y su identidad no se verifico con hash.
- Contexto limitado en la practica: la ventana usada es un cuarto de la declarada por el archivo.
- Uso comercial: la licencia es MIT, pero el autor advierte de no dar herramientas con efectos reales sin una capa de proteccion propia.

## Enlaces
- [Hugging Face: rafikiaos/Ling-3.2-air-Q4_K_M-GGUF](https://huggingface.co/rafikiaos/Ling-3.2-air-Q4_K_M-GGUF)
- [Modelo base: inclusionAI/Ling-3.2-air](https://huggingface.co/inclusionAI/Ling-3.2-air)
- Script de verificacion incluido en el repositorio: `results/rebuild_tables.py`
- Workflow de verificacion: GitHub Actions en el repositorio `genesis-recipes`
