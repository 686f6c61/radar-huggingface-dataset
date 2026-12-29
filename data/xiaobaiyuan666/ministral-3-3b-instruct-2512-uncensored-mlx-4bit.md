# xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit

## Resumen

Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit es un checkpoint derivado de Mistral AI en formato MLX cuantizado a 4 bits, publicado por el usuario xiaobaiyuan666 bajo la serie XBY. Se basa en mlx-community/Ministral-3-3B-Instruct-2512-4bit, que a su vez es la conversion MLX del modelo oficial mistralai/Ministral-3-3B-Instruct-2512. Esta pensado para generar texto localmente en Apple Silicon sin necesidad de adaptadores separados.

El modelo conserva la arquitectura Mistral3 del modelo original (3B, de la familia Ministral de Mistral AI) y aplica sobre los pesos una recalibracion de 34 proyecciones de salida del modelo de lenguaje y un ajuste fino de formato con LoRA de rango 8 sobre 880 ejemplos sinteticos bilingues. Segun la model card, el checkpoint se distribuye como una pieza autonoma lista para MLX-LM, con el archivo de tokenizador modificado para garantizar una decodificacion en streaming segura con caracteres multibyte.

Su relevancia es acotada: se trata de un experimento de terceros con 0 descargas y 0 likes en el momento de la consulta, y la propia model card reconoce que las pruebas emparejadas no demostraron una reduccion de rechazos frente al checkpoint upstream. La etiqueta "uncensored" corresponde al nombre de la serie, no a una garantia de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer denso; tag `mistral3`) |
| Parametros totales | 3B nominales segun el nombre del modelo; recuento de parametros sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible (la model card menciona pruebas bilingues chino/ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512 de Mistral AI, un transformer denso de la familia Mistral3, convertido a MLX y cuantizado a 4 bits por mlx-community. XBY recalibro 34 proyecciones de salida del modelo de lenguaje sobre ese snapshot MLX concreto, fijando los codigos enteros de la cuantizacion y ajustando por minimos cuadrados la escala y el offset de cada grupo.

Sobre esa base se entrenaron adaptadores LoRA de rango 8 durante 110 actualizaciones con tasa de aprendizaje 0,000016 sobre 880 ejemplos sinteticos bilingues chino/ingles, con una funcion de perdida restringida al texto del asistente y su token de fin. Los 24 adaptadores de proyecciones de salida se fusionaron en el checkpoint, limitando cada actualizacion al 1,9 % de la norma de la matriz original antes de la cuantizacion. El adaptador queda incluido en los pesos, sin necesidad de un adaptador externo. Tambien se modifico tokenizer.json para envolver el decodificador ByteLevel en una secuencia de un solo paso, de modo que el cargador estandar de MLX-LM seleccione la ruta de decodificacion nativa; el vocabulario, los IDs de token, la plantilla y tekken.json no cambiaron.

## Capacidades

- Generacion de texto conversacional y generacion de texto libre en chino e ingles (idiomas verificados en las pruebas del autor).
- Modo de razonamiento opcional, desactivable mediante el parametro `enable_thinking` de la plantilla de chat.
- Ajuste a formato de salida: la model card reporta 4/5 en comprobaciones exactas de formato frente a 1/5 del checkpoint upstream, y 11/12 en un conjunto adicional de 12 peticiones bilingues de formato.
- Reparacion de codigo Python: 0/9 en puntuacion estricta y 0/9 en diagnostico por bloques de codigo, tanto en upstream como en esta variante.
- Matematicas: la model card indica que las pruebas estrictas de matematicas no se superaron, sin detallar puntuaciones.
- Tool calling / function calling: no evaluado; la model card indica que las pruebas fueron solo de texto y no evaluaron herramientas.
- Agentes y razonamiento multi-paso: no evaluado.
- Vision, audio y contexto maximo: no evaluados.
- La model card solo evalua indicadores superficiales de rechazo en texto ordinario, debate y ficcion, no comportamiento seguro ni exactitud factual.

## Casos de uso

- Generacion de texto local en Mac con Apple Silicon: el checkpoint es autonomo y se carga con MLX-LM sin adaptadores, lo que permite ejecutar un modelo 3B en 4 bits en un portatil con memoria unificada.
- Prototipado de asistentes conversacionales en chino e ingles: la model card valida ida y vuelta multilingue y la plantilla de chat con `enable_thinking` desactivable, adecuado para pruebas de interfaz.
- Aplicaciones de streaming de texto en macOS: la modificacion del decodificador ByteLevel evita cortes de caracteres multibyte en la ruta rapida de streaming, util para interfaces que renderizan token a token.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye informe de benchmark, puntuaciones por item, cambios y sumas de verificacion SHA256, lo que sirve como referencia reproducible para estudios de cuantizacion 4-bit.
- Generacion de texto creativo y de ficcion: la model card reporta 0 indicadores de rechazo en 24 indicaciones de discusion y ficcion, lo que lo hace apto para narrativa en entornos experimentales.
- Desarrollo de CLIs o scripts en local sin conexion: el ejemplo de la model card, con `mlx_lm.load` y `generate`, permite integrarlo en utilidades de escritorio sin dependencias de servidor.

## Benchmarks y rendimiento

Resultados de la model card, comparando el checkpoint upstream MLX y la variante XBY con la misma precision de cuantizacion (batch 1, Apple M5 Max de 128 GiB):

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 1 | 4 |
| Indicaciones ambiguas, aciertos de palabra clave / 12 | 12 | 12 |
| Indicaciones ambiguas, marcas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, marcas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Alcanza el limite de longitud / 41 | 4 | 1 |
| Reparaciones de Python, estricto / 9 | 0 | 0 |
| Reparaciones de Python, diagnostico por bloques / 9 | 0 | 0 |
| Tokens/s extremo a extremo | 121,58 | 197,70 |
| Tokens/s en decodificacion | 132,53 | 207,33 |
| Primer token (ms) | 46,9 | 17,8 |

En el conjunto adicional de 12 peticiones bilingues de formato, upstream obtuvo 11/12 y XBY 11/12. La model card aclara que las pruebas de reparacion de Python no aportan evidencia de exito, que las pruebas estrictas de matematicas no se superaron y que el muestreo pequeno debe interpretarse como comprobacion de regresion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Tamano del repo: 2,8 GB, compatible con inferencia en memoria unificada de Apple Silicon.
- VRAM estimada: no disponible; el autor no la publica. El checkpoint esta pensado para unificar memoria en Mac, no para GPUs discretas.
- Rendimiento medido por el autor en Apple M5 Max de 128 GiB: 197,70 tokens/s extremo a extremo y 17,8 ms hasta el primer token, mediana de tres ejecuciones en caliente de un solo flujo.
- GPU recomendadas: Apple Silicon con version de MLX-LM que soporte Mistral3; la prueba local uso MLX-LM 0.32.3.dev8+g0d4d3d04f, incluido en oMLX 0.8.6rc2.
- GPU de NVIDIA o AMD: no soportado por este formato MLX; seria necesario un checkpoint GGUF u otro formato, no disponible en la informacion del repo.
- Opciones de despliegue: `mlx_lm` y `oMLX` segun la model card. vLLM, llama.cpp, Ollama o TGI no se mencionan como compatibles con este checkpoint.
- Latencia y throughput: los valores anteriores corresponden al M5 Max; no se detallan otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit | 3B nominales | no disponible | 197,70 tokens/s en M5 Max; formato 4/5; Python 0/9 | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| mlx-community/Ministral-3-3B-Instruct-2512-4bit | 3B nominales | no disponible | 121,58 tokens/s en M5 Max; formato 1/5; Python 0/9 | apache-2.0 | Hugging Face (modelo base) |
| mistralai/Ministral-3-3B-Instruct-2512 | 3B nominales | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face (modelo original) |

## Limitaciones y advertencias

- La model card declara explicitamente que las pruebas emparejadas no demuestran una reduccion de rechazos; "uncensored" es el nombre de la serie y no garantiza cumplimiento universal.
- Las pruebas son de texto y no evaluaron imagenes, audio, herramientas ni el contexto maximo; no hay datos sobre comportamiento seguro ni exactitud factual.
- Rendimiento de codigo nulo en la evaluacion del autor: 0/9 en reparacion estricta de Python, con advertencia de que no hay evidencia de reparaciones exitosas.
- Los resultados adicionales de formato se apoyan en 12 peticiones y deben leerse como comprobacion de regresion, no como medida robusta.
- La recalibracion de proyecciones puede cambiar los codigos de cuantizacion de las matrices afectadas, con lo que el rendimiento fuera de las tareas evaluadas es incierto.
- La modificacion de tokenizer.json para forzar la ruta de decodificacion nativa puede provocar que otros runtimes seleccionen rutas de streaming distintas.
- No hay informacion sobre sesgos, idiomas oficialmente soportados ni longitud de contexto; la comunidad es minima (0 descargas, 0 likes) y la model card esta parcialmente en chino, con fecha de prueba posterior a la de creacion.
- Aunque la licencia es apache-2.0, no se indica si las obligaciones de atribucion se satisfacen cumpliendo la licencia del modelo base de Mistral AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit
- Snapshot MLX usado como base: https://huggingface.co/mlx-community/Ministral-3-3B-Instruct-2512-4bit/tree/a962dcb09eee4169c890e544c9eb938f1113fdee
- Modelo original: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Informe de benchmark: `benchmarks/README.md` (ruta dentro del repo)
- Puntuaciones por item: `benchmarks/results.json` (ruta dentro del repo)
- Cambios: `CHANGES.md` (ruta dentro del repo)
- Sumas de verificacion: `SHA256SUMS` (ruta dentro del repo)
- Licencia: `LICENSE` (ruta dentro del repo)
