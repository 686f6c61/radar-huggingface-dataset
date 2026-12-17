# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF es una cuantización híbrida de precisión mixta del modelo MoE DeepSeek-V4.1-Flash-1214 (aproximadamente 763.000 millones de parámetros según la model card), publicada por el usuario patrickbdevaney. El objetivo es empaquetar el modelo en un único archivo GGUF de 104,8 GB (repositorio de 113,8 GB en seis shards) para que quepa en una máquina con 128 GB de memoria unificada, concretamente una NVIDIA Jetson AGX Thor.

La receta combina poda de expertos (se conservan 312 de los 384 expertos enrutados por capa, de ahí "312E"), un pool de expertos en precisión mixta de unos 1,77 bits de media con cuantización IQ1_M y NVFP4, y el uso de tablas de búsqueda n-gram Engram que se construyen aparte desde el modelo base. El resultado mantiene una fidelidad medida frente al modelo sin podar de 0,7295 de acuerdo top-1 y 0,7406 de KL top-32 sobre 104.107 tokens de validación.

Es relevante porque demuestra que un MoE de escala frontera puede ejecutarse en hardware de borde con memoria unificada de 128 GB, con soporte de texto, imagen y tool calling, aunque requiere un fork específico de llama.cpp y no funciona en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 40 capas, 384 expertos enrutados por capa en el modelo base (312 tras poda); tablas Engram n-gram |
| Parametros totales | 449.944.496.952 según metadatos del Hub; la model card indica ~763B en el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens probados en llama.cpp; el motor CUDA reporta 8K y 200K |
| Tipos de cuantizacion | IQ1_M híbrido con precisión mixta (NVFP4 en parte del pool de expertos), media ~1,77 bits; drafter opcional en Q8_0; mmproj en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 104,8 GB) + mmproj bf16 (0,97 GB) + drafter Q8_0 opcional (7,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos enrutados por capa, donde reside la práctica totalidad de los parámetros, más dos tablas de búsqueda n-gram Engram de aproximadamente 203 GB. La cuantización aplica cuatro transformaciones para reducir el peso: poda de expertos a 312 por capa mediante ranking de saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibración), selección conjunta del conjunto de expertos a conservar y de la precisión de cada uno bajo un presupuesto fijo de bytes (build "U312g"), un pool de expertos en precisión mixta de ~1,77 bits con IQ1_M y NVFP4, y el uso de tablas Engram externas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Sí se documenta el proceso de validación de la cuantización: todas las comprobaciones se registraron antes de ver los datos y pasaron (fidelidad, 20/20 prompts de smoke test, plantilla de chat, fin de turno y drafter), con una prueba de cordura de imagen de 12/12. La fidelidad medida sobre 104.107 tokens retenidos es de 0,7295 de acuerdo top-1 y 0,7406 de KL top-32 frente al modelo 1214 sin podar; el motor CUDA con los mismos pesos obtiene 0,7278 y 0,7511.

## Capacidades

- Generación de texto conversacional con la plantilla de chat original del modelo 1214 incrustada en el GGUF (idéntica byte a byte a `chat_template.jinja`).
- Entrada de imagen mediante el proyector multimodal mmproj (pipeline image-text-to-text); prueba de cordura de imagen superada 12/12.
- Tool calling y tool calling en paralelo, con parseo incluido en el fork de llama.cpp.
- Decodificación especulativa opcional con el drafter DSpark (Q8_0), que aporta aproximadamente un 14 % más de velocidad de decodificación.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento o thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware de borde con 128 GB de memoria unificada: el modelo está diseñado y probado para una Jetson AGX Thor, de modo que un MoE de escala frontera puede ejecutarse sin GPU de centro de datos, a unos 8,1 tok/s en decodificación plana y 9,1 tok/s con drafter.
- Asistentes conversacionales con tool calling: la plantilla de chat original y el parseo de llamadas a herramientas (incluidas paralelas) permiten integrar el modelo en flujos de agente que consultan APIs externas mediante el servidor compatible con OpenAI.
- Procesamiento de documentos con imagen: el soporte image-text-to-text con mmproj permite tareas de comprensión de capturas, diagramas o documentos escaneados en entornos sin conexión.
- Prototipado de agentes multi-paso en entornos aislados: al ejecutarse localmente con licencia MIT, es adecuado para experimentar con razonamiento encadenado y uso de herramientas sin depender de servicios en la nube.
- Evaluación de técnicas de compresión de MoE: la receta documentada (poda por saliencia, presupuesto de bytes, precisión mixta) y las métricas de fidelidad publicadas sirven como referencia reproducible para investigar cuantización extrema de modelos grandes.
- Despliegue en vehículos o robots con Jetson Thor: la memoria unificada de 128 GB y el consumo contenido permiten llevar un modelo de este tamaño a plataformas embebidas con CUDA sm_110.
- Generación de código asistida en local: el modelo base es de propósito general y el stack incluye tool calling, aunque no se han publicado benchmarks de código en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad frente al modelo base y velocidades de inferencia en Jetson AGX Thor:

| Metrica | llama.cpp fork (este repo) | Motor CUDA (repo Thor) |
|---|---|---|
| Decodificación plana | ~8,1 tok/s (contexto 16K) | 24,1 tok/s a 8K; 22,4 a 200K |
| Decodificación especulativa | ~9,1 tok/s (drafter DSpark) | 32,1 tok/s a 8K |
| Prefill | ~36 tok/s en prompts cortos; lento en prompts largos | 311 tok/s a 8K |
| KL top-32 frente al base | 0,7406 | 0,7511 |
| Acuerdo top-1 | 0,7295 | 0,7278 |
| Pesos | 104,8 GB GGUF en 6 shards + 0,97 GB mmproj + 7,98 GB drafter opcional | 108,3 GiB + 3,42 GiB overlay |

Las velocidades de llama.cpp son medianas sobre 12 prompts con salidas de 256 tokens. El brazo plano tenía cargado el mmproj; el brazo con drafter no.

## Requisitos de hardware

- Memoria: aproximadamente 128 GB de memoria unificada. Probado solo en NVIDIA Jetson AGX Thor (128 GB, CUDA, sm_110). A 16K de contexto, la memoria libre mínima observada fue de 11,6 GiB en modo plano (con mmproj) y 3,8 GiB con el drafter (sin mmproj).
- Disco: unos 105 GB para el GGUF y unos 203 GB adicionales en una NVMe local para los dos archivos de filas Engram, que se construyen una vez desde el modelo base.
- Plataformas no probadas: DGX Spark, AMD Strix Halo de 128 GB y Apple Silicon de 128 GB se consideran plausibles, pero no se han ejecutado; hay recetas de portabilidad en el directorio PORTING del repositorio.
- GPU recomendadas: Jetson AGX Thor es la única plataforma validada. Para otra GPU NVIDIA habría que recompilar el fork con su compute capability (por ejemplo 89), lo cual no está probado.
- Opciones de despliegue: exclusivamente el fork `patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`, etiqueta `v41-1214-u312`, compilado con `-DGGML_CUDA=ON` y `-DCMAKE_CUDA_ARCHITECTURES=110` para Thor. llama.cpp estándar, Ollama y LM Studio no pueden cargar el archivo.
- Latencia y throughput: ver la tabla de benchmarks (8,1 tok/s plana y 9,1 tok/s especulativa en llama.cpp; 24,1 y 32,1 tok/s en el motor CUDA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (DeepSeek-V4.1-Flash-1214 312E IQ1_M, llama.cpp fork) | ~450B según Hub (~763B base) | 16K probados | 8,1 tok/s plana; 9,1 tok/s con drafter; KL top-32 0,7406 | MIT | GGUF en Hugging Face, requiere fork |
| DeepSeek-V4.1-Flash-1214-128GB-312E-Thor (motor CUDA del mismo autor) | Mismos pesos | 8K a 200K | 24,1 tok/s a 8K; 32,1 tok/s especulativa; KL top-32 0,7511 | MIT | Pesos para motor CUDA propio |
| Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~763B | no disponible | Referencia de fidelidad | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp; llama.cpp estándar, Ollama y LM Studio no cargan el archivo.
- Los archivos de filas Engram son obligatorios y no están incluidos: hay que construirlos una vez desde el modelo base y ocupan unos 203 GB en NVMe.
- Solo está probado en Jetson AGX Thor; otras plataformas de 128 GB (DGX Spark, Strix Halo, Apple Silicon) no se han validado.
- El prefill es lento en prompts largos en el fork de llama.cpp (~36 tok/s en prompts cortos).
- El drafter y el mmproj juntos dejan menos de 3 GiB libres en el build 1017; la documentación recomienda no usar ambos simultáneamente.
- La poda de expertos introduce una divergencia medible frente al modelo base (acuerdo top-1 de 0,7295), que puede afectar a tareas sensibles a la fidelidad.
- La cuantización a ~1,77 bits de media implica pérdida de precisión adicional; no hay benchmarks de tareas downstream publicados para cuantificar el impacto.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y el fork deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-Hybrid-Quant-GGUF
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio de recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Repositorio con motor CUDA (Thor): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-Thor
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los metadatos del Hub)
