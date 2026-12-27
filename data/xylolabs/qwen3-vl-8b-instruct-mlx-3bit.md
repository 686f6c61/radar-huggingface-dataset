# Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-3bit es la version cuantizada a 3 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por el equipo Qwen de Alibaba y convertido por Xylolabs. Se trata de un modelo vision-language de tipo image-text-to-text que procesa imagenes, video y texto para generar respuestas conversacionales, con arquitectura densa de aproximadamente 8.000 millones de parametros.

La relevancia de esta version concreta reside en su reduccion de tamano: el repositorio ocupa 4,32 GB, lo que permite ejecutar un modelo multimodal de 8B en equipos con memoria unificada limitada (por ejemplo, Macs con Apple Silicon) mediante la libreria MLX. La cuantizacion a 3 bits sacrifica precision frente al modelo base en BF16 (KL de 0,086 en WikiText-2 y 88,31 % de acuerdo top-1), por lo que esta pensada para entornos con restricciones de memoria mas que para maxima fidelidad.

El modelo base Qwen3-VL-8B-Instruct incorpora mejoras en percepcion visual, razonamiento espacial, comprension de video, OCR en 32 idiomas y capacidades de agente visual, con una ventana de contexto nativa de 256K tokens ampliable a 1M. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales destacadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen3-VL, densa) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | ~8.000 millones (modelo base Qwen3-VL-8B-Instruct; recuento sin verificar en el repo) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M (segun model card del modelo base) |
| Tipos de cuantizacion | MLX 3-bit (esta version); el autor publica tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible en la ficha; el modelo base declara OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`) |
| Tamano del repositorio | 4,32 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (commit `0c351dd01ed8`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct emplea una arquitectura transformer multimodal que fusiona un codificador visual ViT con un modelo de lenguaje. Entre las innovaciones tecnicas declaradas por el autor del modelo base destacan Interleaved-MRoPE (asignacion de frecuencias completas sobre tiempo, anchura y altura para razonamiento de video de largo horizonte), DeepStack (fusion de caracteristicas ViT multinivel para alinear imagen y texto con mayor granularidad) y Text-Timestamp Alignment (localizacion temporal precisa de eventos en video, sustituyendo a T-RoPE). La variante 8B es densa; el autor declara tambien variantes MoE de mayor tamano, no relevantes para esta ficha.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La version aqui descrita es unicamente una conversion y cuantizacion a 3 bits realizada por Xylolabs sobre los pesos oficiales de Qwen, sin entrenamiento adicional. La cuantizacion emplea el pipeline de MLX y el autor reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16.

## Capacidades

- Generacion de texto conversacional y comprension de imagenes (image-text-to-text).
- Razonamiento visual y espacial: juicio de posiciones, puntos de vista y oclusiones; grounding 2D y 3D.
- Comprension de video de larga duracion con indexacion a nivel de segundo (segun model card del base).
- OCR mejorado en 32 idiomas, con robustez frente a baja luz, desenfoque y rotacion.
- Generacion de codigo visual: diagramas Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Capacidades de agente visual: reconocimiento de elementos en interfaces GUI de escritorio y movil, invocacion de herramientas y ejecucion de tareas.
- Razonamiento multimodal en STEM y matematicas con analisis causal.
- Capacidad de tool calling y function calling (heredada del modelo base; no se detalla en el repo cuantizado).
- Multilingue: el modelo base declara soporte de 32 idiomas en OCR; el resto de idiomas no se especifica en la informacion disponible.
- Modo thinking: el modelo base se ofrece en ediciones Instruct y Thinking; esta version cuantizada es solo la variante Instruct.

## Casos de uso

- Extraccion de informacion de documentos escaneados en local: gracias al OCR en 32 idiomas y al contexto de 256K tokens, se pueden procesar facturas, contratos o informes completos en un Mac sin conexion a la nube.
- Automatizacion de interfaces GUI: el modelo puede identificar botones, campos y menus en capturas de pantalla y generar acciones o scripts de automatizacion, adecuado para prototipos de agentes de escritorio.
- Generacion de codigo front-end a partir de mockups: convierte imagenes de diseno en HTML, CSS y JavaScript o en archivos Draw.io, util en fases de prototipado rapido.
- Analisis de video de vigilancia o de reuniones: la alineacion temporal texto-marca de tiempo permite localizar eventos concretos por segundo en videos largos, con despliegue local por limitaciones de privacidad.
- Asistente multimodal en aplicaciones de escritorio para Apple Silicon: la cuantizacion a 3 bits reduce la huella a 4,32 GB, lo que permite ejecutar el modelo junto a otras aplicaciones en un MacBook con 16 GB de memoria unificada.
- Razonamiento STEM asistido sobre diagramas y figuras: resolucion de problemas de matematicas o fisica a partir de la imagen del enunciado, con explicaciones paso a paso.
- Clasificacion y descripcion de imagenes en pipelines de datos: etiquetado semiautomatico de colecciones de imagenes en entornos sin GPU dedicada, usando inferencia MLX en CPU/GPU integrada.
- QA visual sobre bases de conocimiento documental: combinacion de texto y capturas de pantalla para responder preguntas en herramientas de soporte interno o bases de conocimiento corporativas.

## Benchmarks y rendimiento

El repositorio publica metricas de fidelidad de la cuantizacion frente al modelo base en BF16 (no benchmarks estandar de tareas como MMLU o HumanEval, que aparecen en la model card del modelo base como imagenes sin datos numericos en el texto extractado).

| Version | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 4,32 GB | 0,085923 | 88,31 % | 0,075547 | 88,67 % | 0,065867 | 88,39 % | 6/7 |
| Xylolabs MLX 4-bit | 4,72 GB | 0,024397 | 93,12 % | 0,023631 | 93,02 % | 0,019273 | 93,75 % | no disponible |
| Xylolabs MLX 6-bit | 7,09 GB | 0,002354 | 97,72 % | 0,002118 | 97,98 % | 0,001506 | 98,06 % | 7/7 |
| Xylolabs MLX 8-bit | 8,70 GB | 0,001815 | 98,00 % | 0,001494 | 98,39 % | 0,001720 | 98,16 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) con valores numericos en la informacion disponible. La model card del modelo base referencia graficas de rendimiento multimodal y de texto puro, pero los valores no aparecen en texto extraido.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,32 GB en disco; con overhead de runtime MLX se estima un uso en torno a 5-6 GB de memoria unificada, aunque no se dan cifras oficiales en la informacion disponible.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en cualquier variante de memoria unificada igual o superior a 8 GB; con 16 GB se ejecuta con holgura). No es compatible de forma nativa con CUDA: MLX solo corre en hardware Apple.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 8 GB o mas. No aplica a RTX 4090, A100, H100 ni otras GPU NVIDIA, que requeririan re-cuantizar el modelo base con otra herramienta (llama.cpp, AWQ, GPTQ).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, servidores locales de `mlx-lm`), `mlx-vlm` para el pipeline multimodal, y el run-book de Xylolabs. Los formatos GGUF, vLLM, Ollama o TGI no son aplicables a este repositorio tal cual; habria que usar el modelo base Qwen3-VL-8B-Instruct convertido a esos formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct MLX 3-bit (esta) | ~8B | 256K (ampliable a 1M) | MLX-safetensors | 3-bit | Apache 2.0 | Hugging Face (Xylolabs) |
| Xylolabs Qwen3-VL-8B-Instruct MLX 4-bit | ~8B | 256K | MLX-safetensors | 4-bit | Apache 2.0 | Hugging Face (Xylolabs) |
| Xylolabs Qwen3-VL-8B-Instruct MLX 8-bit | ~8B | 256K | MLX-safetensors | 8-bit | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3-VL-8B-Instruct (base oficial) | ~8B | 256K | safetensors (Transformers) | BF16 | Apache 2.0 | Hugging Face (Qwen) |

La comparativa relevante dentro del ecosistema MLX son las distintas profundidades de cuantizacion del autor: la version 3-bit apenas ocupa 4,32 GB frente a 8,70 GB de la 8-bit, pero cae en acuerdo top-1 del 98 % al 88 % y en KL de 0,0018 a 0,086. Para comparativas con modelos de otras familias (por ejemplo, Llama 3.2 Vision, Pixtral o InternVL), no se han aportado datos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: 11,7 puntos de caida media en acuerdo top-1 frente a BF16 y divergencia KL de 0,086 en WikiText-2, lo que puede traducirse en errores en tareas sensibles (matematicas, extraccion fina de entidades, OCR de textos pequenos).
- El answer check de 6/7 sugiere al menos una respuesta incorrecta en el set de evaluacion reducido del autor.
- Solo funciona con MLX (Apple Silicon). No es portable a GPU NVIDIA/AMD ni a CPUs x86 sin reconversion.
- El modelo base tiene un modo Thinking; esta variante cuantizada es unicamente Instruct, por lo que no dispone del razonamiento potenciado.
- Riesgo de alucinacion propio de los modelos vision-language: descripciones de imagenes ambiguas o poco nitidas pueden generar contenido inventado. El OCR mejorado no elimina este riesgo.
- Sesgos del modelo base no documentados en esta ficha; aplicar las cautelas habituales en clasificacion, moderacion y decisiones sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor del repo no publica garantias de calidad especificas para la version cuantizada.
- La ventana de 256K tokens en contexto multimodal puede implicar un consumo de memoria y latencia notable, especialmente con video de larga duracion, aunque no se aportan mediciones.
- No hay documentacion de idiomas distintos a los 32 indicados para OCR; el soporte multilingue general del modelo base no se detalla en el repo cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Versiones alternativas del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Qwen Chat: https://chat.qwenlm.ai/
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Referencias arXiv citadas en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
