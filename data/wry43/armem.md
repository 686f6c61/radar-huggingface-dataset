# wry43/ARMem

## Resumen

ARMem es un modelo de generación de vídeo autorregresivo desarrollado por el usuario wry43, presentado como el repositorio oficial del trabajo "ARMem: Autoregressive Latent Memory for Streaming Video Generation". El modelo aborda el problema de la generación de vídeo de largo horizonte mediante un estado latente recurrente que se actualiza a medida que se genera el vídeo y se propaga hacia delante para condicionar los fragmentos (chunks) futuros, lo que permite mantener coherencia temporal más allá de las ventanas cortas típicas de los modelos de difusión de vídeo.

La propuesta técnica se apoya en dos adaptadores LoRA especializados que separan la escritura y la lectura de la memoria, junto con una supervisión de tarea de readout que entrena la memoria para preservar información decodificable en el contenido de vídeo correspondiente. El modelo se construye sobre la base Wan2.1-T2V-1.3B y se entrena con destilación desde un profesor Wan2.1-T2V-14B, lo que lo sitúa en la familia de modelos de difusión de vídeo con destilación por trayectoria (Self Forcing / Causal Forcing).

El repositorio ocupa 11,6 GB y contiene el checkpoint `armem_stage2.pt`, pero la model card no publica la licencia, los idiomas soportados, el pipeline declarado ni métricas de benchmarks, por lo que buena parte de la ficha queda marcada como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo autorregresivo por chunks con memoria latente recurrente, construido sobre Wan2.1-T2V-1.3B |
| Parametros totales | no disponible (base Wan2.1-T2V-1.3B; el checkpoint incluye además adaptadores LoRA de escritura/lectura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 240 frames latentes (~60 s a 16 fps y 832×480); soporta rollouts autorregresivos de 240 s según la figura del autor |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, presumiblemente fp16/bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se remite a LICENSE y NOTICE del repositorio, sin especificar la licencia en la model card) |
| Formato de pesos | `.pt` (PyTorch); checkpoint `armem_stage2.pt` con pesos EMA por defecto |

## Arquitectura y entrenamiento

ARMem parte de Wan2.1-T2V-1.3B como generador base y añade un estado latente recurrente compacto que se actualiza tras cada chunk generado y se reinyecta como condicionamiento para el siguiente. La separación entre escritura y lectura de memoria se implementa mediante dos adaptadores LoRA independientes, de modo que la actualización del estado y su uso para condicionar la generación son funciones diferenciadas. Además, se introduce una supervisión de readout emparejada que obliga a la memoria a retener información decodificable en el vídeo correspondiente, proporcionando una señal de aprendizaje orientada a la tarea sobre el estado recurrente.

El entrenamiento se estructura en dos etapas. La etapa 1 realiza entrenamiento de corto horizonte con readout de memoria emparejado, partiendo de una inicialización ODE de Self Forcing (o, alternativamente, checkpoints chunk-wise de Causal Forcing ODE/CD). La etapa 2 extiende al largo horizonte cargando el generador EMA y el crítico online de la etapa 1. El profesor es Wan2.1-T2V-14B y los datos de prompts provienen del conjunto filtrado y extendido de VidProM de Self Forcing. La receta de entrenamiento requiere 2 nodos × 8 GPUs (16 GPUs en total), con configuración compartida en `configs/default.yaml` y anulaciones por etapa en `configs/stage1.yaml` y `configs/stage2.yaml`.

## Capacidades

- Generación de vídeo texto-a-vídeo (T2V) de corto y largo horizonte.
- Generación de vídeo imagen-a-vídeo (I2V).
- Generación autorregresiva por chunks con memoria latente recurrente, lo que permite rollouts prolongados (hasta 240 s según la figura del autor).
- Salida a 832×480 y 16 fps para configuraciones de 21, 120 y 240 frames latentes (aproximadamente 5, 30 y 60 segundos).
- Registro de tiempos por vídeo en archivos `.timings.json` con desglose de codificación de texto, generación, decodificación VAE, guardado y uso de memoria de GPU.
- Inferencia distribuida multi-GPU por prompt (`--nproc-per-node 8`).
- Soporte de pesos EMA por defecto en inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode.

## Casos de uso

- Generación de vídeo publicitario de formato corto: el modelo puede producir clips de 5 a 30 segundos a 832×480 y 16 fps a partir de prompts de texto, adecuado para prototipado rápido de creatividades con coherencia temporal dentro del clip.
- Storyboards animados de larga duración: gracias a la memoria recurrente y a los rollouts de hasta 240 s, permite generar secuencias continuas donde los elementos visuales persisten entre chunks, útil en previsualización cinematográfica.
- Vídeo a partir de una imagen de referencia: la modalidad I2V permite animar ilustraciones, fotografías de producto o conceptos de personaje manteniendo la identidad visual de la imagen de entrada.
- Investigación en generación de vídeo autorregresiva: el repositorio incluye scripts de entrenamiento en dos etapas y configuración reproducible, lo que lo hace útil como banco de pruebas para estudiar memoria latente y destilación por trayectoria.
- Evaluación comparativa de modelos de vídeo: los prompts de MovieGenVideoBench extendido incluidos en `prompts/` permiten reproducir evaluaciones cualitativas sobre un conjunto estandarizado.
- Generación de material para datasets sintéticos de vídeo: la posibilidad de ejecutar en 8 GPUs por nodo y procesar listas completas de prompts (`--num-prompts 0`) facilita la producción por lotes de clips etiquetados.
- Docencia y demostraciones técnicas: la separación explícita entre escritura y lectura de memoria y la supervisión de readout ofrecen un caso de estudio concreto sobre cómo inyectar estado recurrente en modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente muestra una figura cualitativa con ejemplos de generación (rollout autorregresivo de 240 s y resultados T2V/I2V de 5 y 30 s) y no incluye tablas con métricas como FVD, CLIP score, VBench ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es Wan2.1-T2V-1.3B y el checkpoint ocupa 11,6 GB, por lo que se requiere al menos una GPU con memoria suficiente para cargar pesos, activaciones y decodificador VAE. Los archivos `.timings.json` generados en cada ejecución registran el uso real de memoria de GPU.
- GPU recomendadas: el script de inferencia soporta distribución por prompt en 8 GPUs (`--nproc-per-node 8`); el entrenamiento está pensado para 2 nodos × 8 GPUs (16 GPUs en total), lo que sugiere GPUs de centro de datos tipo A100/H100.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño del checkpoint (11,6 GB) y la necesidad de decodificación VAE y atención con flash-attn 2.8.3 hacen plausible su ejecución en GPUs de consumo de gama alta con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: el repositorio proporciona scripts propios (`scripts/infer.sh`, `scripts/train_stage1.sh`, `scripts/train_stage2.sh`) basados en PyTorch 2.8.0 con CUDA 12.8, flash-attn 2.8.3, ninja y psutil. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo de este tipo).
- Latencia y throughput: no disponibles como cifras publicadas; cada vídeo genera un `.timings.json` con los tiempos de codificación de texto, generación, decodificación VAE y guardado, lo que permite medirlos en el hardware del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARMem | Base 1.3B + LoRA de memoria | Hasta 240 s (240 frames latentes) | Difusión de vídeo autorregresiva con memoria latente recurrente | no disponible | Hugging Face (wry43/ARMem) |
| Wan2.1-T2V-1.3B | 1.3B | Corto horizonte (ventana fija) | Difusión de vídeo T2V | no disponible en esta ficha | Hugging Face (Wan-AI) |
| Self Forcing | Basado en Wan | Corto horizonte | Destilación por trayectoria autoregresiva | no disponible en esta ficha | Hugging Face (gdhe17/Self-Forcing) |
| Causal Forcing | Basado en Wan | Chunk-wise | Destilación causal ODE/CD | no disponible en esta ficha | Hugging Face (zhuhz22/Causal-Forcing) |

No se dispone de datos de rendimiento comparativo (FVD, VBench u otras métricas) en la información proporcionada, por lo que la comparación se limita a enfoque arquitectónico, duración soportada y disponibilidad.

## Limitaciones y advertencias

- La model card no especifica licencia, por lo que el uso comercial queda sujeto a lo que indiquen los archivos LICENSE y NOTICE del repositorio, no verificables desde la información disponible.
- No se documentan los idiomas soportados ni la composición lingüística de los prompts de entrenamiento; el comportamiento multilingüe es incierto.
- No se publican métricas cuantitativas de calidad (FVD, CLIP, VBench), por lo que no es posible evaluar el rendimiento objetivo frente a alternativas.
- El modelo es de generación de vídeo, no de texto: no soporta tool calling, agentes ni razonamiento multi-paso, y su uso en pipelines de texto es inadecuado.
- Riesgo de deriva temporal y acumulación de errores en rollouts largos: la memoria recurrente mitiga pero no elimina la degradación en generaciones de varios minutos.
- Posibles sesgos heredados del dataset de prompts (VidProM filtrado y extendido) y del profesor Wan2.1-T2V-14B, no analizados en la model card.
- El entrenamiento requiere 16 GPUs en dos nodos, lo que limita la reproducibilidad a entornos con infraestructura de centro de datos.
- La fecha de creación del repositorio (2026-10-12) y la de actualización (2026-12-05) son posteriores a la fecha habitual de referencia; conviene verificar la vigencia del checkpoint antes de usarlo en producción.
- El pipeline declarado en Hugging Face no está disponible, lo que puede afectar a la integración automática con la librería `transformers` o `diffusers`.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/wry43/ARMem
- Modelo base Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Profesor Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Self Forcing (código y checkpoints): https://github.com/guandeh17/Self-Forcing
- Checkpoints de Self Forcing: https://huggingface.co/gdhe17/Self-Forcing
- Prompts de MovieGen en Self Forcing: https://github.com/guandeh17/Self-Forcing/tree/main/prompts
- Causal Forcing (código): https://github.com/thu-ml/Causal-Forcing
- Checkpoints chunk-wise de Causal Forcing: https://huggingface.co/zhuhz22/Causal-Forcing/tree/main/chunkwise
- Self Gradient Forcing (código): https://github.com/zhuang2002/Self_Gradient_Forcing
- Paper en arXiv: el badge está presente en la model card, pero la URL no se incluye en la información disponible.
