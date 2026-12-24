# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX affine del modelo Qwen3.5-9B de Alibaba (Qwen), publicada por Xylolabs el 5 de diciembre de 2026 y actualizada el 23 de diciembre del mismo año. El objetivo es desplegar un modelo de 9B parametros en equipos Apple Silicon con memoria limitada: el repo ocupa 5,0 GB y los pesos se han generado con OBS/GPTQ a 4,65 bits por peso, por debajo del umbral de 4,5 bpw que la propia model card asocia a escenarios de memoria restringida.

El modelo base Qwen3.5-9B es un modelo causal con codificador de vision, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con puerta (Gated Attention) en un esquema de 32 capas, 4096 de dimension oculta y 262 144 tokens de contexto nativo. Incorpora un modulo MTP (multi-token prediction) entrenado en varios pasos, lo que habilita decodificacion especulativa en oMLX a partir de la version 0.8.6rc1.

La relevancia practica de esta ficha es concreta: Xylolabs documenta degradacion medida mediante divergencia KL y acuerdo top-1 frente al BF16, con una tabla comparativa entre sus variantes de 8, 6, 4 y 3 bits. Eso permite a un desarrollador decidir con datos si el ahorro de memoria justifica perder aproximadamente diez puntos de acuerdo top-1 en WikiText-2 respecto a la cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con MTP; modelo base con codificador de vision |
| Parametros totales | 9B (modelo base Qwen3.5-9B, segun model card upstream) |
| Parametros activos | no disponible (la model card upstream no detalla el reparto MoE para la variante de 9B) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | MLX affine 3 bits (OBS/GPTQ, group size 64); capas sensibles y atencion en 4/3 bits mixto; embeddings y LM head en 6 bits; RMSNorms en BF16 |
| Idiomas soportados | no disponible en la ficha del cuantizador; el modelo base declara soporte de 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX affine); libreria mlx; un unico archivo `model.safetensors` |

Datos adicionales del cuantizador: tamaño del repo 5,0 GB, peso efectivo 4,65 bits por peso (5,205 GB segun la model card, 4,98 GB en la tabla de precision), 1000 descargas, 0 likes, commit base fijado `c20223623576`.

## Arquitectura y entrenamiento

El modelo base sigue un layout de 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN), con 32 capas en total, dimension oculta 4096 y FFN de dimension intermedia 12288. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. El vocabulario y la capa de salida LM tienen 248 320 entradas (con padding). El modelo base se entrena con fusion temprana de tokens multimodales, RL a gran escala sobre entornos multiagente y una etapa MTP multi-paso que es la que permite luego la decodificacion especulativa.

La cuantizacion de esta ficha no es una cuantizacion post-entrenamiento ingenua: se genera con OBS/GPTQ con tamano de grupo 64 y un mapa de precision escalonado. Las proyecciones MLP (gate, up y down) pasan a 3 bits affine; atencion y capas tempranas/tardias sensibles se mantienen en 4/3 bits mixto; embeddings y LM head se conservan a 6 bits para limitar la perdida en la entrada y salida del vocabulario; los RMSNorms quedan en BF16. Segun el changelog, los pesos de 3 bits se reconstruyeron con OBS/GPTQ el 6 de diciembre de 2026.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo base; esta distribucion MLX se etiqueta como text-generation y conversational.
- Razonamiento, generacion de codigo, matematicas y capacidades de agente heredadas de Qwen3.5, segun las afirmaciones de la model card upstream.
- Capacidades de vision en el modelo base (clasificado como causal LM con codificador de vision); no disponible si el cuantizador preserva el codificador de vision en el paquete MLX de 3 bits.
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1, activando `mtp_enabled = true`.
- Cobertura multilingue declarada de 201 idiomas y dialectos en el modelo base; no disponible en la ficha del cuantizador.
- No se documenta explicitamente tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en MacBook con memoria unificada limitada: el paquete de 5,0 GB permite cargar el modelo en equipos Apple Silicon donde una cuantizacion de 8 bits (9,805 GB) no dejaria margen para el contexto KV.
- Prototipado y evaluacion de Qwen3.5-9B sin acceso a GPU: con `mlx_lm` u oMLX un desarrollador puede probar prompts, comparar salidas frente al BF16 y decidir si la perdida de calidad es aceptable antes de invertir en hardware.
- Reproduccion de experimentos con presupuesto de memoria fijo: al publicarse mapa de precision y metricas KL por variante, el modelo sirve como punto de partida para medir sensibilidad a cuantizacion en otras tareas.
- Procesamiento de documentos largos: el contexto nativo de 262 144 tokens del modelo base permite resumir, extraer entidades o responder preguntas sobre contratos y manuales extensos en una sola pasada, siempre que la memoria unificada admita la caché KV a 3 bits.
- Generacion de codigo y asistencia en IDE: el modelo base se presenta como fuerte en codigo y agentes; en local encaja en flujos de autocompletado y explicacion de codigo por lotes donde la latencia no es critica.
- Chat conversacional de bajo coste: el modelo base esta etiquetado como conversational; en una aplicacion local con un solo usuario es suficiente y evita costes de API.
- Decodificacion especulativa con MTP en oMLX: en escenarios de generacion larga (por ejemplo, redaccion de informes) la combinacion de 3 bits y MTP reduce el coste de memoria manteniendo el esquema de aceleracion del modelo base.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs frente a `Qwen/Qwen3.5-9B` BF16 con `step=1024`. Menor KL es mejor.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

Interpretacion: el salto de 4 a 3 bits multiplica la KL de WikiText-2 por 2,56 (0,0244 a 0,0625) y reduce el acuerdo top-1 en 3,55 puntos; en held-out la KL pasa de 0,0279 a 0,0823. La variante de 3 bits conserva 6/7 en la prueba de respuesta frente a 7/7 de las de 8 y 4 bits.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- Como peso de prueba: el repositorio ocupa 5,0 GB; la model card cita 5,205 GB y la tabla de precision 4,98 GB para el conjunto de pesos de 3 bits. El requisito real en Apple Silicon debe sumar a eso la cache KV y el buffer de trabajo, que dependen del numero de capas (32) y de la longitud de contexto usada.
- Hardware objetivo: Apple Silicon con memoria unificada (tags `mlx`, `apple-silicon`). No disponible: lista de equipos concretos recomendados.
- GPU NVIDIA/A100/H100: el paquete es MLX affine, no GGUF ni safetensors en formato Transformers; para esas plataformas no es directamente desplegable con el runtime declarado. No disponible: confirmacion de compatibilidad con vLLM, TGI o llama.cpp para esta distribucion concreta.
- Despliegue: `mlx-lm` (via `mlx_lm.generate`), `hf download` para descarga local y oMLX >= 0.8.6rc1 con `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Precision | Licencia |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | 262 144 | MLX affine 3 bits | 5,0 GB (4,65 bpw) | Apache-2.0 |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 262 144 | MLX affine 4 bits | 5,990 GB | Apache-2.0 |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 262 144 | MLX affine 6 bits | 7,566 GB | Apache-2.0 |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 262 144 | MLX affine 8 bits | 9,805 GB | Apache-2.0 |
| Qwen/Qwen3.5-9B (base, BF16) | 9B | 262 144 | safetensors Transformers | no disponible | Apache-2.0 |

La comparativa mas informativa es interna: frente a la variante de 4 bits se ahorran unos 1,0 GB de pesos a cambio de 3,55 puntos de acuerdo top-1 en WikiText-2. La model card menciona que BENCHMARKS.md incluye comparaciones con "community rivals" y baselines RTN, pero esa informacion no esta incluida en los datos disponibles.

## Limitaciones y advertencias

- Degradacion de precision documentada: KL de 0,0625 en WikiText-2 y 0,0823 en held-out; el acuerdo top-1 baja al 88,7% y 87,7% respectivamente. No es una cuantizacion casi sin perdida como la de 8 bits.
- La cuantizacion es de 3 bits en las proyecciones MLP; tareas sensibles a precision numerica (codigo largo, calculo, agentes con muchos pasos) pueden degradarse mas que lo que mide la perplejidad.
- Solo disponible en formato MLX affine: no hay conversion GGUF ni paquete Transformers para esta distribucion. Los tags indica "quantized", no hay version sin cuantizar con pesos MLX.
- Riesgo de alucinacion inherente a modelos de 9B, no mitigado por el cuantizador; la prueba de respuesta da 6/7, no 7/7.
- Cobertura idiomatica: la ficha no declara idiomas; el modelo base declara 201, pero la calidad tras cuantizar a 3 bits en idiomas de bajos recursos no esta medida.
- El modelo base incluye vision, pero la model card del cuantizador no detalla si el codificador de vision esta incluido ni con que precision; no asumir capacidades de imagen.
- Licencia Apache-2.0 en la ficha, coherente con el modelo base; sin embargo, conviene verificar las condiciones del modelo base Qwen3.5-9B antes de uso comercial en produccion.
- No se documentan politicas de uso, filtros de seguridad ni evaluaciones de safety para esta cuantizacion.
- El contexto nativo es 262 144 tokens, pero el coste de cache KV a esa longitud puede exceder la memoria de los equipos que motivan el uso de 3 bits; hay que dimensionar antes de adoptarlo.
- Datos de rendimiento (latencia, tokens por segundo) ausentes: no hay base para estimar throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
