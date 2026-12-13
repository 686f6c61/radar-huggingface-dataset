# ShamelesAbyss/DeepSeek-R1-Distill-Qwen-1.5B-QMF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-QMF es una cuantizacion experimental del modelo DeepSeek-R1-Distill-Qwen-1.5B de DeepSeek AI, publicada por el usuario ShamelesAbyss bajo el sello Quantum Morph Laboratory (QML) en su version 0.12.0 "CONVERGENCE". El modelo base es un transformer Qwen2ForCausalLM de 1.777 millones de parametros, 28 capas, dimension oculta 1536, 12 cabezas de atencion de consulta y 2 de clave-valor, y un vocabulario de 151.936 tokens, destilado por DeepSeek para razonamiento.

La particularidad de esta publicacion es el formato de contenedor QMF (Quantum Morph Format) v1, generado en Rust puro con `#![forbid(unsafe_code)]` y sin dependencias de Python. No se trata de archivos GGUF ni safetensors, y no son cargables directamente por Transformers, llama.cpp ni vLLM: requieren el runtime propietario Q-Hub / Q-Synapse de QML. Se publican tres variantes: una referencia BF16 sin perdida, una INT3 general con Hadamard y GPTQ, y una QMR-300 de 3 bits por parametro basada en CONVERGENCE MAP-B y GPTQ.

El interes practico es doble: por un lado, demuestra una compresion de hasta 5,33 veces respecto al safetensors original (3,31 GiB) manteniendo el modelo en un contenedor de 666 MB; por otro, expone una metodologia de calibracion y evaluacion de fidelidad numerica poco habitual en publicaciones de cuantizacion. Su utilidad real esta limitada por el ecosistema cerrado de ejecucion y por la degradacion medida en tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base soporta contexto extendido; la model card no lo declara para el bundle) |
| Tipos de cuantizacion | BF16 de referencia, INT3 (Hadamard + GPTQ), QMR-300 (3 bits, CONVERGENCE MAP-B + GPTQ) |
| Idiomas soportados | en (segun metadatos de Hugging Face) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor nativo de Quantum Morph Laboratory); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Qwen2, con 28 capas, hidden size 1536, 12 cabezas de consulta y 2 de clave-valor (GQA), vocabulario de 151.936 tokens y 339 tensores en total. DeepSeek lo obtuvo por destilacion de su modelo de razonamiento R1, de ahi su orientacion a cadenas de pensamiento y tareas de logica y matematicas. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, por lo que esos datos figuran como no disponibles.

La aportacion tecnica de esta publicacion no es el entrenamiento sino la compresion. El pipeline QMF aplica transformadas de Hadamard y GPTQ para INT3, y una variante propia llamada CONVERGENCE MAP-B combinada con GPTQ para QMR-300. La calibracion se realizo sobre un corpus minimo de 6 documentos y 197 tokens, disjunto de los conjuntos de evaluacion, con identidad de cache documentada. El contenedor incluye cabecera, directorio de tensores, escalas por bloque, metadatos, checksums CRC-32 por blob y un trailer CRC-32 de archivo completo. La verificacion de la variante BF16 frente al safetensors original reporta error relativo de Frobenius y de matvec de 0,0 en las 198 matrices comparadas, lo que confirma que el contenedor no introduce perdida por si mismo.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con modo de razonamiento heredado de DeepSeek-R1 (etiquetas think en la salida del modelo base).
- Razonamiento multi-paso y resolucion de problemas de logica y matematicas, aunque con degradacion medible tras la cuantizacion a 3 bits.
- Generacion de codigo basica, coherente con el modelo destilado de 1.5B.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base no lo garantiza de forma nativa.
- Capacidades de agente: no documentadas.
- Multilingue: limitado a ingles segun los metadatos; el modelo base Qwen2 tiene cobertura multilingue mas amplia, pero el bundle no la declara.
- Capacidades especiales: ninguna adicional (sin vision, sin audio). El unico rasgo diferencial es el contenedor QMF y su motor de inferencia QML.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: el bundle permite reproducir la comparativa entre BF16, INT3 y QMR-300 con perplexity, KL de logits y acuerdo top-1 documentados, util para investigadores que estudien el limite practico de los 3 bits por parametro.
- Despliegue en hardware muy restringido: la variante QMR-300 ocupa 570,9 MB de pesos en GPU y 28,9 MiB de cache KV en INT8, lo que permite ejecutar el modelo en equipos con menos de 1 GB de VRAM dedicada.
- Prototipado de asistentes de razonamiento en local: con 56,36 tok/s en backend GpuFull sobre una RTX 4070 Laptop, sirve para demos interactivas de cadenas de pensamiento sin depender de la nube.
- Investigacion en formatos de contenedor: el diseno QMF con checksums CRC-32 por blob y verificacion criptografica de archivo completo es un caso de estudio para quienes disenen pipelines de distribucion de pesos verificables.
- Educacion y divulgacion: la documentacion de calibracion, fidelidad numerica y atribucion de rendimiento por backend es un ejemplo didactico de evaluacion rigurosa de modelos cuantizados.
- Pruebas de integracion con el runtime QML: util para equipos que ya usan Q-Hub o Q-Synapse y quieren validar el flujo completo de inspeccion, carga y decodificacion greedy sobre un modelo pequeno.

## Benchmarks y rendimiento

La model card publica una matriz de cinco suites propias (TITAN, CHIMERA, SCRIBE, CONVERGENCE y MICRO) con decodificacion greedy, contexto 2048, max_tokens 1024 y cache KV INT8. No se reportan MMLU, HumanEval ni GSM8K.

| Variante | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 | Tok/s (gpu-hybrid) |
|---|---:|---:|---:|---:|---:|---:|
| original-bf16 | 5 | 4 | 0 | 4 | 0 | 7,85 |
| int3-general | 4 | 1 | 1 | 0 | no disponible | 19,87 |
| qmr-300-general | 2 | no disponible | no disponible | no disponible | no disponible | 6,16 |

Fidelidad numerica medida frente a la referencia BF16 (perplexity de referencia 14,757532):

| Variante | Error Frobenius rel. medio | PPL candidato | Ratio PPL | KL de logits medio | Acuerdo top-1 | Coseno capa final | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|
| original-bf16 | 0,0000 | 14,757532 | 1,0000x | 0,000000 | 100,00% | 1,0000 | 100,00% |
| int3-general | 0,2310 | 17,527814 | 1,1877x | 0,323513 | 72,73% | 0,9194 | 78,46% |
| qmr-300-general | 0,2417 | 19,454795 | 1,3183x | 0,509867 | 74,43% | 0,8792 | 75,14% |

En el backend GpuFull, la variante qmr-300-general alcanzo 56,36 tok/s de decodificacion media (9,15 veces mas rapido que los 6,16 tok/s de gpu-hybrid) con idéntico resultado de 2/12 en TITAN.

## Requisitos de hardware

- VRAM de pesos: 3.087.141.968 bytes (2,87 GiB) para BF16, 627.078.224 bytes (598 MiB) para INT3 y 570.929.008 bytes (544 MiB) para QMR-300.
- Cache KV: 28,9 MiB en INT8 para la variante QMR-300 segun la medicion en GpuFull.
- GPU recomendadas: la model card documenta ejecucion en NVIDIA GeForce RTX 4070 Laptop GPU de 8 GiB mediante Vulkan; el backend WGPU Hybrid usa 197 operaciones lineales en GPU y atencion en CPU.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1 GB de VRAM libre para las variantes de 3 bits, y alrededor de 3 GB para la referencia BF16.
- Opciones de despliegue: exclusivamente Q-Hub / Q-Synapse con el CLI o la aplicacion de escritorio de QML 0.12.0. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 56,36 tok/s en GpuFull y 6,16 tok/s en gpu-hybrid para QMR-300; 7,85 tok/s para BF16 en gpu-hybrid. La model card advierte que las cifras no son comparaciones controladas entre backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecutable en ecosistema estandar |
|---|---:|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-QMF (QMR-300) | 1,777 M | no disponible | QMF v1 | MIT | No (solo QML) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,777 M | 32.768 tokens (modelo base Qwen2) | safetensors | MIT | Si (Transformers, vLLM, llama.cpp) |
| Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Si |
| Llama-3.2-1B-Instruct | 1.240 M | 128.000 tokens | safetensors, GGUF | Llama 3.2 Community License | Si |

La comparativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada, ya que los benchmarks publicados son suites internas de QML sin equivalencia con MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- El formato QMF no es compatible con el ecosistema estandar: sin el runtime QML 0.12.0 no se puede cargar el modelo, lo que limita su portabilidad y su uso en produccion convencional.
- La calibracion se hizo con solo 197 tokens en 6 documentos, un corpus muy reducido que puede no representar dominios especializados y sesgar las escalas de cuantizacion.
- La degradacion es sustancial: en QMR-300 la perplexity sube un 31,83% y el acuerdo top-1 cae al 74,43%; en INT3 el acuerdo top-1 es del 72,73%. El razonamiento multi-paso se resiente de forma notable (2/12 en TITAN para QMR-300 frente a 5/12 en BF16).
- Riesgo de alucinacion elevado en las variantes de 3 bits, agravado por el modo de razonamiento del modelo base, que genera cadenas de pensamiento largas donde los errores se acumulan.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- La licencia MIT del bundle se hereda del modelo base, pero el runtime QML es un proyecto separado cuya licencia y condiciones de uso no se detallan en la model card; conviene revisarlas antes de un despliegue comercial.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad; las cifras proceden unicamente del autor.
- El repositorio ocupa 4,9 GB e incluye las tres variantes; conviene descargar solo el artefacto necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Qwen-1.5B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.0 CONVERGENCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.0
- Coleccion en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
