# Xylolabs/mobius-1-MLX-4bit

## Resumen

mobius-1-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo multimodal vllm-sr/mobius-1, publicada por Xylolabs. No es un modelo generativo de texto al uso: está especializado en responder preguntas de opción múltiple, de sí/no y de puntuación (score) sobre texto, imágenes, PDF y vídeo, tarea que se refleja en su etiqueta de pipeline `zero-shot-classification`. El repositorio ocupa 25,7 GB e incluye un runner propio (`mobius_mlx`), necesario porque ni mlx-lm ni mlx-vlm reconocen la arquitectura del modelo.

La relevancia de esta compilación radica en el compromiso entre tamaño y fidelidad numérica: frente a los pesos BF16 de referencia, mantiene un 99,59 % de acuerdo en las respuestas y un KL medio de 0,00078 sobre 5.602 preguntas de 1.897 peticiones, con un 94,84 % de acierto en las 1.104 preguntas con respuesta conocida. La visión se conserva en BF16 y la readout más seis extensiones permanecen en FP32 original, por lo que la cuantización se aplica de forma selectiva.

Los datos de arquitectura interna, número de parámetros, ventana de contexto e idiomas no están disponibles en la información proporcionada; el recuento de parámetros de la ficha de Hugging Face aparece marcado como no verificado y no debe inferirse a partir de él ningún tamaño de pesos o de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas del repo: `muse_glimmer`, `mobius`, multimodal, `custom_code`) |
| Parametros totales | no disponible (recuento en Hugging Face sin verificar) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) en el grueso de los pesos; vision en BF16; readout y seis extensiones en FP32 original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del transformer ni el proceso de entrenamiento de vllm-sr/mobius-1: no se indican número de tokens, composición del dataset, ni si hubo RLHF, DPO o entrenamiento por refuerzo. Las etiquetas del repositorio apuntan a una arquitectura multimodal con etiqueta de modelo `muse_glimmer` y código personalizado (`custom_code`), gestionada por un runner propio llamado `mobius_mlx`.

El proceso de cuantización sí está descrito con precisión. Se parte del checkpoint `vllm-sr/mobius-1` (revisión `2085611f76`) y se generan pesos redondeados a 4 bits idénticos a los de la build Xylolabs/mobius-1-INT4, pero en formato MLX. La visión se mantiene en BF16 y la readout junto con seis extensiones conservan sus pesos FP32 originales, con el objetivo de preservar la calibración de las puntuaciones en tareas de clasificación y elección. Las etiquetas `gptq` y `quantized` sugieren cuantización consciente del formato GPTQ como origen del esquema de redondeo.

## Capacidades

- Respuesta a preguntas de elección múltiple (choice), de sí/no (yes/no) y de puntuación (score) sobre contenido multimodal.
- Entrada de texto, imágenes, documentos PDF y vídeo.
- Clasificación zero-shot, según la etiqueta de pipeline del repositorio.
- Esquema de petición declarativo (`request.json`) procesado por el runner `mobius_mlx`.
- Soporte de PDF mediante `pypdfium2==5.16.0` y de vídeo mediante `opencv-python-headless`.
- No consta soporte de tool calling, function calling, modo de razonamiento explícito, audio ni agentes multi-paso.

## Casos de uso

- Verificación de copias de seguridad y estado de infraestructura: el ejemplo de la model card muestra una pregunta tipo "¿qué le pasó a un backup?" respondida de forma yes/no o de elección, integrándose en pipelines de monitorización donde se necesita una decisión puntuada en lugar de texto libre.
- Triaje documental con PDF: revisión de contratos, partes de incidencia o informes en PDF combinando la extracción de texto con preguntas binarias y de opción múltiple para enrutar expedientes.
- Control de calidad visual en línea de producción: preguntas sí/no sobre imágenes de cámara para aceptar o rechazar piezas, aprovechando la rama de visión conservada en BF16.
- Moderación y revisión de contenido en vídeo: análisis de clips con `opencv-python-headless` para clasificar escenas y emitir puntuaciones de confianza antes de una revisión humana.
- Evaluación de respuestas de un asistente: el modo `score` permite puntuar de forma reproducible la adecuación de respuestas frente a una referencia, útil en la construcción de conjuntos de evaluación.
- Enrutado de peticiones hacia agentes especializados: clasificación zero-shot de la intención del usuario entre un conjunto de etiquetas, antes de derivar la conversación a otro modelo o flujo.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad frente a la build BF16 sobre 5.602 preguntas procedentes de 1.897 peticiones. El acuerdo es el porcentaje de preguntas con la misma respuesta que BF16; KL compara las distribuciones de probabilidad de respuesta; los aciertos se calculan sobre las 1.104 preguntas con respuesta conocida.

| Build | Pesos | Acuerdo con BF16 | KL medio | Respuestas correctas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 25,7 GB | 99,59 % | 0,00078 | 94,84 % |
| Xylolabs INT4 (Transformers) | 24,1 GB | 99,61 % | 0,00083 | 94,66 % |

Latencia medida en la model card: sobre una NVIDIA H200 con MLX CUDA 0.33.0, una petición de 4.080 tokens tarda 1,79 s en la mediana de cinco ejecuciones en caliente, con un pico de uso de memoria de 24,5 GB por parte de MLX. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks académicos en la información disponible.

## Requisitos de hardware

- Pico de memoria de MLX de 24,5 GB para una petición de 4.080 tokens; el repositorio pesa 25,7 GB, por lo que conviene prever margen sobre ese tamaño en memoria unificada o VRAM.
- Entorno de referencia validado: NVIDIA H200 con MLX CUDA 0.33.0.
- Requisitos de software: Python 3.13 o superior, `mlx>=0.33`, `safetensors>=0.8`, `tokenizers<1`, `numpy`, `Pillow`, `Jinja2>=3.1`, `huggingface_hub`; `pypdfium2==5.16.0` para PDF y `opencv-python-headless` para vídeo.
- Compatibilidad con GPU de consumo: no está documentada. Dado el pico de 24,5 GB en una petición de 4.080 tokens, las tarjetas de 16 GB o menos no son candidatas claras; en tarjetas de 24 GB el encaje depende de la longitud de la petición y no puede confirmarse con los datos disponibles.
- Opciones de despliegue: el runner propio `mobius_mlx` (`python -m mobius_mlx --model . request.json`); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI para esta build MLX.
- Throughput no disponible; solo se publica la latencia de la petición de 4.080 tokens indicada arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Formato y runtime |
|---|---|---|---|---|---|
| mobius-1-MLX-4bit | no disponible | no disponible | 99,59 % de acuerdo con BF16; 94,84 % de aciertos | Apache-2.0 | MLX safetensors, runner `mobius_mlx` |
| Xylolabs/mobius-1-INT4 | no disponible | no disponible | 99,61 % de acuerdo con BF16; 94,66 % de aciertos | Apache-2.0 | Transformers, 24,1 GB |
| vllm-sr/mobius-1 (BF16) | no disponible | no disponible | Referencia de fidelidad | Apache-2.0 | Pesos BF16 originales |

No se dispone de datos de otros modelos de la misma categoría (clasificación zero-shot multimodal) en la información proporcionada.

## Limitaciones y advertencias

- No hay información sobre idiomas soportados: no puede asumirse un buen rendimiento multilingüe ni siquiera en castellano.
- Se desconoce la longitud máxima de contexto; las peticiones largas pueden fallar o degradar la precisión sin que exista una cifra publicada.
- Los datos de arquitectura y parámetros no están disponibles, lo que dificulta dimensionar despliegues y planificar el escalado.
- No es un modelo generativo: solo responde preguntas de elección, sí/no y puntuación. No cabe esperar respuestas abiertas, código, matemáticas ni razonamiento libre.
- No hay benchmarks académicos publicados (MMLU, HumanEval, GSM8K, etc.); la única evidencia de calidad es la comparación de fidelidad frente a BF16 y el porcentaje de acierto sobre 1.104 preguntas.
- Riesgo de alucinación inherente a la clasificación: una respuesta de sí/no o de elección siempre se emite, por lo que conviene fijar umbrales sobre la puntuación y validar contra una referencia.
- La cuantización a 4 bits implica una pérdida mínima pero medible (0,41 puntos de acuerdo con BF16); para tareas sensibles al detalle conviene usar la build INT4 o los pesos originales.
- Requiere un runner propietario (`mobius_mlx`): no hay compatibilidad documentada con mlx-lm ni mlx-vlm, lo que complica la integración con pilas estándar.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `NOTICE` y la model card de vllm-sr/mobius-1 por si el modelo base añade condiciones o restricciones adicionales.
- La ficha de Hugging Face marca el recuento de parámetros como no verificado; no debe usarse para estimar memoria o coste de despliegue.
- El repositorio se creó el 28 de diciembre de 2026 y solo tiene 55 descargas: es una build muy reciente con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Build INT4 para Transformers: https://huggingface.co/Xylolabs/mobius-1-INT4
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/mobius-1-mlx-4bit/
- Repositorio de herramientas Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de test y builds: https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/BENCHMARKS.md
- Precisión por tamaño (CSV): https://huggingface.co/Xylolabs/mobius-1-MLX-4bit/blob/main/accuracy-by-size.csv
