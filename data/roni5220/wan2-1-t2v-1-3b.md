# Roni5220/Wan2.1-T2V-1.3B

## Resumen

Wan2.1-T2V-1.3B es la variante de 1.300 millones de parámetros del modelo de generación de vídeo a partir de texto Wan2.1, desarrollado por el equipo Wan (Wan-AI, vinculado al ecosistema Alibaba/ModelScope). Resuelve el problema de generar clips de vídeo coherentes temporalmente desde una descripción textual en inglés o chino, con un enfoque claro en la accesibilidad: es el miembro más ligero de la familia Wan2.1, diseñado para ejecutarse en GPU de consumo.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y con integración en la librería `diffusers`. Su relevancia radica en que ofrece generación texto-a-vídeo de calidad competitiva con solo 8,19 GB de VRAM en inferencia, lo que lo sitúa al alcance de tarjetas como la RTX 4090 o incluso GPUs de gama media, un umbral muy inferior al de los modelos de vídeo de 14B o de soluciones propietarias.

La ficha que sigue corresponde a la réplica publicada por el usuario Roni5220 en Hugging Face (`Roni5220/Wan2.1-T2V-1.3B`), que reproduce la model card oficial de Wan2.1-T2V-1.3B. No consta actividad de descargas ni de interacciones en esa réplica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de vídeo basado en difusión (text-to-video); detalles internos del backbone no disponibles en la información proporcionada |
| Parametros totales | 1.300 millones (1.3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-vídeo, no de contexto textual) |
| Tipos de cuantizacion | No disponible en la información proporcionada; la model card menciona que el rendimiento indicado es sin técnicas de cuantización |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería diffusers) |
| Pipeline | text-to-video |
| Resolución recomendada | 480P (720P posible pero menos estable) |
| VRAM mínima de inferencia | 8,19 GB (sin cuantización) |

## Arquitectura y entrenamiento

Wan2.1 es una suite de modelos fundacionales de generación de vídeo que incluye un VAE propio, denominado Wan-VAE, capaz de codificar y decodificar vídeo 1080P de longitud arbitraria preservando la información temporal. La variante T2V-1.3B emplea este VAE junto con un modelo de difusión para generar vídeo a partir de texto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Como innovaciones destacables, la familia Wan2.1 incluye generación de texto visual (capacidad de renderizar texto en inglés y chino dentro del vídeo generado, algo que la model card presenta como novedad en modelos de vídeo abiertos) y un VAE de alta eficiencia. El modelo 1.3B está pensado para equipos creativos y académicos con recursos de cómputo limitados, y la model card indica que su rendimiento es comparable al de algunos modelos cerrados.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resoluciones 480P y, con menor estabilidad, 720P.
- Generación de clips de 5 segundos en 480P (referencia de la model card: ~4 minutos en RTX 4090 sin optimizaciones).
- Soporte de prompts en inglés y chino.
- Generación de texto visual dentro del vídeo (texto en inglés y chino renderizado en la escena).
- La suite Wan2.1 cubre además image-to-video, edición de vídeo, text-to-image y video-to-audio, aunque esta réplica concreta corresponde solo al modelo T2V-1.3B.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Prototipado creativo en equipos pequeños: generar clips de 5 segundos en 480P desde prompts de texto en una única GPU de consumo, lo que permite iterar ideas de guion o storyboard sin infraestructura de centro de datos.
- Investigación académica en generación de vídeo: el modelo sirve como línea base reproducible con licencia Apache 2.0 y pesos abiertos, adecuado para experimentos de difusión, evaluación de métricas o ajuste fino con recursos limitados.
- Generación de material para redes sociales: creación de vídeos cortos de 480P a partir de descripciones textuales para pruebas de concepto o contenido preliminar antes de producción.
- Localización bilingüe de contenido: al aceptar prompts en inglés y chino y renderizar texto en ambos idiomas, es útil para generar piezas con rótulos en mercados anglófono y sinófono.
- Automatización de pipelines de previsualización: integración en herramientas de edición para producir clips de relleno (B-roll) o animáticas a partir de guiones, gracias a su bajo requisito de VRAM.
- Educación y demostraciones: ejecución en portátiles con GPU de gama media-alta (8,19 GB de VRAM) para talleres, cursos o demos interactivas de generación de vídeo.
- Integración en flujos con `diffusers`: al estar disponible en formato safetensors y con pipeline text-to-video, puede cargarse desde código Python para investigación aplicada y pruebas automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.1 supera a modelos abiertos existentes y a soluciones comerciales en múltiples benchmarks, pero no incluye cifras concretas (MMLU, FVD, VBench u otros) en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,19 GB sin cuantización (dato de la model card).
- GPU recomendadas: RTX 4090 como referencia de rendimiento (5 segundos en 480P en ~4 minutos); compatible con "casi todas las GPU de consumo" según el autor.
- Cabe en GPU de consumo: sí, con al menos 8,19 GB de VRAM (por ejemplo, RTX 3080/3090, RTX 4070/4080/4090, y GPUs con 8 GB o más según el margen disponible).
- Opciones de despliegue: código de inferencia oficial del repositorio GitHub de Wan2.1 (multi-GPU para 14B y 1.3B), integración con `diffusers` (la model card la lista como pendiente en el momento de publicación), y descarga vía `huggingface-cli` o `modelscope-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: ~4 minutos por clip de 5 segundos en 480P en RTX 4090 sin optimizaciones; no se proporcionan más cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B | 1.3B | 480P (720P menos estable) | Apache 2.0 | Hugging Face, ModelScope | 8,19 GB VRAM; texto en inglés y chino |
| Wan2.1-T2V-14B | 14B | 480P y 720P | Apache 2.0 | Hugging Face, ModelScope | Misma familia; requiere más VRAM y multi-GPU |
| Wan2.1-I2V-14B-480P/720P | 14B | 480P / 720P | Apache 2.0 | Hugging Face, ModelScope | Variante image-to-video de la misma suite |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos de otras familias (por ejemplo, otros text-to-video abiertos) para una comparación cuantitativa; por tanto, la comparativa se limita a los miembros de la propia suite Wan2.1.

## Limitaciones y advertencias

- La resolución 720P es posible pero menos estable que 480P debido al entrenamiento limitado a esa resolución; se recomienda 480P para resultados óptimos.
- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un modelo generativo de vídeo, existe riesgo de artefactos visuales, incoherencias temporales y texto renderizado incorrecto.
- Idiomas limitados a inglés y chino; no se garantiza calidad con prompts en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos completos del repositorio oficial y las dependencias.
- Esta réplica concreta (`Roni5220/Wan2.1-T2V-1.3B`) no muestra descargas ni interacciones y no consta verificación de integridad de pesos; para producción se recomienda usar el repositorio oficial `Wan-AI/Wan2.1-T2V-1.3B`.
- El rendimiento de 8,19 GB de VRAM y 4 minutos por clip corresponde a inferencia sin cuantización; con cuantización u otras optimizaciones los requisitos y tiempos pueden variar, aunque no se documentan en la información disponible.
- La integración con `diffusers` figura como pendiente en la lista de tareas de la model card original; la disponibilidad efectiva de ese pipeline debe verificarse.

## Enlaces

- Réplica en Hugging Face: https://huggingface.co/Roni5220/Wan2.1-T2V-1.3B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial: https://github.com/Wan-Video/Wan2.1
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog: https://wanxai.com
- Discord: https://discord.gg/p5XbdQV7
- Paper: anunciado como "Coming soon" en la model card, sin enlace disponible
