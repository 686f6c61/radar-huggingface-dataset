# smdesai/GLiNER25-Small-FP32-CoreML

## Resumen

GLiNER25-Small-FP32-CoreML es una conversión compilada a Core ML del modelo `fastino/gliner2.5-small-v1`, un extractor de fronteras (boundary extractor) compacto para inglés desarrollado por Fastino AI. El modelo original combina un codificador DeBERTa-v3-xsmall con cabeceras especializadas de frontera, clasificación, registros y relaciones, sumando 73.881.879 parámetros. Esta versión, publicada por el usuario smdesai, empaqueta todos esos parámetros en un único modelo multifunción Core ML (`.mlmodelc`) en FP32 de aproximadamente 328 MB, pensado para ejecución totalmente local en dispositivos Apple.

La relevancia de este port radica en que permite realizar extracción de información estructurada —reconocimiento de entidades, clasificación de texto, extracción de relaciones y construcción de registros— directamente en iOS 18+ y macOS 15+, sin depender de servicios en la nube ni de pesos PyTorch en tiempo de inferencia. El modelo compilado contiene 12 funciones que comparten un único conjunto de pesos, organizadas en cuatro tipos por cada uno de los tres buckets de longitud de secuencia (128, 256 y 512 tokens).

Se trata de una ficha de despliegue más que de un modelo nuevo: los pesos aprendidos son idénticos al checkpoint original en FP32 y solo se aplican ajustes a nivel de grafo para que la exportación sea determinista y compatible con Core ML. La licencia es Apache 2.0 y el modelo está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-xsmall (encoder) + cabeceras de frontera, clasificación, registros y relaciones; exportado como Core ML ML Program multifunción |
| Parametros totales | 73.881.879 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Buckets de 128, 256 y 512 tokens (sin truncamiento silencioso) |
| Tipos de cuantizacion | FP32 (única precisión en este port) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` compilado (~328 MB), más tokenizer.json, config.json, constants.json y functions.json |
| Vocabulario del tokenizer | SentencePiece Unigram, 128k tokens, con tokens especiales de GLiNER2 |
| Capacidades por llamada | Hasta 64 consultas extractivas, 192 spans candidatos agrupados, 64 spans explícitos (troceables), 32 tipos de relación, 256 pares de relación (troceables), 32 consultas de instancia de registro sin ancla |
| Destino mínimo de despliegue | iOS 18 / macOS 15 |
| Herramientas de conversión | coremltools 9.0, torch 2.7.1, transformers 4.48.1, Xcode 27.2 (coremlcompiler) |
| Revisión del checkpoint origen | b5d42bf7dc7d01c40304ae4ed43c2f13c325a75b |

## Arquitectura y entrenamiento

El modelo subyacente es un extractor de fronteras GLiNER2.5 que emplea un codificador DeBERTa-v3-xsmall para producir representaciones ocultas de dimensión 384 por token. Sobre ese codificador se montan varias cabeceras: una cabecera de clasificación a nivel de token, un codificador de frontera que genera marginales de consulta y una reserva compartida de candidatos (192 spans), un puntuador de pares con logits nulos y tasas de conteo, y un decodificador de registros con matrices de puntuación. La extracción de relaciones usa un puntuador disperso tipado con agrupación biaffine del contenido del span.

El port a Core ML reorganiza este grafo en 12 funciones que comparten pesos: `context<L>` (encoder + cabecera de clasificación), `boundary<L>` (codificador de frontera, marginales, reserva de candidatos, puntuador de pares, cabeceras de abstención y conteo, y matrices del decodificador de registros), `explicit_spans<L>` (puntuación forzada de spans explícitos para atributos y campos enum) y `relations<L>` (puntuador de relaciones tipadas con pooling biaffine), para L en {128, 256, 512}. Los pesos aprendidos no se modifican; solo se aplican ajustes de exportación: ruta de posición relativa de autoatención de igual longitud en DeBERTa-v2, desempate determinista por clave compuesta en la deduplicación de la reserva compartida (para que el `argsort` de GPU coincida con el orden estable de PyTorch) y cálculo previo de productos bilineales y de punto con embedding nulo del decodificador de registros dentro de `boundary<L>`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card remite al paper arXiv:2507.18546 para los detalles del entrenamiento original.

## Capacidades

- Reconocimiento de entidades nombradas (NER) con descripciones, umbrales, tipos de dato escalares o de lista y políticas de solapamiento.
- Clasificación de texto en modo monoetiqueta, multietiqueta, multicabecera, con prompts y descripciones de etiqueta.
- Extracción de relaciones tipadas y direccionales con pares cabeza-cola y puntuación biaffine del contenido.
- Extracción de registros estructurados en modos `natural`, `latent` y `anchorless`, además de estructuras heredadas.
- Atributos de span y campos enum restringidos mediante `choices`.
- Extracción de fronteras (boundary extraction) como mecanismo central del modelo.
- Ejecución completamente local en dispositivo (on-device) en Apple Silicon, sin llamadas a red.
- Soporte de esquemas multitarea combinados en una misma llamada.
- Capacidad de abstención y conteo mediante cabeceras dedicadas.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Extracción de entidades en aplicaciones iOS: integrar el `.mlmodelc` en una app para detectar personas, organizaciones, lugares o fechas en notas y correos del usuario sin enviar texto a servidores externos, aprovechando el bucket de 512 tokens y las 64 consultas extractivas por llamada.
- Clasificación de documentos en macOS: etiquetar correos, artículos o tickets con categorías monoetiqueta o multietiqueta mediante prompts y descripciones de etiqueta, ejecutando la inferencia en el propio Mac con `.cpuAndGPU`.
- Construcción de registros estructurados a partir de texto libre: usar los modos `natural` o `latent` para convertir descripciones no estructuradas en fichas con campos definidos, útil en gestión de contactos o inventarios.
- Extracción de relaciones en pipelines de conocimiento: identificar pares tipados (por ejemplo, empleado-empresa) con hasta 32 tipos de relación y 256 pares por llamada, troceando cuando sea necesario.
- Procesamiento por lotes en servidor Apple: desplegar el modelo en un Mac con Apple Silicon para tareas de enriquecimiento de datos con latencias medidas de 8,5 a 10,4 ms por llamada en cálida, adecuado para volúmenes moderados.
- Preprocesado de datos para entrenamiento de otros modelos: generar anotaciones estructuradas de forma local y determinista, con fidelidad numérica verificada frente a PyTorch (error máximo de 0,000005).
- Cumplimiento y privacidad: escenarios donde el texto no puede salir del dispositivo, como datos sanitarios o financieros en apps iOS, gracias a la ejecución on-device sin pesos externos.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad tipo MMLU o HumanEval, pero sí una verificación de fidelidad numérica frente al checkpoint FP32 de PyTorch en Apple Silicon (macOS 27.2.1, arm64). Los resultados disponibles son:

| Comprobacion | Unidades de computo | Coincidencias exactas | Error maximo de confianza | Mediana en calido |
|---|---|---:|---:|---:|
| Corpus multitarea — `c128` (Core ML extremo a extremo, sin pesos PyTorch) | `cpu_gpu` | 31 / 31 | 0,000005 | 10,0 ms |
| Corpus multitarea — `c256` | `cpu_gpu` | 37 / 37 | 0,000005 | 8,5 ms |
| Corpus multitarea — `c512` | `cpu_gpu` | 43 / 43 | 0,000005 | 10,4 ms |
| Corpus multitarea — `c512` | `all` | 43 / 43 | 0,000005 | 10,1 ms |

El corpus multitarea cubre entidades, clasificación, relaciones, estructuras heredadas, registros `natural`/`latent`/`anchorless`, campos enum `choices`, atributos de span y esquemas multitarea combinados. La información proporcionada menciona además un corpus extendido de 54 casos entre suites, pero el detalle aparece truncado, por lo que no se recogen sus cifras. No se han publicado resultados de benchmarks de calidad (F1, precisión, recall) en la información disponible.

## Requisitos de hardware

- Tamaño del modelo compilado: ~328 MB en FP32, con 73,9M parámetros.
- Destino mínimo: iOS 18 / macOS 15 sobre Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) con aceleración mediante `.cpuAndGPU` o `.all`; no se especifican requisitos para GPUs NVIDIA.
- Cabe en dispositivos consumer Apple: sí, en iPhone y iPad compatibles con iOS 18 y en Macs con Apple Silicon; el tamaño de 328 MB es asumible en memoria de dispositivo.
- Opciones de despliegue: Core ML nativo en Swift (`MLModel` con `functionName`), con 12 funciones seleccionables (`context128/256/512`, `boundary*`, `explicit_spans*`, `relations*`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: mediana en caliente de 8,5 ms (bucket 256), 10,0 ms (bucket 128) y 10,4 ms (bucket 512) en Apple Silicon con `cpu_gpu`; 10,1 ms en bucket 512 con `all`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| GLiNER25-Small-FP32-CoreML (este) | 73,9M | 128/256/512 tokens | Core ML (iOS/macOS) | Apache 2.0 | Port FP32 verificado frente a PyTorch, ejecución on-device |
| fastino/gliner2.5-small-v1 | 73,9M | 128/256/512 tokens | PyTorch / safetensors | Apache 2.0 (según modelo base) | Checkpoint original; requiere framework Python |
| Otros GLiNER de la familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre benchmarks de calidad comparativos con alternativas, por lo que la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- Es un port de despliegue, no un modelo nuevo: hereda cualquier sesgo o limitación del checkpoint `fastino/gliner2.5-small-v1`.
- Riesgo de alucinación inherente a los modelos de extracción: puede generar spans o relaciones plausibles pero incorrectos, especialmente con umbrales bajos.
- El contexto está limitado a buckets de 128, 256 o 512 tokens; textos más largos deben trocearse manualmente.
- Las capacidades por llamada están acotadas (64 consultas, 192 candidatos, 32 relaciones, 256 pares); esquemas muy grandes requieren troceado.
- Requiere iOS 18 / macOS 15 y Apple Silicon; no es desplegable en otras plataformas sin reconversión.
- Solo se distribuye en FP32; no hay versiones cuantizadas en este repositorio, lo que limita la reducción de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del paper original.
- La verificación numérica se realizó en macOS 27.2.1; no se documentan pruebas en todas las versiones de iOS ni en todos los chips Apple.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smdesai/GLiNER25-Small-FP32-CoreML
- Modelo base: https://huggingface.co/fastino/gliner2.5-small-v1
- Paper GLiNER2: https://arxiv.org/abs/2507.18546
- Sitio de Fastino AI: https://fastino.ai
