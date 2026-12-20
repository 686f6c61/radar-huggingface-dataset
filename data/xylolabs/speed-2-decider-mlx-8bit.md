# Xylolabs/Speed-2-Decider-MLX-8bit

## Resumen

Speed-2-Decider-MLX-8bit es una compilación cuantizada en 8 bits para Apple Silicon (formato MLX) del modelo Speed 2 Decider de sKT-Ai-Labs, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero para realizar decisiones tipadas: dado un estado actual y un conjunto de opciones, selecciona la óptima y devuelve probabilidades calibradas. Xylolabs publica esta versión cuantizada con `group_size=64`, manteniendo los enrutadores MoE en FP16 y las embeddings y atención en 8 bits.

La relevancia de esta versión radica en que ofrece una alternativa de despliegue local en hardware Apple Silicon con un peso de aproximadamente 0,793 GB, lo que permite ejecutar el modelo en equipos de consumo sin GPU dedicada. La cuantización a 8 bits preserva una alta fidelidad respecto al modelo base: la divergencia KL media es de 0,014588 y la coincidencia top-1 es del 90,58 %, con un 93,8 % de acierto en el conjunto de evaluación de 64 prompts.

El modelo está pensado para aplicaciones de enrutamiento, clasificación y toma de decisiones estructuradas, no como un asistente generalista. Su licencia Apache 2.0 facilita la integración en producción, siempre que se respete el aviso de copyright de los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (`group_size=64`); enrutadores MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base Speed 2 Decider es un Mixture-of-Experts entrenado desde cero específicamente para decisiones tipadas. La versión MLX-8bit se obtiene mediante un mapeo sin pérdida desde `Speed2CausalLM` a la clase estándar `MixtralForCausalLM` de MLX, con una correlación de coeficientes de Pearson (PCC) de 1,000000, lo que indica que la transformación de arquitectura no introduce degradación. Durante la cuantización se mantienen las embeddings y la atención en 8 bits, mientras que los enrutadores MoE permanecen en FP16 para preservar la precisión del enrutamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está diseñado para recibir un prompt con instrucciones, estado y una lista de opciones, y devolver la opción seleccionada junto con probabilidades normalizadas calculadas mediante log-softmax sobre las secuencias de tokens de cada opción.

## Capacidades

- Toma de decisiones tipadas: selecciona la opción óptima de un conjunto explícito de alternativas.
- Cálculo de probabilidades calibradas por opción mediante normalización log-softmax.
- Generación de texto condicionada a un formato de prompt estructurado (`### User:` / `### Assistant:`).
- Soporte de conversación multi-turno básica según el pipeline `text-generation`.
- Capacidad de enrutamiento y clasificación en dominios como atención al cliente (billing, shipping, technical).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos posibles (billing, shipping, technical) y devuelve la asignación con probabilidades, lo que permite umbralizar decisiones automáticas o escalar a revisión humana cuando la confianza es baja.
- Clasificación binaria de políticas: con opciones `true`/`false`, el modelo decide si aplicar un reembolso, aprobar una solicitud o activar una acción, devolviendo la probabilidad asociada para auditar la decisión.
- Despliegue local en Mac: al ocupar 0,793 GB en formato MLX, puede ejecutarse en portátiles Apple Silicon sin GPU dedicada, útil para prototipos y entornos de desarrollo sin conexión.
- Sistemas de recomendación de siguiente acción: dado un estado de sesión y un conjunto de acciones candidatas, el modelo puntúa cada una y permite seleccionar la de mayor probabilidad.
- Filtrado previo en pipelines de agentes: como clasificador ligero que decide qué herramienta o subagente debe atender una consulta antes de invocar un modelo mayor.
- Evaluación de fidelidad de cuantizaciones: la tabla de benchmarks incluida permite comparar variantes 3, 4, 6 y 8 bits y elegir el compromiso entre tamaño y precisión para un despliegue concreto.

## Benchmarks y rendimiento

La model card incluye una comparativa entre las distintas compilaciones MLX del modelo, evaluadas con divergencia KL media, coincidencia top-1 y acierto en un conjunto de 64 prompts:

| Build | Pesos (GB) | KL media | Top-1 medio | Decision 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| MLX-4bit | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| MLX-6bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| MLX-8bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,8 GB de pesos en 8 bits, más overhead de ejecución; el repo ocupa 0,8 GB.
- GPU recomendadas: hardware Apple Silicon (serie M) con soporte MLX; no aplica a GPU NVIDIA en esta compilación concreta.
- Cabe en equipos de consumo: sí, en cualquier Mac con Apple Silicon, incluidos modelos base con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), con variantes alternativas en GGUF y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Speed-2-Decider-MLX-8bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | 0,793 GB, 90,58 % top-1 |
| Speed-2-Decider-MLX-6bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | 0,642 GB, 90,19 % top-1 |
| Speed-2-Decider-MLX-4bit | no disponible | no disponible | Apache 2.0 | MLX safetensors | 0,491 GB, 87,34 % top-1 |
| Speed-2-Decider-GGUF | no disponible | no disponible | Apache 2.0 | GGUF | Variante para llama.cpp |
| Speed-2-Decider-NVFP4 | no disponible | no disponible | Apache 2.0 | NVFP4 | Variante para GPU NVIDIA |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría de decisión tipada.

## Limitaciones y advertencias

- El modelo está especializado en decisiones tipadas; su uso como asistente generalista no está respaldado por la documentación.
- No se han documentado sesgos conocidos, pero al ser un modelo entrenado desde cero sin información pública sobre el dataset, el riesgo de sesgos no es evaluable.
- Riesgo de alucinación en generación libre: el formato esperado es una lista de opciones; fuera de ese esquema la fiabilidad no está garantizada.
- No se ha especificado la longitud de contexto soportada, lo que limita el diseño de prompts largos.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- La cuantización a 8 bits introduce una divergencia KL media de 0,014588 respecto al modelo base; para aplicaciones sensibles a la calibración de probabilidades conviene validar contra el modelo original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
