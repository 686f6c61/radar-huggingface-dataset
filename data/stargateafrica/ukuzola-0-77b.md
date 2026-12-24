# StargateAfrica/Ukuzola-0.77B

## Resumen

Ukuzola-0.77B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, obtenido mediante ajuste fino del checkpoint openai/whisper-medium. Está especializado en cuatro idiomas del sur de África: xhosa (xh), zulú (zu), ndebele del sur (nr) y suazi (ss), un grupo de lenguas bantúes con muy poca representación en los modelos ASR de propósito general. El identificador indica 0,77 mil millones de parámetros, coherente con la arquitectura del modelo base.

El modelo resuelve un problema concreto de cobertura: Whisper medium, aunque multilingüe, rinde de forma desigual en lenguas africanas de bajos recursos, y las organizaciones que necesitan transcribir audio en xhosa, zulú o suazi suelen recurrir a modelos ajustados, más que a un modelo general. Su relevancia reside en que ofrece una alternativa específica y de tamaño contenido (4,6 GB en el repositorio) para tareas de transcripción en estos idiomas.

El acceso es restringido: requiere aceptar las condiciones de la licencia en Hugging Face antes de descargar los pesos. La licencia es una licencia propia de investigación y uso académico de Stargate Africa, lo que condiciona su viabilidad en entornos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), según el modelo base openai/whisper-medium |
| Parametros totales | 0,77 mil millones (según el identificador del modelo; no se detalla la descomposición encoder/decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper medium procesa ventanas de audio de 30 segundos en su configuración estándar, pero no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (no se indica cuantización propia; el repositorio ocupa 4,6 GB) |
| Idiomas soportados | xh (xhosа), zu (zulú), nr (ndebele del sur), ss (suazi) |
| Licencia | stargate-africa-research-academic-licence (otra, con acceso restringido) |
| Formato de pesos | No disponible (el repositorio de 4,6 GB sugiere pesos tipo safetensors o binarios de PyTorch, pero no se confirma el formato exacto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper medium: un transformer encoder-decoder entrenado originalmente por OpenAI para reconocimiento de voz multilingüe, con procesamiento de entrada en ventanas de audio. Sobre esa base se ha realizado un ajuste fino (finetune) orientado a los cuatro idiomas citados, lo que supone adaptar los decodificadores de tokens a vocabularios y fonética propios de xhosа, zulú, ndebele del sur y suazi.

No se dispone de datos públicos sobre el volumen de horas de audio empleadas, la composición del dataset, la procedencia de las transcripciones ni si hubo técnicas de regularización, destilación o ajuste por preferencias (RLHF/DPO) en el proceso. Tampoco se documentan innovaciones técnicas específicas del entrenamiento. La información disponible se limita a la ficha de Hugging Face y a su tamaño en disco.

## Capacidades

- Reconocimiento automático del habla en xhosa, zulú, ndebele del sur y suazi.
- Transcripción de audio de tipo conversación, lectura o habla espontánea, con la arquitectura estándar de Whisper medium.
- Capacidad multilingüe limitada a los cuatro idiomas bantúes declarados; no está documentada una detección de idioma fiable fuera de ese conjunto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Modos especiales (thinking, visión, audio adicional): no disponible; únicamente ASR.

## Casos de uso

- Transcripción de entrevistas y encuestas de campo en xhosa y zulú: el modelo puede convertir grabaciones de audio en texto para estudios etnográficos, antropológicos o de salud pública, donde la transcripción manual en estas lenguas es costosa y lenta.
- Subtitulado de contenido audiovisual en lenguas del sur de África: radios comunitarias, televisión regional o vídeos educativos pueden generar subtítulos automáticos en xhosa, zulú, ndebele o suazi.
- Investigación lingüística y creación de corpus: permite generar transcripciones iniciales que luego se revisan, acelerando la construcción de datasets etiquetados para estas lenguas.
- Atención al ciudadano en administraciones locales: cada vez más servicios públicos de Sudáfrica y países vecinos atienden en lenguas bantúes; un ASR local puede transcribir llamadas o mensajes de voz para su enrutamiento.
- Accesibilidad en documentos sanitarios o legales dictados: convertir notas de voz de profesionales que hablan en zulú o xhosa en texto revisable.
- Búsqueda y análisis de archivo sonoro: indexar colecciones de audio histórico o radiofónico con transcripciones etiquetadas por idioma.

En todos los casos, el uso comercial debe verificarse contra la licencia de investigación y uso académico, y el acceso restringido exige aceptación previa de condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 0,77 mil millones de parámetros en precisión FP16 requiere aproximadamente 1,6 GB solo para pesos, más el estado de activaciones y caché; en la práctica, unos 2-4 GB para inferencia de transcripción.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, T4, L4). Para lotes grandes o gran concurrencia, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en GPU de gama media (RTX 3060, RTX 4060, GTX 1660 y superiores) y en algunas integradas con memoria compartida, siempre que se gestione la cuantización o el tamaño de lote.
- Opciones de despliegue: al ser un modelo compatible con la arquitectura Whisper, puede servirse con vLLM-Whisper (según versión), Faster-Whisper, WhisperX (con alineamiento de timestamps), Transformers de Hugging Face, o convertido a otros formatos soportados por llama.cpp/whisper.cpp si se generan pesos compatibles (no confirmado en la ficha).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StargateAfrica/Ukuzola-0.77B | ~0,77B | xh, zu, nr, ss | Ventana de audio de 30 s (Whisper) | Investigación y uso académico (acceso restringido) | Hugging Face (gated) |
| openai/whisper-medium | 0,77B | Multilingüe (99 idiomas) | Ventana de audio de 30 s | MIT | Público en Hugging Face |
| openai/whisper-large-v3 | ~1,55B | Multilingüe (99 idiomas) | Ventana de audio de 30 s | MIT | Público en Hugging Face |
| Modelos ASR ajustados a lenguas africanas (varios) | Variable | Variable | Variable | Variable | Hugging Face (mayoría públicos o gated) |

La diferencia clave frente a Whisper medium es la especialización en cuatro lenguas africanas, a costa de renunciar a parte de la cobertura multilingüe y de una licencia más restrictiva. Frente a Whisper large-v3, este modelo es más ligero pero no se dispone de datos comparativos de precisión (WER) en los idiomas cubiertos.

## Limitaciones y advertencias

- Sesgos conocidos: los derivados de los datos de audio utilizados para el ajuste fino, no documentados; puede haber sesgo hacia acentos o variantes dialectales presentes en el corpus.
- Riesgo de alucinación: los modelos ASR de la familia Whisper pueden producir transcripciones plausibles en segmentos de silencio o ruido; en lenguas de bajos recursos este riesgo puede acentuarse.
- Limitaciones de contexto o idioma: el modelo solo declara xh, zu, nr y ss; no está garantizado su comportamiento en otras lenguas ni en la detección automática de idioma.
- Restricciones de licencia: stargate-africa-research-academic-licence limita el uso a investigación y ámbito académico; cualquier aplicación comercial requeriría permisos adicionales.
- Acceso restringido: gated, requiere aceptar condiciones en Hugging Face antes de descargar.
- Caveat de producción: no se han publicado métricas de WER ni pruebas de robustez con ruido, lo que obliga a una evaluación previa en el dominio de uso antes de desplegar.
- El repositorio indica un tamaño de 4,6 GB, notablemente superior a los ~1,6 GB esperados para 0,77B en FP16; puede incluir más de un formato de pesos o archivos adicionales, detalle no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-0.77B
- Modelo base: https://huggingface.co/openai/whisper-medium
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
