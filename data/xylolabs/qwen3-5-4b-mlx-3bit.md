# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Qwen3.5-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen/Qwen3.5-4B, desarrollada por Xylolabs para ejecucion en Apple Silicon con memoria limitada. El modelo base, creado por el equipo Qwen de Alibaba, es un modelo causal multimodal de 4.205.751.296 parametros con arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion con compuerta, y que integra un codificador de vision mediante fusion temprana de tokens multimodales.

La relevancia de esta version concreta reside en su compresion: reduce los pesos a 2.248 GB (4.28 bits por peso) mediante una cuantizacion mixta que aplica 3 bits a las proyecciones MLP, 4/3 bits mixtos a atencion y capas sensibles, 6 bits a embeddings y LM head, y mantiene las RMSNorm en BF16. El proceso emplea Full-Hessian 2-pass OBS con reconstruccion por bloques, una tecnica de cuantizacion post-entrenamiento que minimiza la divergencia KL respecto al modelo BF16 original.

El modelo base soporta 262.144 tokens de contexto nativo, extensible hasta 1.010.000, y cubre 201 idiomas y dialectos. Esta cuantizacion esta pensada para desarrolladores que quieran ejecutar un modelo de 4B con capacidades multimodales y de agente en equipos Mac con memoria unificada reducida, a costa de una perdida de fidelidad medible frente a las versiones de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con codificador de vision (fusion temprana) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se especifica si el FFN es MoE en esta variante de 4B) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 3-bit mixto (grupo 64): MLP 3-bit, atencion y capas sensibles 4/3-bit mixto, embeddings y LM head 6-bit, RMSNorm BF16; 4.28 bpw |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo `model.safetensors`; repo de 2.3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura causal con vision encoder y un layout hibrido de 32 capas organizadas en 8 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimension 256 y RoPE de dimension 64. La dimension oculta es 2560, la dimension intermedia del FFN es 9216 y el vocabulario (con embedding atado a la salida) es de 248.320 tokens. El modelo se entrena con multi-token prediction (MTP) en varios pasos. Segun la model card del modelo base, el entrenamiento combina pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes y una eficiencia de entrenamiento multimodal cercana al 100 % respecto a texto puro.

Esta cuantizacion concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con Full-Hessian 2-pass OBS (Optimal Brain Surgeon) y reconstruccion por bloques, usando el modelo BF16 como referencia. El resultado se valida midiendo divergencia KL y acuerdo top-1 frente a BF16 con `step=1024` sobre WikiText-2 y un conjunto held-out. La precision mixta por grupo de capas busca preservar las proyecciones mas sensibles (atencion, primeras y ultimas capas, embeddings) mientras comprime agresivamente las MLP.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo, matematicas y tareas de agente segun los benchmarks del modelo base Qwen3.5.
- Comprension visual: el modelo base integra un vision encoder con fusion temprana de tokens multimodales; la cuantizacion conserva la arquitectura completa.
- Soporte de tool calling y function calling heredado del modelo base (compatible con Transformers, vLLM, SGLang y KTransformers en su formato original).
- Razonamiento multi-paso y flujos de agente, reforzado por el entrenamiento RL del modelo base en entornos multi-agente.
- Cobertura multilingue amplia: 201 idiomas y dialectos declarados por el autor del modelo base.
- Contexto largo: hasta 262.144 tokens nativos, extensible a 1.010.000.
- Modo de razonamiento extendido (etiquetas think) segun la practica de la familia Qwen3.5; no se detalla en la informacion disponible para esta variante.

## Casos de uso

- Asistente local en Mac con memoria unificada limitada: con 2.248 GB de pesos, el modelo cabe en equipos de 8-16 GB de RAM unificada, permitiendo un asistente conversacional privado sin conexion a servicios en la nube.
- Procesamiento de documentos largos en local: los 262.144 tokens de contexto nativo permiten resumir o consultar contratos, manuales o bases de codigo extensas en un solo pase, algo inusual en modelos de 4B.
- Generacion de codigo en editores y CLI: el modelo puede integrarse en herramientas tipo Continue o plugins de IDE que usen MLX como backend, aprovechando el soporte de codigo del modelo base y su bajo consumo de memoria.
- Analisis de imagenes en flujos de accesibilidad: al conservar el vision encoder, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en aplicaciones de escritorio para macOS.
- Prototipado de agentes con tool calling: util para validar cadenas de razonamiento y llamadas a funciones en local antes de desplegar la version completa de 8 bits o el modelo BF16 en servidor.
- Traduccion y atencion al cliente multilingue: los 201 idiomas declarados permiten construir un bot de soporte en varios idiomas que corra en un portatil, con la advertencia de que la cuantizacion a 3 bits degrada la calidad frente a 6 u 8 bits.
- Investigacion sobre cuantizacion: sirve como referencia practica para estudiar el impacto de OBS con reconstruccion por bloques frente a cuantizacion RTN, comparando las metricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a Qwen/Qwen3.5-4B en BF16 (step=1024). KL mas bajo es mejor; top-1 es el acuerdo de token mas probable:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.470 | 0.001834 | 97.71 | 0.000964 | 98.19 | no disponible |
| Xylolabs MLX 6-bit | 3.577 | 0.002671 | 97.22 | 0.002062 | 97.76 | 6/7 |
| Xylolabs MLX 4-bit | 2.416 | 0.036317 | 89.99 | 0.041188 | 90.05 | no disponible |
| Xylolabs MLX 3-bit | 2.248 | 0.095749 | 85.72 | 0.097673 | 85.25 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. La model card del modelo base referencia una figura de benchmarks de Qwen3.5 que no se incluye con valores numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: aproximadamente 2,5-3,5 GB para los pesos mas cache KV; con contexto completo de 262.144 tokens el consumo de cache crece de forma significativa y puede superar los 8-16 GB segun el lote y la longitud efectiva.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX no se ejecuta en CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada para contextos cortos; 16 GB o mas recomendable para contextos medios y 32 GB o mas para contexto largo.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), servidores compatibles con MLX como `mlx_lm.server`; no es compatible con vLLM, TGI ni llama.cpp en este formato, aunque el modelo base si lo es en su formato Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-MLX-3bit | 4,2B | 262.144 (ext. 1,01M) | MLX safetensors, Apple Silicon | Apache 2.0 | 2.248 GB, top-1 85,72 % vs BF16 |
| Xylolabs Qwen3.5-4B-MLX-4bit | 4,2B | 262.144 (ext. 1,01M) | MLX safetensors, Apple Silicon | Apache 2.0 | 2.416 GB, top-1 89,99 %; mejor fidelidad por +0,17 GB |
| Xylolabs Qwen3.5-4B-MLX-6bit | 4,2B | 262.144 (ext. 1,01M) | MLX safetensors, Apple Silicon | Apache 2.0 | 3.577 GB, top-1 97,22 %; opcion equilibrada |
| Qwen/Qwen3.5-4B (BF16) | 4,2B | 262.144 (ext. 1,01M) | Transformers, vLLM, SGLang | Apache 2.0 | Referencia sin perdida; requiere hardware CUDA o mas memoria |

La comparacion con modelos de otros autores (Llama, Gemma, Phi) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: 85,72 % de acuerdo top-1 en WikiText-2 frente al 97,71 % del 8-bit. Para tareas sensibles a matices (codigo, matematicas, instrucciones largas) conviene valorar el 4-bit o el 6-bit.
- El autor indica explicitamente que este formato es "for memory-limited use", es decir, un compromiso por memoria, no la opcion de maxima calidad.
- El formato MLX solo funciona en Apple Silicon; no es desplegable en CUDA, ROCm ni CPU x86 convencional sin reconvertir.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion agresiva en capas MLP.
- Sesgos conocidos del modelo base: no se detallan en la informacion disponible; cabe esperar los sesgos de los datos de pre-entrenamiento web de Qwen, no documentados aqui.
- La cobertura de 201 idiomas la declara el autor del modelo base; el rendimiento real por idioma tras cuantizar a 3 bits no esta medido en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3.5-4B y las condiciones de la licencia Apache en la distribucion derivada.
- El contexto de 1.010.000 tokens es una extension declarada por el autor del modelo base; su viabilidad practica con esta cuantizacion en equipos de consumo no esta validada.
- El repositorio tiene pocas descargas (286) y cero likes en el momento de la consulta; no hay validacion independiente de las metricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
