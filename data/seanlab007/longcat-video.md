# seanlab007/LongCat-Video

## Resumen

LongCat-Video es un modelo fundacional de generación de vídeo de 13.600 millones de parámetros desarrollado por Meituan LongCat. Unifica en una única arquitectura tres tareas: texto-a-vídeo, imagen-a-vídeo y continuación de vídeo, de modo que un solo conjunto de pesos cubre todos los casos sin modelos especializados por tarea.

Su principal aportación técnica es el preentrenamiento nativo en continuación de vídeo, que le permite generar vídeos de varios minutos sin deriva de color ni degradación de calidad. Combina una estrategia de generación de grueso a fino en los ejes temporal y espacial con Block Sparse Attention para reducir el coste computacional a altas resoluciones, y se afina mediante RLHF con Group Relative Policy Optimization (GRPO) y múltiples recompensas.

Es relevante ahora porque la generación de vídeo largo y coherente seguía siendo un cuello de botella en los modelos abiertos: la mayoría produce clips de pocos segundos con degradación al encadenarlos. LongCat-Video se publica bajo licencia MIT y con pesos en safetensors compatibles con `diffusers`, lo que facilita su uso comercial y su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo con Block Sparse Attention y estrategia coarse-to-fine temporal y espacial (detalle del backbone no disponible) |
| Parametros totales | 13,6 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (soporta generación de vídeos de varios minutos vía continuación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

LongCat-Video es un modelo de generación de vídeo de 13,6 B de parámetros con una arquitectura unificada que cubre texto-a-vídeo, imagen-a-vídeo y continuación de vídeo con los mismos pesos. La generación se realiza con una estrategia de grueso a fino en los ejes temporal y espacial, de modo que primero se resuelve la estructura global y después el detalle, lo que ahorra cómputo frente a generar directamente a resolución y duración completas. La Block Sparse Attention reduce el coste cuadrático de la atención, especialmente a resoluciones altas, y el modelo se publica con FlashAttention-2 activado por defecto en la configuración (con opción de cambiar a FlashAttention-3 o xformers).

El entrenamiento incluye un preentrenamiento nativo en la tarea de continuación de vídeo, que es la base de su capacidad para producir vídeos de varios minutos sin deriva de color. La fase de alineación usa RLHF con Group Relative Policy Optimization (GRPO) y múltiples recompensas. El informe técnico está disponible como paper en arXiv (2510.22200); los detalles sobre número de tokens de entrenamiento y composición del dataset no están en la información proporcionada.

## Capacidades

- Texto-a-vídeo: generación de vídeo a partir de una descripción textual.
- Imagen-a-vídeo: animación de una imagen inicial.
- Continuación de vídeo: extensión de un vídeo existente manteniendo coherencia.
- Generación de vídeo largo: vídeos de varios minutos sin deriva de color ni pérdida de calidad apreciable.
- Generación interactiva: script de demostración específico para flujo interactivo.
- Resolución y tasa: 720p a 30 fps en tiempos del orden de minutos (según el autor).
- Multilingüe en la entrada textual: inglés y chino.
- No se documentan en la información disponible capacidades de audio, tool calling ni agentes.

## Casos de uso

- Publicidad y contenido de marca: generar clips de 720p y 30 fps a partir de un brief textual, con la ventaja de poder extender el plano mediante continuación de vídeo si el anuncio necesita más duración.
- Prototipado rápido de storyboards: convertir una imagen fija o un guion en un vídeo de referencia para validar una idea antes de rodar, usando imagen-a-vídeo con una sola GPU o con paralelismo de contexto en dos GPUs.
- Creación de fondos animados para web o aplicaciones: generar bucles y planos largos con la tarea de continuación, evitando las costuras visibles típicas de encadenar clips cortos.
- Restauración y extensión de material existente: utilizar la continuación de vídeo para alargar tomas archivadas o completar planos que terminan antes de tiempo.
- Generación interactiva en herramientas creativas: integrar el modo interactivo en una interfaz de edición (el repositorio incluye un demo en Streamlit) para que el usuario modifique el prompt o la condición inicial y vuelva a generar.
- Investigación en modelos del mundo: el propio autor presenta el modelo como primer paso hacia world models; sirve como base para experimentos de predicción de dinámica visual y planificación a partir de vídeo.
- Pipeline de datos sintéticos para entrenamiento: producir vídeos etiquetados por prompt en inglés y chino para aumentar datasets de modelos de vídeo o de visión.

## Benchmarks y rendimiento

El autor afirma que las evaluaciones internas y públicas muestran un rendimiento comparable a los principales modelos abiertos de generación de vídeo y a soluciones comerciales recientes, pero no se han publicado cifras concretas de benchmarks en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 83,3 GB, coherente con pesos en precisión de entrenamiento para 13,6 B de parámetros de un modelo de difusión de vídeo.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 13,6 B en fp16 requieren en torno a 27 GB solo para pesos, más los estados de activación de difusión, que para vídeo a 720p son considerablemente mayores.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) en precisión completa salvo cuantización, para la cual no se documentan opciones.
- GPU recomendadas: no disponibles explícitamente; el soporte de inferencia multi-GPU con `context_parallel_size`, el uso de FlashAttention-2/3 y la generación a 720p apuntan a GPUs de centro de datos (A100, H100 o similares).
- Despliegue: scripts propios con `torchrun` (mono-GPU y multi-GPU con paralelismo de contexto), entorno Python 3.10, PyTorch 2.6 con CUDA 12.4, FlashAttention 2.7.4 y demo en Streamlit. Los pesos están en safetensors con integración `diffusers`/`transformers`, aunque no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI (no aplican directamente a un modelo de difusión de vídeo).
- Latencia y throughput: el autor indica generación de vídeo 720p a 30 fps en cuestión de minutos; no se dan cifras exactas por GPU.

## Comparativa con modelos similares

No se han publicado datos de benchmarks ni especificaciones comparativas en la información disponible que permitan construir una tabla con cifras fiables frente a alternativas como Wan, HunyuanVideo o CogVideoX.

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LongCat-Video | 13,6 B | Vídeos de varios minutos en una sola pasada de continuación; 720p, 30 fps | MIT | Hugging Face (réplica `seanlab007/LongCat-Video`, original `meituan-longcat/LongCat-Video`), GitHub |
| Alternativas (Wan, HunyuanVideo, CogVideoX) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible; en modelos de generación de vídeo es esperable sesgo en personas, escenarios y estilos de los datos de entrenamiento, pero no hay datos concretos.
- Riesgo de alucinación visual: no hay evaluación publicada de fidelidad al prompt ni de coherencia física en la información proporcionada.
- Idiomas de prompt limitados a inglés y chino; no se garantiza el comportamiento con otros idiomas.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero conviene revisar el fichero LICENSE del repositorio original.
- El repositorio listado (`seanlab007/LongCat-Video`) es una réplica y no el repositorio oficial (`meituan-longcat/LongCat-Video`), lo que conviene elijar para descargas y actualizaciones.
- No se documentan versiones cuantizadas ni soporte más allá de `torchrun`, lo que limita el despliegue en hardware fuera de GPUs de centro de datos.
- El tamaño del repositorio (83,3 GB) exige almacenamiento considerable para descarga y despliegue.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/seanlab007/LongCat-Video
- Repositorio oficial en Hugging Face: https://huggingface.co/meituan-longcat/LongCat-Video
- Página del proyecto: https://meituan-longcat.github.io/LongCat-Video/
- Paper (Hugging Face): https://huggingface.co/papers/2510.22200
- Código en GitHub: https://github.com/meituan-longcat/LongCat-Video
- Licencia: https://huggingface.co/meituan-longcat/LongCat-Video/blob/main/LICENSE
- Cuenta de Twitter del proyecto: https://x.com/Meituan_LongCat
