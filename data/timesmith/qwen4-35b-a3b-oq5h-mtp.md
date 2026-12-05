# timesmith/Qwen4-35B-A3B-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-oQ5h-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, una variante MoE (mixture of experts) de la familia Qwen4 que combina un modelo de lenguaje con un codificador de vision y una cabeza MTP (multi-token prediction). El checkpoint ha sido producido por el usuario timesmith mediante la herramienta oQ (oMLX v0.8.5), un esquema de cuantizacion de precision mixta orientado a la libreria MLX de Apple, lo que lo hace ejecutable en hardware Apple Silicon.

El modelo conserva 30.391 millones de parametros logicos distribuidos entre el modelo de lenguaje (8.605B), una tabla de embeddings N-gram de 20.480B, el modulo de vision (0.447B) y la cabeza MTP (0.859B). La nomenclatura "35B-A3B" sugiere un modelo de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el checkpoint cuantizado reporta 30.391B de parametros logicos.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal con capacidad de prediccion multi-token y decodificacion especulativa; por otro, ilustra una tecnica de cuantizacion agresiva (11.010 bits por peso de media en el checkpoint completo) que permite reducir el almacenamiento a 41,8 GB manteniendo partes del modelo en BF16 y otras en 5, 6 u 8 bits. No se dispone de model card oficial de Qwen4-35B-A3B ni de datos de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulo de vision y cabeza MTP (multi-token prediction); inferencia via MLX |
| Parametros totales | 30.390.942.355 (30.391B logicos) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 5-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX), cuantizacion oQ |
| Bits efectivos por peso | 11.010 (checkpoint completo); 21.362 excluyendo la tabla de embeddings N-gram |
| Tamano del repositorio | 41,8 GB (38,951 GiB) |
| Libreria de inferencia | mlx |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun el tag `qwen4_moe`, complementado con un modulo de vision (0,447B de parametros) que habilita entrada multimodal, y una cabeza MTP de 0,859B de parametros. La cabeza MTP permite predecir varios tokens por paso, lo que se asocia habitualmente a decodificacion especulativa y a un mayor throughput en generacion. El modelo incluye ademas una tabla de embeddings N-gram de 20.480B de parametros logicos, que constituye el 67,39% del total y que se almacena en cuantizacion affine 5-bit con grupo 32 (6,00 bits efectivos).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO, ya que la model card del checkpoint cuantizado no lo detalla y no se ha proporcionado la ficha del modelo original. La innovacion tecnica documentada es la cuantizacion mixta de oQ: el modelo de lenguaje ocupa 24,960 GB, la tabla N-gram 15,360 GB, la vision 0,893 GB y la cabeza MTP 0,611 GB, con distintas precisiones asignadas por componente (BF16 para 0,973B de pesos, U32 para 5,276B, y cuantizaciones de 5 a 8 bits para el resto).

## Capacidades

- Generacion de texto y razonamiento en un modelo de lenguaje de 8.605B parametros logicos.
- Procesamiento de vision: el checkpoint incluye un modulo visual de 0,447B de parametros, lo que indica soporte de entrada de imagenes.
- Prediccion multi-token (MTP): la cabeza dedicada de 0,859B permite generar varios tokens por paso, orientada a acelerar la decodificacion.
- Capacidad de mezcla de expertos: enrutamiento a subconjuntos de parametros por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano.
- Tabla de embeddings N-gram de gran tamano (20.480B), que sugiere un mecanismo de memoria o recuperacion basado en n-gramas integrado en el modelo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: al estar empaquetado para MLX, el modelo puede ejecutarse en Macs con memoria unificada suficiente (el checkpoint ocupa 41,8 GB), lo que permite desplegar un modelo multimodal MoE en estaciones de trabajo Apple sin GPU dedicada.
- Prototipado de asistentes multimodales: el modulo de vision integrado permite construir demos que reciben imagenes y texto y generan respuestas, util para validar productos de analisis documental o descripcion de imagenes antes de pasar a produccion.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token es adecuada para escenarios interactivos (chat, autocompletado) donde la latencia por token es critica y se quiere aprovechar la decodificacion especulativa.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio reproducible de oQ, permitiendo medir el impacto de asignar 5, 6 u 8 bits a distintos componentes (atencion, MLP, embeddings) sobre la calidad final.
- Evaluacion de mecanismos N-gram en LLM: la tabla de embeddings N-gram de 20.480B es un objeto de estudio para investigar como los modelos hibridos combinan recuperacion lexica con atencion neuronal en tareas de memoria de largo plazo.
- Despliegue en entornos con memoria limitada: la reduccion a 11,010 bits por peso de media (frente a 16 bits en BF16) permite cargar el modelo en equipos con 48-64 GB de memoria unificada, algo inviable con el checkpoint original en BF16.
- Fine-tuning o adaptacion con LoRA sobre MLX: la disponibilidad de pesos en safetensors y la libreria MLX facilitan experimentos de adaptacion sobre el modelo cuantizado para dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint completo ocupa 38,951 GiB (41,824 GB), por lo que se necesita un equipo con al menos 48 GB de memoria unificada o VRAM para cargarlo con margen para el contexto y los estados de activacion.
- GPU recomendadas: al estar en formato MLX, el destino natural es Apple Silicon (M2 Ultra, M3 Ultra, M4 Max con 48-128 GB de memoria unificada). No se documenta soporte para CUDA en esta ficha.
- Cabe en GPU de consumo: en el ecosistema Apple, si, en configuraciones de 48 GB o superiores (M4 Max 48 GB, M3 Ultra 96 GB, M2 Ultra 64 GB). En GPU NVIDIA de consumo (RTX 4090 con 24 GB) no cabe el checkpoint completo sin cuantizacion adicional o descarga parcial.
- Opciones de despliegue: libreria MLX (mlx-lm y utilidades oMLX). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. La presencia de la cabeza MTP sugiere una mejora de throughput por decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base Qwen4-35B-A3B sin cuantizar, por lo que la comparativa cuantitativa no esta disponible. A continuacion se comparan aspectos estructurales conocidos frente a alternativas plausibles de la misma categoria (MoE de ~30-35B con capacidades multimodales), marcando como "no disponible" los campos sin informacion.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5h-mtp (este) | 30.391B logicos | no disponible | no disponible | no disponible | safetensors MLX (oQ) |
| Qwen4-35B-A3B (base) | ~35B (por nomenclatura) | ~3B (por nomenclatura) | no disponible | no disponible | no disponible |
| Alternativa MoE ~30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- El checkpoint es una cuantizacion mixta de terceros (usuario timesmith, herramienta oQ), no una publicacion oficial del equipo Qwen; la calidad puede diferir de la del modelo original.
- La cuantizacion a 5 y 6 bits en partes del modelo (incluida la tabla N-gram) puede degradar tareas sensibles a precision, como matematicas, codigo o razonamiento de varios pasos; no se aportan evaluaciones que lo cuantifiquen.
- El modelo esta empaquetado exclusivamente para MLX; no hay evidencia de compatibilidad con CUDA, vLLM o llama.cpp, lo que limita su uso a hardware Apple.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo multimodal, existe riesgo adicional de errores en la interpretacion de imagenes.
- El uso de una tabla de embeddings N-gram de gran tamano implica un consumo de memoria significativo (14,305 GiB) que puede limitar el contexto efectivo disponible en equipos con memoria ajustada.
- No se documentan restricciones de uso, pero la ausencia de licencia explicita es en si misma un riesgo legal para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ5h-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper o blog oficial de Qwen4: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
