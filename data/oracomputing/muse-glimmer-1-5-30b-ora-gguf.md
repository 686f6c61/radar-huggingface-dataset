# oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Ora-GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models y cuantizado por Ora Computing para su uso con llama.cpp. El modelo base es un transformer de 27.854.794.240 parametros (aproximadamente 27,9B) con capacidad image-text-to-text, orientado a razonamiento, generacion de codigo y uso de herramientas (tool calling). El repositorio ofrece dos variantes cuantizadas: 3.1bpw (10,74 GB) y 2.5bpw (8,88 GB), que reducen el peso BF16 original de 55,71 GB hasta en 6 veces.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 28B parametros con capacidades de razonamiento, codigo y vision en hardware de consumo, manteniendo una retencion de precision del 100,1% (3.1bpw) y del 98,9% (2.5bpw) respecto al modelo original en BF16, segun la media de ocho benchmarks publicados por el autor. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de produccion.

El encoder de vision es un archivo separado que no se incluye en este repositorio, por lo que las capacidades multimodales requieren descargar dicho componente adicional para funcionar con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 3.1bpw (3,08 bits por peso) y 2.5bpw (2,55 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 21,5 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Pipeline | image-text-to-text |
| Encoder de vision | archivo separado, no incluido en este repositorio |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 27,9B parametros con soporte para entrada de imagen y texto (pipeline image-text-to-text). La model card del repositorio cuantizado no detalla la arquitectura interna (tipo de atencion, capas, dimensiones), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base.

La aportacion tecnica de este repositorio es la cuantizacion realizada por Ora Computing: dos variantes GGUF de 3,08 y 2,55 bits por peso que comprimen el modelo BF16 de 55,71 GB a 10,74 GB y 8,88 GB respectivamente. Segun los datos publicados, la variante 3.1bpw iguala o supera ligeramente la precision media del original (100,1% de retencion, atribuido a ruido de medida) y la 2.5bpw conserva el 98,9%. El encoder de vision se distribuye como archivo independiente y no forma parte de este repositorio.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (tags: reasoning).
- Generacion y resolucion de codigo, con resultados destacados en MBPP+ y LiveCodeBench v6.
- Razonamiento matematico avanzado (evaluado en AIME26).
- Razonamiento cientifico de nivel experto (evaluado en GPQA Diamond).
- Tool calling y function calling, con soporte single-turn y multi-turn (evaluado en BFCL y tau2-bench).
- Capacidades multimodales image-text-to-text mediante el encoder de vision separado.
- Seguimiento de instrucciones (evaluado en IFEval).
- Uso conversacional con endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no se menciona explicitamente en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo obtiene 94,2 en MBPP+ y 90,1 en LiveCodeBench v6 en la variante 3.1bpw, por lo que puede integrarse en editores o pipelines de CI/CD para generacion y revision de codigo en entornos sin conexion a la nube.
- Agentes con tool calling: los resultados en BFCL (78,7 single-turn, 63,8 multi-turn) y tau2-bench retail (85,3) lo hacen adecuado para agentes que invocan APIs y completan tareas de varios pasos en atencion al cliente o automatizacion de back-office.
- Razonamiento matematico y cientifico asistido: con 97,5 en AIME26 y 88,5 en GPQA Diamond (3.1bpw), sirve para tutoria o resolucion de problemas tecnicos en entornos educativos o de investigacion.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text y al encoder de vision separado, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraccion de informacion.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante 2.5bpw (8,88 GB) cabe en GPUs de 12-16 GB de VRAM, permitiendo inferencia local de un modelo de 27,9B para prototipado y desarrollo.
- Evaluacion de modelos cuantizados: el repositorio incluye comparativas detalladas frente a otras cuantizaciones (Unsloth UD-IQ2_XXS e ISTA GSQ-RCO IQ2_XS), util para equipos que necesitan elegir el mejor compromiso tamano/precision.
- Servicio conversacional autoalojado: con licencia Apache 2.0 y formato GGUF compatible con llama.cpp, puede desplegarse en servidores propios para chatbots con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje, mayor es mejor):

| Benchmark | Original BF16 | Unsloth UD-IQ2_XXS | ISTA GSQ-RCO IQ2_XS | Ora 3.1bpw | Ora 2.5bpw |
|---|---|---|---|---|---|
| Tamano | 55,71 GB | 10,74 GB | 10,99 GB | 10,74 GB | 8,88 GB |
| IFEval (prompt-level strict) | 89,5 | 90,4 | 88,5 | 91,1 | 89,8 |
| MBPP+ (pass@1) | 94,2 | 92,6 | 90,7 | 94,2 | 91,0 |
| AIME26 (avg@8) | 97,9 | 97,1 | 94,2 | 97,5 | 96,7 |
| GPQA Diamond (avg@8) | 90,1 | 89,7 | 87,3 | 88,5 | 86,9 |
| LiveCodeBench v6 (avg@4) | 89,6 | 90,4 | 88,7 | 90,1 | 91,0 |
| tau2-bench retail (avg@4) | 86,8 | 84,4 | 84,0 | 85,3 | 85,3 |
| BFCL single-turn | 79,1 | 79,7 | 77,4 | 78,7 | 78,2 |
| BFCL multi-turn | 62,1 | 60,1 | 62,4 | 63,8 | 62,4 |
| Retencion media | 100% | no disponible | no disponible | 100,1% | 98,9% |

La retencion se calcula como la media, sobre los ocho benchmarks, del cociente entre la puntuacion de cada variante y la del modelo original. El autor indica que valores por encima del 100% son ruido de medida y no una mejora real.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,7 GB para la variante 3.1bpw y 8,9 GB para la 2.5bpw (solo pesos del modelo de lenguaje), mas el overhead de contexto KV cache y el encoder de vision separado.
- GPU recomendadas: el modelo original BF16 (55,71 GB) requiere GPUs de datacenter como A100 80GB o H100; las variantes GGUF permiten ejecucion en GPUs de consumo.
- GPU de consumo compatibles: la variante 2.5bpw (8,88 GB) cabe en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) y en 16 GB (RTX 4060 Ti 16GB, RTX 4080); la 3.1bpw (10,74 GB) requiere al menos 12 GB de VRAM dejando margen para el contexto.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), Ollama y otros servidores basados en GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Retencion vs original | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | 27,9B | BF16 | 55,71 GB | 100% (referencia) | Apache 2.0 | Hugging Face |
| Ora 3.1bpw (este repo) | 27,9B | GGUF | 10,74 GB | 100,1% | Apache 2.0 | Hugging Face |
| Ora 2.5bpw (este repo) | 27,9B | GGUF | 8,88 GB | 98,9% | Apache 2.0 | Hugging Face |
| Unsloth UD-IQ2_XXS | 27,9B | GGUF | 10,74 GB | no disponible | Apache 2.0 (heredada) | Hugging Face |
| ISTA-DASLab GSQ-RCO IQ2_XS | 27,9B | GGUF | 10,99 GB | no disponible | Apache 2.0 (heredada) | Hugging Face |

La variante 3.1bpw iguala en tamano a la de Unsloth y supera a la de ISTA en varios benchmarks (MBPP+, AIME26, GPQA Diamond, tau2-bench retail, BFCL multi-turn), mientras que la 2.5bpw es aproximadamente 2 GB mas pequena que ambas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web, es previsible que herede sesgos de dichos datos.
- Riesgo de alucinacion: no cuantificado en la model card; en tareas de razonamiento y generacion abierta debe validarse la salida.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, por lo que no puede garantizarse un rendimiento multilingue ni contextos largos.
- El encoder de vision es un archivo separado no incluido en el repositorio; sin el, el modelo solo funciona en modo texto.
- La cuantizacion a 2,5 bits por peso introduce una perdida media del 1,1% respecto al original (98,9% de retencion), con caidas mas notables en GPQA Diamond (86,9 frente a 90,1) y MBPP+ (91,0 frente a 94,2).
- El valor de retencion del 100,1% de la variante 3.1bpw es ruido de medida segun el propio autor, no una mejora real.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las obligaciones de atribucion y las condiciones del modelo base.
- Para produccion conviene validar el rendimiento real en el hardware objetivo, ya que no se publican datos de latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantizacion ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto de Ora Computing: https://www.oracomputing.com/en/contact
