# Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit

## Resumen
Qwen3-VL-4B-Instruct-MLX-3bit es una cuantizacion en formato MLX a 3 bits del modelo multimodal Qwen3-VL-4B-Instruct, publicada por Xylolabs con fines de inference eficiente en Apple Silicon. El modelos base, desarrollado por Qwen (Alibaba), es un vision-language model de 4B de parametros que procesa imagen y texto de forma unificada, con capacidades destacadas de OCR (32 idiomas), comprension de video de larga duracion y razonamiento multimodal.

Este release concreto reduce el tamaño de los pesos a 2,06 GB, menos de 4,5 bits por peso segun la propia model card, lo que permite ejecutarlo en equipos con memoria unificada limitada (portatiles, Mac Mini). La cuantizacion presenta una degradacion medible frente al BF16: KL de 0,102 en WikiText-2 con top-1 del 87,72%, frente a KL de 0,002 en la version 8-bit. Es relevante para desarrolladores que necesitan desplegar inferencia multimodal en local, y como ejemplo de trade-off agresivo de cuantizacion (3-bit MLX) en modelos vision-language.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) con Interleaved-MRoPE y DeepStack |
| Parametros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (modelo dense, no MoE) |
| Longitud de contexto | 256K nativo, expandible a 1M (según model card de Qwen3-VL) |
| Tipos de cuantizacion | 3-bit (esta ficha); el autor publica tambien 4-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | no disponibles (OCR soporta 32 idiomas según la card base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento
Qwen3-VL-4B-Instruct es un modelo transformer multimodal de tipo vision-language con dos componentes principales: un encoder visual ViT y un modelo de lenguaje. Incorpora tres innovaciones de la familia Qwen3-VL: Interleaved-MRoPE (asignacion de frecuencias completas sobre tiempo, anchura y altura para razonamiento de video de largo horizonte), DeepStack (fusion de caracteristicas ViT multi-nivel para alinear imagen y texto con precision) y Text-Timestamp Alignment (localizacion precisa de eventos con marcas temporales para modelado video). No se dispone de detalles sobre numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada.

La version aquí descrita es una conversion MLX a 3 bits de los pesos oficiales de Qwen en BF16 (`ebb281ec70b0`). No se informa del procedimiento de cuantizacion (GPTQ, AWQ u otro), aunque la referencia en el repo del autor a `tensix-bfp-gptq` sugiere el uso de GPTQ en formato BFP. Los resultados de degradacion indican que se prioriza el tamaño (2,06 GB) sobre la fidelidad numerica.

## Capacidades
- Generacion de texto y razonamiento multimodal.
- Comprension de imagenes: reconocimiento de objetos, personajes, productos, paisajes, flora y fauna.
- Comprension de video de larga duracion (segun la model card base).
- OCR en 32 idiomas, robusto ante poca luz, desenfoque e inclinacion, y con mejor manejo de caracteres raros o antiguos.
- Comprension espacial 2D y 3D (posiciones, puntos de vista, oclusiones) y grounding para IA encarnada.
- Generacion de codigo visual: diagramas Draw.io, HTML/CSS/JS a partir de imagenes o video.
- Visual agent: operacion de GUIs de PC y movil, reconocimiento de elementos e invocacion de herramientas.
- Soporte de tool calling / function calling segun las capacidades de Qwen3-VL.
- Modo de razonamiento extendido solo en la variante Thinking; esta es la variante Instruct.
- Capacidades multilingues en texto: no disponibles como listado explicito; OCR si cubre 32 idiomas.

## Casos de uso
- Digitalizacion de documentos en local: el modelo procesa imagenes de documentos escaneados y extrae texto con OCR en 32 idiomas, ejecutable en un Mac sin GPU dedicada gracias a los 2,06 GB de pesos MLX 3-bit.
- Asistencia de accesibilidad en movil: con grounding 2D y reconocimiento de GUIs, describe y localiza elementos de la pantalla para usuarios con discapacidad visual en un dispositivo con memoria limitada.
- Generacion de prototipos de UI: a partir de un boceto o captura, produce codigo HTML/CSS/JS (capacidad Visual Coding) util en pipelines de prototipado rapido en local.
- Analisis de video de vigilancia o grabaciones largas: el contexto nativo de 256K y el Text-Timestamp Alignment permiten localizar eventos concretos con marcas de tiempo; siempre con la cautela de la degradacion de la cuantizacion 3-bit.
- Clasificacion y catalogacion de imagenes: reconocimiento de productos, flora/fauna o paisajes para inventarios o aplicaciones de campo que funcionen sin conexion en portatiles Apple.
- Automatizacion de tareas sobre GUIs: como visual agent puede interpretar menus y botones e invocar herramientas sobre escritorio, con modelos ligeros para entornos con recursos escasos.
- Chat multimodal de atencion al cliente con imagenes adjuntas: el cliente envia una foto del producto o error y el modelo responde con el contexto adicional de su ventana larga.

## Benchmarks y rendimiento
Los unicos datos publicados son las metricas de fidelidad de cuantizacion del propio autor frente a la referencia BF16 (no son benchmarks de tarea como MMLU o HumanEval):

| Version | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,06 GB | 0,102170 | 87,72% | 0,095687 | 88,61% | 0,080917 | 86,22% | 6/7 |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06% | 0,054782 | 89,84% | 0,057289 | 88,00% | no disponible |
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84% | 0,002506 | 97,84% | 0,002732 | 97,43% | no disponible |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22% | 0,001722 | 98,20% | 0,003709 | 97,69% | no disponible |

La model card base de Qwen3-VL publica graficas comparativas de rendimiento multimodal y de texto puro para los modelos 4B y 8B (Instruct), pero no aparecen cifras numericas en la informacion disponible. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada para esta cuantizacion concreta.

## Requisitos de hardware
- Inferencia via `mlx_lm` en Apple Silicon (requisito del formato MLX): los pesos ocupan 2,06 GB, por lo que cabe holgadamente en equipos con 8 GB de memoria unificada; con 16 GB o más queda margen para el KV cache y el encoder visual.
- No es ejecutable en GPUs NVIDIA ni mediante llama.cpp/vLLM/Ollama, ya que el formato es MLX y requiere el stack de Apple (`ml-explore/mlx-lm`).
- Equipos recomendados: cualquier Mac con chip Apple Silicon (M1, M2, M3, M4, Pro/Max/Ultra). No se dispone de datos de throughput ni latencia medidos.
- Para mayor fidelidad en el mismo hardware, la version 4-bit (2,32 GB) o 6-bit (3,44 GB) ofrecen un mejor compromiso de calidad cuando la memoria lo permite, segun la tabla de KL del autor.
- Opciones de despliegue: `mlx_lm.generate` y la guia Model Zoo del autor. No disponible soporte de servidores OpenAI-compatibles estandar, salvo lo que aporte el ecosistema MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamaño de pesos | Notas |
|---|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | 4B | 256K/1M | MLX 3-bit | Apache 2.0 | 2,06 GB | top-1 87,72% vs BF16; para uso con memoria muy limitada |
| Xylolabs MLX 8-bit | 4B | 256K/1M | MLX 8-bit | Apache 2.0 | 4,27 GB | top-1 98,22%; casi sin perdida |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | 256K/1M | safetensors BF16 | Apache 2.0 | no disponible en la informacion | Referencia oficial, necesita transformers build desde fuente |
| Otros VLM de 4B | no disponible | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparables en la informacion |

Las unicas alternativas documentadas en la informacion proporcionada son las propias versiones 4-bit, 6-bit y 8-bit de Xylolabs y el modelo base BF16. No hay datos comparativos con otros modelos de la misma categoria (p. ej. LLaVA, Phi-3-Vision o InternVL) en el material disponible.

## Limitaciones y advertencias
- La cuantizacion a 3 bits supone una perdida notable de fidelidad: top-1 del 87,72% en WikiText-2 frente al 98,22% de la version 8-bit, y una KL media de 0,102. No es recomendable para tareas que requieran precision alta (matematicas, OCR delicado, extraccion exacta de datos).
- El formato MLX es exclusivo de Apple Silicon; no es portable a GPUs NVIDIA/AMD ni a servidores Linux con aceleradores dedicados.
- Los recuentos de parametros no estan verificados y no deben usarse para inferir requisitos de VRAM (nota de la ficha de HF).
- El modelo es Instruct, no Thinking: no incorpora el modo de razonamiento potenciado de la variante Thinking de Qwen3-VL.
- Riesgo de alucinacion tipico de modelos visuales: descripciones de imagenes y citas de texto OCR pueden ser incorrectas, especialmente en imagenes ruidosas; conviene validar en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion a Qwen y Xylolabs y la nota de derivacion del modelo base.
- No se han publicado datos de evaluacion etnica, de sesgo ni de seguridad para esta cuantizacion; hereda los sesgos del modelo base.
- Idiomas de texto no listados explicitamente; la cobertura multilingue esta garantizada en OCR (32 idiomas) pero el soporte de texto LLM no se detalla en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del cuantizador (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper arxiv:2505.09388: https://arxiv.org/abs/2505.09388
- Paper arxiv:2502.13923: https://arxiv.org/abs/2502.13923
- Paper arxiv:2409.12191: https://arxiv.org/abs/2409.12191
- Paper arxiv:2308.12966: https://arxiv.org/abs/2308.12966
