# panhiuchuen/Qwen3-VL-235B-A22B-Instruct

## Resumen
Qwen3-VL-235B-A22B-Instruct es la variante instructiva de la arquitectura MoE multimodal de la serie Qwen3-VL, publicada como espejo de pesos en el Hub bajo el identificador panhiuchuen/Qwen3-VL-235B-A22B-Instruct. El modelo base es desarrollado por Qwen Team (Alibaba) y combina un codificador visual ViT con un modelo de lenguaje de mezcla de expertos: 235.670.022.896 parametros totales, de los que se activan del orden de 22.000 millones por token, y un contexto nativo de 256.000 tokens ampliable hasta 1.000.000. Resuelve tareas de image-text-to-text: entendimiento de imagen y video, razonamiento espacial, OCR multilingue y agentes visuales capaces de operar interfaces graficas.

Es relevante porque integra en un unico checkpoint capacidad de comprension de texto equivalente a un LLM puro con percepcion visual de larga duracion (videos de horas con indice temporal al segundo) y razonamiento de tipo STEM. La ficha del Hub consultada no incluye pesos alternativos cuantizados ni datos de benchmarks en texto, aunque la model card enlaza tablas comparativas en imagenes externas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL MoE multimodal (codificador ViT + LLM de mezcla de expertos); clase `qwen3_vl_moe` |
| Parametros totales | 235.670.022.896 |
| Parametros activos | 22.000 millones (según denominación A22B; no disponible el desglose exacto en la ficha del Hub) |
| Longitud de contexto | 256.000 tokens nativos, ampliable a 1.000.000 |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors) |
| Idiomas soportados | no disponibles (la model card menciona OCR en 32 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 471,3 GB |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal con mezcla de expertos que empareja un codificador de vision con un LLM de 235.000 millones de parametros totales y 22.000 millones activos. La model card destaca tres innovaciones tecnicas: Interleaved-MRoPE, que reparte embeddings posicionales sobre tiempo, anchura y altura para razonamiento de video de largo alcance; DeepStack, que fusiona caracteristicas ViT de varios niveles para afinar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye el enfoque T-RoPE por localizacion temporal precisa de eventos anclada a marcas de tiempo.

El repositorio consultado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card solo indica preentrenamiento ampliado y de mayor calidad para reconocimiento visual, capacitacion para agentes sobre GUI de PC y movil, y soporte de codigo visual (Draw.io, HTML, CSS y JS a partir de imagen o video). Las referencias citadas en la ficha son el informe tecnico de Qwen3 (arXiv 2505.09388) y los informes de Qwen2.5-VL y Qwen2-VL (arXiv 2502.13923 y arXiv 2409.12191), ademas de arXiv 2308.12966.

## Capacidades
- Generacion de texto y razonamiento multimodal, con entendimiento de texto al nivel de un LLM puro segun la model card.
- Vision: reconocimiento visual amplio (personas, anime, productos, monumentos, flora y fauna) y percepcion espacial 2D y 3D.
- Video: comprension de videos de varias horas con recuperacion completa e indexacion temporal al segundo.
- OCR en 32 idiomas, robusto en baja iluminacion, desenfoque e inclinacion, con soporte de caracteres raros, jerga y parseo de estructura de documentos largos.
- Codigo visual: generacion de diagramas Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Agentes visuales: reconocimiento de elementos de interfaz, comprension de su funcion e invocacion de herramientas en GUI de escritorio y movil.
- Razonamiento STEM y matematico con analisis causal y respuestas basadas en evidencia.
- Soporte de conversacion multi-turno e imagenes multiples mediante plantilla de chat de transformers.
- Tool calling y function calling: no se documenta de forma explicita en la ficha disponible; la model card menciona invocacion de herramientas, por lo que se recomienda validar el formato exacto en la documentacion oficial.

## Casos de uso
- Automatizacion de escritorio e interfaz movil: el modelo identifica controles, entiende su funcion y ejecuta secuencias de acciones sobre la GUI; encaja porque la model card declara capacitacion especifica como agente visual.
- Procesamiento de documentos escaneados: digitalizacion de contratos, facturas y archivos historicos usando OCR en 32 idiomas y parseo de estructura, aprovechando la tolerancia a baja luz, desenfoque y ruido tipografico.
- Analisis de video de vigilancia o grabaciones largas: consultas sobre eventos concretos con indexacion temporal al segundo sobre ventanas de 256.000 tokens ampliables a 1.000.000, para videos de varias horas.
- Generacion de maquetas frontend: conversion de una captura de pantalla o de un diagrama en codigo HTML, CSS y JavaScript o en diagrama Draw.io para prototipado rapido.
- Razonamiento STEM asistido: resolucion de problemas de fisica, matematicas o quimica con explicacion causal apoyada en figuras, graficos o diagramas.
- Robotica y computacion espacial: estimacion de posiciones de objetos, puntos de vista y oclusiones para tareas de grounding 2D/3D y planificacion de manipulacion.
- Asistente de catalogo y comercio: identificacion de productos en imagenes y busqueda cruzada con texto, gracias al reconocimiento visual ampliado de la linea Qwen3-VL.
- Investigacion sobre mecanismos de atencion multimodal: liberacion de pesos completos (471,3 GB) y arquitectura documentada para estudiar MRoPE interleaved y DeepStack.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza tablas comparativas en formato imagen (rendimiento multimodal y de texto puro), pero las cifras no forman parte del texto de la ficha consultada, por lo que no se trasladan valores numericos.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 471 GB de pesos mas overhead de KV cache, lo que exige un nodo multi-GPU (por ejemplo, 6 a 8 aceleradores de 80 GB).
- En FP8: aproximadamente 235 GB; en cuantizaciones de 4 bits teoricas, del orden de 118-130 GB, aunque esta ficha del Hub no ofrece checkpoints cuantizados oficiales.
- GPUs recomendadas: H100 SXM de 80 GB, B200 o A100 de 80 GB en configuracion multi-nodo; el tamano no permite despliegue en una sola GPU de consumo.
- GPU de consumo: no cabe en RTX 4090, RTX 5090 ni similares por capacidad de memoria; tampoco en un servidor de 4x RTX 4090 de 24 GB sin cuantizacion agresiva y offloading.
- Opciones de despliegue: transformers (clase `Qwen3VLMoeForConditionalGeneration`), recomendado desde codigo fuente o transformers 4.57.0 o superior; FlashAttention 2 para reducir memoria en escenarios de multiples imagenes y video. vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-235B-A22B-Instruct (esta ficha) | 235.670.022.896 totales, 22.000 millones activos | 256.000 ampliable a 1.000.000 | Apache 2.0 | Espejo en el Hub, repo de 471,3 GB |
| Qwen3-VL-235B-A22B-Thinking | mismos parametros base | 256.000 ampliable a 1.000.000 | Apache 2.0 | Edition con razonamiento reforzado citada en la model card |
| Qwen2.5-VL | no disponible en la informacion | no disponible | Apache 2.0 (segun la serie) | Publicado por Qwen Team |
| Qwen2-VL | no disponible en la informacion | no disponible | Apache 2.0 (segun la serie) | Publicado por Qwen Team |

No se dispone en la informacion consultada de cifras de rendimiento ni de otros modelos comparables de la misma categoria y tamano; las comparativas detalladas que menciona la model card estan solo en imagenes.

## Limitaciones y advertencias
- No es un modelo de 22B: los 235.670 millones de parametros totales se cargan en memoria; el ahorro de computo de la arquitectura MoE no reduce los requisitos de almacenamiento.
- La ficha consultada pertenece al usuario panhiuchuen, un espejo del repositorio oficial Qwen/Qwen3-VL-235B-A22B-Instruct, no a la organizacion Qwen; conviene verificar integridad y procedencia antes de desplegar en produccion.
- No se declaran idiomas soportados en los metadatos del Hub; el soporte multilingue solo se evidencia en OCR (32 idiomas) y no hay datos sobre calidad por idioma en generacion de texto.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la ficha para cuantificarlo en tareas de vision o razonamiento espacial.
- El parseo de documentos largos y la indexacion de videos dependen de ventanas de 256.000 tokens; superar ese limite requiere activar la extension a 1.000.000, cuyo coste computacional y precision no se documentan.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; aun asi se desconoce si el espejo publica todos los archivos del repositorio oficial.
- No se ofrecen pesos cuantizados, plantillas de chat validadas fuera de transformers ni configuraciones de despliegue servible (vLLM/TGI) en el repositorio consultado.
- La model card recomienda instalar transformers desde codigo fuente, lo que implica una dependencia no establecida para entornos de produccion congelados.

## Enlaces
- Hugging Face: https://huggingface.co/panhiuchuen/Qwen3-VL-235B-A22B-Instruct
- Repositorio oficial de referencia citado en el codigo: https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Instruct
- Chat de Qwen: https://chat.qwenlm.ai/
- Informe tecnico de Qwen3: https://arxiv.org/abs/2505.09388
- Informe tecnico de Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Informe tecnico de Qwen2-VL: https://arxiv.org/abs/2409.12191
- Arquitectura Qwen3-VL (imagen): https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Imagen de ejemplo para inferencia: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-VL/assets/demo.jpeg
