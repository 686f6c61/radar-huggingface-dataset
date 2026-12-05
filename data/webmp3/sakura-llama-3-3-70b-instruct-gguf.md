# webmp3/Sakura-Llama-3.3-70B-Instruct-GGUF

## Resumen

Sakura-Llama-3.3-70B-Instruct-GGUF es una cuantizacion comunitaria en formato GGUF del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por el usuario webmp3. No se trata de un modelo nuevo ni de un fine-tuning: es una conversion de pesos ya cuantizados (requantizacion) que parte del fichero Q8_0 de bartowski y lo reduce a un unico fichero Q4_K_M de 42,5 GB, un 43 % mas pequeno que el Q8_0 original de 75,0 GB. El modelo base conserva la arquitectura transformer densa de Llama 3.3 con 70.553.706.560 parametros y una ventana de contexto de 128.000 tokens.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 70B en hardware mas modesto mediante llama.cpp, LM Studio u Ollama, con una trazabilidad inusualmente detallada (hashes SHA-256 del fichero, del texto de calibracion y de la matriz de importancia, commit exacto del modelo fuente y build de llama.cpp empleado). El autor declara explicitamente que no reclama ninguna mejora de calidad ni benchmark, lo que la convierte en una ficha honesta sobre lo que es y lo que no es.

El modelo esta pensado para inferencia conversacional en ingles y chino, con etiquetas de licencia llama3.3 heredadas de Meta. Al ser una requantizacion de una fuente ya cuantizada, arrastra el error de cuantizacion acumulado, un caveat que el propio autor reconoce en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), decodificador autoregresivo |
| Parametros totales | 70.553.706.560 (70,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.3-70B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado); composicion real de tensores: F32 162, Q4_K 441, Q5_K 40, Q6_K 81 |
| Idiomas soportados | en, zh (declarados en la model card) |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (un unico fichero de 42.520.398.880 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.3-70B-Instruct de Meta: un transformer denso con atencion por cabezas agrupadas (GQA), 80 capas y contexto nativo de 128.000 tokens. Meta entreno el modelo base con un corpus multilingue a gran escala y lo alineo mediante supervised fine-tuning y optimizacion por preferencias humanas (RLHF/DPO), aunque la model card de esta publicacion no detalla el volumen de tokens ni la composicion exacta del dataset de alineamiento.

El proceso de esta publicacion no incluye entrenamiento alguno. Se trata de una requantizacion de un GGUF ya existente: el autor parte del fichero `Llama-3.3-70B-Instruct-Q8_0.gguf` de bartowski (commit `b6c5c9f1...`, SHA-256 verificado) y lo recuantiza a Q4_K_M usando los kernels GGML de llama.cpp con una matriz de importancia (imatrix) calculada con `llama-imatrix` sobre un texto de calibracion fijo de 6144 bytes (ingles, aleman y chino; codigo y formatos de datos; 12 fragmentos de 128 tokens). La model card advierte que el texto de calibracion es corto y que recuantizar una fuente ya cuantizada puede anadir error adicional. No se declara ninguna innovacion tecnica propia mas alla del uso de imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento general, matematicas y generacion de codigo heredados de Llama 3.3-70B-Instruct.
- Soporte de tool calling / function calling (capacidad del modelo base, no verificada de forma independiente en esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Ventana de contexto larga de 128.000 tokens para documentos extensos o conversaciones prolongadas.
- Compatibilidad con endpoints OpenAI a traves de `llama-server` (`/v1`).
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: con 128.000 tokens de contexto se pueden mantener conversaciones largas o inyectar manuales de producto completos sin truncar, y el formato GGUF permite desplegarlo en servidores con una sola GPU de 48 GB o en configuraciones multi-GPU.
- Asistente de documentacion tecnica en chino e ingles: el modelo declara ambos idiomas y puede resumir, traducir y responder preguntas sobre repositorios o manuales extensos.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling del modelo base permite integrarlo en flujos de CI/CD o en asistentes de IDE mediante la API compatible con OpenAI de llama-server.
- Procesamiento por lotes de documentos largos en local: al ser un unico fichero GGUF, se puede ejecutar con llama.cpp en estaciones de trabajo con 2x RTX 3090/4090 (24 GB cada una) sin depender de servicios en la nube.
- Prototipado rapido de agentes: la API OpenAI-compatible de llama-server permite conectar el modelo a frameworks de agentes existentes sin adaptadores adicionales.
- Evaluacion de cuantizaciones: util para investigadores que quieran medir el impacto de Q4_K_M con imatrix frente al Q8_0 de origen en tareas concretas, dado que el autor publica todos los hashes y builds de referencia.
- Despliegue en entornos con requisitos de privacidad: la inferencia local evita enviar datos a terceros, adecuado para datos sensibles en ingles o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun benchmark de codigo, perplejidad ni puntuacion de calidad, y que la unica verificacion realizada es que el fichero carga en llama.cpp y genera texto correctamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 42,5 GB solo para los pesos en Q4_K_M, mas overhead de contexto KV cache (que crece con la longitud de contexto y el numero de usuarios concurrentes). Para 8.192 tokens de contexto se recomienda al menos 48 GB de VRAM total.
- GPU recomendadas: 1x A100 80 GB, 1x H100 80 GB, 2x A6000 48 GB, 2x RTX 4090 24 GB o 2x RTX 3090 24 GB con reparto de capas entre GPUs.
- No cabe en una unica GPU de consumo de 24 GB; requiere al menos dos. En configuracion CPU-only es posible pero con throughput muy bajo (del orden de pocos tokens por segundo en CPUs de escritorio).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama (`ollama run hf.co/webmp3/...:Q4_K_M`). El autor no ha probado LM Studio ni Ollama con este fichero.
- Latencia y throughput: no disponibles; el autor no publica mediciones. Como referencia orientativa de la familia Llama 3.3-70B en Q4_K_M sobre 2x A100, se suele situar en decenas de tokens por segundo, pero este dato no procede de la model card y debe medirse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Llama-3.3-70B-Instruct-GGUF | 70,6 B | 128.000 | Q4_K_M (42,5 GB) | llama3.3 | Hugging Face (465 descargas) |
| bartowski/Llama-3.3-70B-Instruct-GGUF | 70,6 B | 128.000 | Multiples (Q2 a Q8_0) | llama3.3 | Hugging Face (fuente de esta cuantizacion) |
| meta-llama/Llama-3.3-70B-Instruct | 70,6 B | 128.000 | safetensors (BF16) | llama3.3 | Hugging Face (oficial) |
| Mistral-Large-Instruct (referencia de categoria) | ~123 B | 128.000 | safetensors | Mistral Research/Commercial | Hugging Face |

La diferencia principal frente a bartowski es que esta publicacion ofrece un unico fichero Q4_K_M con imatrix y trazabilidad criptografica completa, mientras que bartowski cubre todo el espectro de cuantizaciones. Frente al modelo oficial, Sakura es una version comprimida sin garantias de calidad medida.

## Limitaciones y advertencias

- Requantizacion de una fuente ya cuantizada (Q8_0 a Q4_K_M): el error de cuantizacion se acumula y el autor lo reconoce explicitamente.
- Texto de calibracion corto (6144 bytes) para la imatrix; no se reclama mejora de calidad sin benchmark.
- No se han publicado mediciones de perplejidad, benchmarks ni evaluaciones de calidad; la unica verificacion es que el fichero carga y genera texto.
- Riesgo de alucinacion inherente al modelo base Llama 3.3-70B-Instruct, no mitigado por la cuantizacion.
- Sesgos heredados del corpus de entrenamiento de Meta; no se documentan evaluaciones de sesgo en esta publicacion.
- Idiomas declarados limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia llama3.3: uso comercial permitido bajo los terminos de la Llama 3.3 Community License, con obligaciones de atribucion ("Built with Llama") y politica de uso aceptable de Meta; el autor no verifico la licencia automaticamente.
- No probado por el autor en LM Studio ni en Ollama; requiere builds de llama.cpp que soporten la arquitectura.
- Repositorio con 0 likes y 465 descargas: sin validacion de la comunidad mas alla de la verificacion tecnica del autor.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Llama-3.3-70B-Instruct-GGUF
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Modelo base declarado (finetune): https://huggingface.co/meta-llama/Llama-3.1-70B
- Fuente de la cuantizacion: https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF
- Licencia Llama 3.3: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE
- Model card en el commit de origen: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/6f6073b423013f6a7d4d9f39144961bfbfbc386b/README.md
