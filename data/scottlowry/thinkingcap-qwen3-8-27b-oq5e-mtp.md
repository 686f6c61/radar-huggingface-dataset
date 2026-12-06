# scottlowry/ThinkingCap-Qwen3.8-27B-oQ5e-mtp

## Resumen

ThinkingCap-Qwen3.8-27B-oQ5e-mtp es una cuantizacion mixta de precisión del modelo ThinkingCap-Qwen3.8-27B, desarrollado por bottlecapai y cuantizado por el usuario scottlowry mediante la herramienta oQ (oMLX v0.7.4.dev1). Se trata de un checkpoint de 27.781 millones de parametros derivado de la familia Qwen3.5, con arquitectura transformer que incorpora una cabeza MTP (multi-token prediction) y un modulo de vision, orientado a inferencia local en hardware Apple Silicon gracias al formato MLX.

El modelo resuelve el problema de ejecutar un modelo de casi 28B parametros en equipos con memoria unificada limitada, reduciendo el peso del checkpoint a 20,5 GB con una media efectiva de 5,889 bits por peso. La cuantizacion es selectiva: el 87,97% de los pesos se almacena en 5 bits afín con grupo 64, mientras que capas sensibles (probablemente atencion, embeddings y proyecciones de vision) se mantienen en 6, 8 o BF16 para preservar calidad.

Es relevante porque combina tres elementos poco habituales en un solo artefacto: cuantizacion mixta de alta calidad, soporte de vision y una cabeza MTP que puede habilitar decodificacion especulativa. Sin embargo, la informacion publicada es escasa: no hay licencia declarada, ni idiomas, ni resultados de benchmarks, lo que limita su evaluacion rigurosa antes de un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con cabeza MTP y modulo de vision |
| Parametros totales | 27.781.427.952 (27,781B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 5 bits afín grupo 64 (87,97%), 6 bits afín grupo 64 (5,56%), 8 bits afín grupo 64 (4,61%), BF16 (1,86%); media efectiva 5,889 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), 20,5 GB en repositorio |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base bottlecapai/ThinkingCap-Qwen3.8-27B, que a su vez deriva de la arquitectura Qwen3.5. La estructura incluye tres componentes diferenciados segun el desglose de almacenamiento: el modelo de lenguaje (26,896B parametros, 17,848 GiB), un modulo de vision (0,461B parametros, 0,858 GiB) y una cabeza MTP (0,425B parametros, 0,340 GiB). La presencia de vision y MTP sugiere un modelo multimodal con capacidad de prediccion multi-token.

La cuantizacion se realizo con oQ de oMLX v0.7.4.dev1, que aplica precision mixta por capas: la mayor parte del modelo en 5 bits, con capas seleccionadas elevadas a 6 y 8 bits, y un 1,86% de los pesos (0,516B) mantenidos en BF16. Esta estrategia busca minimizar la perdida de calidad en capas criticas sin disparar el tamano total. El checkpoint fue re-cuantizado el 2026-11-11, por lo que versiones anteriores deben descargarse de nuevo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. Tampoco se detalla el mecanismo exacto de decodificacion especulativa que habilita la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen3.5 esta disenado para tareas de razonamiento, aunque no se publican benchmarks que lo confirmen en esta cuantizacion.
- Procesamiento de vision: incluye un modulo de vision de 0,461B parametros, lo que permite entrada de imagenes junto con texto.
- Prediccion multi-token (MTP): la cabeza dedicada puede acelerar la decodificacion mediante generacion especulativa de varios tokens por paso.
- Ejecucion local en Apple Silicon: el formato MLX permite inferencia nativa en chips M-series con memoria unificada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 20,5 GB cabe en equipos con 32 GB o mas de memoria unificada, permitiendo ejecutar un modelo de 27,8B sin GPU dedicada mediante MLX.
- Asistentes multimodales de escritorio: el modulo de vision permite procesar capturas de pantalla, documentos escaneados o fotografias junto con instrucciones de texto en aplicaciones nativas de macOS.
- Prototipado rapido de razonamiento: la cabeza MTP puede reducir la latencia en tareas de generacion larga, util para iterar sobre prompts en desarrollo.
- Procesamiento de documentos con contexto visual: combinacion de vision y generacion de texto para extraer y resumir informacion de PDFs o imagenes.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio para evaluar el impacto de precisiones mixtas (5/6/8/BF16) en calidad frente al modelo base.
- Desarrollo de pipelines offline y privados: al ejecutarse localmente, evita el envio de datos a APIs externas, adecuado para entornos con requisitos de confidencialidad.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 20,5 GB para el checkpoint completo en formato MLX; se recomienda al menos 24 GB de memoria unificada para dejar margen al contexto y a los buffers de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M1/M2/M3/M4 Pro, Max o Ultra). No es compatible con CUDA de forma nativa por el formato MLX.
- Cabe en GPU consumer: si, en equipos Apple con 32 GB o mas de memoria unificada; no en GPUs NVIDIA consumer de 24 GB o menos por el formato y el tamano.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm y herramientas compatibles con MLX. No se indica soporte directo para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-oQ5e-mtp | 27,781B | no disponible | MLX safetensors 5,889 bits/peso | no disponible | Hugging Face (86 descargas) |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | 27,8B (aprox.) | no disponible | safetensors BF16 | no disponible | Hugging Face |
| Qwen3.5 (familia original) | variable | no disponible | safetensors, GGUF | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni del modelo base, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real y la calidad por idioma.
- Perdida por cuantizacion: aunque la precision mixta preserva capas criticas, el 87,97% de los pesos en 5 bits puede degradar tareas sensibles a precision, como matematicas complejas o generacion de codigo largo.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion en esta cuantizacion.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento del modelo base, no documentado en esta ficha.
- Dependencia de MLX: el checkpoint solo es utilizable en el ecosistema Apple Silicon; no hay versiones GGUF ni compatibilidad con CUDA.
- Versionado: el autor re-cuantizo el modelo el 2026-11-11; copias anteriores pueden diferir en calidad, por lo que conviene verificar la fecha de descarga.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta planificar casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/ThinkingCap-Qwen3.8-27B-oQ5e-mtp
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
