# rezuca/kinesis-1.0

## Resumen

Kinesis 1.0 es un adaptador LoRA de generación de vídeo a partir de texto (text-to-video) desarrollado por rezuca (Rishad Alam) sobre el modelo base Wan-AI/Wan2.1-T2V-1.3B-Diffusers. Se publica bajo licencia Apache 2.0 y se distribuye en formato PEFT sobre la librería diffusers, con un total de 11.796.480 parámetros entrenables (r=16, lora_alpha=16). Forma parte de la familia Rezuca junto a Eikon (imagen) y Cruor (TTS).

El adaptador se entrenó íntegramente en una única GPU Tesla T4 gratuita (12,7 GB de RAM y 15 GB de VRAM), con carga escalonada de modelos por etapas. El modelo base Wan 2.1 T2V 1.3B es un transformer de difusión tridimensional de aproximadamente 1.300 millones de parámetros que genera clips de vídeo a partir de prompts textuales.

Su relevancia radica en que demuestra que es posible afinar un modelo de difusión de vídeo de más de mil millones de parámetros en hardware de consumo o de gama de entrada (T4), manteniendo un coste de entrenamiento reducido y una inferencia viable en 480p con 17 fotogramas en 2 minutos y 29 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de difusión 3D Wan2.1-T2V-1.3B (DiT) |
| Parametros totales | 11.796.480 parámetros entrenables en el adaptador (modelo base Wan2.1-T2V-1.3B de ~1.300 millones) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en float16 para el transformer; bfloat16 para UMT5; float32 para VAE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/diffusers) |

## Arquitectura y entrenamiento

Kinesis 1.0 es un adaptador LoRA de rango 16 (lora_alpha=16) aplicado sobre el transformer de difusión 3D del modelo Wan2.1-T2V-1.3B de Wan-AI. Los módulos objetivo del adaptador son `to_q`, `to_k`, `to_v` y `to_out.0` de las capas de atención, es decir, únicamente las proyecciones de query, key, value y salida del mecanismo de auto-atención. El entrenamiento se realizó en precisión float16 con gradient checkpointing, optimizador AdamW y tasa de aprendizaje 2e-4, sobre clips de 480x832 píxeles y 17 fotogramas.

El creador documenta un pipeline de inferencia por etapas: la etapa 1 codifica el prompt con el texto UMT5 en bfloat16 y anula las posiciones de relleno (padding) para evitar artefactos de repetición en mosaico; la etapa 2 ejecuta el transformer en float16 con el adaptador LoRA usando UniPCMultistepScheduler con flow_shift=3.0 y 25 pasos; la etapa 3 decodifica el VAE en float32 para conservar la estabilidad de exposición y los degradados del cielo; y la etapa 4 aplica un reescalado natural a 1080p combinando al 55 % RealESRGAN_x4 con un 45 % de Lanczos y filtros de ffmpeg (hqdn3d, unsharp, libx264 con crf 17). La publicación incluye también una edición temática anime (kinesis-1.0-anime).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con el pipeline de diffusers.
- Aplicación como adaptador LoRA ligero sobre el modelo base Wan2.1-T2V-1.3B, sin duplicar los pesos completos del transformer.
- Generación de clips cortos (17 fotogramas a 480x832 píxeles en la configuración entrenada; el pipeline base produce 49 fotogramas a 320x832 reescalados a 1080p).
- Integración con la librería diffusers y PEFT (carga mediante `PeftModel.from_pretrained` sobre `WanTransformer3DModel`).
- Soporte de reescalado y posprocesado mediante Real-ESRGAN y ffmpeg.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Prototipado rápido de contenido audiovisual: generar planos de vídeo de naturaleza, paisajes o escenarios a partir de prompts descriptivos (por ejemplo, "slow cinematic drone shot over misty snow-capped alpine peaks") con coste de cómputo bajo en una T4.
- Generación de material B-roll para vídeo corto: producir clips de 1-3 segundos a partir de prompts para pilotar piezas de anuncios, redes sociales o edición en preproducción.
- Investigación sobre afinado de modelos de difusión de vídeo en hardware limitado: el modelo sirve como caso reproducible de entrenamiento LoRA en una GPU de 15 GB de VRAM.
- Experimentación con adaptadores temáticos: el autor publica una variante anime (kinesis-1.0-anime), demostrando la posibilidad de producir variantes de estilo mediante LoRA sobre la misma base.
- Pipeline de postproducción con reescalado: emplear el modelo base con el pipeline escalonado a 1080p del autor combinando Real-ESRGAN y ffmpeg para obtener salida en full HD.
- Educación y demos interactivas: construir demos de text-to-video en cuadernos de diffusers para ilustrar el funcionamiento de transformers de difusión 3D.
- Evaluación de calidad de generación vídeo a vídeo corto: generar variaciones controladas de un mismo prompt para medir estabilidad de brillo y delta entre fotogramas.

## Benchmarks y rendimiento

El autor publica mediciones de tiempos y métricas de calidad de vídeo en una Tesla T4 (denoise time, rango de brillo y delta medio entre fotogramas), no benchmarks académicos de texto como MMLU o HumanEval, que no son aplicables a este tipo de modelo.

| Ejecucion | Precision | Resolucion | Longitud | Tiempo de denoise | Variacion de brillo | Delta medio entre fotogramas |
|---|---|---|---|---|---|---|
| v1 | bf16 | 832x480 -> 1920x1080 | 17 fotogramas (1,06 s) | 14:07 | 116,9-120,1 | 2,39 |
| v2 (por defecto) | fp16 + mezcla 55/45 | 832x480 -> 1920x1080 | 49 fotogramas (3,06 s) | 09:12 | 124,7-125,2 | 0,69 |
| LoRA test | fp16 + Kinesis LoRA | 832x480 | 17 fotogramas (1,06 s) | 02:29 | no disponible | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se entrenó y probó en una Tesla T4 de 15 GB de VRAM con carga escalonada (un modelo activo a la vez), por lo que 15 GB es un mínimo práctico documentado para el pipeline completo.
- GPU recomendadas: Tesla T4 (15 GB), A100 (40/80 GB), H100, RTX 4090 y, en general, cualquier GPU con al menos 12-16 GB de VRAM para las configuraciones en fp16 del modelo base de 1.300 millones de parámetros.
- Cabe en GPU de consumo: sí, en configuraciones de 16 GB o superiores; el propio autor documenta la ejecución en una T4, tarjeta de gama de entrada en centros de datos.
- Opciones de despliegue: librería diffusers con PEFT (documentado), pipeline escalonado en cuatro etapas con UMT5, transformer, VAE y reescalado con Real-ESRGAN y ffmpeg; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de difusión de vídeo.
- Latencia y throughput estimados: inferencia LoRA de 17 fotogramas a 832x480 en 2:29 sobre T4; pipeline base v2 de 49 fotogramas a 832x480 escalado a 1920x1080 en 9:12; pipeline base v1 de 17 fotogramas en 14:07.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinesis 1.0 (adaptador LoRA) | 11.796.480 entrenables sobre Wan2.1-T2V-1.3B | no disponible | Danose en T4: 2:29 por clip de 17 fotogramas | Apache 2.0 | Hugging Face (rezuca/kinesis-1.0) |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | ~1.300 millones | no disponible | Base sobre el que se afina; tiempos v1/v2 documentados por rezuca | Apache 2.0 (según el repositorio de origen) | Hugging Face (Wan-AI) |
| rezuca/kinesis-1.0-anime | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (rezuca) |

No se ha facilitado información comparable sobre otros adaptadores LoRA de text-to-video del mismo tamaño o de modelos de difusión de vídeo alternativos en la búsqueda disponible; los datos de la tabla se limitan a lo documentado.

## Limitaciones y advertencias

- El adaptador está pensado para el tamaño de entrenamiento (480x832, 17 fotogramas); usarlo con otras resoluciones o longitudes puede degradar la calidad.
- El propio autor documenta artefactos de mosaico repetido en el pipeline base, mitigados anulando las posiciones de relleno (padding) en la codificación UMT5; sin esa corrección pueden aparecer defectos.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Wan2.1-T2V-1.3B y de las dependencias del pipeline (Real-ESRGAN en particular).
- No hay información sobre idiomas soportados ni sobre cobertura multilingüe del texto de entrada.
- No se publican datos sobre sesgos ni sobre calidad subjetiva evaluada por humanos en la información disponible.
- El número de descargas y "likes" es cero en el momento de la consulta (publicación muy reciente, 28 de diciembre de 2026), por lo que no existe validación comunitaria del modelo.
- El tamaño del repositorio es de 0.0 GB según la plataforma, lo que puede indicar que los archivos del adaptador todavía no estaban cargados completamente; debe comprobarse la disponibilidad de los pesos antes de usarlo en producción.
- La generación de vídeo sigue siendo propensa a inconsistencias temporales (variaciones de brillo, cambios entre fotogramas), como muestran las métricas reportadas (delta medio de 2,39 en v1 frente a 0,69 en v2).

## Enlaces

- Hugging Face: https://huggingface.co/rezuca/kinesis-1.0
- Edición anime: https://huggingface.co/rezuca/kinesis-1.0-anime
- GitHub del proyecto: https://github.com/rezuca/kinesis
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Real-ESRGAN (créditos de reescalado): https://github.com/ai-forever/Real-ESRGAN
