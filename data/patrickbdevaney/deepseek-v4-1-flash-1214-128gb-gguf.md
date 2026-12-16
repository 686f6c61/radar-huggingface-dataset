# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-GGUF es una cuantización agresiva del modelo base DeepSeek-V4.1-Flash-1214, un mixture-of-experts (MoE) de aproximadamente 763.000 millones de parámetros, publicada por el usuario patrickbdevaney. El objetivo es empaquetar el modelo en un GGUF de 104,8 GB (repartido en 6 shards) para que pueda ejecutarse en una única máquina con 128 GB de memoria unificada, concretamente una NVIDIA Jetson AGX Thor.

La cuantización combina poda de expertos (se conservan 312 de los 384 expertos enrutados por capa, seleccionados por saliencia) con una mezcla de precisiones que promedia unos 1,77 bits por peso (mayoritariamente IQ1_M, con algunos expertos sensibles en IQ2_XXS, IQ2_XS o Q3_K). El resultado es un modelo que mantiene una fidelidad medida frente al original (0,7295 de acuerdo top-1 y 0,7406 de KL top-32 sobre 104.107 tokens de validación) pero que requiere un fork específico de llama.cpp, ya que las distribuciones estándar de llama.cpp, Ollama y LM Studio no pueden cargarlo todavía.

Su relevancia radica en que demuestra que un modelo de razonamiento de escala frontera puede ejecutarse localmente en hardware de borde con memoria unificada de 128 GB, incluyendo visión (mmproj) y tool calling, aunque con tasas de decodificación moderadas (~8-9 tok/s en llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 40 capas, 384 expertos enrutados por capa (312 tras poda) |
| Parametros totales | ~763.000 millones (modelo base); 449.944.496.952 en los metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens probados en llama.cpp; el motor CUDA reporta funcionamiento hasta 200K |
| Tipos de cuantizacion | IQ1_M (mayoría), IQ2_XXS, IQ2_XS, Q3_K (expertos sensibles); Q8_0 para el drafter DSpark; bf16 para el mmproj |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 104,8 GB) + mmproj bf16 (0,97 GB) + drafter opcional (7,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa, donde reside la práctica totalidad de los ~763B parámetros. Además, incorpora dos tablas de búsqueda n-grama "Engram" de aproximadamente 203 GB que se construyen una sola vez a partir del modelo base y deben residir en un NVMe local. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal de esta release es el pipeline de compresión en cuatro pasos que permite reducir el modelo a 128 GB: poda de expertos por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibración, con un solver que elige conjuntamente el conjunto de expertos a conservar y la precisión de cada uno bajo un presupuesto fijo de bytes), cuantización mixta a ~1,77 bits por peso, y la inclusión de un drafter especulativo opcional (DSpark) que aporta aproximadamente un 14% de mejora en decodificación. El repositorio incluye además el chat template original del modelo 1214 byte a byte y soporte de visión mediante mmproj.

## Capacidades

- Generación de texto conversacional con el chat template original del modelo base.
- Razonamiento y matemáticas (capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214).
- Generación de código.
- Tool calling y tool calling en paralelo, con parseo integrado en el fork de llama.cpp.
- Capacidades de agente y razonamiento multi-paso.
- Visión (entrada de imagen) mediante el mmproj bf16 incluido.
- Decodificación especulativa opcional con el drafter DSpark.
- Compatibilidad con API OpenAI (`/v1/chat/completions`) a través de `llama-server`.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).

## Casos de uso

- Inferencia local de un modelo frontera en hardware de borde: despliegue en una Jetson AGX Thor de 128 GB para escenarios sin conectividad o con requisitos de privacidad, aprovechando que todo el modelo cabe en memoria unificada.
- Asistente conversacional con tool calling: el modelo parsea llamadas a herramientas y llamadas paralelas, por lo que puede integrarse en flujos de automatización que consulten APIs externas.
- Procesamiento de documentos con imagen: la inclusión del mmproj permite tareas image-text-to-text, como extracción de información de capturas o diagramas.
- Razonamiento multi-paso en entornos aislados: útil para análisis técnico o depuración de código en máquinas sin acceso a la nube.
- Evaluación e investigación de técnicas de compresión: el repositorio documenta fidelidad medida (KL top-32, acuerdo top-1) frente al modelo sin podar, lo que lo convierte en una referencia para estudiar poda de expertos y cuantización extrema.
- Prototipado de agentes con decodificación especulativa: el drafter DSpark permite experimentar con aceleración especulativa en llama.cpp (~9,1 tok/s frente a ~8,1 tok/s en modo plano).
- Servicio local compatible con OpenAI: `llama-server` expone un endpoint compatible con la API de OpenAI, facilitando la integración con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de fidelidad y velocidad:

| Metrica | llama.cpp fork (este repo) | Motor CUDA (repo Thor) |
|---|---|---|
| Decode plano | ~8,1 tok/s (contexto 16K) | 24,1 tok/s @ 8K; 22,4 @ 200K |
| Decode especulativo | ~9,1 tok/s (drafter DSpark) | 32,1 tok/s @ 8K |
| Prefill | ~36 tok/s en prompts cortos | 311 tok/s @ 8K |
| KL top-32 frente al base | 0,7406 | 0,7511 |
| Acuerdo top-1 | 0,7295 | 0,7278 |
| Pesos | 104,8 GB GGUF en 6 shards + 0,97 GB mmproj + 7,98 GB drafter | 108,3 GiB + 3,42 GiB overlay |

Las velocidades de llama.cpp son medianas sobre 12 prompts con salidas de 256 tokens. La fidelidad se midió sobre 104.107 tokens de validación.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 128 GB de memoria unificada. Probado únicamente en NVIDIA Jetson AGX Thor (128 GB, CUDA, sm_110). Con contexto de 16K, la memoria libre mínima observada fue de 11,6 GiB en modo plano (con mmproj) y 3,8 GiB con el drafter (sin mmproj).
- GPU recomendadas: Jetson AGX Thor (única plataforma probada). DGX Spark, AMD Strix Halo 128 GB y Apple Silicon de 128 GB son plausibles pero no se han probado.
- Cabe en GPU consumer: no, requiere 128 GB de memoria unificada.
- Almacenamiento: ~105 GB para el GGUF y ~203 GB adicionales en un NVMe local para los dos ficheros de filas Engram, que se construyen una vez a partir del modelo base.
- Opciones de despliegue: exclusivamente el fork de llama.cpp `patrickbdevaney/llama.cpp` (rama `deepseek-v4.1-reap-thor`, tag `v41-1214-u312`). llama.cpp estándar, Ollama y LM Studio no pueden cargar el fichero. El repositorio Thor ofrece un motor CUDA propio con ~3x más velocidad.
- Latencia y throughput: ~8,1 tok/s en decodificación plana y ~9,1 tok/s con drafter en llama.cpp; prefill de ~36 tok/s en prompts cortos, lento en prompts largos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna, entre el propio modelo cuantizado y el modelo base sin podar (fidelidad de 0,7295 de acuerdo top-1), y entre las dos implementaciones (llama.cpp fork y motor CUDA).

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp; no funciona con llama.cpp estándar, Ollama ni LM Studio.
- Solo se ha probado en Jetson AGX Thor; otras plataformas de 128 GB son plausibles pero no verificadas.
- Los ficheros de filas Engram (~203 GB) no están incluidos y deben construirse a partir del modelo base, lo que añade complejidad y espacio en disco.
- La poda de expertos (312 de 384) y la cuantización a ~1,77 bits por peso implican una pérdida de fidelidad medible frente al modelo base (acuerdo top-1 de 0,7295).
- El prefill es lento en prompts largos en la implementación de llama.cpp.
- El drafter y el mmproj compiten por memoria: con ambos cargados quedan menos de 3 GiB libres en el build 1017.
- Riesgo de alucinación: no disponible (no se documenta).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base DeepSeek-V4.1-Flash-1214 debe verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una release muy reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio del proyecto (recetas de portado): https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Versión con motor CUDA (Thor): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-Thor
