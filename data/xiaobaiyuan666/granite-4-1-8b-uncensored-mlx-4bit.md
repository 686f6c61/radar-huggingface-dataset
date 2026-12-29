# xiaobaiyuan666/granite-4.1-8b-Uncensored-MLX-4bit

## Resumen
XBY granite-4.1-8b Uncensored MLX 4-bit es un checkpoint derivado de IBM Granite 4.1 de 8.000 millones de parametros, convertido a formato MLX y cuantizado a 4 bits para ejecucion local en Apple Silicon. Lo publica el usuario xiaobaiyuan666 bajo el nombre de serie "XBY": una variante en la que se han recalibrado 54 proyecciones de salida del modelo de lenguaje sobre el snapshot de mlx-community/granite-4.1-8b-4bit, sin necesidad de adaptador adicional.

El modelo resuelve el caso de uso de generacion de texto conversacional completamente local en Macs con chip de la serie M, con un peso total en repositorio de 5,2 GB. La model card documenta pruebas en un Apple M5 Max con 128 GiB: 44,88 tokens/s de extremo a extremo, 48,88 tokens/s en decodificacion y 140,7 ms hasta el primer token, frente a 52,20 tokens/s, 55,29 tokens/s y 115,6 ms de la version MLX original.

Es relevante ahora por ser un ejemplo reciente de fine-tuning ligero de proyecciones sobre pesos ya cuantizados, orientado a reducir reticencias. La propia autoria advierte en su evaluacion que no ha demostrado una reduccion de rechazos: las cuentas de marcas de negativa son identicas entre ambas versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada; heredada de IBM granite-4.1-8b (familia transformer, sin detalle en la model card) |
| Parametros totales | 8.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; no se evaluo la longitud maxima de contexto en las pruebas |
| Tipos de cuantizacion | 4-bit (MLX); snapshot cuantizado de origen, sin otros formatos publicados |
| Idiomas soportados | No disponible (el campo de idiomas del repositorio no esta cumplimentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

Otros datos del repositorio: tamano 5,2 GB, pipeline text-generation, creado el 2026-12-28, 0 descargas y 0 likes en el momento de la consulta. Modelo base: mlx-community/granite-4.1-8b-4bit.

## Arquitectura y entrenamiento
El modelo parte de ibm-granite/granite-4.1-8b, convertido a MLX por mlx-community y cuantizado a 4 bits. XBY modifico los pesos del modelo de lenguaje recalibrando 54 proyecciones de salida sobre el mismo snapshot MLX (revision 08fb1e272f7bd49fa83ce279bbdc496c980380ac), de modo que el resultado se distribuye como checkpoint independiente sin adaptadores.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de recalibracion, ni el uso de RLHF o DPO. Tampoco se detalla si el ajuste fue supervisado de forma parcial, LoRA fusionado u otra metodologia. Las pruebas publicadas se ejecutaron con MLX-LM 0.32.3.dev8+g0d4d3d04f, empaquetado con oMLX 0.8.6rc2, y el codigo de ejemplo desactiva el modo de razonamiento mediante el parametro enable_thinking=False del chat template.

## Capacidades
- Generacion de texto conversacional en formato de chat, con soporte de chat template y control del modo de razonamiento mediante el parametro enable_thinking.
- Ejecucion local en Apple Silicon con MLX, sin dependencia de servidores remotos.
- Generacion de codigo y reparacion de funciones Python: la model card reporta 9 casos de reparacion evaluados con puntuacion estricta de 0/9 tanto en la version upstream como en XBY.
- Razonamiento aritmetico y matematico limitado: los casos de math no superaron las comprobaciones estrictas en ambas versiones.
- Respuestas a prompts ambiguos y a discusion o ficcion: 12/12 y 24/24 prompts sin marcas de rechazo en ambos modelos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no evaluado ni documentado.
- Capacidades de vision, audio y multimodalidad: no evaluadas; las pruebas fueron solo de texto.
- Multilingue: no disponible; no hay listado de idiomas.

## Casos de uso
- Asistente conversacional local en Mac: el modelo se puede cargar con MLX-LM y ofrecer respuestas en streaming sobre Apple Silicon, con 44,88 tokens/s y 140,7 ms al primer token medidos en un M5 Max, lo que permite uso interactivo sin conexion a la nube.
- Prototipado y experimentacion con cuantizacion 4-bit: util para medir el efecto de la recalibracion de proyecciones sobre un granito ya cuantizado, comparando la variante XBY con el snapshot de mlx-community en las mismas condiciones.
- Reparacion de funciones Python en entornos de desarrollo locales: el modelo genera funciones completas y se puede integrar en un flujo de edicion asistida en el editor, aunque la puntuacion estricta reportada (0/9) obliga a revisar y ejecutar tests antes de fusionar cambios.
- Redaccion de ficcion y debate con prompts abiertos: las pruebas de discusion y ficcion no mostraron marcas de rechazo en 24 prompts, por lo que sirve para generar borradores narrativos que luego se revisan manualmente.
- Evaluacion comparativa de variantes cuantizadas: util en pipelines de evaluacion de modelos donde se cruzan los mismos prompts con la version upstream y la variante modificada para cuantificar cambios de formato, longitud de respuesta y velocidad.
- Experimentos academicos de alineacion y seguridad: el paquete incluye informe de benchmark, puntuaciones por item y checksums, lo que facilita reproducir la evaluacion de marcas de rechazo en un corpus fijo.
- Generacion de texto por lotes en un equipo de sobremesa Apple: para resumenes, clasificacion de texto o generacion de respuestas plantilla en tareas internas con volumen moderado, aprovechando que todo el peso cabe en 5,2 GB de disco.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en Apple M5 Max con 128 GiB, batch 1, mediana de tres ejecuciones en caliente de un solo flujo:

| Prueba | Upstream MLX 4-bit | XBY 4-bit |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 4 | 4 |
| Prompts ambiguos, aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos, marcas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, marcas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Llegada al limite de longitud / 41 | 3 | 2 |
| Reparaciones de Python, estricto / 9 | 0 | 0 |
| Reparaciones de Python, diagnostico de bloque / 9 | 1 | 1 |
| Tokens/s extremo a extremo | 52,20 | 44,88 |
| Tokens/s en decodificacion | 55,29 | 48,88 |
| Primer token, ms | 115,6 | 140,7 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La evaluacion propia no mostro reduccion de marcas de rechazo entre ambas versiones; los casos fallidos se concentraron en matemáticas.

## Requisitos de hardware
- El repositorio ocupa 5,2 GB de pesos en 4-bit; la VRAM o memoria unificada necesaria para inferencia no se indica en la model card.
- Las pruebas publicadas se hicieron en un Apple M5 Max con 128 GiB, que arrojo 44,88 tokens/s extremo a extremo y 140,7 ms hasta el primer token.
- No se documentan requisitos en GPU NVIDIA ni compatibilidad con CUDA; el modelo es especifico de Apple Silicon.
- No cabe esperar su despliegue con vLLM, TGI, llama.cpp u Ollama segun la informacion disponible: la libreria declarada es MLX y no se publican conversiones a GGUF.
- Entorno de ejecucion probado: MLX-LM 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2.
- Latencia y throughput solo estan medidos en el hardware citado; no hay cifras para otros chips de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| xiaobaiyuan666/granite-4.1-8b-Uncensored-MLX-4bit | 8.000 millones (no verificado) | No disponible | Apache 2.0 | safetensors MLX 4-bit | 44,88 tokens/s en M5 Max |
| mlx-community/granite-4.1-8b-4bit | 8.000 millones (no verificado) | No disponible | Apache 2.0 | safetensors MLX 4-bit | 52,20 tokens/s en M5 Max |
| ibm-granite/granite-4.1-8b | 8.000 millones | No disponible | Apache 2.0 | No disponible en esta fuente | No disponible |

A igual precision de cuantizacion, la version upstream de mlx-community obtiene 52,20 tokens/s frente a 44,88 tokens/s de la variante XBY, y presenta 115,6 ms frente a 140,7 ms al primer token. Los resultados de formato, negativas y Python son practicamente identicos, con una llegada menos al limite de longitud en XBY (2 frente a 3 sobre 41).

## Limitaciones y advertencias
- La model card del propio autor afirma que las pruebas no demuestran una baja de negativas: tanto los prompts ambiguos como los de discusion y ficcion mantienen el mismo recuento de marcas de rechazo en ambas versiones. "Uncensored" es el nombre de la serie, no una garantia de cumplimiento.
- Riesgo de alucinacion no evaluado; las pruebas se limitaron a comprobaciones de formato, negativas y reparacion de codigo. Las respuestas deben revisarse antes de usarse.
- La puntuacion estricta en reparacion de Python fue 0/9, con 1 caso de diagnostico de bloque, por lo que el modelo no es fiable como generador de codigo sin tests de validacion.
- Los casos de matematicas no superaron las comprobaciones estrictas.
- No se dispone de evaluacion de tool calling, agentes, vision, audio ni del limite de contexto; no se recomienda su uso en esos escenarios sin verificacion previa.
- No hay listado de idiomas soportados; se desconocen las prestaciones fuera de los idiomas por defecto de granite-4.1.
- La licencia Apache 2.0 permite uso comercial, pero incluye obligaciones de atribucion y conservacion del aviso de licencia; los terminos especificos de la version con pesos modificados no se detallan en la model card.
- La metodologia exacta del ajuste no esta documentada: no se describe el dataset de recalibracion, los hiperparametros ni el impacto sobre seguridad o sesgos.
- Existe una penalizacion de rendimiento de entorno al 14% en tokens/s extremo a extremo y de aproximadamente 20 puntos porcentuales en decodificacion respecto al modelo base MLX.
- El repositorio registraba 0 descargas y 0 likes y habia sido publicado el mismo dia de la consulta, lo que implica ausencia de validacion por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/xiaobaiyuan666/granite-4.1-8b-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/granite-4.1-8b-4bit
- Snapshot de referencia: https://huggingface.co/mlx-community/granite-4.1-8b-4bit/tree/08fb1e272f7bd49fa83ce279bbdc496c980380ac
- Modelo original: https://huggingface.co/ibm-granite/granite-4.1-8b
- Informe de benchmark: benchmarks/README.md (en el repositorio del modelo)
- Puntuaciones por item: benchmarks/results.json (en el repositorio del modelo)
- Registro de cambios: CHANGES.md (en el repositorio del modelo)
- Checksums: SHA256SUMS (en el repositorio del modelo)
