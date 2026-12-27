# Xylolabs/gemma-4-E2B-it-MLX-6bit

## Resumen

Gemma 4 E2B-it-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo instructivo multimodal google/gemma-4-E2B-it, desarrollado originalmente por Google DeepMind y convertido por Xylolabs para su ejecucion en hardware de Apple mediante la libreria MLX. Forma parte de la familia Gemma 4, que incluye variantes densas y de mezcla de expertos (MoE) en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, video y audio, y una ventana de contexto de hasta 128K tokens en los modelos pequenos.

Este release concreto se centra en ofrecer una huella de memoria reducida (repositorio de 3,9 GB) manteniendo una fidelidad numerica alta frente a la referencia BF16: el autor reporta una divergencia KL media de 0,015 en WikiText-2 y una coincidencia top-1 del 95,86 %, con una tasa de acierto de 6/7 en una prueba de "answer check". Es relevante para desarrolladores que quieran desplegar un modelo multimodal de razonamiento y codigo en Macs con Apple Silicon sin renunciar al pipeline image-text-to-text.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial y la modificacion, siempre que se respeten los avisos de licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local + atencion global intercalada, p-RoPE); el modelo base E2B pertenece a la familia Gemma 4 |
| Parametros totales | No disponible (el autor advierte que el recuento de parametros del Hub no esta verificado); el identificador del modelo indica "E2B" |
| Parametros activos | No disponible (el modelo base es de tipo denso, segun la documentacion de la familia disponible) |
| Longitud de contexto | Hasta 128K tokens en los modelos pequenos de Gemma 4 (E2B, E4B); los modelos medianos alcanzan 256K |
| Tipos de cuantizacion | 6 bits (este release); la familia Xylolabs ofrece tambien variantes de 4 y 8 bits en MLX |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4 (los campos de idioma del Hub no estan disponibles para este repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it emplea una arquitectura transformer multimodal con atencion hibrida que intercala ventanas locales deslizantes con atencion global completa, asegurando que la capa final sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales comparten claves y valores (unified Keys and Values) y aplican Proportional RoPE (p-RoPE). Esta combinacion busca mantener la velocidad de procesamiento de un modelo ligero sin perder capacidad de modelado en tareas de contexto extenso.

Gemma 4 procesa entrada de texto, imagen (con soporte de relacion de aspecto y resolucion variables), video y audio nativos en las variantes E2B, E4B y 12B, y genera salida de texto. Todos los modelos de la familia estan disenados con modos de razonamiento configurables (etiquetas think) y soporte nativo de rol `system`. Este release concreto es una cuantizacion post-entrenamiento a 6 bits realizada por Xylolabs sobre los pesos BF16 de la version instructiva; no se documentan detalles de la composicion del dataset de entrenamiento ni del proceso de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal image-text-to-text: procesa imagenes con relacion de aspecto y resolucion variables y genera texto a partir de ellas.
- Soporte de video y audio nativo en la familia Gemma 4 E2B, E4B y 12B.
- Generacion de codigo y capacidades agenticas mejoradas, con soporte nativo de function calling.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingue: mas de 140 idiomas segun la documentacion de la familia.
- Pensado para ejecucion en dispositivo (laptops y movil) en las variantes pequenas, con MLX como libreria de ejecucion en Apple Silicon.

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: el modelo se ejecuta con `mlx_lm.generate` y 3,89 GB de pesos, lo que permite mantener un asistente multimodal en portatiles sin conexion a servicios en la nube.
- Analisis de imagenes en cliente: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas visuales localmente, evitando enviar datos sensibles a terceros.
- Automatizacion de agentes con function calling: el soporte nativo de herramientas y del rol `system` facilita agentes de varios pasos que consultan APIs o ejecutan acciones a partir de instrucciones estructuradas.
- Generacion y revision de codigo: el modelo base esta optimizado para tareas de codigo y benchmark de programacion; puede integrarse en revisiones locales o scripts de asistencia para desarrolladores.
- Prototipado multimodal de aplicaciones: con una huella de 3,9 GB y fidelidad top-1 cercana al 96 % frente a BF16, permite validar prototipos en MLX antes de migrar a despliegues en servidor con vLLM o TGI.
- Traduccion y atencion al usuario multilingue: la cobertura de mas de 140 idiomas y el soporte de conversaciones con rol `system` lo hacen adecuado para chatbots multilingues en entornos de baja latencia local.
- Preprocesado de video/audio en flujos de trabajo de Gemma 4: las variantes E2B soportan audio y video nativos, utiles para transcripcion y resumen de contenido multimedia en dispositivos.

## Benchmarks y rendimiento

Mediciones del autor frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,89 GB | 0,015259 | 95,86 % | 0,013337 | 96,27 % | 0,014224 | 95,51 % | 6/7 |
| Xylolabs MLX 8-bit | 4,92 GB | 0,011198 | 96,35 % | 0,007131 | 97,20 % | 0,008520 | 96,82 % | no disponible |
| Xylolabs MLX 4-bit | 3,16 GB | 0,074310 | 89,26 % | 0,062272 | 91,67 % | 0,071292 | 89,96 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este release cuantizado; el autor remite a un archivo BENCHMARKS.md del repositorio para el detalle completo.

## Requisitos de hardware

- VRAM/espacio de pesos: 3,89 GB en disco para los pesos a 6 bits; la memoria de inferencia real depende del contexto y de las activaciones, no de este tamano.
- GPU recomendadas: hardware Apple Silicon compatible con MLX (la libreria mlx-lm esta disenada para chips M de Apple); no se especifican GPU NVIDIA/AMD para este release concreto.
- Idoneidad en GPU consumer: la familia Gemma 4 E2B/E4B esta especificamente disenada para ejecucion en laptops y dispositivos moviles; este release MLX apunta a Macs con Apple Silicon.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/gemma-4-E2B-it-MLX-6bit --prompt "Hello"`), y la Model Zoo run guide de Xylolabs. No se indica compatibilidad de este release con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | KL WikiText-2 | Top-1 WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Xylolabs gemma-4-E2B-it-MLX-6bit (este) | 3,89 GB | 6 bits | 0,015259 | 95,86 % | Apache 2.0 | Hugging Face / MLX |
| Xylolabs gemma-4-E2B-it-MLX-8bit | 4,92 GB | 8 bits | 0,011198 | 96,35 % | Apache 2.0 | Hugging Face / MLX |
| Xylolabs gemma-4-E2B-it-MLX-4bit | 3,16 GB | 4 bits | 0,074310 | 89,26 % | Apache 2.0 | Hugging Face / MLX |
| google/gemma-4-E2B-it (base, BF16) | no disponible | BF16 | referencia | referencia | Apache 2.0 | Hugging Face |

La variante de 6 bits ofrece un equilibrio entre tamano y fidelidad: frente a la de 8 bits pierde 0,49 puntos de top-1 y ~0,004 de KL en WikiText-2 a cambio de ahorrar ~1 GB; frente a la de 4 bits gana ~6,6 puntos de top-1 y reduce el KL unas cinco veces.

## Limitaciones y advertencias

- Es una cuantizacion a 6 bits: existe degradacion medible frente a BF16 (KL de 0,015 en WikiText-2 y 6/7 en el answer check), que puede acumularse en tareas de razonamiento o generacion de codigo de alta precision.
- El recuento de parametros del Hub no esta verificado por el autor; no se deben inferir requisitos de memoria a partir de ese campo.
- El modelo base puede alucinar; no hay datos en la informacion disponible sobre mitigaciones o tasas de alucinacion especificas.
- Los idiomas y sesgos concretos no estan documentados en el repo; la cobertura de 140 idiomas proviene de la documentacion de la familia Gemma 4 y no de una evaluacion especifica de este release.
- Licencia Apache 2.0 declarada, pero se deben conservar los avisos de licencia y atribuir el modelo base google/gemma-4-E2B-it y la conversion a Xylolabs.
- El release esta orientado a MLX/Apple Silicon; no se indica compatibilidad con frameworks de despliegue en servidor (vLLM, TGI) ni con GPU NVIDIA, lo que limita su uso en produccion fuera del ecosistema Apple.
- El repositorio es reciente (creado en diciembre de 2026) y tiene pocas descargas (250) y ningun like; la validacion comunitaria es limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
