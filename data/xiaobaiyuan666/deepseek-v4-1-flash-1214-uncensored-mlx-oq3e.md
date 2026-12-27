# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e es una cuantizacion del modelo DeepSeek V4.1 Flash 1214 (una variante "uncensored" del modelo base de DeepSeek) empaquetada para Apple Silicon, con un total de 112.059.295.538 parametros segun los metadatos del Hub y un repositorio de 381,2 GB repartido en 65 shards. El autor del paquete es el usuario xiaobaiyuan666, que aplica su modificacion "XBY Uncensored" sobre el checkpoint oQ3e-mtp de mlx-community y lo comienza en formato MLX con safetensors, o bien que incluya el tokenizador?

Sigo: incluye vision, Engram, pesos MTP y el tokenizador completo.

El modelo es una mezcla de expertos (MoE) multimodal de pipeline image-text-to-text, con licencia MIT y soporte declarado de chino e ingles. Su relevancia practica es que permite ejecutar un modelo de mas de 110.000 millones de parametros en Mac con chip de la serie M mediante cuantizacion oQ3e y descarga de expertos a SSD, algo que con pesos completos en precision nativa seria inviable en memoria unificada de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal; incluye pesos de vision, Engram y MTP |
| Parametros totales | 112.059.295.538 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e (MLX); 54 proyecciones empaquetadas en grupos afines de 8 bits de tamano 64 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, 65 shards, 381,2 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos multimodal con modulos adicionales de vision (procesamiento image-text-to-text), "Engram" y MTP (multi-token prediction). La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original.

El paquete especifico presentado aqui parte del checkpoint cuantizado oQ3e-mtp publicado por mlx-community y sustituye 54 proyecciones procedentes de la variante XBY Uncensored, en la que el autor afirma haber editado pesos. Las 54 proyecciones editadas se empaquetan en grupos afines de 8 bits de tamano 64; el resto de tensores y el esquema de cuantizacion se mantienen identicos al checkpoint base. El autor indica haber comparado los 27 shards editados contra los bytes originales y de reemplazo. La configuracion y el informe de cuantizacion conservan unicamente los nombres de fichero de las dos rutas de calibracion; los datos de calibracion no se publican.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Capacidad multimodal: entrada de imagen y texto (pipeline image-text-to-text), con pesos de vision incluidos en el checkpoint.
- Soporte de tool calling y generacion de argumentos de herramientas: en las pruebas del autor, la categoria "argumentos de herramientas" obtiene 5/5.
- Generacion de codigo (Python) y resolucion de problemas aritmeticos (5/5 en la categoria de aritmetica).
- Recuperacion y busqueda ("retrieval"): 5/5 en las pruebas del autor.
- Capacidades de razonamiento en multiples pasos y planificacion de agentes: no detalladas en la model card, aunque el checkpoint incluye pesos MTP que podrian habilitar decodificacion especulativa (desactivada en las pruebas publicadas).
- Modo "uncensored": se han eliminado o relajado las restricciones de rechazo del modelo original, aunque la model card advierte explicitamente de que el modelo aun puede rechazar peticiones.

## Casos de uso

- Atencion al cliente monolingue en chino e ingles: el modelo gestiona conversaciones jerarquicas? Perdon, multi-turno; en el test de "chinese explanation" obtuvo 7,60 token/s en M5 Max, mas que suficiente para respuestas de chat concatenadas en el tiempo de turno. La model card no indica la longitud de contexto disponible.
- Extraccion estructurada con tool calling: puede usarse como generador de argumentos para llamadas a APIs externas, un punto reforzado por el resultado 5/5 en "tool arguments".
- Generacion de codigo Python: adecuado para autocompletado y generacion de scripts en entornos de desarrollo locales sobre Mac, con una velocidad medidas de 5,89 token/s en M5 Max 128 GiB.
- Analisis de imagenes con descripcion textual: al soportar image-text-to-text, sirve para etiquetado de imagenes, descripcion automatica de capturas de pantalla o extraccion de texto de fotografias.
- Prototipado de investigadores que necesitan ejecutar un modelo MoE de mas de 110.000 millones de parametros en un solo Mac sin depender de nubes, gracias a la descarga de expertos a SSD.
- Recuperacion y respuesta sobre bases documentales (RAG): la prueba de "retrieval" 5/5 indica utilidad en tareas de identificacion de informacion en contexto, si bien la longitud de contexto exacta no se documenta.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye benchmarks, JSON de resultados y sumas SHA256, lo que lo hace util como objeto de estudio para comparar oQ3e con otros esquemas de cuantizacion MLX.

## Benchmarks y rendimiento

El autor publica pruebas de "smoke" en Apple M5 Max con 128 GiB, con resultado 5/5 en aritmetica, chino, recuperacion, argumentos de herramienta e imagen. Tambien publica tasas de generacion:

| Metrica | Valor |
|---|---:|
| Metal decodificacion, mediana de 3 | 13,55 token/s |
| Latencia del primer token, mediana de 3 | 1319,66 ms |
| Generacion de explicacion en chino (una vez) | 7,60 token/s |
| Generacion de Python (una vez) | 5,89 token/s |
| Memoria pico MLX | 28,43 GiB |

Estas pruebas se realizaron con el modelo cargado en oMLX 0.8.6rc2, con Engram y descarga de expertos MoE a SSD, proporcion residente de 6,25% (24/384) expertos por capa y decodificacion especulativa desactivada. Las velocidades son "direct Metal", sin contar el HTTP ni la tokenizacion del prompt; cada iteracion de conteo genera 64 tokens. No se evaluaron conversaciones largas, concurrencia, tasa de correccion en codigo ni tasa de rechazo.

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 381,2 GB en disco; con el 6,25% de expertos residentes (24/384) la prueba reporta un pico de 28,43 GiB de memoria MLX. Para cargar el modelo con todas las capas residentes haria falta memoria unificada suficiente para albergar el checkpoint completo, lo que no cabe en equipos de consumo.
- GPU recomendadas: Apple M5 Max con 128 GiB es el unico hardware donde el autor ha reportado datos medidos. No se han publicado pruebas en A100, H100 ni RTX 4090; al estar en formato MLX, la ejecucion esta restringida a Apple Silicon.
- Cabe en GPU de consumo: si, en Mac con chip de la serie M y memoria unificada suficiente para alojar los expertos residentes configurados; no hay datos de unos requisitos minimos verificados.
- Opciones de despliegue: oMLX 0.8.6rc2 (configuracion recomendada: Engram y SSD offload para expertos MoE activados, proporcion residente 6,25%, DSpark/MTP desactivados). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX.
- Latencia y throughput: 13,55 token/s en decodificacion directa Metal, 1319,66 ms de latencia de primer token en M5 Max 128 GiB; no hay datos para otros equipos ni concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e | 112.059.295.538 | no disponible | MIT | Hugging Face (repositorio MLX) |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ3e-mtp | no disponible | no disponible | no disponible | Hugging Face (repositorio MLX) |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | Hugging Face (pesos completos) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (modelo original) |

Los tres modelos comparables mencionados corresponden al linaje directo del checkpoint: el base sin modificar, la variante "uncensored" de pesos completos del mismo autor y la cuantizacion oQ3e-mtp original de mlx-community. No se dispone de datos de parametros, contexto ni licencia de cada uno en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento no validado: el autor advierte que no se han evaluado conversaciones largas, concurrencia, correccion de codigo ni tasa de rechazo; las metricas publicadas son de un test de 64 tokens por iteracion.
- El modelo puede rechazar peticiones, cometer errores o generar contenido inseguro; el nombre "Uncensored" no garantiza que toda instruccion vaya a responderse.
- Sesgos: no se documenta la composicion del dataset ni el proceso de entrenamiento del modelo original, por lo que no hay evaluacion publicada de sesgos.
- Riesgo de alucinacion: no hay evaluacion de fidelidad factual; el autor pide verificar la informacion importante de forma independiente.
- Idiomas: solo se declaran soporte de chino e ingles; el comportamiento en castellano u otros idiomas no esta verificado.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial, pero el repositorio derivado hereda las condiciones del modelo original, cuyos terminos de uso no se listan en la informacion disponible.
- Requisitos de hardware: el checkpoint de 381,2 GB no cabe en GPU de consumo convencionales; el despliegue documentado depende exclusivamente de Apple Silicon con oMLX y offload a SSD, lo que implica degradacion en equipos con menos memoria.
- Los datos de calibracion de la cuantizacion solo conservan nombres de fichero como referencia; la reproducibilidad exacta de la cuantizacion no esta completamente documentada.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e
- Informe de rendimiento en M5 Max: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e/blob/main/benchmarks/M5-Max.md
- Datos de prueba en JSON: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e/blob/main/benchmarks/results.json
- Sumas de verificacion: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ3e/blob/main/LICENSE
- Variante XBY Uncensored: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Repositorio base mlx-community oQ3e-mtp: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ3e-mtp
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
