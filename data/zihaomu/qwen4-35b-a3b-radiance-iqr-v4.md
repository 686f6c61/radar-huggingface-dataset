# zihaomu/Qwen4-35B-A3B-Radiance-IQR-V4

## Resumen

Qwen4-35B-A3B Radiance IQR-V4 es una conversion comunitaria del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba), empaquetada por el desarrollador zihaomu en un unico fichero de formato Radiance RAD2 de 39,27 GiB. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantizacion agresiva del modelo original que preserva el codificador de vision, el tokenizer, la plantilla de chat y el bloque MTP (multi-token prediction) nativo del modelo base. El objetivo es permitir la inferencia local del modelo completo en hardware de consumo de gama alta, concretamente en GPUs AMD con soporte RDNA4.

El modelo base es un transformer de tipo mixture-of-experts (MoE) multimodal con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para tareas image-text-to-text. La contribucion de esta version radica en su receta de cuantizacion mixta: los expertos enrutados usan codigos trellis de cuatro bits para gate/up y W4NL para down, mientras que diez expertos de alta energia conservan pesos BF16; el tronco combina int8 rotado con proyecciones trellis de cinco bits, y el codificador de vision se mantiene integramente en BF16.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras conversiones practicas de un modelo Qwen4 MoE multimodal a un formato de inferencia optimizado para GPUs AMD Radeon, y por otro ofrece datos de evaluacion local medidos (95,75% en GSM8K con decodificacion especulativa MTP3) que permiten valorar la viabilidad de desplegar un modelo de esta categoria en una unica GPU de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, con bloque MTP nativo y codificador de vision |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | ~3B por token (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 4-bit (gate/up expertos), W4NL (down expertos), int8 rotado y trellis 5-bit (tronco), BF16 (10 expertos protegidos, vision encoder), FP8 (tabla PLE n-gram), mixta propia (bloque MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), fichero unico de 42.168.680.448 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con capacidad de procesamiento image-text-to-text. La arquitectura combina un codificador de vision con un tronco de lenguaje basado en mezcla de expertos, donde solo una fraccion reducida de parametros (~3B de 35B) se activa por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. Incluye un bloque MTP (multi-token prediction) que actua como cabecera de decodificacion especulativa, acelerando la generacion al predecir varios tokens por paso. Esta conversion no entrena el modelo: parte de los pesos originales de Qwen en la revision `c06f0c19` y aplica una receta de cuantizacion post-entrenamiento.

La receta de cuantizacion, documentada en el repositorio del fork de Radiance, es notablemente heterogenea. Los expertos enrutados usan codigos trellis de cuatro bits para las proyecciones gate y up, y W4NL para down; diez expertos identificados como de alta energia se protegen y conservan en BF16 para preservar calidad. El tronco mezcla int8 rotado con proyecciones trellis de cinco bits. La tabla PLE n-gram en FP8 ocupa 19,07 GiB del total, lo que explica el tamano del fichero. El bloque MTP tiene su propia receta de precision mixta y el codificador de vision permanece en BF16. La calibracion se realizo con 8.192 tokens de texto y 8.160 pares MTP adyacentes. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto de forma conjunta (pipeline image-text-to-text).
- Razonamiento matematico: validado localmente con 95,75% de acierto en GSM8K (1.263 de 1.319 preguntas).
- Procesamiento de vision: el codificador de vision se conserva en BF16; una prueba de humo identifico correctamente imagenes de color rojo y azul solidos.
- Decodificacion especulativa nativa: el bloque MTP permite generar varios tokens por paso de decodificacion; en la evaluacion local se uso MTP3.
- Modo de pensamiento oculto: la evaluacion local se realizo con "hidden thinking disabled", lo que indica que el modelo base dispone de un modo de razonamiento interno que puede activarse o desactivarse.
- Soporte de plantilla de chat: incluye la plantilla de chat original de Qwen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo resuelve problemas de aritmetica y algebra de nivel GSM8K con un 95,75% de acierto en una unica GPU AMD Radeon AI PRO R9700, lo que lo hace adecuado para tutoria matematica o verificacion de calculos en entornos sin conexion a la nube.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios escaneados y combinarla con razonamiento textual, por ejemplo para digitalizar facturas o resumir graficos.
- Asistente de escritorio con privacidad total: al caber en un unico fichero de 39,27 GiB y ejecutarse con Radiance sobre ROCm, permite desplegar un asistente multimodal sin enviar datos a servicios externos, util en sectores regulados.
- Generacion de texto asistida por decodificacion especulativa: con MTP3 y un throughput medido de 229,59 tok/s en decodificacion, es viable para aplicaciones interactivas de chat o autocompletado donde la latencia importa.
- Prototipado de pipelines multimodales en hardware AMD: sirve como banco de pruebas para desarrolladores que quieran validar cargas de trabajo MoE multimodales sobre GPUs RDNA4 antes de invertir en infraestructura mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: la receta mixta (trellis, W4NL, int8 rotado, proteccion de expertos) permite estudiar el impacto de cada formato en la calidad, usando GSM8K como referencia reproducible.
- Investigacion en decodificacion especulativa: el bloque MTP incluido y los datos de throughput publicados facilitan experimentos sobre el equilibrio entre velocidad y precision en generacion de tokens.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GSM8K | 95,75% (1.263/1.319) | Evaluacion five-shot con ejemplos resueltos, thinking oculto desactivado, decodificacion greedy, un intento por pregunta, extraccion numerica estricta con `####` |
| Throughput de decodificacion (ponderado, tras el primer token) | 229,59 tok/s | AMD Radeon AI PRO R9700, ROCm 10.1.0, TP1, MTP3, KV int8 |
| Throughput end-to-end (incluyendo prefill) | 160,39 tok/s | Mismas condiciones; 187.392 tokens de salida en la ejecucion completa |
| Prueba de humo de vision | Identificacion correcta de imagenes roja y azul solidas | Mismas condiciones de hardware |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 39,27 GiB; se necesita al menos una GPU con 48 GB de VRAM para cargar el modelo con margen para KV cache y buffers de activacion.
- GPU recomendadas: AMD Radeon AI PRO R9700 (validada oficialmente con ROCm 10.1.0); otras GPUs con soporte RDNA4 y al menos 48 GB de VRAM.
- Compatibilidad con GPUs de consumo: no cabe en GPUs consumer tipicas de 24 GB (RTX 4090, RX 7900 XTX); requiere una GPU profesional o de estacion de trabajo con 48 GB o mas.
- Opciones de despliegue: Radiance 2.4.1 (commit `abfa948e` del fork de zihaomu) con soporte de kernel RDNA4; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con el formato RAD2.
- Latencia y throughput medidos: 229,59 tok/s en decodificacion y 160,39 tok/s end-to-end sobre Radeon AI PRO R9700 con MTP3 e int8 KV.
- Requisito de software: ROCm 10.1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Radiance IQR-V4 (esta ficha) | 35B totales, ~3B activos | no disponible | GSM8K 95,75% (local, condicionado) | Apache 2.0 | Hugging Face, formato RAD2 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de la misma categoria mas alla del modelo base original.

## Limitaciones y advertencias

- Modelo cuantizado: la cuantizacion mixta a 4 y 5 bits introduce perdida de precision respecto al modelo original en BF16; el 95,75% en GSM8K es un resultado de una unica evaluacion local, no un benchmark oficial reproducible de forma universal.
- Dependencia de hardware especifico: el formato RAD2 y los kernels RDNA4 limitan la ejecucion a GPUs AMD con ROCm 10.1.0 y una build concreta de Radiance; no es portable a CUDA sin conversion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en tareas fuera de su distribucion de entrenamiento; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero el autor incluye la licencia original de Qwen; conviene verificar los terminos del modelo base antes de un despliegue en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 4 de diciembre de 2026; es una publicacion reciente sin validacion comunitaria amplia.
- La evaluacion de GSM8K se realizo con thinking oculto desactivado; el rendimiento en modo de razonamiento completo no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/zihaomu/Qwen4-35B-A3B-Radiance-IQR-V4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Notas de conversion y build: https://github.com/zihaomu/radiance/blob/abfa948e122ba231b55059159cbeeb9f1b14fad2/docs/QWEN4-35B.md
- Radiance upstream: https://codeberg.org/StillDeadcode/radiance
- Receta de cuantizacion base: https://github.com/zihaomu/radiance/blob/abfa948e122ba231b55059159cbeeb9f1b14fad2/data/recipes/qwen4-35b-a3b-iqr-v4.recipe
- Reglas de proteccion de expertos: https://github.com/zihaomu/radiance/blob/abfa948e122ba231b55059159cbeeb9f1b14fad2/data/recipes/qwen4-35b-a3b-iqr-v4-protected.recipe
