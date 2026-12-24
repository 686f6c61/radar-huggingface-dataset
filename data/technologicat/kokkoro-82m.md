# Technologicat/Kokkoro-82M

## Resumen

Kokkoro-82M es un paquete de modelos de síntesis de voz (text-to-speech) publicado por Technologicat bajo licencia Apache 2.0, construido sobre Kokoro-82M de hexgrad. Su aportación principal es un modelo de finetuning para finés sobre el que funcionan las 54 voces originales de Kokoro, de modo que cada voz conserva su nombre en todos los idiomas (por ejemplo, `af_heart` hablando finés sigue siendo Heart). El repositorio incluye además los modelos alemanes de kikiri-tts (`df_victoria` y `dm_martin`) y una copia sin cambios de Kokoro-82M con sus voces originales para inglés y el resto de idiomas de Kokoro.

El repositorio agrupa 82 millones de parámetros por checkpoint, pesos en safetensors y un tamaño total de 3,2 GB repartido entre modelos, voces y checkpoints de entrenamiento. La salida de audio es a 24 kHz y el proyecto Kokkoro añade normalización textual previa a la síntesis en inglés, alemán, finés y japonés (horas, rangos, teléfonos, unidades, fórmulas químicas y contadores en japonés), además de tokens con marcas de tiempo. Es relevante porque ofrece una vía Apache 2.0 para TTS multilingüe de bajo coste computacional con soporte de finés y alemán añadido al conjunto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los tags de la ficha indican styletts2 y kokoro) |
| Parametros totales | 82 millones (Kokkoro-82M y modelos derivados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fi, en, de, es, fr, hi, it, pt, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: los tags apuntan a la familia Kokoro y a StyleTTS2, y el identificador indica 82 millones de parámetros por checkpoint (312 MB por modelo en safetensors). El componente diferencial es un modelo de finés derivado de Kokoro-82M, identificado como `kokkoro-fi-v1_0` en `fi/`, junto con su checkpoint de época 8 (`-ep8`), que usan las voces `am_echo` y `am_michael` y que el autor describe como más limpio al oído. Los modelos alemanes provienen de kikiri-tts y los pesos de Kokoro-82M se replican sin modificar, convertidos tensor a tensor.

No se proporcionan datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas de entrenamiento. El repositorio incluye una carpeta `train/` con los checkpoints del modelo finés (2 × 0,7 GB) para continuar el ajuste fino. La inferencia produce audio a 24 kHz y el proyecto añade normalización de texto multilingüe y tokens con marcas de tiempo (`Result.tokens`), como hace Kokoro en inglés.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con 54 voces de Kokoro en finés y en el resto de idiomas del modelo base.
- Dos voces alemanas adicionales: `df_victoria` (femenina) y `dm_martin` (masculina), cada una con su propio modelo.
- Consistencia de identidad de voz entre idiomas: el nombre de cada voz (`af_heart`, `am_echo`, etc.) se mantiene al cambiar de lengua.
- Normalización textual previa a la síntesis en inglés, alemán, finés y japonés: horas, rangos, números de teléfono, unidades, fórmulas químicas y contadores en japonés; en finés también fechas y abreviaturas comunes, con la flexión de caso que requiere la frase.
- Tokens de palabra con marcas de tiempo (`Result.tokens`) disponibles en esos cuatro idiomas.
- Gestión de descarga bajo demanda de modelos y voces mediante la librería `kokkoro` o el comando `kokoro --download`.
- No se documentan capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso.

## Casos de uso

- Locución en finés para contenidos educativos o informativos: el finetuning específico permite leer texto finés con las 54 voces de Kokoro y, gracias a la normalización de fechas, abreviaturas y unidades con flexión de caso, evita errores habituales al verbalizar texto administrativo o técnico.
- Audiolibros y podcasts multilingües: el mismo nombre de voz puede narrar capítulos en finés, inglés y alemán, lo que facilita mantener una identidad sonora coherente entre ediciones de un mismo contenido.
- Asistentes de voz locales para aplicaciones de escritorio: con 82 millones de parámetros por modelo y pesos de 312 MB, la síntesis cabe en CPU y en GPUs modestas, lo que permite ejecutar el TTS sin depender de servicios en la nube.
- Verbalización de informes y datos en finés y alemán: la conversión previa de horas, rangos, teléfonos y unidades reduce la post-edición necesaria en sistemas de avisos, partes meteorológicos o resúmenes financieros.
- Integración en interfaces conversacionales con subtítulos: los tokens con marcas de tiempo permiten sincronizar el texto mostrado con el audio generado en inglés, alemán, finés y japonés.
- Prototipado de voces para productos en diez idiomas: la licencia Apache 2.0 y la disponibilidad en safetensors simplifican la evaluación y el despliegue comercial en inglés, español, francés, hindi, italiano, portugués, japonés, chino, alemán y finés.
- Ajuste fino adicional: los checkpoints en `train/` permiten a desarrolladores continuar el entrenamiento del modelo finés con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única valoración cualitativa es del autor, que describe las voces `am_echo` y `am_michael` con el checkpoint de época 8 como más limpias al oído.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo, dado que cada checkpoint en safetensors ocupa 312 MB y las voces pesan 28 MB en total.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño de los pesos, cualquier GPU consumer con más de 1 GB de memoria puede cargar el modelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o integrada moderna; también es viable en CPU.
- Opciones de despliegue: librería `kokkoro` (`pip install kokkoro`, `KPipeline`), con descarga selectiva de archivos por parte del cliente y comando `kokoro --download`. No se documentan servidores de inferencia como vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponible. La salida es a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Technologicat/Kokkoro-82M | 82 M por checkpoint | fi, en, de, es, fr, hi, it, pt, ja, zh | Apache 2.0 | Hugging Face, pesos safetensors, 629 descargas, 0 likes |
| hexgrad/Kokoro-82M (modelo base) | 82 M | inglés y otros idiomas de Kokoro; sin finés ni alemán añadidos | Apache 2.0 (según la ficha del paquete) | Hugging Face, modelo base referenciado |
| kikiri-tts (voces alemanas) | 82 M por modelo | de | no disponible en la información | replicado dentro del repositorio |

No se dispone de datos de benchmarks ni de otros modelos comparables con los que contrastar el rendimiento.

## Limitaciones y advertencias

- Las voces de Kokoro son sintéticas; el autor indica explícitamente que no son voces humanas grabadas.
- No hay benchmarks objetivos publicados: la calidad por idioma solo está avalada por ejemplos de audio y valoración auditiva del autor.
- La normalización textual detallada y los tokens con marcas de tiempo se limitan a inglés, alemán, finés y japonés; para el resto de idiomas no se documenta.
- El modelo específico de finés usa el nombre público `af_heart` y similares, lo que puede confundir si se mezclan modelos de distintos idiomas en un mismo pipeline sin control de carga.
- Hay dos modelos para finés (`kokkoro-fi-v1_0` y `-ep8`) y las voces `am_echo` y `am_michael` dependen del checkpoint de época 8; un uso incorrecto de la combinación puede degradar la calidad.
- La licencia Apache 2.0 permite uso comercial, pero la información disponible no detalla condiciones adicionales de los modelos alemanes de kikiri-tts ni de los datasets de entrenamiento.
- El repositorio completo pesa 3,2 GB por los checkpoints de entrenamiento; conviene excluir `train/` al descargar si no se va a reentrenar.
- No se documentan sesgos, errores de pronunciación por voz ni límites de longitud de entrada; el repositorio tiene pocas descargas y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Technologicat/Kokkoro-82M
- Proyecto Kokkoro (GitHub): https://github.com/Technologicat/kokkoro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Documentación de safetensors: https://huggingface.co/docs/safetensors
- Paper referenciado en los tags (arXiv:2306.07691): https://arxiv.org/abs/2306.07691
- Muestras de audio: https://huggingface.co/Technologicat/Kokkoro-82M/resolve/main/samples/af_heart.flac y https://huggingface.co/Technologicat/Kokkoro-82M/resolve/main/samples/am_echo.flac
