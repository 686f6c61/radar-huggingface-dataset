# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Qwen3.5-27B-MLX-4bit es una cuantizacion de 4 bits de los pesos del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs para su uso con mlx-lm sobre Apple Silicon. El modelo base es multimodal (pipeline image-text-to-text) y de tipo conversacional, con 27.000 millones de parametros nominales, y esta pensado para ejecutarse en chips de Apple mediante el framework MLX.

La cuantizacion reduce el peso del repo a 16,0 GB (unos 15,995 GB de pesos) y, segun la model card, ocupa aproximadamente un 45 % menos que la version de 8 bits del mismo autor. Con esos pesos, el modelo cabe con 8K de contexto en 24 GB de memoria unificada o con 32K en 36 GB, lo que lo hace atractivo para ejecutar un modelo de 27B en portatiles y equipos de sobremesa con Apple Silicon.

Su relevancia actual radica en que permite desplegar localmente un modelo multimodal de 27B con una perdida de fidelidad respecto a BF16 medida y documentada: KL medio de 0,0171 y 94,4 % de acuerdo Top-1 frente a BF16 en WikiText-2, chat y prosa reservada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3.5 de tipo conversacional multimodal) |
| Parametros totales | 27B nominales (segun el nombre del modelo base Qwen/Qwen3.5-27B; no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 8K en 24 GB de memoria unificada; hasta 32K en 36 GB (segun la model card) |
| Tipos de cuantizacion | 4 bits (pesos cuantizados con MLX); el repo ocupa 16,0 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); libreria mlx |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.5-27B en la documentacion proporcionada: no se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimension de embeddings. El pipeline declarado es image-text-to-text, lo que implica capacidad de procesar imagenes junto con texto, y la relacion con el modelo base es de cuantizacion.

Respecto al proceso de cuantizacion, la model card documenta que los archivos de 3 y 4 bits quedan por debajo de 4,5 bits por peso. La perdida de fidelidad se evalua con divergencia KL media y acuerdo Top-1 frente a BF16 sobre WikiText-2, datos de chat y prosa reservada. No se indica el metodo exacto de cuantizacion (por ejemplo, GPTQ, AWQ o cuantizacion uniforme de MLX), ni datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) del modelo original. La card menciona soporte de MTP (multi-token prediction) en oMLX 0.8.6rc1 o posterior mediante el parametro `mtp_enabled = true`, lo que sugiere que el modelo base incorpora decodificacion predictiva de varios tokens, pero no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational`.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imagenes junto con instrucciones en lenguaje natural.
- Ejecucion local en Apple Silicon mediante mlx-lm y oMLX.
- Soporte de decodificacion multi-token (MTP) en oMLX 0.8.6rc1 o superior, activable en la configuracion del modelo.
- Compatibilidad con el flujo de descarga de Hugging Face (`hf download`) y servidores locales de oMLX.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en portatiles Apple Silicon: con 15,995 GB de pesos, el modelo puede cargarse en equipos de 24 GB de memoria unificada y mantener conversaciones de hasta 8K tokens sin conexion a la nube, lo que resulta util cuando no se pueden enviar datos a servicios externos.
- Analisis de documentos con imagenes en equipos de sobremesa Mac Studio: con 36 GB de memoria unificada se pueden procesar prompts que combinen capturas, diagramas o paginas escaneadas con hasta 32K tokens de contexto.
- Prototipado de aplicaciones multimodales con mlx-lm: el comando `mlx_lm.generate` permite validar prompts de imagen y texto en una sola linea, sin infraestructura de servidores GPU.
- Servidor de inferencia local con oMLX: `omlx serve --model-dir ./models` expone el modelo a traves de una API local, adecuado para integrarlo en herramientas de escritorio o agentes de codigo que trabajen en la misma maquina.
- Evaluacion de cuantizaciones para investigacion: los datos de KL y Top-1 frente a BF16 permiten comparar el impacto de 3, 4, 6 y 8 bits en tareas de generacion, util para decidir el compromiso entre calidad y memoria.
- Flujos de agentes de codigo que orquestan la descarga y ejecucion del modelo: la card incluye un prompt listo para que un agente de programacion ejecute el modelo en mlx-lm, lo que facilita la automatizacion de entornos de desarrollo locales.
- Despliegue en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede integrarse en productos comerciales sin restricciones de copyleft, siempre que se cumplan las condiciones de atribucion de la licencia.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL media y acuerdo Top-1), no benchmarks de tareas como MMLU o HumanEval:

| Archivo | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 11,990 | 0,0741 | 89,0 % |
| Xylolabs 4-bit | 15,995 | 0,0171 | 94,4 % |
| Xylolabs 6-bit | 22,998 | 0,0021 | 98,2 % |
| Xylolabs 8-bit | 29,080 | 0,0013 | 98,6 % |

Las metricas se calculan sobre WikiText-2, chat y prosa reservada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: los 15,995 GB de pesos caben con 8K de contexto en 24 GB de memoria unificada y con 32K en 36 GB, segun la model card.
- GPU recomendadas: chips de Apple Silicon con al menos 24 GB de memoria unificada (por ejemplo, configuraciones de MacBook Pro o Mac mini con 24 GB o mas); para 32K de contexto se recomienda un equipo con 36 GB o mas (Mac Studio o MacBook Pro de gama alta).
- GPU consumer: no aplica a GPUs NVIDIA o AMD; el formato MLX esta orientado especificamente a Apple Silicon. En ese ecosistema, cabe en equipos consumer de Apple con 24 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX 0.8.6rc1 o posterior (servidor local con soporte de MTP), y descarga mediante `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B nominales | 8K (24 GB) / 32K (36 GB) | KL 0,0171; Top-1 94,4 % | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B nominales | No disponible | KL 0,0741; Top-1 89,0 % | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B nominales | No disponible | KL 0,0013; Top-1 98,6 % | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-27B (base) | 27B nominales | No disponible | Referencia BF16 | Apache 2.0 | Multiplataforma |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida medible de fidelidad: un acuerdo Top-1 del 94,4 % frente a BF16 implica que aproximadamente 1 de cada 18 predicciones de token difiere del modelo original, con un KL medio de 0,0171.
- El recuento de parametros del repositorio no esta verificado; el dato de 27B proviene del nombre del modelo base y no de un recuento comprobado.
- El modelo esta empaquetado exclusivamente para MLX, por lo que no puede ejecutarse directamente en GPUs NVIDIA, AMD o CPUs x86 sin reconvertir los pesos.
- No se especifican los idiomas soportados; no se puede asegurar un rendimiento uniforme fuera del ingles sin evaluacion previa.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la documentacion proporcionada.
- El contexto maximo depende de la memoria unificada disponible (8K en 24 GB, 32K en 36 GB); usar contextos mayores en equipos con menos memoria puede provocar fallos de asignacion.
- El soporte de MTP requiere oMLX 0.8.6rc1 o posterior, una version release candidate, lo que implica un riesgo de estabilidad en entornos de produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, deben cumplirse las obligaciones de atribucion y aviso de cambios de la licencia.
- No se han publicado benchmarks de tareas que permitan comparar el modelo cuantizado con alternativas en MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-4bit/
- Version 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- mlx-lm: https://github.com/ml-explore/mlx-lm
