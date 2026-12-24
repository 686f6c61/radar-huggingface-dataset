# Thox-ai/thox-pro-32b

## Resumen

thox-pro-32b es una distribucion configurada por Thox-ai sobre los pesos de Qwen/Qwen3-32B, orientada a inferencia local en un unico dispositivo para analisis de documentos y flujos de trabajo profesionales multi-paso. Thox-ai no ha entrenado los pesos: su aportacion es la configuracion, la capa de agrupacion (clustering) y la documentacion, junto con un prompt de sistema propio. El modelo se distribuye como archivo GGUF cuantizado en Q4_K_M de 20,2 GB y se ejecuta mediante Ollama.

La relevancia actual reside en que ofrece un modelo de 32.000 millones de parametros con capacidad de razonamiento y llamada a herramientas ejecutable en local, sin enviar datos a servicios externos. La licencia de los pesos es Apache 2.0, heredada del modelo base. El repositorio de Hugging Face actua como pagina de model card y registro de empaquetado; la build ejecutable se sirve desde Ollama.

Los resultados publicados corresponden a una evaluacion propia de THOX (GSM8K, MATH niveles 1-4, ARC-Challenge y llamadas a funciones) ejecutada el 2026-12-13 sobre el modelo publicado en Ollama, con conjuntos de 50 elementos por prueba y modo de razonamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-32B; detalles de atencion no disponibles) |
| Parametros totales | 32.000 millones (heredados de Qwen3-32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 20,20 GB) |
| Idiomas soportados | Ingles (segun metadatos del modelo) |
| Licencia | Apache 2.0 (pesos) |
| Formato de pesos | GGUF (distribuido via Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer denso de 32.000 millones de parametros desarrollado por Alibaba Cloud. Thox-ai declara explicitamente que no ha entrenado estos pesos: su trabajo consiste en la configuracion, una capa de clustering y la documentacion, ademas de un prompt de sistema propio y ajustes de ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion destacable no es arquitectonica sino de empaquetado: el modelo se sirve como archivo GGUF Q4_K_M de 20,20 GB (SHA256 `3291abe70f16ee9682de7bfae08db5373ea9d6497e614aaad63340ad421d6312`) ejecutable con Ollama. La model card indica que comparte pesos con Thox-ai/thoxmesh-32b, de modo que ambas paginas sirven el mismo archivo y los resultados publicados son mediciones unicas sobre esos pesos compartidos. La model card incluye una correccion explicita: versiones anteriores describian la build como FP16/BF16, cuando la build servida es Q4_K_M segun el manifiesto de configuracion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) activado durante la evaluacion publicada.
- Resolucion de problemas matematicos: GSM8K y MATH niveles 1-4 evaluados.
- Razonamiento de sentido comun y conocimiento cientifico: ARC-Challenge evaluado.
- Llamada a funciones (tool calling) nativa, con capacidad de no invocar herramienta cuando ninguna encaja (100% en el conjunto de 100 preguntas sin herramienta aplicable).
- Analisis de documentos complejos y sintesis entre dominios, segun la orientacion declarada para cargas de trabajo profesionales.
- Inferencia completamente local en un unico dispositivo, con soporte declarado para PC y GPU.
- Capacidades multilingues: solo ingles declarado en metadatos; no hay informacion sobre otros idiomas.
- Sin capacidades de vision ni audio declaradas.

## Casos de uso

- Analisis de documentos legales o tecnicos en local: el modelo puede procesar y sintetizar documentos extensos sin salida de datos a terceros, lo que resulta adecuado para entornos con requisitos de confidencialidad donde no se permite enviar contenido a APIs externas.
- Flujos de trabajo profesionales multi-paso: tareas encadenadas de extraccion, transformacion y sintesis que requieren mantener estado entre pasos y razonamiento intermedio.
- Automatizacion con tool calling: el 100% de invocacion nativa y el 66% de coincidencia exacta en el conjunto de 146 prompts de llamada a funciones lo hacen utilizable en pipelines que necesitan invocar funciones concretas, aunque la coincidencia exacta del 66% exige validacion posterior.
- Asistencia matematica y cuantitativa: con un 96% en GSM8K y un 66% en MATH niveles 1-4, es viable para problemas aritmeticos y de nivel medio, no para matematicas avanzadas.
- Despliegue en estaciones de trabajo sin conexion: ejecutable via Ollama en un PC o GPU, apropiado para entornos air-gapped o con conectividad limitada.
- Prototipado de agentes locales: la combinacion de razonamiento con etiquetas think y tool calling permite construir agentes de varios pasos en infraestructura propia.
- Evaluacion comparativa de configuraciones sobre Qwen3-32B: al ser una distribucion configurada sobre un modelo base conocido, sirve como referencia para medir el efecto de ajustes de prompt y plantilla frente al base.

## Benchmarks y rendimiento

Evaluacion THOX estandar ejecutada el 2026-12-13 sobre el modelo publicado en Ollama, 50 elementos por conjunto, ollama 0.40.22, razonamiento activado, semilla por elemento y prompt de sistema plano (se sustituye el prompt de persona de la pagina). Infraestructura: instancia GPU de AWS con NVIDIA L40S. THOX advierte que con 50 elementos la variacion es de aproximadamente ±7 puntos y con 150 elementos de ±4 puntos, por lo que las cifras proximas deben tratarse como empates.

| Test | Base (Qwen/Qwen3-32B) | thox-pro-32b |
|---|---|---|
| GSM8K accuracy | 92,0% | 96,0% |
| MATH L1-4 accuracy | 64,0% | 66,0% |
| ARC-Challenge accuracy | 98,0% | 96,0% |
| Tool calls: llamada nativa realizada | 100,0% | 100,0% |
| Tool calls: coincidencia exacta | 68,0% | 66,0% |
| Sin llamada cuando ninguna herramienta encaja | 100,0% | 100,0% |
| Tokens medianos de respuesta en GSM8K | 1.186 | 1.182 |
| Tokens medianos de respuesta en MATH | 2.258 | 2.022 |
| Tokens medianos de respuesta en ARC | 464 | 512 |

Todas las diferencias entre base y thox-pro-32b caen dentro del margen de error declarado para conjuntos de 50 elementos, por lo que no deben interpretarse como mejoras o degradaciones significativas. La model card incluye ademas una nota que retira cifras anteriores de rendimiento, latencia, concurrencia, costes y cumplimiento normativo, declarando que no se reclama ninguna de esas metricas para esta version.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q4_K_M ocupa 20,20 GB, por lo que se necesita al menos ese espacio en memoria del dispositivo (VRAM en GPU o memoria unificada/RAM en CPU), mas margen para el contexto y el estado de ejecucion.
- GPU recomendadas: la evaluacion publicada se ejecuto en NVIDIA L40S. Por tamano, encaja en GPU con 24 GB o mas de VRAM (por ejemplo, RTX 4090, RTX 3090, A5000, L40S, A100, H100), aunque no se publican mediciones de latencia ni throughput por GPU.
- GPU de consumo: si, cabe en GPU de consumo con 24 GB de VRAM o mas en cuantizacion Q4_K_M, siempre que se controle la longitud de contexto.
- No cabe en los dispositivos THOX: la propia model card advierte que el archivo Q4_K_M de 20,2 GB supera la RAM de cualquier dispositivo THOX (ThoxMini y ThoxClip tienen 12 GB). Debe ejecutarse en PC o GPU via Ollama.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-pro-32b`) es el metodo soportado y probado (ollama 0.40.22); al ser GGUF, tambien es compatible con llama.cpp. No hay informacion sobre vLLM, TGI ni otros servidores.
- Latencia y throughput: no disponibles; la model card retira explicitamente cualquier cifra de latencia o rendimiento para esta version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-pro-32b | 32.000 M | No disponible | GSM8K 96,0%, MATH L1-4 66,0%, ARC-C 96,0%, tool calls exact 66,0% | Apache 2.0 | GGUF via Ollama; pagina en Hugging Face |
| Qwen/Qwen3-32B (base) | 32.000 M | No disponible en la informacion proporcionada | GSM8K 92,0%, MATH L1-4 64,0%, ARC-C 98,0%, tool calls exact 68,0% | Apache 2.0 | Hugging Face |
| Thox-ai/thoxmesh-32b | 32.000 M | No disponible | Mismos pesos que thox-pro-32b (resultados compartidos) | Apache 2.0 | Ollama |

Las diferencias medidas entre thox-pro-32b y su base Qwen3-32B estan dentro del margen de error de los conjuntos de 50 elementos, de modo que en la practica deben considerarse equivalentes en las pruebas publicadas. No se dispone de datos para comparar con otros modelos de 32.000 millones de parametros ajenos a la familia THOX.

## Limitaciones y advertencias

- No es un modelo entrenado: Thox-ai declara explicitamente que no ha entrenado los pesos; las capacidades son las del Qwen3-32B base mas la configuracion aplicada.
- Alcance idiomatico restringido: solo ingles declarado en metadatos; no hay evaluacion de otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la coincidencia exacta del 66% en llamadas a funciones implica que aproximadamente un tercio de las invocaciones no coincide exactamente con lo esperado, por lo que conviene validacion en produccion.
- Math y razonamiento cuantitativo: MATH niveles 1-4 al 66,0% limita su uso en matematicas avanzadas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; conviene verificarla antes de cargas con documentos extensos.
- Incompatibilidad con dispositivos THOX: pese a la orientacion "on-device", el archivo de 20,2 GB no cabe en ThoxMini ni ThoxClip (12 GB de RAM).
- Licencia: Apache 2.0 para los pesos, heredada del modelo base. La model card corrige una afirmacion anterior de licencia MIT, que era incorrecta para los pesos.
- Sin certificaciones: la model card retira explicitamente cualquier afirmacion de cumplimiento HIPAA, SOC 2, FERPA, FISMA o ITAR; no hay certificacion declarada.
- Sin metricas operativas: no se reclaman cifras de latencia, throughput, concurrencia, uptime ni ahorro de costes para esta version.
- Repositorio de Hugging Face: el tamano del repo figura como 0,0 GB y no aloja los pesos; la build ejecutable esta en Ollama.
- Difusion: 0 descargas y 0 likes en Hugging Face en la fecha de consulta; proyecto con validacion independiente pendiente segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-pro-32b
- Ollama (build ejecutable): https://ollama.com/Thox-ai/thox-pro-32b (referenciado en la model card junto a Thox-ai/thoxmesh-32b)
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Imagenes de la model card: https://huggingface.co/Thox-ai/thox-pro-32b/resolve/main/assets/thox-pro-32b-badges.png, https://huggingface.co/Thox-ai/thox-pro-32b/resolve/main/assets/thox-pro-32b-stack.png, https://huggingface.co/Thox-ai/thox-pro-32b/resolve/main/assets/thox-pro-32b-accuracy.png, https://huggingface.co/Thox-ai/thox-pro-32b/resolve/main/assets/thox-pro-32b-tools.png, https://huggingface.co/Thox-ai/thox-pro-32b/resolve/main/assets/thox-pro-32b-tokens.png
