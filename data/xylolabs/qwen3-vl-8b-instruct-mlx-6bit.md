# Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen (Alibaba) y convertida por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un vision-language model (VLM) denso de 8.000 millones de parametros que procesa entradas de imagen, video y texto para generar respuestas conversacionales.

La relevancia de esta release radica en que permite ejecutar un VLM de 8B en hardware Apple con un peso de 7,09 GB, manteniendo una fidelidad muy alta respecto a la referencia BF16: divergencia KL de 0,002354 en WikiText-2 y un 97,98% de acuerdo top-1 en el conjunto de chat. Frente a la version de 4 bits (4,72 GB, 93,02% top-1) y a la de 3 bits (4,315 GB, 88,67% top-1), la cuantizacion de 6 bits ofrece un equilibrio favorable entre huella de memoria y degradacion.

El modelo base destaca por su contexto nativo de 256K tokens (ampliable a 1M), soporte de video de larga duracion, OCR en 32 idiomas, capacidades de agente visual sobre GUIs y percepcion espacial 2D/3D. Esta ficha describe tanto el modelo base como la release cuantizada MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica tambien 8, 4 y 3 bits |
| Idiomas soportados | No disponible en la model card; OCR soporta 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`); tamano del repo 7,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso de 8B parametros con un codificador visual ViT integrado. La arquitectura incorpora tres innovaciones declaradas por el autor: Interleaved-MRoPE, que asigna frecuencias posicionales completas sobre tiempo, anchura y altura para mejorar el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas en video.

La model card del modelo base menciona mejoras en comprension de texto y generacion, percepcion visual y razonamiento, contexto extendido, comprension de dinamicas espaciales y de video, y capacidades de interaccion con agentes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La release de Xylolabs es una conversion y cuantizacion a 6 bits del checkpoint `0c351dd01ed8` de Qwen/Qwen3-VL-8B-Instruct, publicada el 06-12-2026 junto con metricas KL frente a BF16, CSV y graficas.

## Capacidades

- Generacion de texto y comprension de texto a nivel comparable a LLMs puros, segun el autor.
- Comprension de imagen y video, incluyendo video de varias horas con indexacion a nivel de segundo.
- Razonamiento multimodal en STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Agente visual: reconoce elementos de GUI de PC y movil, comprende funciones e invoca herramientas para completar tareas.
- Codigo visual: genera Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista y oclusiones; grounding 2D y 3D para razonamiento espacial y IA encarnada.
- OCR en 32 idiomas, robusto en baja luz, desenfoque e inclinacion, con soporte de caracteres raros o antiguos y jerga.
- Reconocimiento visual amplio: celebridades, anime, productos, lugares, flora y fauna.
- Modo Instruct (conversacional); el autor menciona ediciones Thinking con razonamiento mejorado en la familia Qwen3-VL, aunque esta release es la variante Instruct.
- Soporte de tool calling e interaccion con agentes (declarado en las mejoras de la familia Qwen3-VL).

## Casos de uso

- Automatizacion de atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto y responder en conversaciones multi-turno, aprovechando la ventana de 256K tokens para mantener historial extenso.
- Agente de escritorio en macOS: gracias al formato MLX y a las capacidades de agente visual, puede integrarse en aplicaciones nativas de Apple Silicon para reconocer elementos de GUI, invocar herramientas y ejecutar tareas sobre PC o movil.
- Extraccion de informacion de documentos escaneados: el OCR en 32 idiomas con soporte de documentos largos permite digitalizar facturas, contratos o formularios con estructura compleja y caracteres raros.
- Analisis de video de vigilancia o grabaciones largas: la indexacion a nivel de segundo y el contexto de 256K-1M permiten localizar eventos concretos en videos de horas sin perder recall.
- Generacion de interfaces a partir de mockups: el modelo puede producir HTML, CSS, JS o diagramas Draw.io desde una imagen de diseno, util en prototipado rapido.
- Razonamiento STEM asistido: para resolver problemas de matematicas o ciencias a partir de figuras, graficos o enunciados escaneados, con explicaciones causales.
- Asistente de accesibilidad en macOS: descripcion de imagenes y videos en tiempo real para usuarios con discapacidad visual, ejecutandose localmente en un Mac con Apple Silicon.
- Clasificacion y moderacion de contenido visual: reconocimiento de productos, lugares, flora y fauna para catalogacion automatica en comercio electronico o bases de datos biologicas.

## Benchmarks y rendimiento

La model card de la release cuantizada proporciona metricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,09 GB | 0,002354 | 97,72% | 0,002118 | 97,98% | 0,001506 | 98,06% | 7/7 |
| Xylolabs MLX 8-bit | 8,70 GB | 0,001815 | 98,00% | 0,001494 | 98,39% | 0,001720 | 98,16% | no disponible |
| Xylolabs MLX 4-bit | 4,72 GB | 0,024397 | 93,12% | 0,023631 | 93,02% | 0,019273 | 93,75% | no disponible |
| Xylolabs MLX 3-bit | 4,315 GB | 0,085923 | 88,31% | 0,075547 | 88,67% | 0,065867 | 88,39% | 6/7 |

La model card del modelo base incluye graficas de rendimiento multimodal y de texto puro, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 7,1 GB; en Apple Silicon la memoria unificada debe cubrir pesos mas cache KV y buffers de activacion. Con contexto de 256K, la cache KV puede crecer de forma significativa, por lo que se recomienda al menos 16 GB de memoria unificada para contexto moderado y 32 GB o mas para contextos largos.
- GPU compatibles: Apple Silicon (series M1, M2, M3 y M4) mediante MLX. No es un formato ejecutable directamente en GPUs NVIDIA o AMD sin reconversion.
- Cabe en consumer hardware: si, en Mac con Apple Silicon; no en GPUs consumer NVIDIA en formato MLX.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit --prompt "Hello"`), y el flujo de Model Zoo de Xylolabs. Para el modelo base en otros entornos, Transformers (>= 4.57.0, recomendado instalar desde git) y ecosistema Qwen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-8B-Instruct-MLX-6bit | 8B | 256K (hasta 1M) | MLX safetensors 6-bit | Apache 2.0 | 7,09 GB, 97,98% top-1 chat vs BF16 |
| Xylolabs Qwen3-VL-8B-Instruct-MLX-8bit | 8B | 256K (hasta 1M) | MLX safetensors 8-bit | Apache 2.0 | 8,70 GB, 98,39% top-1 chat vs BF16 |
| Xylolabs Qwen3-VL-8B-Instruct-MLX-4bit | 8B | 256K (hasta 1M) | MLX safetensors 4-bit | Apache 2.0 | 4,72 GB, 93,02% top-1 chat vs BF16 |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B | 256K (hasta 1M) | safetensors BF16 | Apache 2.0 | Referencia original, mayor huella de memoria |

La comparativa con otros VLM de 8B (por ejemplo, familias Llama, Gemma o InternVL) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como todo VLM, puede generar descripciones o respuestas no sustentadas en la imagen o el texto; no se han publicado tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el reconocimiento visual amplio (celebridades, productos, lugares) puede heredar sesgos del dataset de entrenamiento.
- Contexto e idioma: la lista de idiomas soportados no esta disponible en la model card; el OCR cubre 32 idiomas, pero no se especifica el rendimiento por idioma en generacion de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y las dependencias de MLX.
- Portabilidad: el formato MLX solo es ejecutable en Apple Silicon; para otros entornos hay que usar el modelo base o reconvertir.
- Degradacion por cuantizacion: la version de 6 bits pierde aproximadamente un 0,4% de acuerdo top-1 en chat respecto a 8 bits; en tareas sensibles a precision puede ser relevante.
- Cache KV: con contexto de 256K-1M, el consumo de memoria de la cache puede dominar el uso total; planificar el hardware en consecuencia.
- Recuento de parametros no verificado: el dato de 8B procede del nombre del modelo base, no de un recuento verificado en esta release.
- Estado del modelo base: la model card indica que Transformers 4.57.0 no estaba publicada en el momento de redactarla; verificar compatibilidad antes de desplegar.

## Enlaces

- Hugging Face (release cuantizada): https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Release 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Release 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Release 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper de referencia: arXiv:2505.09388
- Paper de referencia: arXiv:2502.13923
- Paper de referencia: arXiv:2409.12191
- Paper de referencia: arXiv:2308.12966
