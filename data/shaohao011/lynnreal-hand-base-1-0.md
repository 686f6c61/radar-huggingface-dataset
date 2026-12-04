# shaohao011/LynnReal-Hand-Base-1.0

## Resumen

LynnReal-Hand-Base-1.0 es un modelo generativo de vídeo controlado por movimiento de manos, desarrollado por el autor shaohao011 (equipo LynnReal-AI) y publicado en Hugging Face. Se trata de un fine-tune del modelo MiniMax-H3 (MiniMaxAI/MiniMax-H3) especializado en generar secuencias de vídeo a partir de una imagen inicial, un prompt de texto, un vídeo de movimiento de manos alineado y poses de cámara. El modelo se presenta como un "world model" interactivo orientado a la generación de vídeo con control fino de la interacción manual.

La arquitectura es un transformer de 33.122.992.896 parámetros (aproximadamente 33B) con muestreo bidireccional de secuencia completa, que hereda el codificador de imagen/texto Qwen y el VAE nativo de H3 del modelo base. La resolución de salida por defecto es de 1344 × 768 píxeles, y el pipeline declarado es image-to-video. El modelo está pensado para investigación en generación de vídeo controlable, no para inferencia ligera en hardware de consumo.

Es relevante ahora porque aborda una de las limitaciones clásicas de los modelos de vídeo generativo: el control preciso de la interacción mano-objeto en escenas dinámicas. Frente a modelos de image-to-video puramente guiados por texto, LynnReal-Hand añade condicionamiento conjunto de movimiento de mano y pose de cámara, lo que permite dirigir la generación con una fidelidad que los benchmarks del informe técnico cuantifican (181,67 FVD y 93,02 MANO Dice en HandBench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de muestreo bidireccional de secuencia completa (base MiniMax-H3), con condicionamiento conjunto de mano y cámara |
| Parametros totales | 33.122.992.896 (≈33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (soporta secuencias de 124, 158, 243 o 260 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license_name: minimax-h3-community) |
| Formato de pesos | safetensors (transformer, VAE y componentes de condicionamiento); salida en MP4 |
| Resolucion de salida | 1344 × 768 por defecto |
| Tamano del repo | 197,1 GB |
| Pipeline | image-to-video |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-11-29 |
| Descargas | 1007 |
| Likes | 3 |

## Arquitectura y entrenamiento

LynnReal-Hand-Base se construye sobre MiniMax-H3 y conserva su backbone transformer, su VAE nativo y el codificador Qwen de imagen y texto. La innovación principal es el condicionamiento conjunto de movimiento de manos (a partir de un vídeo de movimiento alineado) y de poses de cámara, que se inyectan junto con la imagen inicial y el prompt de texto. El modelo emplea muestreo bidireccional de secuencia completa, en lugar de generación autorregresiva, lo que permite atender a toda la secuencia durante la síntesis.

El paquete incluye el transformer especializado en muestreo, el VAE nativo de H3, el codificador Qwen de imagen/texto, tokenizer y vocabulario, processor, scheduler y configuración de inferencia. El transformer incorpora únicamente las tablas de modulación AdaLN requeridas por su calendario de muestreo por defecto (30 puntos de muestreo, shift 3), omitiendo las matrices de proyección por bloque aprendidas; esto reduce el tamaño de descarga y la memoria de parámetros residentes. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo image-to-video a partir de una imagen inicial y un prompt de texto.
- Control de la interacción manual mediante un vídeo de movimiento de manos alineado en campo de visión y orden de frames.
- Control de cámara mediante poses de cámara alineadas temporal y espacialmente con la secuencia.
- Generación de secuencias completas con muestreo bidireccional (no autorregresivo).
- Soporte de longitudes de secuencia de 124, 158, 243 o 260 frames, preservando el frame rate de entrada.
- Salida en MP4 a 1344 × 768 por defecto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, audio ni thinking mode.
- Capacidades multilingües: no disponibles (el condicionamiento textual depende del codificador Qwen de H3, pero no se especifican idiomas).

## Casos de uso

- Investigación en generación de vídeo controlable: el modelo sirve como banco de pruebas para estudiar cómo el condicionamiento conjunto de mano y cámara afecta a la coherencia temporal y a la fidelidad de la interacción.
- Prototipado de animación de manos en postproducción: a partir de una imagen fija y una captura de movimiento de mano, se puede generar una secuencia de vídeo con la interacción deseada para previsualizar planos.
- Simulación de interacción mano-objeto para robótica o visión por computador: generar datos sintéticos de manipulación con control explícito de la trayectoria de la mano y de la cámara.
- Creación de contenido para realidad virtual o aumentada: generar clips de 1344 × 768 con cámara controlada para insertar en entornos inmersivos.
- Evaluación comparativa de world models: usar HandBench (FVD y MANO Dice) como referencia para comparar variantes de modelos de vídeo controlable.
- Docencia y divulgación: ilustrar cómo funcionan los modelos de vídeo con condicionamiento multimodal (imagen, texto, movimiento y cámara) en entornos académicos.
- Generación de vídeo para publicidad o demostraciones de producto: controlar la cámara y el gesto de la mano para mostrar un objeto desde ángulos concretos.

## Benchmarks y rendimiento

Resultados reportados en el informe técnico sobre HandBench:

| Metrica | Valor |
|---|---|
| FVD (calidad visual) | 181,67 |
| MANO Dice (fidelidad de control de mano) | 93,02 |

No se han publicado en la información disponible resultados comparativos de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 197,1 GB y el modelo tiene 33B parámetros, por lo que la inferencia completa requiere múltiples GPUs o cuantización agresiva no documentada.
- GPU recomendadas: se exige una GPU CUDA Hopper con FlashAttention-3; el entorno de referencia usa una NVIDIA H200.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, etc.) con los pesos completos; no se documenta soporte de cuantización para reducir requisitos.
- Opciones de despliegue: runtime propio `lynnreal-hand` (comandos `prepare` e `infer`), con scripts de descarga de pesos; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Linux, Python 3.10, PyTorch 2.9.1 con CUDA 12.8, FlashAttention-3 y FFmpeg.
- Latencia y throughput: no disponibles; dependen de la longitud de secuencia y de la configuración de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frames | Control de mano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LynnReal-Hand-Base-1.0 | ≈33B | 124, 158, 243 o 260 frames | Sí (movimiento de mano + cámara) | MiniMax H3 Community | Hugging Face |
| MiniMax-H3 (base) | no disponible | no disponible | No específico | MiniMax H3 Community | Hugging Face |
| Otros modelos image-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría (world models con control de mano) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El calendario de muestreo empaquetado usa 30 puntos y shift 3; cambiarlo requiere una nueva exportación de tablas AdaLN.
- La imagen inicial, el vídeo de mano y las poses de cámara deben alinearse en campo de visión y tiempo; una alineación incorrecta reduce la fidelidad del control.
- Las interacciones generadas pueden presentar artefactos en las manos, deriva de objetos o inestabilidad temporal.
- Los resultados de benchmark no garantizan un comportamiento consistente en todas las escenas o movimientos.
- La licencia es la MiniMax H3 Community License Agreement, con restricciones que deben revisarse antes de uso comercial; los componentes de terceros conservan sus licencias.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo existe riesgo de contenido no deseado o poco realista.
- Requiere hardware de gama alta (GPU Hopper con FlashAttention-3), lo que limita su uso en entornos con recursos modestos.
- Solo se distribuyen pesos de inferencia y código; no se incluye información sobre el proceso de entrenamiento ni sobre el dataset.

## Enlaces

- Hugging Face: https://huggingface.co/shaohao011/LynnReal-Hand-Base-1.0
- arXiv: https://arxiv.org/pdf/2611.21479
- Hugging Face Paper: https://huggingface.co/papers/2611.21479
- YouTube (demo): https://youtu.be/OdywWF0srpU
- Código: https://github.com/LynnReal-AI/LynnReal
- Guía de inferencia: https://github.com/LynnReal-AI/LynnReal/blob/main/docs/inference.md
- Guía de instalación: https://github.com/LynnReal-AI/LynnReal/blob/main/docs/installation.md
- Preparación de datos: https://github.com/LynnReal-AI/LynnReal/blob/main/docs/data.md
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
