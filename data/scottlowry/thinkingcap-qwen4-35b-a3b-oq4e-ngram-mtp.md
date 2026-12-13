# scottlowry/ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp es una cuantizacion mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario scottlowry. El artefacto se ha generado con oQ (oMLX v0.8.6rc2), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple, y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria mlx. La nomenclatura del repositorio indica una arquitectura Qwen4 de tipo MoE con 35B de parametros totales y 3B activos, ademas de una tabla de embeddings N-gram y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

El checkpoint combina varios formatos de almacenamiento: pesos afines de 4, 6 y 8 bits en grupos de 64 o 128, junto con una porcion importante en BF16. Segun la model card, el promedio efectivo es de 4,934 bits por peso excluyendo la tabla de embeddings N-gram, y de 8,922 bits por peso considerando el checkpoint completo. El repositorio ocupa 63,4 GB, de los cuales 38,1 GiB corresponden unicamente a la tabla N-gram de 20,48B de parametros logicos, lo que condiciona fuertemente los requisitos de memoria.

La relevancia de esta publicacion es doble: por un lado, muestra el estado de las tecnicas de cuantizacion mixta aplicadas a modelos MoE con componentes auxiliares (vision, MTP, N-gram); por otro, es un artefacto de muy reciente creacion y con nula traccion (0 descargas, 0 likes) en el momento de la consulta, por lo que debe tratarse como material experimental y no como una distribucion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (segun tag del repositorio); incluye modulo de vision y cabeza MTP |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje, 20,480B en embeddings N-gram, 0,447B en vision, 0,859B en cabeza MTP); el nombre del repo indica 35B-A3B para el modelo base |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64 y BF16; promedio efectivo 4,934 bits/peso sin N-gram y 8,922 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors para MLX (libreria mlx); cuantizacion oQ |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 con 35B de parametros totales y 3B activos, segun la nomenclatura del identificador. Sobre esa base, el checkpoint incorpora tres componentes adicionales que aparecen desglosados en la model card: un modulo de vision de 0,447B de parametros, una cabeza MTP de 0,859B para prediccion multi-token y una tabla de embeddings N-gram de 20,480B de parametros logicos. Esta ultima es la que domina el almacenamiento (38,1 GiB de los 59,0 GiB totales) y se mantiene en BF16, lo que explica que el promedio de bits por peso se dispare al contabilizarla.

La cuantizacion se ha realizado con oQ (oMLX v0.8.6rc2), que asigna precision de forma heterogenea: la mayor parte de los pesos del modelo de lenguaje (33,018B) se almacena en affine 4-bit con grupo 64, mientras que un subconjunto pequeno se conserva en 6 y 8 bits y una porcion de 20,950B permanece en BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones de atencion o decodificacion mas alla de la presencia de la cabeza MTP, que sugiere soporte para decodificacion especulativa multi-token.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base ThinkingCap-Qwen4-35B-A3B; el nombre "ThinkingCap" sugiere un modo de razonamiento extendido, aunque la model card no lo detalla.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B de parametros, por lo que cabe esperar capacidad multimodal imagen-texto, si bien no se documenta en la informacion disponible.
- Decodificacion especulativa: la cabeza MTP de 0,859B permite prediccion multi-token, orientada a acelerar la generacion.
- Embeddings N-gram: la tabla de 20,48B de parametros logicos apunta a un mecanismo de recuperacion o sesgo lexical basado en N-gramas, cuyo funcionamiento exacto no se describe.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no confirmado; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada amplia, aprovechando la integracion de mlx con el hardware Apple.
- Investigacion en cuantizacion: el checkpoint sirve como caso de estudio de oQ y de la distribucion heterogenea de bits (4/6/8/BF16) sobre un MoE con componentes auxiliares.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput frente a decodificacion autoregresiva clasica en el mismo hardware.
- Experimentacion con embeddings N-gram: la tabla de 20,48B de parametros logicos posibilita estudiar tecnicas de recuperacion lexical o sesgo de vocabulario en generacion.
- Prototipado multimodal: el modulo de vision, aunque pequeno (0,447B), permite probar pipelines imagen-texto en local sin depender de APIs.
- Reproducibilidad de artefactos comunitarios: util para verificar la fidelidad de la cuantizacion respecto al modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 63,4 GB (59,0 GiB); para cargarlo completo se necesita al menos esa cantidad de memoria, lo que descarta la mayoria de GPUs de consumo.
- Desglose de memoria: 19,6 GiB para el modelo de lenguaje, 38,1 GiB para la tabla N-gram, 0,8 GiB para vision y 0,5 GiB para la cabeza MTP.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 64 GB o superior (M2/M3/M4 Max o Ultra), dado que el formato es MLX.
- GPU NVIDIA: no es el objetivo del artefacto; no se documenta soporte para CUDA ni para vLLM, TGI o llama.cpp.
- Opciones de despliegue: libreria mlx (y presumiblemente mlx-lm / mlx-vlm); no se confirma compatibilidad con Ollama ni con otros runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp (este) | 56,823B logicos en checkpoint; 35B-A3B en el base | no disponible | Mixta 4/6/8/BF16, 8,922 bits/peso total | no disponible | Hugging Face, formato MLX |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Original (presumiblemente BF16) | no disponible | Hugging Face |
| Qwen4-35B-A3B (familia Qwen4) | 35B totales, 3B activos | no disponible | Multiples variantes comunitarias | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto sin traccion ni validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que haya sido probado por terceros.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B.
- Requisito de memoria elevado: 63,4 GB de checkpoint, con 38,1 GiB solo para la tabla N-gram, lo que limita el despliegue a equipos con memoria unificada muy amplia.
- Dependencia del ecosistema MLX: no es portable a CUDA ni a runners habituales como vLLM o llama.cpp sin conversion adicional.
- Falta de documentacion: no se detallan contexto, idiomas, datos de entrenamiento ni comportamiento del modo thinking.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; debe asumirse el comportamiento del modelo base, sin garantias.
- Cuantizacion mixta no verificada: la asignacion de bits por tensor puede degradar capas sensibles; no hay evaluacion de calidad publicada.
- Fecha de creacion muy reciente (2026-12-13) y sin actualizaciones posteriores documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen4-35B-A3B-oQ4e-ngram-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
