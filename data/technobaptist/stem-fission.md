# TechnoBaptist/stem-fission

## Resumen

Stem Fission es un modelo de separación de fuentes musicales desarrollado por TechnoBaptist. Recibe una mezcla de audio completa y la descompone en cuatro pistas: voz, batería, bajo y otros instrumentos. En el momento de su publicación, el autor lo presenta como estado del arte en calidad de separación, con valoraciones de oyentes humanos que igualan en media la calidad de las pistas originales de referencia.

El repositorio incluye los pesos de tres variantes: `v1-Large` (modelo por defecto, 1034 M parámetros), `v1-Small` (444 M parámetros) y `dereverb-v1-Large` (909 M parámetros), este último orientado a eliminar reverberación sobre voces ya aisladas. El código de inferencia se distribuye de forma separada en el repositorio `facebookresearch/stem-fission`.

La relevancia principal es práctica: ofrece separación de cuatro pistas con un modelo de algo más de mil millones de parámetros, que cabe en GPUs de consumo en bf16 (7 GB de VRAM para la variante grande, 4 GB para la pequeña), lo que facilita el post-procesado musical, la creación de stems y el análisis de audio en entornos con recursos limitados. Arquitectura, contexto de audio y detalles de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1034 M (`v1-Large`), 444 M (`v1-Small`), 909 M (`dereverb-v1-Large`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | no disponible (el autor especifica VRAM en bf16) |
| Idiomas soportados | no disponible (tarea de audio; sin idiomas declarados) |
| Licencia | MIT (código y pesos; encoders derivados de PupuM2D bajo MIT) |
| Formato de pesos | no disponible (ficheros `.pt` de PyTorch; tamaño total del repo: 9.5 GB) |
| Pipeline | audio-to-audio |
| Pistas de salida | `vocals`, `drums`, `bass`, `other` (`v1-*`); `vocals`, `reverb` (`dereverb-v1-Large`) |
| Almacenamiento necesario | 4.1 GB (`v1-Large`), 1.8 GB (`v1-Small`), 3.6 GB (`dereverb-v1-Large`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Sí se indica que los pesos de los encoders de audio (`stem-fission-*-encoder-*.pt`) son derivados de PupuM2D, y el título del artículo asociado, "Stem Fission: Source Separation Using Pre-learned Embeddings", apunta a un enfoque basado en embeddings preaprendidos para la separación. No hay datos sobre número de tokens o horas de audio de entrenamiento, composición del dataset ni uso de RLHF o DPO.

El repositorio incluye tres modelos con propósitos diferenciados: dos variantes generales de separación en cuatro pistas (grande y pequeña) y una variante de desreverberación que opera sobre voces aisladas y separa voz limpia y reverberación.

## Capacidades

- Separación de una mezcla musical completa en cuatro pistas: `vocals`, `drums`, `bass`, `other`.
- Variante de desreverberación sobre voces aisladas, con dos salidas: `vocals` y `reverb`.
- Inferencia desde línea de comandos mediante `stem-fission song.wav`.
- Dos tamaños de modelo que permiten elegir entre calidad y huella de memoria/VRAM.
- Soporte de inferencia en bf16 con 7 GB de VRAM en la variante grande y 4 GB en la pequeña.
- Soporte de tool calling / function calling: no disponible (no aplica a este tipo de modelo).
- Capacidades multilingües: no disponible.
- Capacidades de razonamiento, código o visión: no disponibles (modelo de audio puro).

## Casos de uso

- Procesado de stems para producción musical: dividir una mezcla en `vocals`, `drums`, `bass` y `other` para construir remezclas o versiones instrumentales sin acceso a las pistas originales.
- Creación de pistas de acompañamiento (karaoke): extraer la pista de voz y reutilizar la mezcla instrumental resultante, con `v1-Large` dado que solo requiere 7 GB de VRAM.
- Limpieza de voces grabadas con reverberación: usar `dereverb-v1-Large` sobre la salida `vocals` del modelo de separación para obtener voz seca y la reverberación separada.
- Análisis musical y musicología computacional: obtener componentes instrumentales separados para medir densidad de batería, líneas de bajo o actividad vocal.
- Aplicaciones en tiempo casi real o en equipos de consumo: desplegar `v1-Small` (444 M parámetros, 4 GB de VRAM, 1.8 GB de almacenamiento) en una GPU doméstica o en un portátil con GPU.
- Preparación de datasets para entrenamiento: generar stems sintéticos a partir de mezclas para tareas de transcripción, etiquetado o entrenamiento de modelos de audio.
- Muestreo y remuestreo creativo en flujos de DJ/VJ: aislar componentes en directo sobre archivos de audio para loops y efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona únicamente una evaluación subjetiva: oyentes humanos valoran la calidad de las salidas de forma comparable, en media, a las pistas originales de referencia del dataset de evaluación. No se especifican métricas numéricas (SDR, SIR, SAR), tamaños de dataset de evaluación ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM en inferencia a bf16: 7 GB para `v1-Large` y `dereverb-v1-Large`; 4 GB para `v1-Small`.
- Almacenamiento: 4.1 GB (`v1-Large`), 1.8 GB (`v1-Small`), 3.6 GB (`dereverb-v1-Large`); el repositorio completo ocupa 9.5 GB.
- Cabe en GPUs de consumo: `v1-Small` con 4 GB de VRAM y `v1-Large` con 7 GB, por lo que es viable en tarjetas como las de 8 GB o superiores recientes; no hay datos específicos de modelos de GPU recomendados (A100, H100, RTX) en la información disponible.
- Opciones de despliegue disponibles: el repositorio oficial `facebookresearch/stem-fission` con CLI (`pip install git+https://github.com/facebookresearch/stem-fission` y `stem-fission song.wav`). No hay referencias a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: no disponibles. El autor no publica tiempos de inferencia ni métricas de velocidad (por ejemplo, factor en tiempo real).

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos de separación de fuentes en la información disponible.

| Modelo | Tamaño | Pistas | VRAM bf16 | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Stem Fission `v1-Large` | 1034 M | 4 | 7 GB | MIT | Valoración subjetiva por oyentes, sin métricas numéricas |
| Stem Fission `v1-Small` | 444 M | 4 | 4 GB | MIT | No disponible |
| Stem Fission `dereverb-v1-Large` | 909 M | 2 | 7 GB | MIT | No disponible |
| Alternativas (por ejemplo, modelos de separación de fuentes de la misma categoría) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay métricas objetivas (SDR, SIR, SAR) publicadas en la información disponible, por lo que la afirmación de estado del arte se apoya solo en evaluaciones subjetivas del autor.
- El modelo no describe sesgos conocidos, pero al operar sobre música puede heredar las limitaciones de los datos de entrenamiento, que no se detallan.
- Riesgo de artefactos de separación (sangrado entre pistas, distorsión) no cuantificado en la model card.
- El contexto de audio procesable por fragmento no está especificado; se desconoce si requiere troceado del audio para canciones largas.
- La licencia MIT permite uso comercial sin restricciones explícitas adicionales, pero los encoders derivados de PupuM2D están sujetos también a la licencia MIT de ese proyecto.
- Los archivos de pesos están en formato `.pt`; no se ofrecen variantes cuantizadas ni formatos alternativos, lo que limita el despliegue en entornos que no usan PyTorch.
- El proyecto está recién publicado (descargas y likes a cero en el momento de la consulta), lo que implica poca validación externa y posible inestabilidad de la API o del código.
- No hay información sobre calidad en idiomas o géneros musicales concretos ni sobre el comportamiento en audios no musicales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechnoBaptist/stem-fission
- Repositorio de inferencia: https://github.com/facebookresearch/stem-fission
- Artículo (arXiv): https://arxiv.org/abs/2612.27694
- Proyecto PupuM2D (encoders derivados): https://github.com/sizigi/PupuM2D
