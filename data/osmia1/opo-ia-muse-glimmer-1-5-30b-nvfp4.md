# OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-NVFP4

## Resumen
OPO-IA-Muse-Glimmer-1.5-30B-NVFP4 es una subida derivada (mirror) del punto de control cuantizado NVFP4 de Muse Glimmer 1.5 30B, publicado originalmente por Meta Superintelligence Labs en diciembre de 2026. El repositorio lo mantiene el usuario OSMIA1 y reproduce la versión NVFP4 (cuantización de 4 bits en punto flotante, generada con NVIDIA ModelOpt y entrenamiento consciente de cuantización) del modelo base `meta-models/Muse-Glimmer-1.5-30B`.

Muse Glimmer 1.5 es un transformador causal denso de unos 29,6 miles de millones de parámetros con un codificador de percepción visual independiente de ~1,8B (ViT-G/14). Está orientado a flujos de trabajo agénticos y a generación de código, con énfasis en despliegue local eficiente, ventana de contexto de más de 1M de tokens, soporte nativo de imagen y vídeo como entrada y decodificación especulativa mediante borradores DFlash-2.

La relevancia de esta variante concreta radica en que reduce el peso del modelo a ~17,4 GB de archivos safetensors mediante NVFP4, lo que permite ejecutarlo en GPU con aceleración nativa NVFP4 (NVIDIA Blackwell) con una degradación de precisión declarada del 1,3 % promedio frente al modelo en BF16, manteniendo licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye ~1,8B del codificador de vision) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (pesos; activaciones NVFP4 en capas FFN, BF16 en atencion y lm_head; KV cache global NVFP4 y local BF16); existe tambien variante INT4w/INT8a del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt) |
| Tamano del repo | 17,4 GB |
| Capas / dimension oculta | 52 capas / 6656 |
| Patron de atencion | [Local, Local, Local, Global] con ventana deslizante de 2048 y GQA 32Q / 2KV, funcion de puerta en atencion |
| Codificador de vision | ViT-G/14, 50 capas, anchura 1536, patch 14, maximo 4096 tokens visuales por imagen |
| Vocabulario | 202.048 tokens (200.000 BPE + 2.048 especiales) |
| Codificacion posicional | RoPE (theta = 500.000) solo en capas globales |
| Fecha de corte de conocimiento | 2026-02-28 |
| Modalidades | Entrada: texto + imagen + video; salida: texto |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de Muse Glimmer 1.0: un transformador causal denso con 52 capas y patron de atencion alterno [Local, Local, Local, Global], con ventana deslizante de 2048 tokens en las capas locales y atencion global completa cada cuatro capas. Usa SwiGLU en las FFN (dimensión intermedia 19.968), atencion con puerta y GQA con relacion 16:1 (32 cabezas de consulta y 2 de clave/valor), y RoPE con theta 500.000 aplicado únicamente en capas globales. El codificador de percepcion es un ViT-G/14 de ~1,8B de parámetros.

Los datos de entrenamiento proceden de contenido multimodal de fuentes públicas, de terceros y de productos y servicios de Meta, curados por personas y proveedores externos, con fecha de corte de conocimiento del 28 de febrero de 2026. No se especifican en la información disponible el número total de tokens ni la composición exacta del dataset.

La innovación técnica principal de esta variante es la cuantización NVFP4 obtenida mediante destilación consciente de cuantización (QAD) del modelo en BF16: los pesos lineales, embeddings y lm_head se almacenan en NVFP4 con bloques 1x16 y escalas de bloque FP8 más escala tensorial FP32; las activaciones permanecen en BF16 en atención y lm_head y solo usan NVFP4 en capas FFN; la caché KV global se cuantiza a NVFP4 sin escala global y la local se mantiene en BF16. Se acompaña de un borrador de decodificación especulativa DFlash-2 (~2,8B, 5 capas, W4A16 NVFP4) y de un codificador de percepción con PTQ mixto. El autor declara una pérdida media de precisión del 1,3 % frente a BF16 (2,0 % para la variante INT4).

## Capacidades
- Generación de texto conversacional y completado de texto.
- Razonamiento de múltiples pasos con trazas más cortas que en la versión 1.0, según el autor.
- Generación de código y finalización de tareas de programación complejas.
- Uso de herramientas (tool calling y function calling) con secuencias más concisas.
- Comportamiento agéntico para tareas encadenadas de larga duración.
- Comprensión multimodal de entrada: imagen y vídeo (salida solo texto), con hasta 4096 tokens visuales por imagen.
- Manejo de contexto muy largo (1M+ tokens), reforzado con entrenamiento sobre contextos extendidos.
- Decodificación especulativa mediante borradores DFlash-2 para acelerar la inferencia local.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Agentes de programación que operan sobre repositorios completos: la ventana de 1M+ tokens permite incluir grandes volúmenes de código y documentación en una sola sesión y encadenar ediciones multipaso con tool calling.
- Asistente de refactorización y revisión de código en pipelines de CI/CD: el soporte de function calling permite invocar linters, compiladores o tests en un bucle agéntico y devolver parches concretos.
- Automatización de escritorio y navegador: la combinación de entrada de imagen (capturas de pantalla, hasta 4096 tokens visuales) con llamadas a herramientas habilita agentes que interpretan interfaces gráficas y actúan sobre ellas.
- Análisis de vídeo para vigilancia industrial o control de calidad: el modelo acepta fotogramas de vídeo como entrada y puede resumir secuencias o detectar eventos descritos en lenguaje natural.
- Atención al cliente automatizada con contexto largo: la ventana de 1M+ tokens permite mantener conversaciones multi-turno con historial extenso y anexos visuales (facturas, capturas) sin truncar.
- Asistente de análisis documental multimodal en local: gracias a la cuantización NVFP4 (~17,4 GB de pesos), puede desplegarse en una estación de trabajo con GPU Blackwell para extraer y razonar sobre PDFs escaneados, imágenes técnicas y documentos extensos sin enviar datos a terceros.
- Copiloto de terminal o IDE con decodificación especulativa: los borradores DFlash-2 reducen la latencia en generación de código, lo que lo hace utilizable en autocompletado interactivo sobre hardware de consumo compatible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara degradaciones medias de precisión de la cuantización frente a BF16: 1,3 % para NVFP4 y 2,0 % para INT4 (INT4w/INT8a).

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 17,4 GB en pesos safetensors NVFP4, de modo que se requiere al menos ~18-20 GB de VRAM para pesos, más el borrador DFlash-2 (~2,8B en W4A16) si se usa decodificación especulativa, más la caché KV (global NVFP4, local BF16; crece con el contexto, considerable a 1M tokens). No se especifican cifras exactas de VRAM en la información disponible.
- GPU recomendadas: NVIDIA Blackwell (aceleración nativa de Tensor Cores NVFP4), que es el objetivo declarado de esta variante. En otras GPU puede servirse en modo W4A16 con activaciones BF16/FP16.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo concretas; el autor menciona aceleración de inferencia local en hardware de consumo «compatible», sin listar modelos.
- Opciones de despliegue: el autor indica que se publicará el formato `muse-inference` y una guía temporal de inicio (GETTING_STARTED.md) hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa. El formato del checkpoint es ModelOpt; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible. Para la variante INT4 del modelo base se menciona soporte GGUF (Q4_1/Q8_0), pero no para esta variante NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-Muse-Glimmer-1.5-30B-NVFP4 (esta ficha) | ~29,6B (denso) | 1M+ | Texto + imagen + video (entrada) | Apache 2.0 | Hugging Face (mirror, 61 descargas) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B (denso) | 1M+ | Texto + imagen + video (entrada) | Apache 2.0 | Hugging Face (original de Meta) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B (denso) | 1M+ | Texto + imagen + video (entrada) | Apache 2.0 | Hugging Face |
| Variante INT4 (INT4w/INT8a) de Muse Glimmer 1.5 | ~29,6B (denso) | 1M+ | Texto + imagen + video (entrada) | Apache 2.0 | Hugging Face |

Los datos de rendimiento comparado frente a modelos de otros fabricantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinación: como cualquier modelo de lenguaje generativo, puede producir contenido incorrecto con apariencia de corrección; no se documentan tasas medidas.
- Sesgos: no se documentan sesgos específicos en la información disponible; los datos de entrenamiento incluyen contenido de productos de Meta y de terceros, lo que puede introducir sesgos no caracterizados.
- Idiomas: no se ha publicado la lista de idiomas soportados; conviene validar el rendimiento en castellano antes de producción.
- Licencia: Apache 2.0 permite uso comercial y derivados, pero el checkpoint cuantizado procede de un modelo base de Meta y la model card original impone condiciones de atribución; conviene revisar la licencia y los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B`.
- Hardware: esta variante NVFP4 está pensada para GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos; en otras GPU se degrada a W4A16 y se pierde parte de la aceleración. Además, el autor indica que aún no existe soporte nativo en motores upstream y que se necesita una guía de inicio temporal.
- Cuantización: aunque el autor declara solo un 1,3 % de pérdida media de precisión, la cuantización a 4 bits puede afectar tareas sensibles como matemáticas exactas, código muy especializado o comprensión visual fina.
- Caché KV: la cuantización NVFP4 de la caché global sin escala global según arXiv:2609.19969 puede introducir errores acumulados en contextos muy largos cerca del límite de 1M tokens.
- Fecha de corte de conocimiento: 28 de febrero de 2026; no conoce eventos ni bibliotecas posteriores.
- Repositorio: se trata de una resubida (mirror) con 61 descargas y 0 likes; la trazabilidad de integridad conviene verificarla frente al original de Meta.
- El contenido de la model card incluye un enlace a un servidor Discord del autor; no es un recurso oficial de Meta y su uso es responsabilidad del lector.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado NVFP4 (original): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del codificador de percepción (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper de cuantización de KV cache (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Discord del autor: https://discord.gg/hKrYsatX9X
