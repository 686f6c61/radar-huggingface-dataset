# ZMC2019/LongCat-Video-bf16

## Resumen

LongCat-Video es un modelo fundacional de generación de vídeo desarrollado por el equipo LongCat de Meituan. Con 13.600 millones de parámetros, unifica en una sola arquitectura tres tareas: texto a vídeo (text-to-video), imagen a vídeo (image-to-video) y continuación de vídeo (video-continuation). Está diseñado específicamente para la generación de vídeos largos de alta calidad, produciendo vídeos de varios minutos sin deriva de color ni degradación progresiva de la calidad.

La relevancia del modelo radica en su estrategia de inferencia eficiente: genera vídeo a 720p y 30 fps en cuestión de minutos mediante una generación de grueso a fino (coarse-to-fine) a lo largo de los ejes temporal y espacial, complementada con Block Sparse Attention para mejorar el rendimiento a altas resoluciones. Además, incorpora un entrenamiento de RLHF con múltiples recompensas basado en Group Relative Policy Optimization (GRPO).

La ficha que nos ocupa corresponde a `ZMC2019/LongCat-Video-bf16`, una copia no oficial en bfloat16 del modelo original `meituan-longcat/LongCat-Video`. El repositorio pesa 43,7 GB frente a los 83 GB del original, lo que facilita su descarga y despliegue sin alterar el comportamiento del pipeline oficial, ya que este carga todos los componentes en bf16 de todos modos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (no disponible el detalle exacto de la arquitectura interna) |
| Parametros totales | 13.600 millones (13.6B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (la copia de este repositorio); el original en float32 |
| Idiomas soportados | en, zh |
| Licencia | MIT (Copyright (c) 2025 Meituan) |
| Formato de pesos | safetensors, compatible con diffusers y transformers |

## Arquitectura y entrenamiento

LongCat-Video es un modelo de difusión para generación de vídeo con 13.6B parámetros que unifica las tareas de texto a vídeo, imagen a vídeo y continuación de vídeo en un único marco. Se entrena de forma nativa en la tarea de continuación de vídeo, lo que le permite generar vídeos de varios minutos sin deriva de color ni degradación de calidad. Emplea una estrategia de generación de grueso a fino a lo largo de los ejes temporal y espacial, junto con Block Sparse Attention para mejorar la eficiencia a altas resoluciones.

El entrenamiento incorpora RLHF con múltiples recompensas mediante Group Relative Policy Optimization (GRPO), lo que según el informe técnico le permite alcanzar un rendimiento comparable a los principales modelos de generación de vídeo de código abierto y a soluciones comerciales recientes. La copia bf16 de este repositorio convierte todos los tensores de pesos float32 a bfloat16 (redondeo al par más cercano), excepto los escalares de dimensión 0 y las proyecciones de salida FFN (`*.wo.*`) del codificador de texto UMT5, que transformers mantiene en float32. El resto de componentes (configuraciones, tokenizer, scheduler, LoRA, assets y licencia) permanece sin cambios.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen (image-to-video).
- Continuación de vídeo (video-continuation), incluyendo la generación de vídeos de varios minutos sin degradación.
- Generación de vídeo a 720p y 30 fps.
- Generación eficiente mediante estrategia coarse-to-fine y Block Sparse Attention.
- Soporte multilingüe limitado a inglés (en) y chino (zh).
- Compatibilidad con el pipeline oficial basado en diffusers y transformers.
- Soporte de FlashAttention-2 por defecto, con opción de FlashAttention-3 o xformers.
- Inferencia en una o varias GPU (context parallel).

## Casos de uso

- Generación de vídeo publicitario a partir de texto: el modelo puede producir clips a 720p y 30 fps en minutos, adecuado para prototipado rápido de creatividades en agencias y equipos de marketing.
- Animación de imágenes fijas: mediante image-to-video, un diseñador puede convertir ilustraciones o fotografías en secuencias animadas para presentaciones o redes sociales.
- Creación de vídeos largos para narrativa o documental: gracias al entrenamiento nativo en video-continuation, permite generar secuencias de varios minutos sin deriva de color, útil para storyboards animados o contenido de formato largo.
- Previsualización de escenas en producción audiovisual: los equipos pueden generar previsiones animadas de planos antes del rodaje, reduciendo costes de preproducción.
- Generación de contenido para formación y e-learning: creación de vídeos explicativos a partir de guiones de texto en inglés o chino, con calidad suficiente para material didáctico.
- Investigación en modelos del mundo (world models): el modelo se presenta como un primer paso hacia modelos del mundo, por lo que sirve como base para experimentación académica en generación de vídeo y dinámica temporal.
- Integración en pipelines de difusión con diffusers: al ser compatible con la librería diffusers y transformers, puede incorporarse en flujos automatizados de generación de contenido por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones internas y públicas comparables a modelos líderes de código abierto y soluciones comerciales, pero no proporciona cifras concretas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio bf16 pesa 43,7 GB, por lo que se requiere una GPU con al menos esa capacidad de memoria para cargar los pesos completos en bf16.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo se necesitan GPU de datacenter como A100 o H100. El pipeline oficial soporta inferencia multi-GPU con context parallel.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; con 43,7 GB en bf16 no cabe en GPU de consumo de 24 GB sin cuantización adicional, que no se documenta.
- Opciones de despliegue: pipeline oficial de LongCat-Video (repositorio GitHub), diffusers, transformers; soporte de FlashAttention-2, FlashAttention-3 o xformers.
- Latencia y throughput: la model card indica que genera vídeos a 720p y 30 fps "en minutos", sin cifras exactas de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos concretos de otros modelos de generación de vídeo comparables (parámetros, contexto, rendimiento o licencia) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Copia no oficial: este repositorio es una conversión bf16 no oficial del modelo original de Meituan; para producción se recomienda validar contra el repositorio oficial.
- Idiomas limitados: solo se declaran inglés y chino; no hay soporte documentado para castellano.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir contenido incoherente, artefactos o resultados no fieles al prompt.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo entrenado con datos a gran escala es probable que herede sesgos de los mismos.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de Meituan.
- Requisitos de hardware elevados: el tamaño del modelo (43,7 GB en bf16) limita su despliegue a GPU de alta capacidad.
- Dependencia de versiones concretas: el pipeline oficial requiere torch 2.6.0+cu124, flash-attn 2.7.4.post1 y Python 3.10 según la guía de instalación.
- Sin datos de benchmarks públicos en la información disponible, lo que dificulta una evaluación objetiva previa al despliegue.

## Enlaces

- Repositorio Hugging Face de esta copia: https://huggingface.co/ZMC2019/LongCat-Video-bf16
- Modelo original: https://huggingface.co/meituan-longcat/LongCat-Video
- Página del proyecto: https://meituan-longcat.github.io/LongCat-Video/
- Informe técnico (paper): https://huggingface.co/papers/2510.22200
- Repositorio de código: https://github.com/meituan-longcat/LongCat-Video
- Licencia: https://huggingface.co/meituan-longcat/LongCat-Video/blob/main/LICENSE
