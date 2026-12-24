# StargateAfrica/Fluister-0.77B

## Resumen
Fluister-0.77B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica mediante ajuste fino de `openai/whisper-medium`. El modelo está especializado en afrikáans (`af`), una lengua hablada principalmente en Sudáfrica y Namibia, y da respuesta al problema de la escasa cobertura de lenguas africanas en sistemas de transcripción de uso general. Se distribuye en Hugging Face bajo acceso restringido (gated) y con una licencia propia de carácter académico-científico denominada `stargate-africa-research-academic-licence`.

El nombre y el tamaño declarado (0.77B) coinciden con la arquitectura estándar de Whisper medium: un encoder-decoder transformer de aproximadamente 769 millones de parámetros. Su relevancia actual radica en que reutiliza un backbone ampliamente contrastado y lo adapta a un dominio lingüístico poco representado, reduciendo la barrera para investigadores y desarrolladores que necesitan transcripción en afrikáans sin entrenar desde cero. El repositorio ocupa 4.6 GB y fue creado en junio de 2026, con última actualización en diciembre del mismo año.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium, ajuste fino de openai/whisper-medium) |
| Parametros totales | ~0.77B (769 millones, derivado del tamaño declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium emplea ventanas de audio de 30 segundos, dato no aportado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | afrikáans (af) |
| Licencia | stargate-africa-research-academic-licence (acceso restringido/gated) |
| Formato de pesos | no disponible (repositorio de 4.6 GB; probablemente safetensors/bin, sin confirmar) |

## Arquitectura y entrenamiento
Fluister-0.77B parte de `openai/whisper-medium`, un modelo transformer con encoder y decoder de duración fija, entrenado originalmente por OpenAI para transcripción multilingüe y traducción de audio. Sobre esa base, StargateAfrica ha realizado un ajuste fino supervisado orientado a afrikáans, manteniendo la arquitectura y el tamaño de parámetros. No se ha publicado en la información disponible el volumen de tokens de audio, la composición del dataset, la duración total de las grabaciones ni si se aplicaron técnicas de regularización, destilación o decodificación especulativa.

Tampoco consta si el entrenamiento incluyó datos propios, reutilización de corpus públicos de afrikáans o incremento de datos (data augmentation). Al tratarse de una ficha derivada de una model card de Hugging Face con metadatos mínimos, los detalles de hiperparámetros, tasa de aprendizaje, número de épocas y estrategia de partición de conjuntos no están disponibles.

## Capacidades
- Reconocimiento automático del habla (ASR) en afrikáans: transcripción de audio a texto.
- Procesamiento de audio en ventanas de duración limitada, conforme al diseño de Whisper medium.
- Soporte de salida de transcripción con puntuación y segmentación temporal si el pipeline estándar de `automatic-speech-recognition` de Transformers lo permite.
- Posible traducción de audio a inglés heredada de Whisper medium, aunque no confirmada para este ajuste fino.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, capacidades multimodales adicionales (visión, vídeo), modo de razonamiento extendido ni agentes multi-paso.
- Capacidad multilingüe: no disponible más allá del afrikáans declarado en los tags.

## Casos de uso
- Transcripción de entrevistas y estudios de campo en afrikáans: el modelo permitiría convertir grabaciones de investigación cualitativa en texto con un pipeline estándar de ASR, aprovechando el ajuste específico al idioma.
- Subtitulado de contenido audiovisual regional: plataformas de vídeo o televisiones que emiten en afrikáans podrían generar subtítulos automáticos a partir de las pistas de audio, reduciendo el trabajo manual de transcripción.
- Sistemas de atención al cliente en centros de contacto sudafricanos: integración en una tubería de ASR para transcribir llamadas en afrikáans antes de pasarlas a un módulo de análisis de intenciones o resumen.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en tiempo casi real en vídeos formativos o institucionales grabados en afrikáans.
- Archivo y digitalización de fondos sonoros: bibliotecas, universidades y radios comunitarias podrían indexar y buscar audio en afrikáans mediante transcripciones automáticas alimentadas por este modelo.
- Investigación lingüística y creación de corpus: investigadores en lenguas bantúes podrían usar el modelo para generar primeras transcripciones que después se corrigen manualmente, acelerando la construcción de corpus anotados.
- Integración en pipelines de análisis de opinión o minería de medios: una vez transcrito el audio, los textos pueden pasar a modelos de clasificación o resumen para monitorizar tendencias en medios en afrikáans.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión fp16: aproximadamente 1.5-2 GB para un modelo de 0.77B, más overhead de memoria de activaciones y buffers de audio; cifra orientativa, no confirmada por el autor.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0.8-1 GB; en 4 bits, aproximadamente 0.5-0.7 GB (estimaciones derivadas del tamaño, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) debería poder ejecutar la inferencia; para lotes grandes o procesamiento masivo, A100, H100 o L40S aportan margen de paralelismo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 6 GB o superiores; también es plausible en tarjetas de gama entrada con 4 GB si se aplica cuantización, aunque no hay pruebas publicadas.
- Opciones de despliegue: Transformers + pipeline `automatic-speech-recognition`, vLLM (soporte de Whisper en evolución), TGI (si soporta Whisper en la versión desplegada), Faster-Whisper (si los pesos son convertibles a CTranslate2), llama.cpp/whisper.cpp (si hay conversión a GGUF o equivalente compatible).
- Latencia y throughput estimados: no disponibles. En Whisper medium, la transcripción suele ser más lenta que tiempo real en CPU y puede acercarse a tiempo real o mejor en GPU, pero no hay mediciones publicadas para este ajuste fino concreto.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fluister-0.77B (este modelo) | ~0.77B | no disponible (ventana Whisper medium de 30 s, no confirmado en ficha) | stargate-africa-research-academic-licence, acceso gated | Hugging Face, gated |
| openai/whisper-medium | ~0.77B | ventana de 30 s (diseño Whisper) | MIT según el repositorio original de OpenAI (no confirmado en la ficha) | Abierto en Hugging Face |
| openai/whisper-small | ~0.24B | ventana de 30 s (diseño Whisper) | MIT según el repositorio original (no confirmado en la ficha) | Abierto en Hugging Face |
| Modelos ASR africanos de la comunidad (p. ej. ajustes finos de Whisper para lenguas bantúes) | variable | generalmente 30 s | diversas, con frecuencia abiertas | Hugging Face |

La comparativa se limita a señalar familias y alternativas reconocibles, ya que no hay benchmarking disponible en la información proporcionada. El principal diferenciador de Fluister-0.77B es la especialización en afrikáans; su desventaja frente a `openai/whisper-medium` es la licencia restrictiva y el acceso gated, que limitan el uso comercial directo.

## Limitaciones y advertencias
- Licencia restrictiva: la `stargate-africa-research-academic-licence` está orientada a investigación y uso académico; antes de emplear el modelo en producción o con fines comerciales debe revisarse el texto completo de la licencia y, en su caso, solicitar autorización al autor.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos, lo que añade fricción a la integración automatizada y a los pipelines de CI/CD.
- Cobertura lingüística limitada: el modelo solo está etiquetado para afrikáans (`af`); el rendimiento en otras lenguas sudafricanas o en inglés no está respaldado por artefactos de evaluación publicados.
- Riesgo de alucinación y errores de transcripción: como cualquier modelo Whisper ajustado con datos limitados, puede producir transcripciones plausibles pero incorrectas, especialmente con ruido de fondo, acentos no presentes en el conjunto de entrenamiento o vocabulario técnico.
- Sin benchmarks publicados: no hay evidencia cuantitativa (WER, CER) que permita comparar su calidad con `whisper-medium` original ni con otros ASR para afrikáans; se recomienda evaluación propia antes de adoptarlo.
- Información de despliegue incompleta: no se confirman formatos de pesos ni compatibilidad con motores de inferencia habituales, lo que exige verificación previa de los archivos del repositorio.
- Repositorio con 0 descargas y 1 like en el momento de la ficha: escasa validación comunitaria y posible volatilidad en mantenimiento o soporte por parte del autor.
- Sesgos potenciales: el modelo hereda los sesgos y limitaciones de `whisper-medium` y refleja la distribución del corpus de ajuste, no descrito en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Fluister-0.77B
- Modelo base: https://huggingface.co/openai/whisper-medium
- No se han encontrado en la búsqueda web otros enlaces a papers, blogs, repositorios de código o demos asociados a Fluister-0.77B.
