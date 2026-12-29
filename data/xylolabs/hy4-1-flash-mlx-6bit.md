# Xylolabs/Hy4.1-flash-MLX-6bit

## Resumen
Hy4.1-flash-MLX-6bit es una cuantización en 6 bits de Hy4.1-flash, el modelo multimodal y de razonamiento de Tencent Hunyuan, publicada por Xylolabs en formato MLX para su uso con el servidor oMLX. El modelo base es un MoE de 220.000 millones de parámetros totales —de los cuales 64.000 millones son parámetros Engram— con 12.000 millones de parámetros activos por token, y acepta de forma nativa texto e imagen con una ventana de contexto de hasta 1 millón de tokens.

La relevancia de esta ficha concreta reside en que permite ejecutar el modelo con una divergencia KL muy baja respecto al original en BF16 (0,0039 sobre respuestas propias y un 98,7 % de coincidencia top-1) a cambio de un tamaño de descarga de 184,7 GB. Esa cifra lo restringe a estaciones Mac o equipos NVIDIA con al menos 256 GB de memoria unificada o VRAM, por lo que no está pensado para GPU de consumo.

Su interés práctico ahora es que ofrece pesos listos para macOS en Apple Silicon, algo poco habitual en modelos de este tamaño, con el respaldo de variantes alternativas en GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de lenguaje de 42 capas (1 capa densa + 41 capas MoE) con Hyper-Connections de identidad (iHC) y codificador de visión adaptado de SigLIP2-So400m-Patch16-Res512 (detalles de la conexión no disponibles) |
| Parametros totales | 220B (incluye 64B de parámetros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 6-bit MLX (esta versión); el autor publica además MLX 3-bit y 4-bit, GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (`mlx`, `6-bit`, `quantized`); biblioteca `mlx` |

## Arquitectura y entrenamiento
El backbone de lenguaje consta de 42 capas: una capa de feed-forward densa y 41 capas de mezcla de expertos (MoE), con Hyper-Connections de identidad (iHC) para modelar el flujo de información entre capas. El modelo suma un codificador de visión adaptado de SigLIP2-So400m-Patch16-Res512, que habilita la entrada de imágenes junto con texto. Los 220.000 millones de parámetros totales incorporan 64.000 millones de parámetros Engram, y solo 12.000 millones se activan por token, lo que explica su apuesta por el coste computacional ajustado frente a modelos densos del mismo orden de magnitud.

La model card consultada menciona capacidades de razonamiento y de uso de ordenador, un modo de razonamiento que puede desactivarse mediante `reasoning_effort: "no_think"`, y decodificación especulativa con DFly2.1. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si el proceso incluyó RLHF, DPO u otra etapa de alineamiento posterior.

La cuantización de esta variante es de 6 bits en MLX. La tabla de precisión publicada por Xylolabs indica una divergencia KL de 0,0039 en respuestas propias, 0,0083 en WikiText-2, 0,0134 en held-out y 0,0037 en thinking, con un 98,7 % de coincidencia top-1 frente al modelo BF16.

## Capacidades
- Generación de texto y razonamiento en modo conversacional, con un modo de pensar que puede desactivarse.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con salida únicamente de texto.
- Capacidades de conocimiento cotidiano y trabajo de conocimiento, desarrollo frontend y uso de ordenador, según las mejoras destacadas por el autor.
- Contexto largo de hasta 1M tokens, adecuado para documentos completos, repositorios o transcripciones extensas.
- Multilingüismo limitado al inglés y el chino.
- Servidor compatible con OpenAI API (`/v1`) a través de oMLX.
- Decodificación especulativa mediante DFly2.1 en el modelo base.
- Soporte de tool calling y de agentes: no confirmado en la información disponible.

## Casos de uso
- Automatización de trabajo de conocimiento sobre documentos corporativos: el contexto de hasta 1M tokens permite cargar informes, contratos o manuales enteros y hacer preguntas cruzadas sin trocear manualmente, con un coste de 12B parámetros activos por token.
- Desarrollo frontend asistido: el autor destaca mejoras específicas en este dominio, así que encaja en generación y revisión de componentes y estilos con el historial de ficheros del proyecto dentro de la ventana de contexto.
- Uso de ordenador y automatización de interfaz: las mejoras de computer use publicadas por Tencent indican que el modelo puede razonar sobre capturas de pantalla y decidir acciones sobre una aplicación, lo que sirve para automatizar tareas repetitivas de escritorio.
- Análisis de imágenes con preguntas en lenguaje natural: al aceptar imagen y texto de forma nativa, es adecuado para extraer información estructurada de capturas, diagramas o paneles.
- Despliegue local en macOS profesional: con oMLX y 256 GB de memoria unificada, se puede servir la API compatible con OpenAI en un Mac Studio, útil para prototipado con datos que no deben salir de la máquina.
- Razonamiento con modo thinking desactivable: para tareas de clasificación o resumen con latencia ajustada se puede enviar `reasoning_effort: "no_think"` y evitar el coste de las etiquetas think.
- Evaluación de cuantizaciones en investigación: la publicación incluye métricas de KL y top-1 frente a BF16, lo que permite al investigador medir el impacto de la cuantización sobre su propio conjunto antes de adoptar la variante de 6 bits.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (MLMU, HumanEval, GSM8K u otros). Lo único que aparece son métricas de fidelidad de la cuantización frente al modelo BF16, cedidas por el autor:

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, held-out | KL, thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 113,2 GB | 0,0637 | 0,1027 | 0,0928 | 0,0612 | 94,8 % |
| MLX 4-bit | 131,8 GB | 0,0182 | 0,0344 | 0,0395 | 0,0177 | 97,2 % |
| MLX 6-bit | 184,7 GB | 0,0039 | 0,0083 | 0,0134 | 0,0037 | 98,7 % |

| Variante | Tamano | Parámetros activos | Contexto |
|---|---:|---:|---:|
| Hy4.1-flash-MLX-6bit | 184,7 GB | 12B | 1M tokens |
| Hy4.1-flash-MLX-4bit | 131,8 GB | 12B | 1M tokens |
| Hy4.1-flash-MLX-3bit | 113,2 GB | 12B | 1M tokens |

## Requisitos de hardware
- Memoria: 184,7 GB solo para los pesos, más el contexto y los búferes de imagen. El autor indica que hace falta al menos un Mac de 256 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada grande (Mac Studio o MacBook Pro con 256 GB o más). Para NVIDIA, la model card da instrucciones de compatibilidad con MLX CUDA 0,32.5 y 0.33.0, sin listar modelos concretos; por capacidad de VRAM, encajarían tarjetas de centro de datos como A100, H100 o H200 en configuraciones multi-GPU.
- GPU de consumo: no cabe en placas consumer tipo RTX 4090 (24 GB) ni en las de 32-48 GB, dado el tamaño de pesos.
- Despliegue: oMLX 0.8.9 o superior con `omlx serve --model-dir`; la API expone `http://localhost:8000/v1` con el nombre `Hy4.1-flash-MLX-6bit`. Para el modelo base, el autor documenta vLLM y SGLang, con decodificación especulativa DFly2.1. Esta cuantización MLX concreta no está documentada para llama.cpp, Ollama ni TGI.
- Ajustes de concurrencia: en GPU NVIDIA, añadir `--max-concurrent-requests 1`, ya que MLX CUDA 0.32.5 y 0.33.0 mezcla peticiones concurrentes; en CUDA 0.32.5, reducir los fragmentos de prompt de 4.096 a 2.048 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos de rendimiento de terceros en la información disponible para comparar con alternativas de la misma categoría. La única comparación posible se limita a las variantes del mismo modelo base:

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Hy4.1-flash-MLX-6bit | 220B (64B Engram) | 12B | 1M tokens | Tencent Hy License 1.0 | MLX safetensors |
| Xylolabs Hy4.1-flash-MLX-4bit | 220B (64B Engram) | 12B | 1M tokens | Tencent Hy License 1.0 | MLX safetensors |
| Xylolabs Hy4.1-flash-MLX-3bit | 220B (64B Engram) | 12B | 1M tokens | Tencent Hy License 1.0 | MLX safetensors |
| tencent/Hy4.1-flash | 220B (64B Engram) | 12B | 1M tokens | Tencent Hy License 1.0 | safetensors (BF16) |

Otros modelos comparables de la misma categoría (MoE multimodal con contexto millonario) no disponibles en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a modelos de razonamiento y conversación; la cuantización a 6 bits introduce una divergencia KL de 0,0039 frente a BF16, pequeña pero no nula (98,7 % de coincidencia top-1).
- Idiomas: solo inglés y chino; sin cobertura declarada de castellano, por lo que el rendimiento en español no está garantizado.
- Licencia: Tencent Hy License Version 1.0, una licencia propia con condiciones distintas de las de código abierto permisivo. Hay que revisar el fichero LICENSE y NOTICE antes de cualquier uso comercial o de redistribución.
- Hardware: requiere 256 GB de memoria; no es viable en GPU de consumo ni en portátiles de 64-128 GB.
- Concurrencia: con MLX CUDA 0.32.5 y 0.33.0 las peticiones concurrentes se mezclan; hay que limitar a una petición concurrente en NVIDIA.
- Compatibilidad: la cuantización está pensada para oMLX; el uso con otros runners MLX o convertidores no está verificado en la información disponible.
- Parámetros Engram: la model card no describe cómo se comportan los 64B parámetros Engram en inferencia; no se puede estimar su impacto en memoria por separado.
- Recuento de parámetros sin verificar, según la ficha de Hugging Face.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy4.1-flash-mlx-6bit/
- oMLX: https://github.com/jundot/omlx
- Variante GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Variante INT4: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Variante EXL3: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Variante Sushi STQ: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw
- Variante Basalt: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Variante Strata: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit
- Sitio oficial de Tencent Hy: https://hy.tencent.ai/research/hy4-flash
- GitHub de Tencent Hunyuan: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
