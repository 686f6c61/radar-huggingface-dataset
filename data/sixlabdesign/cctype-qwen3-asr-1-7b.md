# SIXlabdesign/cctype-qwen3-asr-1.7b

## Resumen

cctype-qwen3-asr-1.7b es una réplica (mirror) cuantizada del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado por el equipo Qwen (Alibaba Cloud, Tongyi Lab) y redistribuido por SIXlabdesign para su aplicación de dictado nativa de macOS llamada ccVox. El modelo combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripción con puntuación, y está empaquetado en formato MLX para ejecutarse en Apple Silicon.

La relevancia de esta ficha radica en que ofrece dos variantes listas para producción en Mac: una copia sin modificar en bfloat16 (unos 4,7 GB) y una versión cuantizada a 8 bits con grupos de 64 (unos 2,2 GB), con una precisión prácticamente idéntica según las mediciones del autor. El modelo base soporta 30 idiomas y 22 dialectos chinos, y acepta contexto en texto libre (por ejemplo, listas de nombres propios) que utiliza durante la transcripción.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y tokenizador Qwen2 byte-level BPE. El repositorio ocupa 6,9 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (transformer) |
| Parametros totales | 1,7 B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 sin modificar (`original/`) y 8 bits MLX con grupos de 64 (`8bit/`); se probó 4 bits y se descartó |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos según la model card; etiquetado como zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tokenizador Qwen2 byte-level BPE |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos componentes: un codificador de audio que procesa características estilo Whisper (128 bins log-mel, ventana de 25 ms, salto de 10 ms) y un modelo de lenguaje Qwen3 que escribe la transcripción. El prompt utiliza la plantilla de chat de Qwen, con el contexto en el turno de sistema y el audio en el turno de usuario; la respuesta sigue el formato `language Chinese<asr_text>…`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La contribución de SIXlabdesign se limita al mirror y a la cuantización: aplica cuantización afín de MLX a todas las capas lineales y de embedding con grupos de 64, y verifica la implementación en Swift contra la implementación de referencia `mlx-qwen3-asr` con resultados idénticos en las frases de prueba.

## Capacidades

- Transcripción de voz a texto con puntuación automática.
- Soporte de 30 idiomas y 22 dialectos chinos.
- Buen rendimiento en habla mixta chino-inglés.
- Acepta contexto en texto libre (listas de nombres y términos) que el modelo utiliza al transcribir.
- Salida con etiqueta de idioma detectado en el formato `language <idioma><asr_text>…`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado nativo en macOS: la aplicación ccVox integra el modelo con MLX en Apple Silicon para transcribir voz a texto en tiempo real, con la variante de 8 bits reduciendo el tiempo por frase de 1,14 s a 740 ms.
- Transcripción de reuniones bilingües chino-inglés: el modelo maneja bien el cambio de idioma dentro de una misma frase, lo que lo hace adecuado para entornos empresariales con equipos mixtos.
- Reconocimiento de nombres propios y jerga técnica: al aceptar una lista de términos como contexto, mejora la transcripción de nombres de personas, productos o acrónimos específicos del dominio.
- Subtitulado y transcripción de contenido audiovisual en chino: los 22 dialectos soportados permiten cubrir material con acentos regionales.
- Asistentes de voz para aplicaciones de productividad: la variante de 8 bits (2,2 GB) cabe en memoria unificada de Macs con 8 GB o más y permite ejecución local sin conexión.
- Procesamiento por lotes de grabaciones: la copia en bfloat16 sin modificar permite reproducir exactamente los resultados del modelo oficial de Qwen en pipelines de evaluación o investigación.

## Benchmarks y rendimiento

Mediciones del autor en 10 frases dictadas en chino y 10 frases mixtas chino-inglés (un hablante, Apple M3, vocabulario como contexto, activaciones float16):

| Variante | CER chino | CER mixto | Tiempo por frase (4-8 s de voz) |
|---|---|---|---|
| `original/` (bfloat16) | 0,5 % | 1,6 % | 1,14 s |
| `8bit/` (MLX 8 bits) | 0,5 % | 2,4 % | 740 ms |

El autor advierte que con solo 10 frases un carácter de error mueve la tasa en torno a 0,8 puntos, por lo que ambas variantes son aproximadamente equivalentes en precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 4,7 GB para la variante bfloat16 y 2,2 GB para la variante de 8 bits.
- Hardware objetivo: Apple Silicon (macOS) con MLX; medido en Apple M3.
- No se documenta soporte para GPU NVIDIA ni para CUDA en esta réplica.
- Opciones de despliegue: MLX y la implementación en Swift del repositorio ccVox (`Packages/Qwen3ASR`); también existe la implementación de referencia `mlx-qwen3-asr`.
- Latencia medida: 1,14 s por frase de 4-8 s de voz en bfloat16 y 740 ms en 8 bits sobre Apple M3.
- No se documenta throughput agregado ni despliegue con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cctype-qwen3-asr-1.7b | 1,7 B | No disponible | 30 idiomas, 22 dialectos chinos | Apache 2.0 | Hugging Face (MLX) |
| Qwen3-ASR-1.7B (original) | 1,7 B | No disponible | 30 idiomas, 22 dialectos chinos | Apache 2.0 | Hugging Face (formato original) |
| ccvox-qwen3-asr-0.6b | 0,6 B | No disponible | No disponible | Apache 2.0 (según el modelo base) | Hugging Face (MLX) |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las mediciones internas del autor.

## Limitaciones y advertencias

- La cuantización a 4 bits se descartó porque el modelo de 1,7 B a 4 bits a veces respondía en inglés en lugar de transcribir el chino escuchado.
- Las mediciones de precisión se basan en solo 10 frases por categoría y un único hablante, por lo que la variabilidad estadística es alta (aproximadamente 0,8 puntos de CER por carácter).
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no se documenta compatibilidad con CUDA, ROCm ni otros entornos.
- Aunque la model card menciona 30 idiomas, las etiquetas del repositorio solo declaran zh y en; no se detalla la lista completa de idiomas soportados.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una réplica de terceros; conviene verificar la licencia y condiciones del modelo base Qwen3-ASR-1.7B antes de producción.
- El repositorio no registra descargas ni likes, lo que indica que es una publicación reciente y sin validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SIXlabdesign/cctype-qwen3-asr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante 0.6B: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-0.6b
