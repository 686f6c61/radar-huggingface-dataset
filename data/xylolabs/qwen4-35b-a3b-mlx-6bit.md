# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversion y cuantizacion corre a cargo de Xylolabs, que elimina el codificador de vision y el modulo MTP del modelo original para ofrecer una variante exclusivamente de texto optimizada para inferencia local en Macs con chip de la serie M.

El modelo base emplea la arquitectura Qwen4, un hibrido de atencion lineal y atencion dispersa (sparse attention) con embeddings de n-gramas, disenado para escenarios de secuencias largas con una ventana de contexto nativa de 1.000.000 de tokens y una huella de cache muy reducida. Es un modelo de mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, lo que explica el sufijo A3B.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gama alta en hardware de consumo Apple con una perdida de calidad muy contenida: la cuantizacion a 6 bits mantiene una divergencia KL de 0,029675 frente a la referencia BF16 en WikiText-2 y un acuerdo top-1 del 93,21%, con un tamano de 46,2 GB que cabe en Macs con 64 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4: hibrido de atencion lineal y atencion dispersa (sparse attention), MoE con embeddings de n-gramas |
| Parametros totales | 55.518.000.128 (segun safetensors); 35B nominales en la nomenclatura del modelo base |
| Parametros activos | Aproximadamente 3B por token (MoE, segun el sufijo A3B) |
| Longitud de contexto | 1.000.000 de tokens nativa en el modelo base; en esta cuantizacion, 128K con 128 GB de memoria unificada y 256K con 256 GB |
| Tipos de cuantizacion | 6 bits (MLX); la familia Xylolabs ofrece tambien 8, 4 y 3 bits |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que combina atencion lineal con atencion dispersa para reducir el coste computacional y el tamano de la cache KV en secuencias largas. Incorpora embeddings de n-gramas, un mecanismo que mejora la calidad del modelo sin incrementar el coste de computo ni la memoria del acelerador. El modelo original incluye un codificador de vision y un modulo MTP (multi-token prediction), ambos omitidos en esta cuantizacion de Xylolabs, que es exclusivamente de texto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base dentro de la informacion proporcionada. La model card menciona que Qwen4 se entreno con tecnicas orientadas a mejorar la eficiencia de tokens y las capacidades agenticas de largo horizonte, pero sin cifras concretas. La cuantizacion de Xylolabs se limita a convertir los pesos de texto a MLX y aplicar cuantizacion de 6 bits, segun declara el autor.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base.
- Razonamiento y modos de pensamiento con niveles de esfuerzo (thinking mode), segun la model card del modelo base.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte y razonamiento multi-paso.
- Soporte de tool calling / function calling en el modelo base (la API oficial de Qwen Cloud incluye herramientas integradas).
- Capacidades multilingues: no detalladas en la informacion disponible; la evaluacion de Xylolabs incluye un conjunto held-out en coreano.
- Capacidad de vision: presente en el modelo base, pero eliminada en esta cuantizacion (se omite el codificador de vision).

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede integrarse en editores y terminales mediante mlx-lm para autocompletado, refactorizacion y generacion de tests, aprovechando la cuantizacion de 6 bits para mantener buena calidad con 46,2 GB de memoria.
- Agentes de largo horizonte en estaciones de trabajo Apple: con contexto de 128K o 256K en Mac Studio, el modelo puede sostener tareas multi-paso con tool calling y memoria de trabajo extensa, adecuado para automatizacion de flujos de conocimiento.
- Procesamiento de documentos largos: la ventana de contexto nativa de 1M tokens del modelo base permite resumir, extraer y consultar corpus extensos, aunque en esta cuantizacion el contexto practico depende de la memoria unificada disponible.
- Desarrollo frontend y creativo: la model card del base destaca mejoras en codigo para entregables visuales (frontend, 3D, videojuegos), por lo que puede usarse como asistente de generacion de interfaces y prototipos.
- Chat de atencion al cliente autoalojado: al ejecutarse en local no requiere enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad, con conversaciones multi-turno sobre contexto largo.
- Evaluacion e investigacion de cuantizacion: la familia de cuantizaciones de Xylolabs (3, 4, 6 y 8 bits) con metricas KL publicadas permite estudiar el compromiso entre tamano y calidad en hardware Apple.
- Prototipado sin GPU dedicada: desarrolladores con MacBook o Mac Studio pueden probar un modelo de 35B MoE sin depender de A100/H100, usando mlx-lm como runtime.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59,35 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| **Xylolabs MLX-6bit** | 46,17 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 34,81 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 27,76 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 46,2 GB de pesos; con 48 GB (M4/M5 Max) no cabe segun la propia model card.
- MacBook Pro / Mac Studio con 64 GB: cabe, pero requiere elevar el limite de memoria GPU de macOS.
- Mac Studio M5 Max con 128 GB: contexto de 128K.
- Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- No esta pensado para GPUs NVIDIA ni CUDA; el runtime es mlx-lm (mlx >= 0.32.5, con soporte Qwen4 via PR #2140).
- Opciones de despliegue: `mlx_lm.generate` y el ecosistema mlx-lm; no se mencionan vLLM, llama.cpp ni Ollama para esta variante MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-6bit | 55,5B totales, ~3B activos | 128K-256K segun memoria | MLX 6 bits, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 55,5B totales, ~3B activos | 128K-256K segun memoria | MLX 8 bits, 59,35 GB | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 55,5B totales, ~3B activos | 128K-256K segun memoria | MLX 4 bits, 34,81 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | 1M nativo | Transformers, vLLM, SGLang | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Esta variante es solo de texto: se omiten el codificador de vision y el modulo MTP del modelo base, por lo que no puede procesar imagenes ni usar prediccion multi-token.
- El contexto practico queda muy por debajo del 1M nativo: 128K con 128 GB y 256K con 256 GB de memoria unificada.
- Con 48 GB de memoria unificada el modelo no cabe; con 64 GB exige ajustar el limite de memoria GPU de macOS.
- La cuantizacion a 6 bits introduce divergencia respecto a BF16 (KL de 0,029675 en WikiText-2), aceptable pero no nula; para maxima fidelidad existe la variante de 8 bits.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- No se detalla la lista de idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos convertidos.
- Depende de una version concreta de mlx-lm (PR #2140) y de mlx >= 0.32.5, lo que puede complicar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit/blob/main/accuracy-by-size.csv
