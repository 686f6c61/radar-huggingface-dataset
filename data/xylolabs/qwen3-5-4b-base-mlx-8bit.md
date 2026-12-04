# Xylolabs/Qwen3.5-4B-Base-MLX-8bit

## Resumen

Qwen3.5-4B-Base-MLX-8bit es una cuantizacion en 8 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple (Apple Silicon). No es un modelo nuevo ni un fine-tuning: es una conversion de pesos que preserva el comportamiento del modelo original con una perdida de fidelidad muy baja, pensada para ejecutar inferencia local en Macs con memoria unificada.

El modelo subyacente es un transformer de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) de la familia Qwen3.5 en su variante Base, es decir, sin ajuste por instrucciones ni alineamiento conversacional. La cuantizacion emplea precision afin de 8 bits con tamano de grupo 64 sobre todas las proyecciones lineales del modelo de lenguaje y los embeddings atados, manteniendo escalas y normalizaciones en bfloat16.

Su relevancia practica es doble: por un lado, permite desplegar un modelo de 4B en equipos de consumo Apple con una huella de 4,47 GB y una divergencia KL de 0,000775 frente al BF16 original; por otro, sirve como punto de partida para fine-tuning o para pipelines de generacion de texto donde se prioriza la fidelidad al modelo base sobre la compacidad extrema de una cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), segun el modelo base |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit affine, group size 64, escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Qwen/Qwen3.5-4B-Base: un transformer decoder-only de aproximadamente 4,2 mil millones de parametros con embeddings atados. Esta publicacion no entrena ni modifica el modelo; aplica cuantizacion post-entrenamiento de 8 bits con esquema affine y grupo de 64 sobre todas las proyecciones lineales del modelo de lenguaje y sobre los embeddings atados, conservando escalas y capas de normalizacion en bfloat16 para minimizar la degradacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras etapas de alineamiento. Al tratarse de una variante Base, cabe esperar que no haya pasado por ajuste por instrucciones, aunque este extremo no se confirma en la informacion disponible. La innovacion tecnica de esta ficha es la propia cuantizacion: el autor reporta una divergencia KL de 0,000775 en WikiText-2 y 0,000784 en un conjunto held-out frente a BF16, con una concordancia top-1 del 97,77% y 98,19% respectivamente.

## Capacidades

- Generacion de texto autoregresiva: es la funcion principal del modelo, heredada del base Qwen3.5-4B.
- Modelo base sin alineamiento: no esta optimizado para seguir instrucciones ni para formato conversacional, aunque el pipeline declarado sea text-generation y las etiquetas incluyan conversational.
- Razonamiento y conocimiento general: capacidad esperable de un transformer de 4B, sin datos de benchmarks publicados en esta ficha.
- Codigo y matematicas: capacidad no verificada en la informacion disponible.
- Tool calling / function calling: no disponible; al ser un modelo base, no se documenta soporte nativo.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Inferencia local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Fine-tuning local en Apple Silicon: el modelo sirve como base de 4B en 8 bits para ajuste supervisado o LoRA en un Mac con memoria unificada suficiente, partiendo de pesos ya convertidos a MLX y con fidelidad casi identica al BF16.
- Generacion de texto en aplicaciones de escritorio para macOS: integracion via mlx-lm en herramientas nativas, aprovechando la huella de 4,47 GB y la aceleracion de MLX en chips M-series.
- Prototipado de pipelines de NLP: al ser un modelo base, es adecuado para tareas de continuacion de texto, perplexity scoring y evaluacion de tecnicas de decodificacion antes de pasar a modelos alineados.
- Investigacion en cuantizacion: la publicacion incluye metricas de KL y top-1 frente a BF16, lo que la convierte en un punto de referencia para comparar esquemas de cuantizacion (8-bit frente a 4-bit del mismo autor).
- Generacion aumentada por recuperacion (RAG) en local: con contexto suficiente (no confirmado) podria usarse como generador en pipelines RAG que corran enteramente en el dispositivo, sin enviar datos a la nube.
- Evaluacion comparativa de modelos base: util para medir el impacto de la cuantizacion en tareas downstream antes de invertir en modelos mayores o en variantes alineadas.
- Educacion y experimentacion: coste de hardware bajo y licencia Apache-2.0 facilitan su uso en docencia y laboratorios.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 4,47 GB | 2,37 GB |
| WikiText-2 KL | 0,000775 | 0,029900 |
| WikiText-2 top-1 | 97,77% | 90,35% |
| Held-out KL | 0,000784 | 0,033316 |
| Held-out top-1 | 98,19% | 90,46% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,47 GB de pesos en 8 bits, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; no aplica a GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: mlx-lm (libreria oficial de esta publicacion); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4,21B | no disponible | 8-bit affine group 64 | Apache-2.0 | safetensors MLX |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4,21B | no disponible | 4-bit | Apache-2.0 | safetensors MLX |
| Qwen/Qwen3.5-4B-Base (BF16) | 4,21B | no disponible | sin cuantizar | Apache-2.0 | safetensors |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de tareas que permitan contrastarlo con otras familias de 4B. Frente a la variante 4-bit, la 8-bit ofrece una divergencia KL unas 38 veces menor y un tamano aproximadamente 1,9 veces mayor.

## Limitaciones y advertencias

- Modelo base: no esta alineado para seguir instrucciones; puede producir continuaciones no deseadas en prompts conversacionales.
- Riesgo de alucinacion: inherente a un modelo de 4B sin alineamiento; no se documentan mitigaciones.
- Idiomas: no se especifican los idiomas soportados; no asumir cobertura multilingue sin verificacion.
- Contexto: no se documenta la longitud de contexto; no planificar pipelines con ventanas largas sin comprobarlo.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio por los cambios respecto al modelo base.
- Plataforma: los pesos estan en formato MLX y requieren Apple Silicon; no son directamente utilizables en CUDA ni en CPU generica sin conversion.
- Fidelidad: aunque la perdida es baja (KL ~0,0008), no es nula; para tareas sensibles a la precision conviene validar contra el BF16 original.
- Madurez: repositorio con 34 descargas y 0 likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
