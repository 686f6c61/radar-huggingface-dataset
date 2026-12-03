# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

Gemma-4-26B-A4B-MLX-4bit es una cuantizacion en 4 bits del modelo google/gemma-4-26B-A4B, realizada por Xylolabs y publicada en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) de Google con aproximadamente 25.200 millones de parametros totales, del cual esta version omite la torre de vision y conserva unicamente los pesos de texto. La cuantizacion reduce el peso en disco de 50,5 GB (BF16) a 14,5 GB, lo que permite ejecutar el modelo en equipos con memoria unificada de 32 GB o superior.

La relevancia de esta publicacion reside en que hace accesible un modelo MoE de gran tamano en portatiles y estaciones de trabajo Mac sin GPU dedicada, manteniendo una fidelidad razonable respecto a los pesos originales: la divergencia KL media frente a BF16 es de 0,0309 en WikiText-2 y la concordancia top-1 es del 92,9 %, con una tasa de acierto de 6/7 en la comprobacion de respuestas. La model card incluye una tabla comparativa que muestra que esta cuantizacion supera a la version 4-bit publicada por mlx-community en las tres metricas de fidelidad evaluadas.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta orientado a generacion de texto con una ventana de contexto documentada de 32K tokens en la guia de hardware del autor. No se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo base (A4B); pesos de texto unicamente, sin torre de vision |
| Parametros totales | 25.233.053.440 (aprox. 25,2 B) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4 B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta publicacion); existe una variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`), cuantizacion 4-bit |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer con arquitectura de mezcla de expertos, tal como indica el sufijo A4B del nombre, que en la convencion de nomenclatura de Gemma alude a parametros activos por token. Esta version de Xylolabs conserva exclusivamente los pesos de texto y descarta la torre de vision del modelo original, de modo que la inferencia se limita a generacion de texto. La cuantizacion se ha aplicado con la herramienta `tensix-bfp-gptq` del propio autor, segun los enlaces de la model card, y los pesos se empaquetan para `mlx-lm` en su version 0.32.2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base en la informacion proporcionada. La model card se limita a documentar el proceso de conversion y cuantizacion, junto con las metricas de fidelidad frente a los pesos BF16 de Transformers. La version 4-bit fue reconstruida el 2 de diciembre de 2026, mejorando la divergencia KL en WikiText-2 de 0,0665 a 0,0309 y la concordancia top-1 en datos held-out del 88,29 % al 91,69 %.

## Capacidades

- Generacion de texto autoregresiva en formato MLX, orientada a ejecucion local en Apple Silicon.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4, aunque no se detallan capacidades especificas en la model card.
- Soporte de conversaciones multi-turno (la tabla de fidelidad incluye una evaluacion sobre "raw chat").
- Ventana de contexto de 32K tokens segun la guia de hardware del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida; la torre de vision ha sido omitida en esta conversion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de texto local en Mac: el modelo puede ejecutarse con `mlx-lm` en un Mac Studio con 36 GB de memoria unificada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin conexion a servicios externos.
- Procesamiento por lotes de documentos largos: con 32K tokens de ventana se pueden resumir o extraer informacion de informes, contratos o articulos tecnicos en una sola pasada, aprovechando la eficiencia de un MoE con pocos parametros activos.
- Generacion de codigo en entornos de desarrollo para macOS: integrable en editores o scripts locales mediante la CLI de `mlx-lm`, adecuado para autocompletado y explicacion de fragmentos sin enviar codigo a la nube.
- Prototipado de investigacion en aprendizaje automatico: la fidelidad documentada frente a BF16 (KL 0,031, top-1 92,9 %) permite usar la version 4-bit para experimentos exploratorios antes de validar con pesos completos.
- Despliegue en estaciones de trabajo con memoria limitada: al ocupar 14,5 GB, cabe en equipos de 32 GB de memoria unificada, lo que facilita entornos de demostracion o pruebas de concepto en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: la model card incluye metricas de KL y top-1 frente a BF16 y frente a la version de mlx-community, lo que resulta util para decidir entre 4-bit y 8-bit segun el equilibrio entre memoria y calidad.
- Generacion de contenido editorial asistida: redaccion y reescritura de textos largos en local, con la ventaja de privacidad que supone no depender de APIs externas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 de Transformers, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Raw chat KL | Raw chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 26,811 GB | 0,004689 | 97,373 % | 0,004118 | 97,098 % | 0,003810 | 97,255 % | 6/7 |
| MLX 8-bit (mlx-community) | 26,811 GB | 0,004727 | 97,333 % | 0,004451 | 97,059 % | 0,003756 | 97,118 % | 6/7 |
| MLX 4-bit (Xylolabs) | 14,468 GB | 0,030878 | 92,902 % | 0,026823 | 92,961 % | 0,031417 | 91,686 % | 6/7 |
| MLX 4-bit (mlx-community) | 14,468 GB | 0,067097 | 89,824 % | 0,057799 | 90,902 % | 0,068579 | 88,059 % | 6/7 |
| BF16 | 50,466 GB | - | - | - | - | - | - | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 14,5 GB para la version 4-bit; 26,8 GB para la version 8-bit; 50,5 GB para BF16.
- Hardware recomendado segun el autor: Mac Studio M5 Max con GPU de 32 nucleos y 36 GB de memoria unificada para la version 4-bit; Mac Studio M5 Max de 40 nucleos y 48 GB o mas para la version 8-bit; Mac Studio M5 Ultra para configuraciones de 96 GB en adelante.
- Compatibilidad con GPU de consumo: el modelo esta empaquetado para MLX, por lo que esta pensado para Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta publicacion.
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante la CLI `mlx_lm.generate` o su API de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos concretos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 25,2 B (MoE) | 32K | MLX 4-bit, 14,5 GB | Apache 2.0 | Hugging Face, 123 descargas |
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 25,2 B (MoE) | 32K | MLX 8-bit, 26,8 GB | Apache 2.0 | Hugging Face |
| mlx-community MLX 4-bit (referencia en la model card) | 25,2 B (MoE) | no disponible | MLX 4-bit, 14,5 GB | no disponible | Hugging Face |
| google/gemma-4-26B-A4B (BF16) | 25,2 B (MoE) | no disponible | safetensors BF16, 50,5 GB | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos sobre modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad: la concordancia top-1 con BF16 es del 92,9 % en WikiText-2 y del 91,7 % en datos held-out, por lo que no es adecuada cuando se requiere paridad exacta con el modelo original.
- La torre de vision ha sido eliminada; el modelo no procesa imagenes.
- No se documentan los idiomas soportados, por lo que no puede garantizarse un rendimiento multilingue concreto.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la model card.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en GPU NVIDIA sin reconversion.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero NOTICE del repositorio y las condiciones del modelo base de Google antes de un despliegue comercial.
- El numero de descargas (123) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion (2026) y las actualizaciones recientes indican un artefacto joven, con posible inestabilidad en los pesos si se publican nuevas revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria de inferencia: `mlx-lm` 0.32.2 (https://github.com/ml-explore/mlx-lm)
