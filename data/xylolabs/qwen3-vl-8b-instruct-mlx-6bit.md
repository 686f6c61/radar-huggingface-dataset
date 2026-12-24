# Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba), realizada por Xylolabs. Se distribuye como repositorio de pesos safetensors para la libreria ml-explore/mlx-lm de Apple y esta pensada para ejecutar un modelo vision-lenguaje de 8.000 millones de parametros en hardware Apple Silicon con una merma de precision moderada.

El modelo base resuelve tareas de comprension y generacion conjunta de imagen, video y texto, con capacidades destacadas de OCR multilingue (32 idiomas), percepcion espacial 2D/3D, comprension de video de larga duracion y uso como agente visual sobre interfaces graficas. La cuantizacion a 6 bits reduce el peso del repositorio a 7,1 GB, frente a los 8,70 GB de la variante de 8 bits de la misma familia, manteniendo una concordancia top-1 del 97,72 % en WikiText-2 y del 97,98 % en chat respecto a la referencia BF16.

La relevancia actual radica en que permite desplegar localmente un modelo multimodal de gama 8B en Macs con memoria unificada, sin depender de servicios en la nube, con licencia Apache 2.0 y con datos de evaluacion de cuantizacion publicados por el propio autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3-VL, densa); mejoras Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B en el modelo base (Qwen3-VL-8B-Instruct); recuento sin verificar segun la ficha de HF |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativos en el modelo base, ampliables a 1M |
| Tipos de cuantizacion | 6 bits (MLX); la familia Xylolabs publica tambien variantes de 8, 4 y 3 bits |
| Idiomas soportados | No disponibles de forma explicita en la ficha; el modelo base declara OCR en 32 idiomas y uso conversacional multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria mlx); tamano del repo 7,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer denso multimodal de la familia Qwen3-VL, con codificador visual ViT acoplado a un decodificador de lenguaje. Introduce tres cambios de arquitectura declarados por Qwen: Interleaved-MRoPE, que reparte la asignacion de frecuencias posicionales sobre tiempo, anchura y altura para el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de varios niveles para mejorar el alineamiento imagen-texto y el detalle fino; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas. El contexto nativo es de 256K tokens, ampliable a 1M.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Respecto a la cuantizacion, Xylolabs convierte y cuantiza los pesos desde el checkpoint `0c351dd01ed8` de Qwen/Qwen3-VL-8B-Instruct y publica metricas de divergencia KL y concordancia top-1 frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out), ademas de una comprobacion de respuestas (7/7 aciertos en la variante de 6 bits).

## Capacidades

- Generacion de texto y comprension de imagen y video en un unico pipeline `image-text-to-text`.
- OCR en 32 idiomas, con resistencia declarada a baja iluminacion, desenfoque, inclinacion y caracteres raros o antiguos.
- Percepcion espacial: posicion de objetos, puntos de vista y oclusiones, con grounding 2D y 3D.
- Comprension de video de horas de duracion con indexacion a nivel de segundo y recall completo.
- Agente visual: reconocimiento de elementos de GUI de escritorio y movil, comprension de su funcion e invocacion de herramientas.
- Codigo visual: generacion de Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Razonamiento multimodal en STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Comprension de texto comparable a la de LLM puros segun el autor del modelo base.
- Soporte conversacional multi-turno (etiqueta `conversational` en la ficha de HF).
- No se confirma en la informacion disponible si esta variante cuantizada conserva capacidades de tool calling o modo thinking del modelo base.

## Casos de uso

- Extraccion de datos de documentos escaneados en macOS: el modelo procesa facturas, formularios y libros completos combinando OCR en 32 idiomas con un contexto de 256K tokens, lo que permite tratar documentos de cientos de paginas sin troceado manual.
- Analisis de video en local: con indexacion temporal a nivel de segundo y contexto ampliable a 1M, se pueden resumir grabaciones de horas, localizar eventos concretos y responder preguntas sobre su contenido sin subir el video a un servicio externo.
- Automatizacion de interfaces graficas: como agente visual puede reconocer controles de escritorio y movil, comprender su funcion e invocar acciones, util para pruebas de regresion de UI y asistentes de accesibilidad.
- Generacion de interfaces a partir de capturas: la capacidad de codigo visual permite producir HTML/CSS/JS o diagramas Draw.io desde una imagen de referencia, integrable en herramientas de prototipado.
- Asistencia en tareas STEM: el razonamiento multimodal sobre diagramas, graficos y ecuaciones permite resolver ejercicios y justificar el analisis causal a partir de evidencia visual.
- Clasificacion y catalogacion de imagenes en local: el reconocimiento amplio de productos, monumentos, flora y fauna sirve para etiquetado automatico de bibliotecas fotograficas en Macs sin conexion.
- Inferencia privada en Apple Silicon: la cuantizacion a 6 bits en MLX permite ejecutar el modelo con `mlx_lm.generate` en equipos con memoria unificada, evitando el envio de imagenes y documentos sensibles a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible para esta variante. La model card del autor de la cuantizacion si publica metricas de fidelidad frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,09 GB | 0,002354 | 97,72 % | 0,002118 | 97,98 % | 0,001506 | 98,06 % | 7/7 |
| Xylolabs MLX 8-bit | 8,70 GB | 0,001815 | 98,00 % | 0,001494 | 98,39 % | 0,001720 | 98,16 % | no disponible |
| Xylolabs MLX 4-bit | 4,72 GB | 0,024397 | 93,12 % | 0,023631 | 93,02 % | 0,019273 | 93,75 % | no disponible |
| Xylolabs MLX 3-bit | 4,315 GB | 0,085923 | 88,31 % | 0,075547 | 88,67 % | 0,065867 | 88,39 % | 6/7 |

La variante de 6 bits se situa a 0,28 puntos porcentuales de top-1 en WikiText-2 respecto a la de 8 bits, con un 18,5 % menos de tamano de archivo, y supera en mas de 4 puntos porcentuales a la de 4 bits.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon (MLX); no es un formato ejecutable en GPU NVIDIA o AMD sin conversion previa.
- Tamano en disco de los pesos: 7,1 GB (repo) / 7,09 GB de archivo segun la tabla del autor.
- Memoria unificada estimada: el peso de los pesos mas el overhead de KV cache y activaciones; el autor no publica cifras exactas. Como referencia, la familia completa ocupa 4,315 GB (3 bits) a 8,70 GB (8 bits).
- Encaje en Macs consumer: previsiblemente viable en equipos con 16 GB o mas de memoria unificada con la variante de 6 bits, y con mayor margen en configuraciones de 32 GB o superiores; el autor no publica requisitos minimos verificados.
- Opciones de despliegue: ml-explore/mlx-lm mediante `mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit`; tambien es posible usar el modelo base Qwen3-VL-8B-Instruct con transformers si se necesita ejecutar en GPUs no Apple.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit | 8B (base) | 256K nativo (base), 1M ampliable | Safetensors MLX | Apache 2.0 | Hugging Face, 252 descargas |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8B (base) | 256K (base) | Safetensors MLX | Apache 2.0 | Hugging Face, repo publico |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8B (base) | 256K (base) | Safetensors MLX | Apache 2.0 | Hugging Face, repo publico |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B | 256K, ampliable a 1M | Safetensors, transformers | Apache 2.0 | Hugging Face, modelo oficial |

El compromiso entre variantes es claro: 6 bits pierde 0,28 puntos de top-1 en WikiText-2 frente a 8 bits a cambio de un 18,5 % menos de tamano, y gana 4,6 puntos frente a 4 bits con un 50 % mas de espacio. No se dispone de comparativas frente a modelos de otras familias (por ejemplo, Llama o Mistral con cuantizacion MLX) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: las metricas del autor muestran perdida de fidelidad frente a BF16 (KL 0,002354 en WikiText-2), que puede amplificarse en tareas de OCR fino, grounding espacial o razonamiento complejo.
- Los idiomas exactamente soportados en esta variante no estan documentados en la ficha; el modelo base declara OCR en 32 idiomas pero no se concreta la lista.
- El formato MLX esta atado al ecosistema Apple: su uso en Linux, Windows o GPUs NVIDIA requiere reconvertir o recurrir al modelo base original.
- El autor no publica requisitos minimos de memoria, latencia ni throughput verificados, por lo que los despliegues en produccion deben medirse en el hardware objetivo.
- El recuento de parametros de la ficha de HF esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en tareas de reconocimiento visual abierto (celebricidades, productos, especies) y en OCR con caracteres raros o documento degradado.
- Sesgos conocidos no documentados en la informacion disponible; conviene auditarlos en el dominio de aplicacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar las atribuciones al modelo base de Qwen y revisar el archivo LICENSE del repositorio.
- Los datos de descargas y likes de la ficha (252 descargas, 0 likes) indican una adopcion baja, lo que reduce la probabilidad de encontrar soluciones a incidencias en la comunidad.
- La existencia de varias cuantizaciones de terceros del mismo modelo puede generar deriva entre variantes; fijar el identificador del repositorio y la revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-6bit/
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat oficial de Qwen: https://chat.qwenlm.ai/
- Referencias arXiv citadas en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
