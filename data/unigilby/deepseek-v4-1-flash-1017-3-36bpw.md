# unigilby/DeepSeek-V4.1-Flash-1017-3.36bpw

## Resumen

DeepSeek-V4.1-Flash-1017-3.36bpw es una cuantizacion mixta de precision por tensor del modelo deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario unigilby. No es un modelo entrenado desde cero, sino un checkpoint derivado cuyo objetivo es hacer viable la inferencia de un modelo MoE de 222.615.845.386 parametros totales en un Mac con Apple Silicon de 256 GB de memoria unificada (por ejemplo, un M5 Ultra 256 GB), manteniendo la ventana de contexto completa de 1.048.576 tokens, el drafter MTP DSpark y la torre de vision.

La relevancia de esta ficha radica en que demuestra una ruta practica para ejecutar modelos de escala frontera en hardware de consumo de gama alta sin GPU dedicada, mediante cuantizacion mixta guiada por una importance matrix y un layout de pesos optimizado para Metal. El resultado es un repositorio de 241 GB en disco con 224,44 GiB de tensores, con una fidelidad de logits frente al modelo original de KL media 0,0789 y una coincidencia top-1 del 94,1%.

El modelo base es un transformer MoE con atencion y expertos compartidos, capacidades multimodales (image-text-to-text) y decodificacion especulativa mediante un drafter MTP. Esta cuantizacion conserva la licencia MIT del original y esta pensada explicitamente para el runtime TensorFold Metal, no para ecosistemas CUDA convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y compartidos, atencion, torre de vision y drafter MTP (DSpark); cuantizacion mixta TensorFold |
| Parametros totales | 222.615.845.386 (segun safetensors); el backbone cableado a GPU suma 551,88B pesos en 216,14 GiB |
| Parametros activos | no disponible (la model card no publica el numero de parametros activos por token) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Mixta por tensor: MXFP4 sin perdida, a2g64, a2g32, a3g64, a4g64, a5g64, a6g64, a8g64, FP8 y BF16; media global 3,40 bpw en los 47 shards |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout tensorfold-dsv41-mixedbit v1, offsets alineados a 256 bytes para Metal) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que combina expertos enrutados (543,58B pesos en las matrices w1, w2, w3) con expertos compartidos (1,42B) y una parte densa Engram junto con routers, normas y tensores hc_*. Incorpora ademas una torre de vision (0,49B, BF16) para la pipeline image-text-to-text y un drafter MTP DSpark (14,23B) para decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Se parte de una importance matrix de 800.239 tokens y de conteos de enrutamiento por experto obtenidos de unsloth/DeepSeek-V4.1-Flash-1017-GGUF. Sobre esa base se resuelve una optimizacion de mochila multiple-choice sobre el error relativo medido en GPU para las 46.429 matrices recuantizables, con un presupuesto de 215,555 GiB de pesos cableados. Las matrices recuantizadas usan codigos sin signo empaquetados al estilo MLX (weight = scale * q + bias, con scales y biases en BF16 y grupo de 64 o 32), inicializados con min-max y refinados con dos ajustes de minimos cuadrados ponderados por la imatrix. Los tensores marcados como keep son copias identicas byte a byte del checkpoint original. El resultado es de 3,36 bpw en el backbone y 3,31 bpw en los expertos enrutados, con 3,77 bpw efectivos ponderados por frecuencia de enrutamiento, ya que el 56,8% del trafico de tokens recae en expertos conservados en MXFP4 sin perdida.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento multimodal image-text-to-text gracias a la torre de vision incluida (0,90 GiB, BF16, no cableada al backbone).
- Contexto largo extremo: ventana de 1.048.576 tokens, validada con recuperacion tipo needle en 32K, 131K y 500K, y verificada a 1.011.610 tokens en un M5 Ultra de 256 GB.
- Function calling de una sola herramienta: 20/20 en las pruebas de calidad reportadas.
- Decodificacion especulativa mediante el drafter DSpark MTP, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think ni un modo de razonamiento explicito.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir codebases enteros o documentacion extensa en una sola pasada y responder preguntas cruzadas entre ficheros, algo inviable en modelos con ventanas de 32K o 128K.
- Asistentes de investigacion sobre corpus largos: permite cargar articulos, informes o transcripciones de cientos de miles de tokens y mantener coherencia en conversaciones multi-turno sin truncar el material de referencia.
- Procesamiento de documentos con imagenes: la pipeline image-text-to-text y la torre de vision permiten extraer y razonar sobre diagramas, capturas o paginas escaneadas junto con su texto asociado.
- Desarrollo local en Apple Silicon: un equipo con M5 Ultra de 256 GB puede servir el modelo con 85,7 tok/s en codigo y 68,1 tok/s en chat, suficiente para prototipado interactivo sin depender de la nube.
- Evaluacion de modelos en aislamiento: util para investigadores que necesitan ejecutar un MoE de gran escala en hardware local con contexto completo, por ejemplo para estudios de fidelidad de cuantizacion o de recuperacion en contexto largo.
- Automatizacion con function calling: el modelo resuelve llamadas a una sola herramienta de forma fiable (20/20), lo que permite integrarlo en flujos de extraccion estructurada o consulta a APIs internas.
- Pruebas de recuperacion en contexto muy largo: los resultados de needle recall a 500K y 1M tokens lo hacen adecuado para validar pipelines de RAG de contexto extendido antes de desplegarlos en produccion.

## Benchmarks y rendimiento

| Metrica | Este modelo (3,36 bpw) | Modelo base (release) |
|---|---|---|
| MMLU-200 (greedy) | 86,5% (173/200) | 89,0% (178/200) |
| Function calling de una herramienta | 20/20 | no disponible |
| Needle recall en contexto largo | 9/9 (32K, 131K, 500K) | no disponible |
| Needle recall a 1.011.610 tokens | verificado en M5 Ultra 256 GB | no disponible |
| Fidelidad de logits (KL media, 38 prompts) | 0,0789 | referencia |
| Coincidencia top-1 | 94,1% | referencia |
| Throughput codigo (M5 Ultra 256 GB) | 85,7 tok/s | no disponible |
| Throughput chat (M5 Ultra 256 GB) | 68,1 tok/s | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K del modelo base en la informacion disponible mas alla de los datos anteriores.

## Requisitos de hardware

- Memoria: disenado para un Mac con Apple Silicon de 256 GB de memoria unificada (M5 Ultra 256 GB). El conjunto de residencia del backbone es de 216,5 GiB.
- Ajuste del sistema: requiere elevar el limite de memoria cableada de la GPU con sudo sysctl iogpu.wired_limit_mb=249036 y servir con DSV41_LOAD_LIMIT_GB=235.
- Almacenamiento: 240,98 GB en disco para los 47 shards safetensors, mas las tablas Engram del release (~189 GB) que no se duplican en este repositorio y deben apuntarse con TF_DSV41_ENGRAM_RELEASE y TF_DSV41_ENGRAM_DIR.
- GPU dedicadas: no se documenta soporte para CUDA, A100, H100 ni RTX 4090; el layout esta optimizado para buffers Metal.
- Consumer GPU: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamano del backbone.
- Despliegue: runtime TensorFold Metal con decodificacion especulativa DSpark. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 85,7 tok/s en codigo y 68,1 tok/s en chat con temperatura 0 y un solo stream, con carga en caliente de 2,3 s en M5 Ultra 256 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-3.36bpw (este) | 222,6B totales | 1.048.576 | safetensors mixto 3,36 bpw | MIT | Apple Silicon 256 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 222,6B totales | 1.048.576 | MXFP4/FP8/BF16 (~4,33 bpw en backbone) | MIT | Servidores con GPU de gran memoria |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | 222,6B totales | 1.048.576 | GGUF | MIT | Estaciones con llama.cpp |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas en la informacion disponible; no se han encontrado referencias a modelos alternativos de la misma categoria en la busqueda.

## Limitaciones y advertencias

- Perdida de calidad medible: MMLU-200 baja de 89,0% a 86,5% y la coincidencia top-1 frente al release es del 94,1%, con KL media de 0,0789. No es una cuantizacion sin perdida.
- Dependencia de las tablas Engram del release: el repositorio no incluye los ~189 GB de tablas Engram, por lo que hay que disponer del checkpoint original y configurar las rutas correctamente.
- Hardware muy especifico: el layout tensorfold-dsv41-mixedbit v1 esta pensado para Metal y Apple Silicon; no hay garantia de funcionamiento en CUDA, ROCm u otros runtimes.
- Requiere ajustes de sistema: sin elevar iogpu.wired_limit_mb y sin DSV41_LOAD_LIMIT_GB=235 el backbone no se mantiene cableado y el rendimiento se degrada.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingue de esta cuantizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad o sesgo para esta cuantizacion; se heredan los riesgos del modelo base, no documentados aqui.
- Function calling limitado en las pruebas: solo se valida una unica herramienta (20/20); no hay datos sobre llamadas multiples o encadenadas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de calibracion de unsloth.
- Repositorio con pocas descargas (174) y 2 likes: no hay evidencia de adopcion amplia ni de validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1017-3.36bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Calibracion GGUF de unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
