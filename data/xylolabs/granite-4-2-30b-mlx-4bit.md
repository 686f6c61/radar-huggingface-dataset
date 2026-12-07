# Xylolabs/granite-4.2-30b-MLX-4bit

## Resumen

Granite-4.2-30b-MLX-4bit es una cuantización de 4 bits del modelo ibm-granite/granite-4.2-30b, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El modelo base, desarrollado por IBM, es un transformer denso de aproximadamente 29.280 millones de parámetros (29.276.770.304 según los pesos safetensors) orientado a generación de texto y conversación. Esta variante reduce el peso de 21,5 GB, lo que permite ejecutar un modelo de casi 30B en equipos con memoria unificada de 36 GB o superior.

La relevancia de esta ficha reside en que traslada un modelo de escala 30B al ecosistema consumer de Apple mediante cuantización mixta (4/6/8 bits) con calibración Hessian OBS, manteniendo una fidelidad respecto a la referencia BF16 del 90,90 % de coincidencia top-1 en WikiText-2 y del 93,08 % en prosa reservada. Frente a la variante de 8 bits del mismo autor (31,11 GB, 97,45 % top-1), esta versión de 4 bits sacrifica algo de precisión a cambio de caber en configuraciones de memoria más ajustadas.

La licencia Apache 2.0 del modelo base se mantiene en esta cuantización, lo que facilita su uso comercial. No obstante, la información disponible no detalla el contexto máximo del modelo base ni los idiomas soportados, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-30b); cuantización MLX |
| Parametros totales | 29.276.770.304 (~29,28B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits mixto (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); variante 8 bits disponible por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo base más allá de identificarlo como granite-4.2-30b de IBM. Se trata, por los parámetros declarados, de un transformer denso de cerca de 29,28B de parámetros. La innovación técnica documentada en esta ficha es el proceso de cuantización: Xylolabs aplica una calibración Hessian OBS con esquema affine mixto de 4/6/8 bits y grupo de tamaño 64, manteniendo normas, escalas y sesgos en BF16. El resultado se evalúa mediante divergencia KL y coincidencia top-1 frente a la referencia BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de esta cuantización no los detalla. Tampoco se documentan innovaciones de decodificación o atención específicas del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, según los tags del repositorio (text-generation, conversational).
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Cuantización mixta que preserva normas y sesgos en BF16 para reducir la degradación.
- Soporte de contexto de hasta 32K tokens según la tabla de hardware del autor.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes ni modo de razonamiento extendido. Se marcan como no disponibles.

## Casos de uso

- Inferencia local en MacBook Pro: con 36 GB de memoria unificada el modelo cabe a 32K de contexto, lo que permite desplegar un 30B en un portátil sin GPU dedicada para tareas de generación y conversación.
- Prototipado de asistentes conversacionales en Apple Silicon: al ejecutarse con `mlx_lm.generate`, sirve para validar flujos de chat multi-turno en local antes de migrar a infraestructura de servidor.
- Procesamiento de documentos largos en local: los 32K de contexto permiten resumir o extraer información de textos extensos sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: la model card publica métricas KL y top-1 frente a BF16 y frente a la variante de 8 bits, lo que facilita estudios de degradación por cuantización en pipelines de investigación.
- Desarrollo de aplicaciones macOS/iOS con MLX: al estar empaquetado para MLX, se integra en proyectos que usan el stack de Apple para inferencia on-device.
- Docencia y experimentación: permite a investigadores reproducir inferencia de un modelo de ~29B en hardware consumer, con un coste de memoria de 21,5 GB de pesos.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta ficha) | 21,52 GB | 0,053661 | 90,90 % | 0,031955 | 93,08 % |
| MLX 8-bit | 31,11 GB | 0,004315 | 97,45 % | 0,002718 | 97,95 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pesos de 21,52 GB; el autor indica encaje a 32K de contexto con 36 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Pro con 36 GB, MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU consumer: no aplica directamente; está pensado para Apple Silicon con memoria unificada. No se documenta soporte en GPUs NVIDIA.
- Despliegue: librería MLX, con el comando `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-4bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-4.2-30b-MLX-4bit (esta ficha) | ~29,28B | 32K | 4 bits mixto | Apache 2.0 | Hugging Face, MLX |
| Xylolabs granite-4.2-30b-MLX-8bit | ~29,28B | 32K | 8 bits | Apache 2.0 | Hugging Face, MLX |
| ibm-granite/granite-4.2-30b (base) | ~29,28B | No disponible | BF16 | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce degradación medible: 90,90 % de coincidencia top-1 en WikiText-2 frente al 97,45 % de la variante de 8 bits.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento del modelo base.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- El contexto máximo documentado (32K) proviene de la tabla de hardware del autor; conviene validarlo en producción.
- Uso comercial permitido por Apache 2.0, pero deben respetarse las condiciones del modelo base de IBM.
- Requiere hardware Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para vLLM, llama.cpp o TGI.
- El repositorio tiene pocas descargas (57) y ningún like, lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit/blob/main/BENCHMARKS.md
