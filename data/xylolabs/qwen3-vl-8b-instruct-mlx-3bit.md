# Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, empaquetada en formato MLX para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo original es un vision-language model de arquitectura dense orientado a tareas image-text-to-text, con soporte de texto, imagen y video como entradas y con una ventana de contexto nativa de 256K tokens ampliable hasta 1M. Xylolabs convierte los pesos a MLX y los comprime por debajo de 4,5 bits por peso, lo que reduce el repositorio a 4,32 GB frente a los 8,70 GB de su variante de 8 bits.

La relevancia de esta version concreta radica en su perfil de memoria: al ocupar aproximadamente la mitad que el modelo en BF16, permite desplegar un VLM de 8B parametros con capacidades de grounding espacial, OCR multilingue, comprension de video y agente visual en equipos con memoria unificada limitada, como Macs de 16 GB. El coste de esa compresion es medible: frente a la referencia BF16, la cuantizacion en 3 bits obtiene un KL de 0,085923 en WikiText-2 y un 88,31% de coincidencia top-1, sensiblemente por debajo de las variantes de 4, 6 y 8 bits del mismo autor.

El artefacto se publica bajo licencia Apache 2.0, con 316 descargas y sin likes en el momento de la consulta (actualizado el 28 de diciembre de 2026). Es una opcion practica para prototipado local en macOS, no para despliegues de maxima fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) dense de la familia Qwen3-VL; en la version cuantizada, pesos MLX con cuantizacion de 3 bits |
| Parametros totales | 8B (segun la denominacion del modelo base; recuento de parametros sin verificar por Hugging Face) |
| Parametros activos | No aplica (arquitectura dense, no MoE) |
| Longitud de contexto | 256K tokens nativa, ampliable a 1M (especificacion del modelo base) |
| Tipos de cuantizacion | 3 bits (inferior a 4,5 bits por peso); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | No disponible en la ficha; el modelo base declara OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), repositorio de 4,3 GB |
| Libreria | mlx-lm |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (revision 0c351dd01ed8), relacion: quantized |
| Fecha de creacion / actualizacion | 2026-12-07 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct emplea una arquitectura de vision-language de tipo transformer con torre de vision ViT y proyeccion hacia el modelo de lenguaje, con las siguientes innovaciones declaradas por Qwen: Interleaved-MRoPE, que reparte las frecuencias de los embeddings posicionales entre tiempo, anchura y altura para el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas multi-nivel del ViT para mejorar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas en video. El modelo se distribuye en ediciones Instruct y Thinking, y esta ficha corresponde a la Instruct.

Los datos de entrenamiento no se detallan en la informacion proporcionada: no hay cifra de tokens, composicion del dataset ni confirmacion de si se aplicaron RLHF, DPO u otras tecnicas de alineamiento. La model card cita cuatro articulos de referencia (arXiv:2505.09388, 2502.13923, 2409.12191 y 2308.12966) como base tecnica. La contribucion especifica de Xylolabs es la conversion y cuantizacion a MLX con 3 bits de precision, evaluada contra la referencia BF16 mediante divergencia KL y coincidencia top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen como entrada).
- Comprension de imagen: reconocimiento visual amplio (personajes publicos, anime, productos, monumentos, flora y fauna), OCR en 32 idiomas con robustez ante baja iluminacion, desenfoque e inclinacion, y analisis de estructura de documentos largos.
- Percepcion espacial avanzada: juicio de posiciones relativas de objetos, puntos de vista y oclusiones; grounding 2D y grounding 3D para IA encarnada.
- Comprension de video: contexto de hasta 256K tokens (1M ampliable), con localizacion temporal de eventos al segundo.
- Agente visual: operacion de interfaces GUI de PC y movil, reconocimiento de elementos, comprension de funciones e invocacion de herramientas.
- Codigo a partir de imagen o video: generacion de Draw.io, HTML, CSS y JavaScript.
- Razonamiento STEM y matematico con analisis causal y respuestas basadas en evidencia.
- Soporte de conversacion multi-turno; soporte de tool calling y function calling no detallado en la informacion disponible.
- No se documenta soporte de audio en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos escaneados en local: el modelo puede extraer texto y estructura de facturas, contratos o formularios en 32 idiomas con OCR robusto ante iluminacion deficiente y tilt, lo que permite montar un pipeline de document AI en un Mac sin enviar datos a la nube.
- Analisis de video de vigilancia o industrial: con ventana de 256K tokens y alineamiento texto-timestamp, se pueden indexar eventos de videos de horas y responder preguntas del tipo "que ocurrio entre el minuto 12 y el 15".
- Interaccion con interfaces como agente visual: reconocimiento de elementos GUI y generacion de acciones sobre escritorio o movil, adecuado para prototipos de automatizacion de tareas donde la privacidad excluye APIs externas.
- Conversion de mockups a codigo: entrada de una captura o video de demo y salida de HTML, CSS, JS o Draw.io, util en validacion rapida de UI en entornos de desarrollo en macOS.
- Raid�גo y accesibilidad: descripcion de escenas con juicio espacial y de oclusiones (posicion relativa, punto de vista) para asistentes que operan sobre imagenes en tiempo real.
- Razonamiento multimodal STEM: resolucion de problemas de fisica o matematicas a partir de figuras, con analisis causal, en entornos educativos o de auditoria tecnica offline.
- Prototipado de asistentes de atencion al cliente con entrada de capturas: el contexto de 256K permite hilos multi-turno con historial largo de imagenes y texto, aunque la fidelidad reducida del 3 bits desaconseja produccion.

## Benchmarks y rendimiento

Xylolabs publica una tabla de fidelidad de cuantizacion frente a la referencia BF16 (no son benchmarks de tarea como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 4,32 GB | 0,085923 | 88,31% | 0,075547 | 88,67% | 0,065867 | 88,39% |
| Xylolabs MLX 4-bit | 4,72 GB | 0,024397 | 93,12% | 0,023631 | 93,02% | 0,019273 | 93,75% |
| Xylolabs MLX 6-bit | 7,09 GB | 0,002354 | 97,72% | 0,002118 | 97,98% | 0,001506 | 98,06% |
| Xylolabs MLX 8-bit | 8,70 GB | 0,001815 | 98,00% | 0,001494 | 98,39% | 0,001720 | 98,16% |

La model card incluye imagenes de rendimiento multimodal y de texto puro del modelo base (graficas `qwen3vl_4b_8b_vl_instruct.jpg` y `qwen3vl_4b_8b_text_instruct.jpg`), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,32 GB en disco; hay que anadir la cache KV, que crece con el contexto y con el numero de tokens visuales. Para contexto corto, un Mac con 16 GB de memoria unificada deberia ser suficiente; para contextos de 128K-256K tokens, el consumo de cache KV crece de forma significativa y se recomienda 32 GB o mas (estimacion, no confirmada por el autor).
- GPU recomendadas: esta version esta destinada a Apple Silicon (M1/M2/M3/M4) mediante MLX; no es directamente ejecutable en GPU NVIDIA sin reconvertir los pesos. Para los demas formatos del modelo base (BF16) serian necesarias GPU de 24-80 GB como A100 o H100, segun contexto y precision.
- Cabe en GPU consumer: si, en GPU integradas de Apple Silicon con memoria unificada; en RTX 4090 o similares habria que usar otros formatos del modelo base, no la build MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit --prompt "Hello"`), y el resto de herramientas del ecosistema MLX en macOS; para servidores Linux con NVIDIA se usarian vLLM, llama.cpp, Ollama o TGI con conversiones del modelo base (no verificadas aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit | 8B dense | 256K (1M ampliable) | 3 bits MLX | Apache 2.0 | Hugging Face, 4,32 GB |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8B dense | 256K (1M ampliable) | 4 bits MLX | Apache 2.0 | Hugging Face, 4,72 GB |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8B dense | 256K (1M ampliable) | 8 bits MLX | Apache 2.0 | Hugging Face, 8,70 GB |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B dense | 256K (1M ampliable) | 16 bits | Apache 2.0 | Hugging Face |

La comparativa revela el compromiso de este artefacto: frente a la variante de 4 bits ahorra solo 0,40 GB pero pierde casi 5 puntos de coincidencia top-1 (88,31% frente a 93,12% en WikiText-2). Las variantes de 6 y 8 bits alcanzan fidelidades cercanas al 98% con un coste de 7,09 y 8,70 GB respectivamente. No hay otros VLM de 8B en formato MLX citados en la informacion proporcionada para comparar.

## Limitaciones y advertencias

- Fidelidad reducida: la cuantizacion a 3 bits incurre en un KL de 0,085923 en WikiText-2 y un 88,31% de coincidencia top-1 frente a BF16, degradacion notable frente al 4-bit (0,024397 y 93,12%) por tan solo 0,4 GB de ahorro.
- Alucinaciones: el riesgo de alucinacion es mayor que en las variantes de mayor precision al degradarse la distribucion de salida; no se han publicado evaluaciones de alucinacion especificas.
- Memoria de contexto: aunque el modelo base soporta 256K tokens, en memoria limitada el cache KV puede inviabilizar contextos largos, de modo que la ventana efectiva depende del hardware.
- Idiomas: la ficha no lista los idiomas soportados; el modelo base declara OCR en 32 idiomas, pero la cobertura de lenguaje natural no se detalla.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda cualquier restriccion del modelo base Qwen3-VL-8B-Instruct, que tambien es Apache 2.0 segun los tags.
- Plataforma: solo Apple Silicon mediante MLX; no es un artefacto portable a CUDA sin reconversion.
- Caveat de produccion: dado el nivel de degradacion, esta variante esta pensada por el propio autor para usos "memory-limited", no para cargas criticas de alta precision; para produccion se recomienda como minimo la variante de 4 o 6 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwenlm.ai/
- Papers citados: https://arxiv.org/abs/2505.09388, https://arxiv.org/abs/2502.13923, https://arxiv.org/abs/2409.12191, https://arxiv.org/abs/2308.12966
