# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de 8.953.803.264 parametros (aproximadamente 9B) desarrollado por Qwen, y esta version cuantizada incluye el modulo de prediccion multi-token (multi-token prediction) del modelo original.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados con metricas de fidelidad publicadas (KL divergence y top-1 agreement frente a los pesos BF16 de referencia), lo que permite a desarrolladores evaluar el impacto de la cuantizacion antes de desplegar. El archivo Q4_K_M ocupa 5.580 GB y, segun el autor, cabe en GPUs de 24 GB o superiores y en Apple Silicon con contextos de hasta 256K tokens.

El repositorio esta etiquetado para generacion de texto en ingles y coreano, con licencia Apache 2.0, y dispone de soporte multimodal opcional mediante archivos mmproj separados para llama-mtmd-cli.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B, con modulo de prediccion multi-token) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Hasta 256K tokens segun el autor |
| Tipos de cuantizacion | GGUF cuantizado (Q4_K_M documentado; otros niveles en BENCHMARKS.md) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos mmproj BF16 y Q8_0 para multimodal |

## Arquitectura y entrenamiento

El modelo es una conversion a GGUF y cuantizacion de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9B parametros. La model card de esta conversion no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion remite a la model card original de Qwen/Qwen3.5-9B.

La innovacion tecnica destacable en esta publicacion es que los archivos GGUF incluyen el modulo de prediccion multi-token del modelo original, y que se acompanan de archivos mmproj (BF16 y Q8_0) que habilitan entrada multimodal mediante llama-mtmd-cli. La cuantizacion se realizo con tecnicas de imatrix (segun los tags del repositorio), y el autor publica metricas de fidelidad frente a los pesos BF16 de referencia: para Q4_K_M, KL de 0.015133 y top-1 del 94.603% en WikiText-2, y KL de 0.014435 y top-1 del 95.069% en un conjunto held-out.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3.5-9B, no detalladas en la model card de la conversion).
- Prediccion multi-token integrada en los archivos GGUF.
- Entrada multimodal opcional mediante los archivos mmproj (BF16 o Q8_0) y llama-mtmd-cli.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso con llama.cpp.
- Soporte de plantillas de chat via `--jinja`.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el archivo Q4_K_M (5.580 GB) permite ejecutar el modelo en GPUs como RTX 4090 o A5000 con margen para contextos largos, usando llama-cli o llama-server.
- Inferencia en Apple Silicon: el autor indica compatibilidad con Macs de Apple Silicon hasta 256K de contexto, adecuado para asistentes locales sin dependencia de la nube.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens permite resumir o analizar contratos, informes o codebases completos en una sola pasada.
- Atencion al cliente en ingles y coreano: el soporte bilingue y el formato conversacional permiten construir chatbots multi-turno para mercados angloparlantes y coreanos.
- Pipelines de generacion de codigo asistida: integrable en flujos de CI/CD o editores mediante llama.cpp y plantillas Jinja, siempre que se validen las capacidades de codigo del modelo base.
- Analisis multimodal ligero: con los archivos mmproj y llama-mtmd-cli se pueden procesar imagenes junto a texto en entornos locales, por ejemplo para extraccion de informacion de capturas o documentos escaneados.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a investigadores medir el compromiso entre tamano y fidelidad antes de elegir un nivel de cuantizacion para produccion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5.580 GB | 0.015133 | 94.603% | 0.014435 | 95.069% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5.6 GB para el archivo Q4_K_M en inferencia; el resto de niveles de cuantizacion se detallan en BENCHMARKS.md (no incluidos en la informacion disponible).
- GPU recomendadas: el autor indica que cabe en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A5000, A100, H100) con contextos de hasta 256K tokens.
- Compatibilidad con consumer GPU: si, en GPUs de 24 GB como la RTX 4090; en GPUs de menor VRAM seria necesario reducir contexto o usar cuantizaciones mas agresivas.
- Apple Silicon: soportado, segun el autor, hasta 256K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-mtmd-cli para multimodal; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | ~9B | Hasta 256K (segun autor) | GGUF | Apache 2.0 | Cuantizacion de Qwen3.5-9B con metricas KL publicadas |
| Qwen/Qwen3.5-9B | ~9B | No disponible en esta ficha | Pesos originales (BF16) | Apache 2.0 (heredada) | Modelo base de referencia |
| Otras cuantizaciones GGUF de Qwen3.5-9B | ~9B | Depende del archivo | GGUF | Apache 2.0 | El autor compara con rivales en BENCHMARKS.md, no incluidos aqui |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otras familias (Llama, Mistral, Gemma) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; dependen del modelo base Qwen3.5-9B.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se publican evaluaciones de factualidad en esta ficha.
- Idiomas: la model card solo declara ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Qwen/Qwen3.5-9B.
- Cuantizacion: el uso de Q4_K_M introduce una perdida medible de fidelidad (top-1 del 94.603% en WikiText-2 frente a BF16); para tareas sensibles a precision puede requerirse un nivel de cuantizacion superior.
- Compatibilidad: requiere una build reciente de llama.cpp (el autor enlaza una revision concreta) para el modulo de prediccion multi-token.
- Multimodal: requiere descargar archivos mmproj adicionales y usar llama-mtmd-cli; no funciona con llama-cli estandar.
- Capacidades de tool calling y agentes: no documentadas en la informacion disponible; deben validarse antes de usarlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/BENCHMARKS.md
