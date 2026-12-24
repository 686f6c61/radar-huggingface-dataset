# nokkela-ai/Muse-Glimmer-1.5-30B-INT4-assistant

## Resumen

Muse-Glimmer-1.5-30B-INT4-assistant es un drafter DFlash-2 empaquetado en INT4 destinado a decodificacion especulativa junto con Muse-Glimmer-1.5-30B-INT4. El repositorio es un fork independiente publicado por Nokkela.AI a partir del modelo original de Meta Superintelligence Labs (meta-models/Muse-Glimmer-1.5-30B-INT4-assistant). El modelo base es un transformer causal denso de unos 29,6B parametros con un encoder de percepcion ViT-G/14 de 1,8B, orientado a flujos agenticos y generacion de codigo con despliegue local eficiente.

La pieza que ocupa este repositorio es el drafter: un modulo de aproximadamente 2,8B parametros y 5 capas, entrenado con QAT en W4A16, que propone tokens candidatos para que el modelo principal los verifique en paralelo. Su interes practico es que reduce la latencia de inferencia en hardware de consumo sin modificar la calidad del modelo objetivo; el repo pesa 1,8 GB, coherente con un drafter cuantizado en 4 bits.

La ficha describe el conjunto (modelo objetivo y drafter) porque la informacion disponible corresponde a la model card del conjunto Muse Glimmer 1.5, con licencia Apache 2.0 y publicacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion ViT-G/14; el repo contiene un drafter DFlash-2 de 5 capas para decodificacion especulativa |
| Parametros totales | ~29,6B en el modelo objetivo (incluye encoder de vision); ~2,8B en el drafter DFlash-2; ~1,8B en el encoder de percepcion |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M+ tokens en el modelo objetivo; ventana deslizante de 2048 en capas locales (patron [Local, Local, Local, Global] repetido) |
| Tipos de cuantizacion | INT4 (INT4w/INT8a): pesos asimetricos INT4 con grupo 256 y escalas/zero points FP16; activaciones INT8 simetricas por token; KV cache global INT4 asimetrica (grupo 32), local BF16/FP16. Esquema alternativo NVFP4 para Blackwell. Drafter en W4A16 INT4 (grupo 256) o NVFP4 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien cuantizacion GGUF con Q4_1/Q8_0 para el encoder de percepcion) |

Otras especificaciones del modelo objetivo: dimension oculta 6656, 52 capas, 32 cabezas Q y 2 cabezas KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19,968, RoPE con theta 500,000 aplicado solo en capas locales, vocabulario de 202,048 tokens (200,000 BPE + 2,048 especiales), maximo 4,096 tokens visuales por imagen y fecha de corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo objetivo sigue el patron de Muse Glimmer 1.0: un transformer causal denso con atencion intercalada (tres capas locales de ventana 2048 seguidas de una global), GQA de ratio 16:1 y FFN SwiGLU. La atencion global sostenida por las capas globales permite el contexto de 1M+ tokens, reforzado con entrenamiento en contexto extendido. El encoder de percepcion es un ViT-G/14 de aproximadamente 1,8B parametros, 50 capas y anchura 1536, con patch de 14, que habilita entrada multimodal de imagen y video.

Las variantes cuantizadas se entrenan con destilacion consciente de la cuantizacion (QAD) desde el modelo BF16, de modo que los pesos INT4 y NVFP4 recuperan calidad respecto a la cuantizacion post-entrenamiento pura. Cada esquema se acompaña de drafters DFlash-2 (~2,8B, 5 capas, W4A16 QAT) para decodificacion especulativa, y el encoder de percepcion usa PTQ de precision mixta. No se indica en la informacion disponible el numero de tokens de entrenamiento ni el uso especifico de RLHF o DPO.

## Capacidades

- Generacion de texto en un solo hilo con razonamiento de forma mas concisa que la generacion anterior (trazas de razonamiento y secuencias de llamadas a herramientas mas cortas).
- Generacion y edicion de codigo, con mejoras especificas en tareas de programacion compleja.
- Flujos agenticos de varios pasos con use de herramientas y soporte de tool calling / function calling.
- Comprension multimodal: entradas de imagen y video, salida de texto, con hasta 4,096 tokens visuales por imagen.
- Manejo de contexto de mas de 1M de tokens para tareas de codigo y agentes de larga duracion.
- Inferencia local acelerada mediante decodificacion especulativa con los drafters DFlash-2 acompanantes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de programacion en local: el modelo objetivo procesa repositorios completos dentro de su contexto de 1M+ tokens y devuelve parches, con el drafter DFlash-2 reduciendo la latencia por token en hardware de consumo.
- Agentes autonomos de varios pasos: el soporte de tool calling y las trazas de razonamiento mas cortas reducen el coste computacional de bucles largos de planificacion y ejecucion.
- Atencion a soporte con imagenes y video: la entrada multimodal (hasta 4,096 tokens visuales por imagen) permite adjuntar capturas, diagramas o clips en una conversacion de varias interacciones.
- Revision de codigo en pipelines de integracion continua: el modelo puede analizar diffs y ficheros de contexto amplio y emitir comentarios estructurados via llamadas a herramientas.
- Analisis de documentacion tecnica en video: el encoder ViT-G/14 habilita resumir tutoriales o demostraciones grabadas junto con la documentacion textual.
- Despliegue en equipos sin acelerador de servidor: la cuantizacion INT4 con activaciones INT8 esta pensada para Apple M5+, GPUs NVIDIA pre-Blackwell, GPUs AMD/Intel y CPUs, y el formato GGUF del encoder facilita runners de tipo llama.cpp.
- Prototipado de agentes de investigacion: el contexto largo y la salida de llamadas a herramientas permiten recorrer fuentes extensas y encadenar busquedas.
- Serve de baja latencia en Blackwell: la variante NVFP4 del conjunto (modelo y drafter) aprovecha los tensor cores nativos para alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara mejoras cualitativas en capacidades agenticas, programacion, eficiencia de razonamiento y manejo de contexto largo frente a Muse Glimmer 1.0, sin cifras.

## Requisitos de hardware

- VRAM estimada: para el modelo objetivo de 29,6B en INT4 (pesos ~4 bits mas escalas/zero points FP16 por grupo de 256), la huella de pesos ronda los 15-18 GB en funcion del esquema; con activaciones INT8, KV cache global INT4 y cache local BF16/FP16, el consumo total en contexto largo crece de forma apreciable. El drafter DFlash-2 (~2,8B, W4A16) ocupa aproximadamente 1,8 GB en disco y anade un coste moderado de VRAM. Cifras exactas no disponibles.
- GPUs recomendadas: NVIDIA Blackwell (B200/GB200 o serie RTX 50) para el esquema NVFP4 con tensor cores nativos; NVIDIA pre-Blackwell (H100, A100, RTX 40) con el esquema INT4w/INT8a en W4A16 o con activaciones INT8; Apple M5+ con Neural Accelerators para INT8 nativo.
- Encaje en GPU de consumo: si, la cuantizacion INT4 esta explicitamente disenada para hardware de consumo, incluidos Apple M5+ y GPUs de escritorio pre-Blackwell de gama alta, con la salvedad del contexto largo.
- Opciones de despliegue: el autor indica que hasta que llegue el soporte nativo a los motores upstream se consulte la guia GETTING_STARTED de Muse-Glimmer-1.5-30B; el repo usa safetensors y la cuantizacion GGUF Q4_1/Q8_0 aparece para el encoder de percepcion. No se detallan vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el beneficio declarado es la aceleracion de la inferencia local mediante decodificacion especulativa y QAD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-assistant (este repo, drafter DFlash-2) | ~2,8B (drafter); ~29,6B modelo objetivo | 1M+ (objetivo) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-INT4 (meta-models) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16, meta-models) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face |
| Otras familias en la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio no es un modelo autonomo: es un drafter que debe usarse junto con Muse-Glimmer-1.5-30B-INT4; sin el modelo objetivo no genera respuestas usables.
- Es un fork independiente de Nokkela.AI: la trazabilidad y las actualizaciones dependen del mantenedor del fork, no de Meta.
- El soporte nativo del formato en motores upstream (vLLM, TGI, llama.cpp, Ollama) es limitado segun la propia model card; puede requerir configuracion manual con la guia temporal de inicio.
- La cuantizacion QAD esta disenada para ser consistente con el modelo BF16, pero la model card advierte de una degradacion ligeramente mayor en calidad que debe tenerse en cuenta en tareas sensibles.
- El encoder de percepcion usa cuantizacion post-entrenamiento de precision mixta; su calidad en tareas visuales finas no esta cuantificada en la informacion disponible.
- La lista de idiomas soportados no se publica; no se puede garantizar el rendimiento en idiomas distintos de los dominantes en los datos de entrenamiento.
- Riesgo de alucinacion habitual en modelos generativos: no hay evaluaciones publicadas en el repo que lo cuantifiquen.
- Sesgos concretos no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento declarados en la model card del modelo base.
- Fecha de corte de conocimiento 2026-02-28: no conoce hechos posteriores.
- El asistente se actualizo el 24 de diciembre de 2026 y tiene 0 descargas y 0 likes; el ecosistema y la validacion comunitaria son practicamente inexistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base del fork: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Articulo del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Articulo sobre KV cache sin escala global: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
