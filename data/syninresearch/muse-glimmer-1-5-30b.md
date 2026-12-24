# Syninresearch/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Combina un transformer causal denso con un codificador de percepción dedicado (ViT-G/14 de unos 1,8B parámetros) que le permite aceptar entradas de texto, imagen y vídeo, y producir únicamente texto.

El modelo está orientado a flujos de trabajo agénticos y programación, con especial enfasis en despliegue local eficiente. Es una evolucion de la arquitectura Muse Glimmer 1.0 que mejora las capacidades agénticas y de código, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplía el contexto hasta más de 1 millón de tokens mediante atención local/global deslizante y acelera la inferencia local mediante destilacion consciente de cuantizacion y decodificacion especulativa.

Su relevancia actual reside en que ofrece un modelo multimodal de 30B con el que se puede trabajar en hardware de consumo, con dos esquemas cuantizados oficiales (NVFP4 e INT4/INT8) acompanados de borradores DFlash-2 para decodificacion especulativa, además de un motor de inferencia propio, muse-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | 29,78B (29.776.626.688 segun metadatos del Hub; ~29,6B incluyendo el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (nativo), NVFP4, INT4 (INT4w/INT8a); variantes GGUF Q4_1/Q8_0 para el codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible para variantes cuantizadas |
| Dimensión oculta | 6656 |
| Capas | 52 |
| Patrón de atención | [Local, Local, Local, Global] repetido; ventana deslizante de 2048 |
| Cabeceras de atención (Q/KV) | 32 / 2 (GQA ratio 16:1), dimensión de cabecera 128 |
| FFN | SwiGLU, dimensión intermedia 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto, imagen, vídeo; Salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimensión oculta 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968 y atencion con cabeceras agrupadas (GQA 16:1, 32 cabeceras de consulta y 2 de clave/valor). El patron de atencion alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global, lo que reduce el coste quadratico en secuencias largas y permite operar con más de 1M de tokens de contexto. La codificacion posicional RoPE (θ = 500.000) se aplica solo en las capas locales. La atencion es de tipo gated.

El codificador de percepción es un ViT-G/14 de aproximadamente 1,8B parámetros, 50 capas y anchura 1536, con patch de tamano 14, que emite hasta 4096 tokens visuales por imagen. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales). Los datos de entrenamiento proceden de contenido multimodal de fuentes publicas, de terceros y de productos y servicios de Meta, curado y enriquecido por proveedores externos y personal de Meta; no se especifica el numero de tokens. No se detalla en la informacion disponible si se emplearon RLHF, DPO u otras tecnicas de alineacion.

La innovacion diferencial es la combinacion de destilacion consciente de cuantizacion (QAD) con decodificacion especulativa: el modelo se publica con dos esquemas cuantizados entrenados desde el modelo BF16 (NVFP4 para GPU Blackwell e INT4/INT8 para hardware con operaciones INT8 nativas, incluidos aceleradores neurales Apple M5+, GPU NVIDIA pre-Blackwell, GPU AMD/Intel y CPU), cada uno acompanado de un borrador DFlash-2 de ~2,8B parámetros y 5 capas (QAT W4A16) y de codificadores de percepción con PTQ de precision mixta. La perdida media de precision respecto al modelo completo es del 1,3 % con NVFP4 y del 2,0 % con INT4.

## Capacidades

- Generacion de texto con razonamiento y modo de pensamiento con trazas más cortas que la version anterior.
- Generacion y edicion de codigo, con soporte para tareas de programacion complejas y multi-paso.
- Comprension de imagenes y video como entrada (texto + imagen + video), con salida exclusivamente textual.
- Llamada a herramientas (tool calling / function calling) y uso conciso de secuencias de llamadas.
- Flujos agénticos multi-paso y razonamiento prolongado dentro de un contexto de 1M+ tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa integrada mediante el borrador DFlash-2 para acelerar la inferencia local.
- Compatibilidad con endpoints y servidor HTTP local via muse-inference, con soporte de multi-sesion.

## Casos de uso

- Asistente de programacion en el IDE: integrado como backend local, puede completar funciones, refactorizar ficheros y resolver issues en tareas de varias etapas usando la ventana de 1M+ tokens para mantener el contexto de un repositorio completo.
- Agente autonomo de gestion de incidencias y CI/CD: con tool calling y decodificacion especulativa, puede consultar el sistema de control de versiones, ejecutar tests y proponer parches con un coste de inferencia reducido en tarjetas Blackwell o equipos de escritorio con GPU de consumo.
- Atencion al cliente con entrada multimodal: permite al usuario adjuntar capturas o fotos de producto y video corto para diagnosticar problemas, manteniendo conversaciones multi-turno dentro de un contexto largo.
- Analisis de documentacion tecnica y manuales escaneados: al aceptar imágenes y hasta 4096 tokens visuales por imagen, puede extraer tablas y diagramas de manuales extensos y responder preguntas sobre ellos junto con el texto de contexto.
- Revision de video de vigilancia o inspeccion industrial: analiza secuencias de video y texto asociado para redactar informes estructurados, desplegado localmente sin envio de datos a la nube.
- Workflows RAG locales con documentos largos: al soportar 1M+ de tokens, permite concatenar corpus documentales extensos sin troceado agresivo y responder en un entorno de escritorio con cuantizacion INT4 o NVFP4.
- Copiloto de documentacion de producto: genera descripciones y guias a partir de capturas de pantalla y de material textual de referencia, con un consumo de VRAM acotado por las variantes cuantizadas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso BF16 completo: 59,6 GB de repositorio; requiere al menos ~60 GB de memoria para cargar los pesos, por lo que en una sola GPU encaja en A100 80GB, H100 80GB o B200, no en tarjetas de 24 o 48 GB.
- Variante INT4/INT8: reduce la huella aproximadamente a la cuarta parte de la del BF16, lo que permite ejecucion en GPU de 24-32 GB y en macOS con Apple M5+ y Apple Silicon de gama alta.
- Variante NVFP4: requiere GPU NVIDIA Blackwell (B100, B200, RTX 50xx) con Tensor Cores NVFP4; en otro hardware puede servirse en W4A16 con activaciones BF16/FP16.
- Borrador DFlash-2: ~2,8B parámetros en W4A16, un consumo adicional pequeno frente al modelo principal.
- Encoder visual ViT-G/14 (~1,8B): PTQ de precision mixta en NVFP4/INT8, con variantes GGUF Q4_1/Q8_0.
- Cabe en GPU de consumo: si, en formato INT4 para GPUs de 24 GB y superiores (por ejemplo RTX 4090) y en Apple Silicon con aceleradores neurales M5+.
- Opciones de despliegue: transformers, muse-inference (servidor HTTP local con multi-sesion y tool calling), vLLM y llama.cpp/GGUF para variantes cuantizadas; no se indica soporte certificado de TGI o Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos similares concretos; la informacion proporcionada no incluye benchmarks ni referencias a modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Modalidades | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Apache 2.0 | texto, imagen, video | no disponible |
| Muse Glimmer 1.0 | no disponible | no disponible (1.5 amplía el contexto) | no disponible en la informacion | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo multimodal: no admite salida distinta de texto; no puede devolver imagenes ni audio.
- No se documentan sesgos concretos ni auditorias de sesgo en la informacion disponible.
- Riesgo de alucinacion habitual en LLM; los benchmarks de referencia no estan publicados, por lo que no se puede cuantificar el rendimiento fuera del entorno del autor.
- Idiomas soportados no especificados: aunque el vocabulario de 202.000 BPE sugiere cobertura multilingue, no hay datos oficiales de calidad por idioma.
- Contexto de 1M+: aunque el modelo lo soporta, el rendimiento efectivo a longitudes extremas y el coste de atencion a largo plazo no estan documentados.
- Licencia Apache 2.0: sin restricciones de uso comercial, pero sujeto a los terminos de las dependencias (ViT, tokenizer y configuraciones de terceros).
- Dependencia de hardware especifico para sacar partido de NVFP4 (solo Blackwell); los demas entornos deben recurrir a INT4 o W4A16.
- El repositorio publicado no tiene descargas ni likes y la guia de inicio rapido es temporal mientras los motores upstream no soportan nativamente la arquitectura Muse Glimmer 1.5; conviene validar estabilidad en produccion.
- El codificador de percepción se incluye con PTQ, no con QAD, por lo que la degradacion en tareas visuales puede ser mayor que en texto.

## Enlaces

- Hugging Face: https://huggingface.co/Syninresearch/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio rapido: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Repositorio muse-inference: https://github.com/meta-models/muse-inference
- Paper del encoder de percepción (ViT): https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion del KV cache global: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion QAD NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
