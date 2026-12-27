# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen
`Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw` es una cuantizacion de 2,25 bits por peso (formato STQ de Sushi) del modelo multimodal y MoE `Qwen/Qwen4-35B-A3B`, publicada por Xylolabs el 5 de diciembre de 2026 y con ultima actualizacion el 26 de diciembre de 2026. Su objetivo declarado es ejecutar el modelo base en sistemas Apple Silicon con 16-24 GB de memoria unificada, reduciendo el repositorio a 15,6 GB de safetensors, de los que 12,106 GiB corresponden a pesos cargados en GPU y 9,215 GB a shards enrutados.

El modelo base, parte de la serie abierta de Qwen que hereda el diseno del `Qwen4-Max`, emplea una arquitectura MoE dispersa y comentada por el autor con atencion lineal e hibrida, embeddings de n-gramas, torre de vision y un drafter MTP para decodificacion especulativa. Igual que otros packs de baja precision de la misma familia, este artefacto incluye pesos visuales y enrutados en el repo, pero requiere descargar diez shards `ngram-00000..00009` desde el original.

La relevancia ahora es de indole practica: ofrece un modelo de 35B parametros en un paquete de ~12,1 GiB de pesos GPU que cabe en portatiles con memoria unificada de 16 GB, a cambio de una perdida de precision medible frente al BF16, sin por ello publicar ni benchmarks de tareas cerradas ni un aumento de licencias restrictivo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa derivada de Qwen4, con atencion lineal e hibrida y embeddings de n-gramas; torre de vision multimodal; drafter MTP para decodificacion especulativa |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 35B (el autor marca el recuento como no verificado) |
| Parametros activos | No disponible de forma verificada; el nombre del modelo indica 3B activos |
| Longitud de contexto | 1.000.000 tokens en el modelo base Qwen4 segun su model card; no verificada en el pack cuantizado |
| Tipos de cuantizacion | STQ 2,25 bpw (formato Sushi); el repo tambien ofrece packs de 3 bpw y 4 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model-*` del pack; `ngram-00000..00009` del repo base como dependencia) |

## Arquitectura y entrenamiento
El modelo base `Qwen4-35B-A3B` pertenece a la arquitectura Qwen4, que segun la model card combina atencion lineal con atencion dispersa para reducir el coste de cache en secuencias largas y habilitar una ventana nativa de 1.000.000 tokens, junto con embeddings de n-gramas que mejoran la calidad sin anadir memoria de acelerador. El pack conserva el tronco de lenguaje, la torre de vision, un drafter MTP y `ngram-00010`, mientras que los diez primeros n-gramas se deben descargar del repositorio original y verificar con checksums SHA-256 antes de servir. Se desconoce la composicion exacta de datos de entrenamiento, el numero de tokens o si se emplearon tecnicas de RLHF o DPO, ya que la informacion proporcionada no lo indica.

La cuantizacion se ha realizado a 2,25 bits por peso mediante el formato STQ de `beamivalice/sushi`, orientado a Apple Silicon. La model card mide la fidelidad frente a BF16 con divergencia KL y acuerdo top-1, no con evaluaciones de tareas: con este pack se obtiene KL media de 0,130726, WikiText-2 KL 0,161252 con top-1 del 83,91 %, chat KL 0,084552 con top-1 del 87,54 % y texto reservado KL 0,146374 con top-1 del 80,66 %. Para comparar, el pack de 3 bpw logra kl 0,072025 (top-1 del 87,72 % en WikiText-2) y el de 4 bpw 0,044292 (90,27 %). El propio autor advierte que por debajo de 4,5 bpw estos pesos estan destinados a entornos con memoria limitada.

## Capacidades
- Generacion de texto, conversacion multi-turno y razonamiento de largo horizonte segun la descripcion del modelo base.
- Procesamiento de imagen y texto con salida textual (`image-text-to-text`): la torre de vision se incluye en el pack.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de juegos mediante herramientas profesionales segun la model card del base.
- Capacidades agenticas declaradas para el modelo base, expresamente orientadas a tareas sostenidas en el tiempo.
- Soporte de tool calling y function calling en el servicio gestionado Qwen Cloud (`qwen4-35b-a3b`) con herramientas integradas; no se detalla si el pack local conserva la configuracion de herramientas.
- Decodificacion especulativa en el pack mediante el drafter MTP incluido.
- Capacidad multilingue no especificada para este artefacto; la model card del base no detalla idiomas.

## Casos de uso
- Ejecucion local en portatiles Apple Silicon: el pack reduce los pesos GPU a 12,106 GiB, lo que permite cargar el modelo base en 16-24 GB de memoria unificada dentro de un flujo de trabajo Sushi, util para desarrolladores sin GPU dedicada.
- Prototipado de agentes de codigo en local: con el tronco de lenguaje y el drafter MTP, permite experimentar con generacion de codigo y asistencia sobre repositorios sin depender de una API, por ejemplo para evaluar prompts largos con la ventana extendida de Qwen4.
- Pipeline multimodal de entrada de imagenes a texto: al incluir torre de vision, puede usarse para extraer texto de capturas, pantallas o diagramas y encadenar esa salida a un flujo conversacional.
- Conversacion prolongada con contexto muy largo (hasta el limite de 1M tokens del base): la atencion lineal y el uso reducido de cache del diseno Qwen4 hacen viable el procesamiento de documentos extensos; el pack de 2,25 bpw es adecuado cuando la memoria manda sobre la fidelidad.
- Escenarios de agentes multi-paso en fase experimental: la model card del base menciona capacidades de razonamiento sostenido y ejecucion de tareas profesionales; el pack sirve para validar esos flujos en hardware portatil antes de migrar a 3 bpw o 4 bpw.
- Despliegue en entornos offline o de laboratorio: el formato local y la verificacion con `shasum -a 256 -c ngram-upstream.sha256` permiten instalar un modelo completo en maquinas aisladas, usando el repo como fuente fija de artefactos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas abiertas (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. Los unicos datos de evaluacion disponibles son metricas de fidelidad de la cuantizacion frente a BF16:

| Pack | Pesos GPU (GiB) | Shards enrutados (GB) | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Texto reservado KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 | 16,263 | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 | 12,235 | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2.25bpw (este) | 12,106 | 9,215 | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

## Requisitos de hardware
- Memoria: el autor declara un objetivo de 16-24 GB de memoria unificada en Apple Silicon para el pack de 2,25 bpw; los pesos GPU ocupan 12,106 GiB y los shards enrutados 9,215 GB, por lo que el pico real depende del sistema de servido de Sushi.
- GPU: destinado a Apple Silicon con memoria unificada. No hay datos de compatibilidad declarada con CUDA ni de uso en A100, H100 o RTX 4090 para este pack concreto.
- Verificacion de la etiqueta `8-bit` del repositorio: el artefacto es una cuantizacion STQ de 2,25 bpw; no se detalla por que figura la etiqueta `8-bit` en la metadata.
- Opciones de despliegue: el procedimiento documentado es `sushi serve "$PWD"` con `beamivalice/sushi`, antes descargando los n-gramas `ngram-00000..00009` del repo `Qwen/Qwen4-35B-A3B` en la revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`. La model card del base menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed para los pesos originales; no se confirma soporte de esos motores para los pesos STQ.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tamano de pesos | Contexto | Licencia | Rendimiento frente a BF16 | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs 2.25bpw (este) | 12,106 GiB GPU / 9,215 GB shards | 1M en el base, no verificado en el pack | Apache 2.0 | KL 0,130726; top-1 WikiText-2 83,91 % | Hugging Face, requiere Sushi y n-gramas del base |
| Xylolabs 3bpw | 14,919 GiB GPU / 12,235 GB shards | 1M en el base, no verificado en el pack | Apache 2.0 | KL 0,072025; top-1 WikiText-2 87,72 % | Hugging Face |
| Xylolabs 4bpw | 18,671 GiB GPU / 16,263 GB shards | 1M en el base, no verificado en el pack | Apache 2.0 | KL 0,044292; top-1 WikiText-2 90,27 % | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 33 shards de safetensors en el repo base | 1M tokens nativos | Apache 2.0 | Referencia | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed |

Otros modelos comparables de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- El autor indica que por debajo de 4,5 bpw estos pesos estan pensados para entornos con memoria limitada; en este pack la top-1 de WikiText-2 baja al 83,91 % frente al 90,27 % del de 4 bpw, por lo que la degradacion es apreciable.
- El pack no es autonomo: necesita descargar diez n-gramas del repositorio base y validar checksums; usar los n-gramas de otra revision o sin verificar puede alterar el comportamiento.
- La ejecucion se documenta exclusivamente en Apple Silicon con Sushi (`beamivalice/sushi`, Qwen4 STQ PAIR1/SPEC1); no hay evidencia en la informacion disponible de soporte en vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de seguridad, sesgos o alucinacion especificas para el pack ni cifras de la model card del base en la informacion proporcionada.
- Idiomas: no disponible; la model card del base no lista idiomas, por lo que el comportamiento fuera de los idiomas del entrenamiento no esta verificado.
- Lisencia: Apache 2.0 permite uso comercial, pero al tratarse de un artefacto derivado conviene revisar las condiciones del modelo base y del formato Sushi.
- La metadata del repo incluye la etiqueta `8-bit` y el pipeline `image-text-to-text`, mientras que el artefacto es una cuantizacion STQ de 2,25 bpw; conviene no asumir compatibilidades a partir de las etiquetas.
- El recuento de parametros figura como no verificado por parte del autor; las cifras de 35B y 3B activos proceden del nombre y no deben usarse sin comprobacion propia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Packs hermanos: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw y https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-2.25bpw/
- Repositorio de Sushi: https://github.com/beamivalice/sushi
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del pack: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw/blob/main/BENCHMARKS.md
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
