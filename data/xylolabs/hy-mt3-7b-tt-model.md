# Xylolabs/Hy-MT3-7B-tt-model

## Resumen

Hy-MT3-7B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de generacion de texto tencent/Hy-MT3-7B (7.000 millones de parametros, licencia Apache-2.0) sobre aceleradores Tenstorrent Blackhole, en concreto sobre una tarjeta P150. No es un modelo nuevo entrenado desde cero, sino un bundle de scripts, manifiesto de configuracion y pesos cuantizados que adapta el modelo base de Tencent al ecosistema tt-model-manager, tensix-runner y tensix-kernels de Xylolabs, utilizando el stack TT-NN (ttnn==0.83.0) y un servidor HTTP compatible con la API de OpenAI.

Su relevancia reside en que amplia la disponibilidad de modelos de 7.000 millones de parametros fuera del ecosistema habitual de GPU NVIDIA/AMD, ofreciendo una ruta de despliegue reproducible en hardware Tenstorrent con pesos bfp8-packed de 8,48 GB. El bundle expone un servidor de inferencia monousuario con longitud maxima de contexto configurada en 4224 tokens y soporta tool calling, con correcciones recientes orientadas a agentes de programacion.

La ficha se centra en el paquete de despliegue publicado en Hugging Face, ya que la model card original del modelo base tencent/Hy-MT3-7B no esta incluida en la informacion disponible; los datos de arquitectura, entrenamiento e idiomas del modelo base se indican como no disponibles cuando no aparecen en el material consultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de tencent/Hy-MT3-7B; detalles internos no disponibles) |
| Parametros totales | 7.000 millones (según denominacion Hy-MT3-7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8-packed (8,48 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Apache-2.0; pesos: licencia del modelo base Apache-2.0) |
| Formato de pesos | bfp8-packed, cargados desde Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix (revision 32e058888d17) |

## Arquitectura y entrenamiento

El modelo subyacente es tencent/Hy-MT3-7B, un modelo de generacion de texto de 7.000 millones de parametros desarrollado por Tencent y publicado con licencia Apache-2.0. El paquete Hy-MT3-7B-tt-model no entrena el modelo: reempaqueta los pesos en formato bfp8-packed y los ejecuta sobre un chip Blackhole P150 mediante los kernels Tensix de Xylolabs (tensix-runner y tensix-kernels, con commits fijados en install.sh) y la capa TT-NN 0.83.0.

El despliegue se realiza a traves de un servidor HTTP compatible con OpenAI con un limite de una secuencia simultanea (max_num_seqs = 1) y longitud maxima de modelo de 4224 tokens. El rendimiento escala con el numero de chips Blackhole: la tabla publicada muestra un TTFT de 315,5 ms y 28,07 tokens/s en un chip P150, 94,6 ms y 38,80 tokens/s en dos chips P300 y 84,7 ms y 41,55 tokens/s en cuatro chips. La primera ejecucion compila los kernels TT-NN; las siguientes arrancan en 54 segundos sobre 4 nucleos de un Ryzen 9 9950X. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones de arquitectura del modelo base.

## Capacidades

- Generacion de texto en ingles y, presumiblemente, otros idiomas, aunque la lista de idiomas no esta disponible.
- Soporte de tool calling con conservacion de tipos de argumento en las llamadas a herramientas, segun el changelog del 30 de diciembre de 2026.
- Compatibilidad con flujos de agentes y agentes de programacion mediante un prompt de arranque rapido incluido en la model card.
- Streaming de respuestas con listas y ocultacion de cadenas de parada.
- Servicio HTTP con interfaz compatible con OpenAI (endpoint de chat completions).
- Ejecucion en hardware Tenstorrent Blackhole (P150, P300, configuraciones multichip como QuietBox 2).
- Capacidad de razonamiento, matematicas, codigo o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 7.000 millones en entornos con aceleradores Tenstorrent: el bundle permite arrancar un servidor compatible con OpenAI en una P150 con un solo comando (tt-model serve) y consumir el modelo desde clientes existentes sin cambios de codigo.
- Integracion en pipelines de agentes de programacion: la conservacion de tipos de argumento en tool calling y el soporte de streaming facilitan su uso como backend de agentes que invocan herramientas externas en un flujo multi-paso.
- Prototipado en centros de investigacion sin GPU: el paquete ofrece una alternativa a vLLM o llama.cpp sobre CUDA, con un perfil de consumo de 53,2 W en P150 y 1,868 J/token, util para evaluar modelos en plataformas de bajo consumo energetico.
- Evaluacion comparativa de hardware: el bundle publica perfiles de rendimiento (TTFT, prefill, throughput, vatios) para P150, P300 y P300x2, lo que permite medir el escalado del modelo al aumentar el numero de chips en un QuietBox 2.
- Servicio de pruebas y demos de baja concurrencia: con max_num_seqs = 1 y max_model_len = 4224, el servidor es adecuado para aplicaciones de un solo usuario, como demos internas, generacion de textos cortos o asistencia puntual.
- Generacion de texto en entornos de investigacion con requisitos de licencia permisiva: al estar el base model y el bundle bajo Apache-2.0, es viable en proyectos academicos o comerciales que exijan esa licencia.
- Automatizacion con agentes basados en la nube de Xylolabs: el README sugiere pasar un prompt a un agente de programacion para ejecutar el bundle en tt-model, lo que encaja con flujos de infraestructura como codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una tabla de rendimiento de inferencia medida en un QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn==0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 315,5 | 1.622,6 | 28,07 | 53,2 | 1,868 |
| p300 | 512 | 128 | 1 | 94,6 | 5.414,2 | 38,80 | 107,8 | 2,743 |
| p300x2 | 512 | 128 | 1 | 84,7 | 6.046,8 | 41,55 | 190,5 | 4,551 |

Datos adicionales: throughput con d4096 de 25,88 (p150), 36,04 (p300) y 38,19 (p300x2) tokens/s. El repositorio Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix contiene datos de divergencia KL y precision de respuesta, no reproducidos en esta ficha.

## Requisitos de hardware

- Hardware: Linux x86_64, acelerador Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o configuraciones multichip como QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Firmware: TT-KMD >= 2.11; SFPI 7.96.0 provisionado automaticamente por install.sh si es necesario.
- Pesos: bfp8-packed de 8,48 GB, cargados desde el repositorio Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix.
- Memoria: el bundle consume espacio en BB y de cache de modelo; la cantidad exacta de memoria por chip no esta disponible en la model card.
- Software de despliegue: tt-model-manager (comandos pull, serve, check y stop), ttnn==0.83.0, tensix-runner y tensix-kernels. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: el tag vllm aparece en la metadata, pero el README describe un servidor HTTP compatible con OpenAI propio del bundle; no se detalla integracion con motores CUDA.
- Latencia y throughput: ver tabla de benchmarks. El arranque en caliente tarda 54 segundos sobre 4 nucleos de un Ryzen 9 9950X.
- No es compatible con GPU NVIDIA/AMD: solo funciona sobre chips Tensix Blackhole con el stack TT-NN.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoria: la informacion proporcionada no incluye benchmarks del modelo base tencent/Hy-MT3-7B ni de outros modelos de 7.000 millones ejecutados en Tenstorrent. Los datos de contexto y licencia son comparables en la medida en que la model card los indica, pero el rendimiento del bundle no es extrapolable a otros modelos.

| Aspecto | Hy-MT3-7B-tt-model | Modelos de 7.000 millones en GPU (p. ej. Llama-3-8B, Qwen2-7B) |
|---|---|---|
| Parametros | 7.000 M | 7.000-8.000 M (depende del modelo) |
| Contexto | 4224 tokens | no disponible para esta comparacion |
| Hardware | Tenstorrent Blackhole | NVIDIA/AMD GPU |
| Licencia | Apache-2.0 | variable |
| Rendimiento en benchmarks | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No hay benchmarks publicados del modelo base ni del bundle, por lo que la calidad en tareas de razonamiento, codigo o matematicas no se puede contrastar con otras alternativas.
- El servidor esta limitado a una secuencia simultanea (max_num_seqs = 1) y 4224 tokens de contexto; no es adecuado para aplicaciones de alta concurrencia ni para contextos largos.
- No hay informacion sobre sesgos, riesgos de alucinacion, cobertura idiomatica ni datos de entrenamiento del modelo base; cualquier uso en produccion requiere evaluacion propia.
- La primera ejecucion compila los kernels TT-NN y puede tardar; ademas, el bundle depende de commits fijados de tensix-runner y tensix-kernels, y de una version concreta de ttnn (0.83.0), lo que puede dificultar actualizaciones.
- Requiere hardware Tenstorrent Blackhole, TT-KMD >= 2.11 y Linux x86_64; no es un modelo portable a entornos CUDA sin reconversion.
- La licencia Apache-2.0 permite uso comercial, pero los pesos dependen de la licencia de tencent/Hy-MT3-7B (Apache-2.0 segun la model card); conviene verificar la licencia efectiva del base model antes de desplegar.
- Se trata de un proyecto comunitario independiente de Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc. y el proyecto no esta afiliado ni respaldado por ella.
- Los comandos del README, como tt-model pull o tt-model serve, son instrucciones operativas del autor y no deben interpretarse como recomendaciones de seguridad; hay que revisar el codigo antes de ejecutarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy-mt3-7b-tt-model/
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner (Xylolabs): https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (Xylolabs): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
