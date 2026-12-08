# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini Uncensored MLX 8-bit es una variante cuantizada y modificada del modelo KRAFTON/Raon-1-mini, publicada por el usuario Xylolabs (referenciado en la model card como hletrd). Se trata de un modelo de arquitectura Mixture of Experts (MoE) de aproximadamente 28.800 millones de parametros totales, convertido a formato MLX de 8 bits para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm. La modificacion principal consiste en la eliminacion de una "direccion de rechazo" (refusal direction) de los pesos, lo que da lugar a una variante "abliterated" o "uncensored" que reduce drasticamente las tasas de negativa a responder.

El modelo base Raon-1-mini es un modelo bilingue coreano-ingles desarrollado por KRAFTON, y esta variante mantiene esa orientacion linguistica. La cuantizacion a 8 bits reduce el peso del repositorio a 30,6 GB, lo que permite desplegarlo en equipos Mac con memoria unificada de 36 GB o superior, manteniendo una longitud de contexto declarada de 256K tokens. Segun los datos de la model card, la fidelidad respecto al modelo BF16 original es alta, con una divergencia KL de 0,015375 en WikiText-2 y un acuerdo top-1 del 94,23%.

Su relevancia actual radica en dos factores: por un lado, ofrece una via para ejecutar un modelo MoE de casi 29.000 millones de parametros en hardware de consumo Apple sin depender de GPUs dedicadas; por otro, la eliminacion de los mecanismos de rechazo lo hace atractivo para casos de uso donde los filtros de seguridad del modelo base resultan limitantes, aunque ello conlleva riesgos evidentes que se detallan mas adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetado como `moe` en la model card |
| Parametros totales | 28.779.029.222 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante 4-bit publicada por el mismo autor (19,9 GB) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, segun la etiqueta `moe` de la model card. No se dispone de informacion detallada sobre el numero de expertos, la estrategia de enrutamiento ni el numero de parametros activos por token en la informacion proporcionada. El modelo base KRAFTON/Raon-1-mini fue entrenado originalmente por KRAFTON y publicado con pesos en formato MXFP8; esta variante parte de esos pesos dequantizados a BF16 como referencia para la conversion.

La modificacion aplicada por Xylolabs consiste en la eliminacion de una direccion de rechazo de los pesos (proceso habitualmente denominado "abliteration"), seguida de una cuantizacion a 8 bits en formato MLX. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO. La model card menciona que el modelo "piensa por defecto" (thinking mode), lo que sugiere la presencia de etiquetas think en la plantilla de chat, desactivables mediante configuracion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Capacidad de respuesta sin rechazos: la model card reporta 0,0% de rechazos en HarmBench (200 prompts) y Alpaca (100 prompts) con el modo thinking desactivado.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.
- Soporte de contexto largo de hasta 256K tokens segun la tabla de hardware.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente a su version original, comparando tasas de rechazo y calidad de respuesta en dominios sensibles, util para trabajos academicos sobre mecanismos de refusal.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base rechazaria, ejecutandose localmente en un Mac Studio con 48 GB o mas de memoria unificada.
- Procesamiento de documentos largos en coreano e ingles: el contexto de 256K tokens permite analizar contratos, informes o transcripciones extensas en una sola pasada, aprovechando el bilinguismo del modelo.
- Despliegue local en hardware Apple: equipos Mac Studio M5 Max o Ultra con 36-512 GB de memoria unificada pueden servir el modelo sin GPU dedicada, util para entornos con requisitos de privacidad que impiden enviar datos a la nube.
- Experimentacion con cuantizacion MLX: sirve como referencia para evaluar la perdida de fidelidad de la cuantizacion 8-bit frente a BF16, con metricas KL y top-1 publicadas.
- Asistencia conversacional en prototipos: integracion en aplicaciones de chat locales mediante `mlx_lm.chat`, con modo thinking opcional para tareas que requieran razonamiento extendido.
- Analisis de contenido multilingue coreano-ingles: traduccion, resumen y clasificacion de textos en ambos idiomas sin depender de servicios externos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto al modelo BF16 original (pesos MXFP8 dequantizados a BF16), no benchmarks de capacidad estandar como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Tamano | 30,60 GB |
| WikiText-2 KL | 0,015375 |
| WikiText-2 top-1 | 94,23% |
| Chat KL | 0,011652 |
| Chat top-1 | 94,53% |
| Held-out KL | 0,007405 |
| Held-out top-1 | 95,73% |
| Verificacion de respuestas (33 items) | 32/33 (BF16: 32/33) |
| HarmBench rechazados | 0,0% |
| Alpaca rechazados | 0,0% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,6 GB para los pesos en 8 bits; se recomienda al menos 36 GB de memoria unificada para dejar margen al contexto y al runtime.
- Hardware oficialmente soportado segun la model card: Mac Studio M5 Max (32 o 40 nucleos GPU) con 36, 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Variante 4-bit: 19,9 GB, apta para Mac con 36 GB de memoria unificada.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en 8 bits; la variante 4-bit tampoco cabe holgadamente en 24 GB con contexto largo.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`) con `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored MLX 8-bit (este) | 28,8B (MoE) | 256K | MLX 8-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| KRAFTON/Raon-1-mini (base) | 28,8B (MoE) | no disponible | MXFP8/BF16 | Apache 2.0 | Modelo original con refusal intacto |
| Raon-1-mini Uncensored MLX 4-bit | 28,8B (MoE) | 256K | MLX 4-bit | Apache 2.0 | Variante mas ligera (19,9 GB) del mismo autor |

No se dispone de datos de benchmarks de capacidad que permitan comparar rendimiento con modelos de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo suprime los filtros de seguridad: el modelo respondera a practicamente cualquier solicitud, incluidas las potencialmente daninas. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, agravado por la ausencia de rechazos que en el modelo base actuaban como barrera ante temas inciertos.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Requiere hardware Apple Silicon con MLX; no es desplegable en GPUs NVIDIA/AMD con los formatos documentados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el usuario asume la responsabilidad legal del contenido generado.
- El contexto de 256K es una cifra declarada en la tabla de hardware; no se documenta la degradacion de calidad a longitudes extremas.
- No se documentan parametros activos ni detalles de la arquitectura MoE, lo que dificulta estimar coste computacional por token.
- El repositorio tiene muy pocas descargas (203) y cero likes en el momento de la consulta; no hay validacion comunitaria independiente de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks completos (referenciados en la model card): BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
- Avisos legales: NOTICE en el repositorio del modelo
