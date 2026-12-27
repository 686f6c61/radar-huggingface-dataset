# Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por Qwen (Alibaba). Este modelo es de tipo vision-language (image-text-to-text) y esta optimizado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y mlx-lm. La cuantizacion a 6 bits reduce el repositorio a 7.1 GB, lo que facilita su despliegue en equipos con memoria unificada modesta sin sacrificar excesivamente la fidelidad respecto al modelo BF16 de referencia.

El modelo base, Qwen3-VL-8B-Instruct, es la generacion mas reciente de la familia Qwen3-VL, con mejoras en percepcion visual, razonamiento multimodal, comprension de video de larga duracion y capacidades de agente visual. Su contexto nativo es de 256K tokens, ampliable hasta 1M. La version cuantizada mantiene la licencia Apache 2.0 y se distribuye en safetensors compatible con MLX.

Es relevante ahora porque permite ejecutar un modelo vision-language de 8B parametros en Macs con Apple Silicon usando mlx-lm, con una degradacion medida frente a BF16 muy controlada (KL divergence de 0.002354 en WikiText-2 y 97.72% de top-1 agreement). El repo registra 305 descargas y fue actualizado el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8B (modelo base); cuantizado a 6 bits |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | 6-bit MLX (existen variantes 3-bit, 4-bit y 8-bit del mismo autor) |
| Idiomas soportados | no disponible en los metadatos; el modelo base soporta OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct emplea una arquitectura vision-language densa de 8B parametros. Incluye innovaciones como Interleaved-MRoPE (asignacion de frecuencias completas sobre tiempo, anchura y altura para mejorar el razonamiento en video de largo horizonte), DeepStack (fusion de caracteristicas ViT multinivel para alinear imagen y texto con mayor detalle) y Text-Timestamp Alignment (localizacion temporal precisa de eventos en video). La version aqui presentada es una conversion y cuantizacion a 6 bits del checkpoint original (revision 0c351dd01ed8) realizada por Xylolabs mediante su pipeline tensix-bfp-gptq, orientada a MLX.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Los tags del repositorio referencian articulos arXiv (2505.09388, 2502.13923, 2409.12191, 2308.12966) que probablemente documentan el entrenamiento, pero su contenido no esta incluido en la ficha disponible.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text).
- Razonamiento visual y espacial: juicio de posiciones de objetos, puntos de vista y oclusiones, con grounding 2D y 3D.
- Comprension de video de larga duracion con indexacion a nivel de segundo.
- OCR robusto en 32 idiomas, incluyendo caracteres raros, antiguos y jerga tecnica, con tolerancia a baja luz, desenfoque e inclinacion.
- Agente visual: reconocimiento de elementos en interfaces GUI de PC y movil, comprension de funciones e invocacion de herramientas.
- Generacion de codigo visual (Draw.io, HTML/CSS/JS) a partir de imagenes o video.
- Razonamiento multimodal en STEM y matematicas con analisis causal.
- Comprension de texto comparable a LLMs puros (fusion texto-vision sin perdida).
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingue a nivel de OCR (32 idiomas); el resto de idiomas no esta detallado en la informacion disponible.
- No se menciona soporte de tool calling/function calling explicito en la informacion proporcionada.

## Casos de uso

- Automatizacion de agentes visuales en escritorio: el modelo puede interpretar capturas de pantalla de GUI, reconocer elementos interactivos e invocar acciones, adecuado para RPA asistido por IA en macOS con MLX.
- Extraccion estructurada de documentos: gracias al OCR en 32 idiomas y al contexto de 256K tokens, puede procesar libros o informes largos manteniendo recall completo y estructura de documento.
- Analisis de video de larga duracion: con indexacion a nivel de segundo y contexto hasta 1M tokens, permite consultas sobre horas de video sin perder eventos temporales.
- Generacion de interfaces a partir de mockups: convierte imagenes o video de prototipos en codigo Draw.io, HTML, CSS o JS para acelerar el desarrollo frontend.
- Razonamiento STEM multimodal: resolucion de problemas de matematicas, fisica o quimica a partir de diagramas y figuras, con analisis causal.
- Clasificacion y grounding espacial en robotica o embodied AI: juicio de posiciones 3D y oclusiones util para planificacion de movimiento en entornos simulados o reales.
- Prototipado en local en Apple Silicon: desarrolladores en Mac pueden ejecutar el modelo via mlx-lm para pruebas de concepto sin enviar datos a la nube.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de la cuantizacion medida frente al modelo BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval, que no se han publicado en la informacion disponible):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (este modelo) | 7.09 GB | 0.002354 | 97.72% | 0.002118 | 97.98% | 0.001506 | 98.06% | 7/7 |
| Xylolabs MLX 8-bit | 8.70 GB | 0.001815 | 98.00% | 0.001494 | 98.39% | 0.001720 | 98.16% | - |
| Xylolabs MLX 4-bit | 4.72 GB | 0.024397 | 93.12% | 0.023631 | 93.02% | 0.019273 | 93.75% | - |
| Xylolabs MLX 3-bit | 4.315 GB | 0.085923 | 88.31% | 0.075547 | 88.67% | 0.065867 | 88.39% | 6/7 |

El modelo base Qwen3-VL-8B-Instruct publica graficas de rendimiento multimodal y de texto puro en su model card, pero los valores numericos concretos no se han incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 7.09 GB en disco; se recomienda al menos 8-10 GB de memoria unificada para inferencia a 6 bits con overhead de KV cache.
- Hardware objetivo: Apple Silicon (M-series) mediante MLX y mlx-lm; no esta pensado para GPU NVIDIA/AMD directamente.
- Cabe en Macs consumer con memoria unificada de 16 GB o superior; en equipos de 8 GB puede ser ajustado especialmente con contexto largo o entrada de imagenes/video.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit --prompt "Hello"`). No se menciona soporte nativo de vLLM, llama.cpp, Ollama o TGI para este formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit | 8B | 256K-1M | MLX 6-bit (7.09 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8B | 256K-1M | MLX 8-bit (8.70 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8B | 256K-1M | MLX 4-bit (4.72 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B | 256K-1M | BF16 | Apache 2.0 | Hugging Face |

El 6-bit ofrece un equilibrio frente al 4-bit (KL 0.002 frente a 0.024, top-1 97.7% frente a 93.1%) con un coste de ~2.4 GB adicionales respecto al 4-bit, y una perdida marginal frente al 8-bit (KL 0.0023 frente a 0.0018).

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible frente al BF16: KL de 0.002354 en WikiText-2 y top-1 agreement de 97.72%, suficiente para la mayoria de tareas pero no identico al modelo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque el modelo base hereda los sesgos tipicos de datos web a gran escala.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo multimodal, puede producir contenido plausible pero incorrecto.
- La etiqueta "Alcance del recuento de parametros sin verificar" indica que el tamano de 8B no debe usarse para inferir VRAM ni peso exacto de pesos en esta version cuantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las atribuciones y avisos de la licencia.
- Compatibilidad: el formato MLX es especifico de Apple Silicon; no se puede cargar directamente en PyTorch, vLLM o llama.cpp sin reconversion.
- El soporte de idiomas no esta listado explicitamente en los metadatos del repo; el OCR cubre 32 idiomas segun la model card del modelo base.
- No se documenta soporte de tool calling en la informacion proporcionada; verificar antes de usarlo en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- Paper 1: https://arxiv.org/abs/2505.09388
- Paper 2: https://arxiv.org/abs/2502.13923
- Paper 3: https://arxiv.org/abs/2409.12191
- Paper 4: https://arxiv.org/abs/2308.12966
- BENCHMARKS.md: ./BENCHMARKS.md (relativo al repositorio de Hugging Face)
