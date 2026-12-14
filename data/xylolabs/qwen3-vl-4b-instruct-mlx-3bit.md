# Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-3bit es una versión cuantizada a 3 bits del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, convertida al formato MLX por Xylolabs para su ejecución eficiente en hardware Apple Silicon. El modelo original resuelve tareas de imagen-texto-a-texto: combina comprensión visual (imágenes y vídeo) con generación de texto, razonamiento, OCR multilingüe y uso de herramientas. Esta variante concreta prioriza el ahorro de memoria (2,06 GB de pesos) a costa de una pérdida de precisión medible frente a la referencia en BF16.

La relevancia de esta ficha radica en que permite desplegar un modelo visión-lenguaje de 4 mil millones de parámetros en equipos con memoria unificada limitada, como portátiles Mac, sin necesidad de GPU dedicada. No obstante, la cuantización a 3 bits introduce una degradación notable en la fidelidad de las respuestas (KL de 0,102 en WikiText-2 frente a 0,002 del 8-bit), por lo que su uso debe limitarse a escenarios donde la restricción de memoria sea el factor dominante.

El modelo base pertenece a la familia Qwen3-VL, disponible en arquitecturas densas y MoE, con ediciones Instruct y Thinking. Esta versión concreta es la Instruct densa de 4B, con contexto nativo de 256K tokens ampliable a 1M, según la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), densa; vision encoder ViT con DeepStack e Interleaved-MRoPE en el modelo base |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct; recuento sin verificar) |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M (modelo base) |
| Tipos de cuantizacion | 3-bit (esta version); el autor publica tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible (OCR del modelo base soporta 32 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 2,1 GB; pesos cuantizados 2,06 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer denso multimodal que combina un codificador visual ViT con un decodificador de lenguaje. Incorpora tres innovaciones arquitectonicas destacadas por el autor original: Interleaved-MRoPE, que asigna frecuencias completas sobre tiempo, anchura y altura para mejorar el razonamiento sobre vídeo de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar la alineacion imagen-texto; y alineacion texto-marca temporal (text-timestamp alignment), que sustituye a T-RoPE para localizar eventos con precision temporal en vídeo.

Esta version concreta no ha sido reentrenada: es una conversion y cuantizacion de los pesos originales (commit `ebb281ec70b0`) al formato MLX con 3 bits por peso. El autor no documenta el proceso de calibracion ni la composicion del dataset de cuantizacion. La model card incluye metricas de divergencia KL frente a la referencia BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar la perdida de fidelidad introducida por la cuantizacion. No se dispone de informacion sobre RLHF, DPO ni volumen de tokens de entrenamiento en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension lectora con calidad cercana a modelos de lenguaje puros, segun el autor del modelo base.
- Comprension de imagenes: reconocimiento de objetos, escenas, personajes, productos, lugares y especies.
- Comprension de video con indexacion a nivel de segundo y recuperacion completa en videos de varias horas.
- OCR en 32 idiomas, robusto ante baja iluminacion, desenfoque, inclinacion, caracteres raros o antiguos y jerga tecnica.
- Razonamiento espacial 2D y 3D, incluida estimacion de posiciones, puntos de vista y oclusiones, orientado a IA encarnada.
- Agente visual: reconoce elementos de interfaz de PC y movil, comprende su funcion e invoca herramientas para completar tareas.
- Generacion de codigo visual: produce diagramas Draw.io y codigo HTML/CSS/JS a partir de imagenes o videos.
- Razonamiento multimodal en STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Soporte de tool calling y function calling (heredado del modelo base).
- Modo Instruct (esta version); el modelo base dispone ademas de una edicion Thinking con etiquetas think, no incluida aqui.

## Casos de uso

- Asistente de accesibilidad en Mac: el modelo puede describir imagenes, leer documentos escaneados y responder preguntas sobre capturas de pantalla directamente en un portatil Apple Silicon, gracias a sus 2,06 GB de pesos que caben en memoria unificada de 8 GB o superior.
- Digitalizacion de documentos con OCR multilingue: extraccion de texto de facturas, formularios o libros en 32 idiomas, con tolerancia a baja iluminacion y desenfoque, adecuado para pipelines de ingestion documental en local.
- Automatizacion de interfaz grafica (GUI agents): reconocimiento de botones, campos y menus en capturas de pantalla para generar secuencias de acciones sobre aplicaciones de escritorio o moviles, aprovechando la capacidad de agente visual del modelo base.
- Generacion de prototipos web desde mockups: a partir de una imagen de diseno, el modelo produce HTML/CSS/JS o diagramas Draw.io, util para equipos de front-end que iteran rapidamente sobre bocetos.
- Analisis de video de vigilancia o deportivo: indexacion temporal de eventos en videos de varias horas con marcas de tiempo precisas, gracias al contexto de 256K tokens y a la alineacion texto-marca temporal.
- Tutoria STEM multimodal: resolucion de problemas de matematicas o fisica a partir de fotografias de enunciados o pizarras, con explicaciones paso a paso, en un entorno sin conexion y sin enviar datos a la nube.
- Clasificacion y moderacion de contenido visual en local: etiquetado de imagenes por categorias (productos, lugares, flora y fauna) en dispositivos con recursos limitados, donde la privacidad impide usar APIs externas.

## Benchmarks y rendimiento

La model card del autor proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o HumanEval. Se reproducen a continuacion:

| Version | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,06 GB | 0,102170 | 87,72% | 0,095687 | 88,61% | 0,080917 | 86,22% | 6/7 |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06% | 0,054782 | 89,84% | 0,057289 | 88,00% | no disponible |
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84% | 0,002506 | 97,84% | 0,002732 | 97,43% | no disponible |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22% | 0,001722 | 98,20% | 0,003709 | 97,69% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada. El modelo base remite a graficas de rendimiento multimodal y de texto puro en sus propias imagenes, sin cifras textuales en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,06 GB; con overhead de MLX y cache KV para contexto largo, se recomienda al menos 4-6 GB de memoria unificada para uso basico y 8-16 GB para contextos extendidos.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores), ya que MLX solo se ejecuta de forma nativa en macOS con chips Apple.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o mas; no esta pensado para GPU NVIDIA/AMD mediante CUDA o ROCm.
- Opciones de despliegue: `mlx_lm.generate` (segun la model card); el ecosistema MLX incluye `mlx-lm` y `mlx-vlm` para modelos vision-lenguaje; vLLM, llama.cpp, Ollama y TGI no soportan directamente pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-4B-Instruct-MLX-3bit | 4B | 256K (base) | 3-bit MLX, 2,06 GB | apache-2.0 | Hugging Face, 49 descargas |
| Xylolabs Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 256K (base) | 8-bit MLX, 4,27 GB | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | 256K (base) | BF16 | apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | 8B | 256K (base) | BF16 y cuantizaciones | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de competidores directos (por ejemplo, otros VLM de 4B). La eleccion entre la version 3-bit y la 8-bit depende del presupuesto de memoria: la 3-bit reduce el tamano a menos de la mitad pero multiplica por 45 la divergencia KL en WikiText-2 (0,102 frente a 0,002).

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: top-1 de 87,72% en WikiText-2 y 86,22% en held-out, frente a mas del 97% en las versiones 6-bit y 8-bit; la answer check es de solo 6/7.
- Riesgo elevado de alucinacion y de errores en tareas que requieren precision numerica o factual, derivado de la perdida de informacion de la cuantizacion.
- No se documentan sesgos conocidos del modelo base ni de esta version en la informacion disponible; el modelo original puede heredar sesgos de sus datos de preentrenamiento.
- Idiomas soportados no declarados en esta ficha; el OCR del modelo base cubre 32 idiomas, pero el rendimiento de esta cuantizacion en cada uno no esta medido.
- La licencia apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y de los pesos convertidos.
- Dependencia exclusiva de MLX y Apple Silicon: no es portable a CUDA, ROCm ni CPU x86 sin reconversion.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no debe inferirse VRAM a partir de el.
- El modelo es Instruct, no Thinking: no dispone del modo de razonamiento extendido de las ediciones Thinking del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (referencia arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (referencia arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (referencia arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (referencia arXiv:2308.12966): https://arxiv.org/abs/2308.12966
