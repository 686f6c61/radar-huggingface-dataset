# SolsticeAI/Qwen4-35B-A3B-MLX

## Resumen

Qwen4-35B-A3B-MLX es una colección de cuantizaciones en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen y cuantizado por SolsticeAI. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de visión y texto (pipeline image-text-to-text), pensado para su ejecución en hardware Apple Silicon mediante la librería MLX y el paquete mlx-vlm.

El repositorio distribuye cinco carpetas independientes, una por anchura de bits (3, 4, 5, 6 y 8 bits), cada una con un checkpoint completo y autocontenido que incluye pesos, configuración, tokenizer, plantilla de chat y ficheros de procesador. La cuantización es afín con tamaño de grupo 64. El modelo base mantiene la licencia Apache-2.0.

La relevancia de esta ficha radica en que permite ejecutar localmente un MoE multimodal de gran tamaño en equipos Apple Silicon sin depender de GPUs NVIDIA, a costa de requerir mlx-vlm con soporte para la arquitectura qwen4_moe (mlx-lm no la soporta). No se han publicado resultados de calidad de generación ni de divergencia KL para estas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con torre de visión; incluye tabla n-gram/engram |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 3, 4, 5, 6 y 8 bits, group size 64 (MLX); routers y gates de expertos compartidos en 8 bits; torre de visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (5 variantes: 3bit 25,2 GB / 4bit 32,1 GB / 5bit 39,1 GB / 6bit 46,0 GB / 8bit 59,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con componentes multimodales: una torre de visión que procesa imágenes y un modelo de lenguaje que incluye una tabla n-gram/engram. La cuantización realizada por SolsticeAI afecta al modelo de lenguaje completo (incluida la tabla engram, cuantizada con el mismo modo que el resto), mientras que los routers y las puertas de expertos compartidos se mantienen en 8 bits por defecto de mlx-vlm y la torre de visión permanece en BF16. Cada carpeta conserva los 3263 tensores del layout BF16 original, excluyendo los tensores MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se incluye un drafter MTP: el soporte de decodificación especulativa en MLX está en pausa por parte del autor, por lo que estas carpetas son únicamente modelos base sin decodificación especulativa habilitada.

## Capacidades

- Generación de texto y comprensión de imágenes (image-text-to-text).
- Razonamiento multimodal: entrada conjunta de imagen y texto.
- Procesamiento multilingüe limitado a inglés y chino.
- Soporte de plantilla de chat incluida en cada checkpoint.
- Arquitectura MoE con activación de 3B parámetros, orientada a eficiencia en inferencia.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar la carpeta de 4 bits (32,1 GB) con mlx-vlm permite ejecutar un MoE multimodal de 35B en equipos con memoria unificada suficiente, sin GPU NVIDIA.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer y describir contenido de capturas, diagramas o páginas escaneadas en flujos de trabajo locales.
- Prototipado de asistentes visuales en inglés o chino: la plantilla de chat incluida facilita conversaciones multi-turno con entrada de imagen.
- Investigación en cuantización: las cinco variantes permiten comparar el efecto de la anchura de bits sobre la calidad en un mismo modelo base.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente vía MLX, los datos no salen del equipo.
- Evaluación de arquitecturas MoE multimodales: útil para estudiar el comportamiento de routers y expertos compartidos en 8 bits frente al resto cuantizado.
- Integración en pipelines de experimentación con Python: la API load/generate de mlx-vlm permite incorporar el modelo en scripts de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existen resultados de calidad de generación ni de KLD para estas cuantizaciones MLX.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX; no está pensado para CUDA.
- VRAM/memoria unificada estimada según carpeta: 3bit ~25,2 GB, 4bit ~32,1 GB, 5bit ~39,1 GB, 6bit ~46,0 GB, 8bit ~59,9 GB (más overhead de ejecución).
- La variante de 4 bits requiere al menos ~32 GB de memoria unificada; la de 8 bits exige equipos de gama alta (64 GB o más).
- Despliegue mediante mlx-vlm (obligatorio, con soporte qwen4_moe); mlx-lm no soporta esta arquitectura.
- Herramientas que cargan desde la raíz del repo (LM Studio, oMLX) no encontrarán los pesos: hay que descargar la subcarpeta y abrirla como directorio local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX (este) | 35B totales / 3B activos | no disponible | MLX safetensors (3-8 bits) | Apache-2.0 | Solo Apple Silicon, vía mlx-vlm |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Modelo original sin cuantizar |
| SolsticeAI/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF (llama.cpp) | Apache-2.0 | Misma familia, formato para llama.cpp |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y chino: no hay soporte declarado de castellano.
- No se han publicado evaluaciones de calidad de las cuantizaciones; el degradado por cuantización es desconocido.
- Riesgo de alucinación inherente al modelo base; no cuantificado en esta distribución.
- Sin drafter MTP: no hay decodificación especulativa disponible en estas carpetas.
- Dependencia estricta de mlx-vlm con soporte qwen4_moe; mlx-lm no sirve.
- Los pesos están en subcarpetas: apuntar herramientas a la raíz del repo falla.
- Excluye tensores MTP respecto al layout BF16 original.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Longitud de contexto no documentada: precaución en casos de uso con contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Repositorio de recetas: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF/tree/main/reproduce/formats
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
