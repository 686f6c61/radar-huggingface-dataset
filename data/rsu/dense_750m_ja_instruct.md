# rsu/Dense_750M_ja_instruct

## Resumen

Dense_750M_ja_instruct es un modelo de lenguaje causal de 747 millones de parametros desarrollado por el usuario rsu, resultado del ajuste fino instructivo del modelo base Dense_750M_ja, entrenado desde cero sobre 20.000 millones de tokens en japones con una unica GPU de consumo (RTX 4060 Ti de 8 GB). Tras el preentrenamiento, el autor aplico 1.000 millones de tokens adicionales de mid-training con esquema WSD, un SFT en japones puro sin datos de traduccion automatica y dos rondas de RFT (Rejection Sampling Fine-Tuning) con autogeneracion del propio modelo.

El modelo emplea la arquitectura LlamaForCausalLM estandar de Hugging Face, con 24 capas, dimension oculta de 1.536, FFN SwiGLU de 4.608, 12 cabezas de atencion con GQA 3:1, vocabulario SentencePiece de 28.000 tokens y una longitud maxima de contexto de 1.024 tokens. Su relevancia radica en demostrar que es posible entrenar y alinear un modelo japones competente desde cero con hardware de consumo, sin destilacion de LLMs externos en la fase de generacion de datos, y publicarlo bajo licencia Apache 2.0.

El modelo esta disenado para generacion de texto y conversacion en japones, con soporte secundario de ingles, y se distribuye en formato safetensors compatible con transformers, TGI y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only causal) |
| Parametros totales | 746.661.376 (aprox. 747M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (RoPE, theta=10000.0) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; compatible con cuantizacion estandar de transformers/llama.cpp) |
| Idiomas soportados | japones (principal), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso compatible con la implementacion oficial LlamaForCausalLM de Hugging Face. Cuenta con 24 capas, dimension oculta de 1.536, dimension intermedia FFN de 4.608 con activacion SwiGLU, normalizacion RMSNorm con epsilon 1e-6 en configuracion pre-norm, 12 cabezas de atencion con Grouped-Query Attention en relacion 3:1 (4 cabezas KV), embeddings no atados y vocabulario de 28.000 tokens SentencePiece. La longitud maxima de secuencia es de 1.024 tokens.

El entrenamiento consta de tres fases. El preentrenamiento cubre 20.000 millones de tokens (305.176 pasos, batch efectivo 64, secuencia de 1.024) con una composicion de 55% FineWeb-2 Edu japones, 25% Wikipedia japonesa, 15% codigo Python permisivo de codeparrot-clean y 5% Aozora Bunko, alcanzando una valid loss fija de 2,5531 (PPL 12,85). El mid-training anade 1.000 millones de tokens con esquema WSD (15.259 pasos, peak_lr 8e-5, stable_ratio 0,70) mezclando replay de preentrenamiento, Wikipedia, datos tipo magpie y QA, y dialogos multi-turno limpios. La fase de alineamiento combina SFT en japones puro (sin fuentes de traduccion automatica, usando subconjuntos comercialmente permisibles de Japanese-SFT-Tengentoppa-Curated-12K y llm-jp/magpie-sft-v1.0) con dos rondas de RFT donde el propio modelo genera multiples candidatos Best-of-N y un Qwen3-8B en temperatura 0 evalua cada candidato de forma absoluta para seleccionar las mejores respuestas, sin destilar las salidas del modelo evaluador. Todo el entrenamiento se ejecuto en una unica NVIDIA RTX 4060 Ti de 8 GB con BF16, FastSRAdafactor y residuos maestros FP32 descargados a CPU.

## Capacidades

- Generacion de texto conversacional en japones con formato de chat mediante `apply_chat_template`.
- Respuestas a preguntas de conocimiento general y explicaciones divulgativas en japones.
- Razonamiento basico y aritmetica elemental con respuestas paso a paso (segun los ejemplos de la model card).
- Capacidad multilingue limitada: japones como idioma principal e ingles como secundario.
- Formato de prompt especifico: `ユーザー: {user}\nアシスタント: {assistant}</s>`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido (thinking mode).
- No se documenta soporte de vision, audio ni otras modalidades.
- No se documenta capacidad de agentes multi-paso.

## Casos de uso

- Asistente conversacional japones en local: el modelo puede gestionar dialogos multi-turno en japones con un contexto de 1.024 tokens, adecuado para turnos cortos y respuestas de hasta unos cientos de tokens en entornos sin conexion o con requisitos de privacidad.
- Prototipado de chatbots en japones sobre GPU de consumo: con 747M de parametros, cabe en tarjetas de 8 GB o menos en BF16 o cuantizado, lo que permite iterar rapidamente en desarrollo y demos.
- Generacion de respuestas a preguntas frecuentes y explicaciones divulgativas: los ejemplos de la model card muestran respuestas estructuradas sobre cultura japonesa, lo que encaja en bases de conocimiento o asistentes de soporte de dominio acotado.
- Educacion y tutoria basica en japones: el mid-training incluyo datos de aritmetica y logica con pasos, por lo que puede usarse en ejercicios sencillos de matematicas elementales y explicaciones paso a paso.
- Investigacion sobre alineamiento sin destilacion: el pipeline SFT + RFT con evaluador externo y autogeneracion lo convierte en una referencia reproducible para estudiar tecnicas de alineamiento en modelos pequenos y en japones.
- Fine-tuning posterior para dominios especificos en japones: al ser un modelo pequeno con licencia Apache 2.0 y arquitectura Llama estandar, sirve como punto de partida para ajustes en atencion al cliente, documentacion tecnica o generacion de contenido en japones.
- Evaluacion comparativa de modelos japoneses pequenos: util como linea base en benchmarks de japones para modelos sub-1B entrenados desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la valid loss fija del preentrenamiento (2,5531) y la perplejidad correspondiente (12,85) sobre el conjunto de validacion del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16/FP16 para los pesos (747M parametros), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el consumo puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor uso una RTX 4060 Ti de 8 GB para el entrenamiento completo, por lo que la inferencia es viable en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU y en Apple Silicon via MPS (el codigo de ejemplo de la model card contempla cuda, mps y cpu).
- Opciones de despliegue: transformers con AutoModelForCausalLM, Text Generation Inference (TGI, etiqueta text-generation-inference en el Hub), endpoints compatibles de Hugging Face; la model card no menciona integracion explicita con llama.cpp, Ollama ni vLLM, aunque la arquitectura Llama estandar facilita su conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dense_750M_ja_instruct (rsu) | 747M | 1.024 | Apache 2.0 | Entrenado desde cero en japones en una RTX 4060 Ti; SFT + RFT sin destilacion |
| Dense_750M_ja (rsu) | 747M | 1.024 | Apache 2.0 | Modelo base preentrenado, sin alineamiento instructivo |
| Modelos japoneses sub-1B de la familia llm-jp | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |
| Modelos japoneses sub-1B de la familia Swallow (tokyotech-llm) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.024 tokens), lo que limita dialogos largos, documentos extensos y tareas que requieran memoria de contexto amplia.
- Tamano de 747M parametros: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas muy por debajo de modelos de mayor escala; riesgo elevado de alucinacion en preguntas factuales.
- El idioma principal es el japones; el rendimiento en ingles y en otros idiomas no esta documentado y previsiblemente sera limitado.
- Los ejemplos de la model card muestran errores de razonamiento aritmetico (por ejemplo, comparaciones de decimales con justificacion incorrecta), lo que indica fiabilidad limitada en matematicas.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datos web y Wikipedia en japones, es esperable heredar sesgos de esas fuentes.
- Restricciones de licencia: pesos bajo Apache 2.0, pero el autor indica que se excluyeron datos no comerciales (NC) del entrenamiento; aun asi, conviene revisar las licencias de los datasets citados (FineWeb-2 Edu ODC-By 1.0, codeparrot-clean solo licencias permisivas, entre otros) si se redistribuye o se usa comercialmente.
- El modelo se publico en diciembre de 2026 con muy pocas descargas (98) y likes (1), por lo que carece de validacion comunitaria extensa.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que restringe su uso en pipelines agenticos.
- La evaluacion RFT depende de un evaluador externo (Qwen3-8B) para filtrar respuestas; no se han publicado metricas independientes que cuantifiquen la mejora.

## Enlaces

- Hugging Face: https://huggingface.co/rsu/Dense_750M_ja_instruct
- Modelo base: https://huggingface.co/rsu/Dense_750M_ja
- Dataset de preentrenamiento: https://huggingface.co/datasets/rsu/japanese-pretrain-20b
- Dataset FineWeb-2 Edu japones: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset llm-jp/magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset wikipedia-qa-ja-100k: https://huggingface.co/datasets/alfredplpl/wikipedia-qa-ja-100k
- Dataset swallow-magpie-ultra-v0.1: https://huggingface.co/datasets/tokyotech-llm/swallow-magpie-ultra-v0.1
- Dataset Japanese-SFT-Tengentoppa-Curated-12K: https://huggingface.co/datasets/Takenoko12345678/Japanese-SFT-Tengentoppa-Curated-12K
- Dataset oasst1-chat-44k-ja: https://huggingface.co/datasets/kunishou/oasst1-chat-44k-ja
