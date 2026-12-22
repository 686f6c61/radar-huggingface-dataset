# stelterlab/Muse-Glimmer-1.5-30B-W4A16-AWQ

## Resumen

Muse-Glimmer-1.5-30B-W4A16-AWQ es una cuantizacion experimental en 4 bits (AWQ, pesos W4A16) del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por Meta Superintelligence Labs y cuantizado por el usuario stelterlab con llm-compressor (0.16.1.dev7). El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un encoder de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, disenado para flujos de trabajo agenticos y programacion con enfasis en despliegue local eficiente.

La ficha se centra en esta variante cuantizada: el autor la marca explicitamente como experimental y de uso bajo propio riesgo, y la ha probado en una NVIDIA L40 (48 GB) con una version personalizada de vLLM que incluye el PR #75696. El modelo base soporta entradas de texto, imagen y video, con una ventana de contexto declarada de mas de 1 millon de tokens, lo que lo hace relevante para tareas de codigo de larga duracion y agentes multi-paso que requieren gestionar contexto extenso en hardware de gama profesional.

La relevancia actual reside en que la cuantizacion W4A16 reduce el espacio de pesos respecto al modelo en BF16, permitiendo servir un modelo de casi 30B en una GPU de 48 GB con cache KV en fp8 y decodificacion especulativa (DFlash-2), aunque la calidad se degrada ligeramente respecto al modelo completo (el autor del modelo base reporta una perdida media de precision del 2,0 % para INT4 frente al 1,3 % de NVFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye encoder de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens (en la configuracion vLLM de ejemplo se sirve con max-model-len 32768) |
| Tipos de cuantizacion | AWQ 4 bits W4A16 (pesos INT4, activaciones FP16/BF16); esquema INT4w/INT8a del modelo base; el repo usa compressed-tensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compressed-tensors) |

Datos adicionales del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido con ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), hasta 4.096 tokens visuales por imagen y corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con atencion hibrida: tres capas locales con ventana deslizante de 2048 seguidas de una capa global, lo que reduce el coste de atencion en contextos largos manteniendo acceso global periodico. Usa GQA con ratio 16:1 (32 cabezas Q, 2 KV), atencion con compuerta, FFN SwiGLU y RoPE con theta 500.000 aplicado solo en las capas locales. El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, de unos 1,8B de parametros, que acepta imagen y video y produce hasta 4.096 tokens visuales por imagen.

El entrenamiento del modelo base combino contenido multimodal de datos publicos, datos de terceros e informacion de productos y servicios de Meta, curado por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. Para las variantes cuantizadas, Meta aplico destilacion consciente de cuantizacion (QAD) desde el modelo BF16, emparejada con borradores DFlash-2 de aproximadamente 2,8B parametros y 5 capas entrenados con QAT W4A16, y encoders de percepcion con PTQ de precision mixta. Esta variante de stelterlab es una cuantizacion AWQ adicional generada con llm-compressor, no la variante oficial QAD de Meta, por lo que su comportamiento puede diferir del esquema INT4 oficial.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de razonamiento mas concisas segun el autor del modelo base.
- Programacion y tareas de codigo complejas, con enfasis declarado en tareas agenticas de multiples pasos.
- Soporte multimodal de entrada: texto, imagen y video (salida solo texto).
- Soporte de tool calling y function calling, con parser dedicado `muse_glimmer` en vLLM y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso con parser de razonamiento `muse_glimmer` (etiquetas think).
- Manejo de contexto largo de 1M+ tokens gracias al entrenamiento con contexto extendido y la atencion hibrida local/global.
- Decodificacion especulativa mediante borradores DFlash-2 en el modelo base, orientada a acelerar la inferencia local.
- Capacidades multilingues: no disponible (los idiomas no estan listados en la informacion proporcionada).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar y revisar codigo en repositorios grandes aprovechando la ventana de 1M+ tokens del modelo base, aunque en la configuracion vLLM de ejemplo se limita a 32.768 tokens, suficiente para archivos y modulos completos.
- Agentes autonomos multi-paso: con tool calling nativo y parser de razonamiento, puede encadenar llamadas a herramientas (busqueda, ejecucion de codigo, APIs) en flujos de trabajo agenticos con trazas de razonamiento mas cortas que reducen el coste computacional.
- Analisis de documentos con imagenes: al aceptar imagen y video, puede extraer informacion de capturas, diagramas o fotogramas y responder preguntas sobre ellos en el mismo hilo conversacional.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y soporte de herramientas para consultar sistemas internos, desplegado en una L40 o GPU equivalente de 48 GB.
- Revision de codigo en pipelines de CI/CD: integrado via vLLM con API compatible con OpenAI, puede analizar diffs y sugerir correcciones en un paso automatizado.
- Procesamiento de video para resumenes: el encoder ViT-G/14 admite entradas de video, util para generar resumenes o buscar eventos en grabaciones.
- Despliegue local en estaciones de trabajo: la cuantizacion W4A16 reduce el espacio de pesos para ejecutar un modelo de ~30B en GPUs profesionales de 48 GB, con cache KV en fp8 y `--gpu-memory-utilization 0.85`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base solo reporta perdidas medias de precision de las cuantizaciones oficiales: 1,3 % para NVFP4 y 2,0 % para INT4 frente al modelo BF16. No hay datos especificos de esta cuantizacion AWQ de stelterlab.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 22,3 GB en safetensors; con cache KV en fp8 y la configuracion de ejemplo (`--gpu-memory-utilization 0.85`) se ha probado en una NVIDIA L40 de 48 GB. La VRAM real depende de la longitud de contexto y del numero de secuencias concurrentes (`--max-num-seqs 8` en el ejemplo).
- GPU recomendadas: NVIDIA L40 (48 GB) es la probada por el autor; GPUs con al menos 24-32 GB podrian servir el modelo con contextos mas cortos, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no hay confirmacion en la informacion proporcionada; el modelo base menciona aceleracion en hardware de consumo mediante QAD y decodificacion especulativa, pero esta variante AWQ no documenta pruebas en RTX 4090 u otras.
- Opciones de despliegue: vLLM con una version personalizada que incluye el PR #75696 y `--quantization compressed-tensors`; el modelo base menciona tambien el motor muse-inference (PyTorch, ExecuTorch, Helion) y formatos GGUF para el esquema INT4 oficial, pero no se confirma compatibilidad de esta variante AWQ con llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El modelo base cita decodificacion especulativa con DFlash-2 para acelerar la inferencia, pero sin cifras en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A16-AWQ (esta ficha) | ~29,6B (cuantizado AWQ 4 bits) | 1M+ (modelo base) | Texto, imagen, video | Apache 2.0 | Hugging Face, 275 descargas |
| Muse-Glimmer-1.5-30B (base, BF16) | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base BF16 y a los esquemas cuantizados oficiales (NVFP4 e INT4w/INT8a).

## Limitaciones y advertencias

- Cuantizacion experimental: el autor la marca como experimental y de uso bajo propio riesgo; no es la variante oficial QAD de Meta, por lo que la degradacion de calidad puede ser mayor que el 2,0 % reportado para el INT4 oficial.
- Requiere una version personalizada de vLLM (PR #75696) para funcionar; hasta que el soporte nativo de Muse Glimmer 1.5 llegue a los motores upstream, el despliegue es mas fragil.
- Riesgo de alucinacion: no hay evaluaciones publicadas de esta variante; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en contextos muy largos.
- Sesgos conocidos: no disponibles; el modelo base se entreno con datos publicos, de terceros y de productos de Meta, lo que puede introducir sesgos no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Meta Superintelligence Labs y la cuantizacion es de un tercero; conviene revisar los terminos del modelo base.
- Contexto: aunque el modelo base declara 1M+ tokens, la configuracion de ejemplo limita a 32.768 tokens; superar ese limite requiere ajustar `--max-model-len` y disponer de VRAM suficiente.
- Cache KV en fp8 y cuantizacion de pesos pueden afectar a tareas de precision, como matematicas o codigo con dependencias sutiles; no hay datos de benchmarks que lo cuantifiquen.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/stelterlab/Muse-Glimmer-1.5-30B-W4A16-AWQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cache KV sin escala global: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
