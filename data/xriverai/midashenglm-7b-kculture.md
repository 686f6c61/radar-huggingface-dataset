# xriverAI/midashenglm-7b-kculture

## Resumen

MiDashengLM-7B 국악 (midashenglm-7b-kculture) es un modelo de lenguaje audio-texto desarrollado por xriverAI mediante ajuste fino con LoRA sobre el modelo base mispeech/midashenglm-7b-0804-bf16, creado originalmente por Xiaomi Research. El modelo está especializado en el análisis de música tradicional coreana (국악, gugak): recibe como entrada fragmentos de audio de hasta 30 segundos y genera descripciones, clasificaciones y respuestas en coreano e inglés sobre instrumentos, género, región del folclore, intérprete, ritmo (장단), tonalidad (조), tempo y letra.

El modelo resuelve un problema concreto: los modelos de audio generalistas tienen un rendimiento muy bajo en música tradicional coreana. Según la propia model card, el modelo base obtiene un 0,00 de precisión en clasificación de género y un 0,35 en identificación de región sobre este dominio, mientras que esta versión ajustada alcanza 58,50 y 86,51 respectivamente. La relevancia actual reside en que demuestra que un ajuste LoRA ligero (rank 32, una época) sobre un modelo de audio generalista puede transformar por completo su comportamiento en un dominio cultural específico y de nicho.

Arquitectura y tamaño: el modelo cuenta con 8.281.739.904 parámetros totales (aproximadamente 8,3 mil millones) y se distribuye en formato safetensors con un repositorio de 16,6 GB. Los pesos LoRA están fusionados con el modelo base, por lo que puede cargarse directamente sin necesidad del modelo original. La longitud de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje audio-texto basado en transformer (MiDashengLM), ajustado con LoRA y fusionado |
| Parametros totales | 8.281.739.904 (aproximadamente 8,3 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (transformers, con trust_remote_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MiDashengLM, un modelo de comprensión de audio que combina un codificador de audio con un modelo de lenguaje para generar descripciones de audio generales. Sobre esta base, xriverAI aplicó un ajuste fino con LoRA de rango 32 y alpha 32, con una tasa de aprendizaje de 1e-4, una sola época y un tamaño de lote de 8. Los pesos LoRA resultantes se fusionaron con el modelo base, de modo que el artefacto publicado es un modelo completo listo para usar.

Los datos de entrenamiento consisten en fuentes de audio de música tradicional coreana: aproximadamente 35.000 pistas entre entrenamiento y evaluación, en formato de 16 kHz, mono y con una duración máxima de 30 segundos por fragmento. La model card no detalla la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifica el número total de tokens de entrenamiento. La innovación principal no es arquitectónica sino metodológica: demuestra que un ajuste LoRA de bajo coste sobre un modelo de audio generalista basta para especializarlo en un dominio cultural concreto con mejoras muy sustanciales en todas las tareas evaluadas.

## Capacidades

- Generación de texto descriptivo (captioning) sobre audio musical, en coreano e inglés.
- Clasificación de instrumentos musicales (por ejemplo, gayageum).
- Clasificación de género musical.
- Identificación de la región de origen de canciones folclóricas coreanas.
- Reconocimiento del género del intérprete vocal.
- Verificación e identificación de hablante.
- Etiquetado de audio multiobjetivo (audio tagging).
- Respuesta a preguntas musicales de opción múltiple (Music QA).
- Respuesta a preguntas abiertas sobre audio (Audio QA).
- Transcripción de letras (reconocimiento automático de voz sobre canto).
- Respuesta a preguntas específicas sobre ritmo (장단), tonalidad (조), tempo y atmósfera de la pieza.
- Soporte de conversación multimodal audio-texto mediante plantilla de chat.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode).

## Casos de uso

- Catalogación automatizada de archivos de música tradicional coreana: el modelo puede procesar fragmentos de hasta 30 segundos y generar etiquetas de instrumento, género y región, lo que permite indexar grandes fonotecas sin intervención manual. Es adecuado porque las métricas de clasificación en este dominio superan el 58 % en género y el 86 % en región, frente a valores cercanos a cero del modelo base.

- Generación de descripciones para plataformas de streaming o archivos culturales: a partir del análisis del audio, el modelo produce captions en coreano e inglés que pueden acompañar a cada pista. La model card incluye un flujo de ejemplo en el que el análisis de este modelo se pasa a Gemma 4 para redactar la caption final, lo que indica que el modelo está pensado como componente de un pipeline más amplio.

- Investigación musicológica asistida: el modelo responde preguntas sobre 장단, 조, tempo y atmósfera, lo que puede servir de apoyo a investigadores que necesiten una primera clasificación rápida de grabaciones antes de un análisis manual detallado.

- Transcripción de letras de canciones tradicionales: la tarea de ASR sobre canto obtiene un CER de 39,45 frente a 137,21 del modelo base, lo que lo hace útil para digitalizar repertorios vocales y generar subtítulos o transcripciones aproximadas.

- Preservación y divulgación del patrimonio cultural: la identificación de región y de género del intérprete permite enriquecer fichas de archivo y facilitar búsquedas por procedencia geográfica o tipo de voz, algo relevante para museos, universidades y organismos culturales.

- Docencia y aplicaciones educativas: el modelo puede emplearse en herramientas que expliquen al usuario qué instrumento suena o a qué región pertenece una melodía, con respuestas en coreano o inglés según el público.

- Moderación y organización de contenido generado por usuarios: en plataformas que reciban subidas de audio, el modelo puede clasificar automáticamente si una pieza pertenece al repertorio de música tradicional coreana y etiquetarla en consecuencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base sin ajuste (zero-shot) con esta versión ajustada. La evaluación sigue el código del paper de MiDashengLM; la métrica FENSE en coreano emplea un modelo de frases multilingüe.

| Tarea | Métrica | MiDashengLM-7B (base) | Este modelo |
|---|---|---|---|
| Music Captioning (inglés) | FENSE | 17,11 | 46,91 |
| Music Captioning (coreano) | FENSE | 41,56 | 68,11 |
| Clasificación de instrumento musical | ACC | 0,90 | 86,20 |
| Clasificación de género musical | ACC | 0,00 | 58,50 |
| Music QA (opción múltiple) | ACC | 37,30 | 68,90 |
| Audio Tagging (multiobjetivo) | mAP | 39,61 | 51,33 |
| Reconocimiento de género del intérprete | ACC | 89,88 | 96,76 |
| Verificación de hablante | ACC | 53,60 | 87,10 |
| Identificación de región | ACC | 0,35 | 86,51 |
| ASR (letra) | CER | 137,21 | 39,45 |
| Audio QA (abierto) | FENSE | 64,88 | 91,37 |

La model card incluye además una tabla de referencia con los resultados del modelo base sobre los conjuntos de datos del paper original (MusicCaps, NSynth, FMA, MuChoMusic, FSD50K, VoxCeleb, AISHELL-2, MusicQA). El propio autor advierte que esos datos no son directamente comparables con la tabla anterior porque proceden de conjuntos distintos.

Throughput medido con audio de 30 segundos, 100 tokens nuevos, en una GPU H200 con bf16:

| Tamaño de lote | 1 | 8 | 64 | 512 |
|---|---|---|---|---|
| Muestras por segundo | 0,39 | 2,98 | 14,21 | 21,15 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB según la model card (pesos en bf16). Con cuantización a 8 bits podría reducirse a unos 8-9 GB y a 4 bits a unos 5-6 GB, aunque el autor no documenta estas opciones.
- GPU recomendadas: el rendimiento se midió en una NVIDIA H200. Para uso en producción se recomienda A100 (40/80 GB) o H100/H200.
- Compatibilidad con GPU de consumo: con 16 GB en bf16 cabe en una RTX 4090 (24 GB) y en una RTX 4080 (16 GB) al límite. En GPUs de 8-12 GB sería necesario recurrir a cuantización, no documentada oficialmente.
- Opciones de despliegue: la model card solo documenta el uso mediante transformers con trust_remote_code y AutoModelForCausalLM. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo. El flujo de ejemplo sí usa vLLM, pero únicamente para servir Gemma 4 como componente auxiliar del pipeline de captioning.
- Latencia y throughput: 0,39 muestras por segundo con lote de 1 y 21,15 con lote de 512 en H200 (audio de 30 segundos, 100 tokens nuevos). El requisito de audio es de 16 kHz mono, con una duración máxima efectiva de 30 segundos (si el audio es más largo se recortan los primeros 30 segundos).
- El pipeline de captioning completo con Gemma 4 31B requiere además unos 86 GB de VRAM para el servidor auxiliar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xriverAI/midashenglm-7b-kculture | 8,3 mil millones | No disponible | Música tradicional coreana (audio-texto) | CC BY-SA 4.0 | Hugging Face |
| mispeech/midashenglm-7b-0804-bf16 | 8,3 mil millones (aproximado) | No disponible | Comprensión de audio general | No disponible en la información proporcionada | Hugging Face |
| Modelos de audio-texto generalistas de tamaño similar (Qwen-Audio, SALMONN, etc.) | Variable | Variable | Audio general, sin especialización en gugak | Variable | No disponible en la información proporcionada |

La comparación más directa y documentada es con el modelo base MiDashengLM-7B, del que este modelo hereda arquitectura y tamaño. La diferencia fundamental es el ajuste LoRA sobre música tradicional coreana, que mejora todas las tareas evaluadas en el dominio. No se dispone de datos de benchmarks que permitan comparar esta versión con otros modelos de audio-texto especializados en música, por lo que esa comparación se indica como no disponible.

## Limitaciones y advertencias

- El modelo tiende a responder con letra e información sobre el género del intérprete incluso en piezas puramente instrumentales, según reconoce el autor.
- Puede inventar nombres de escuelas o estilos musicales y títulos de canciones que no se corresponden con la realidad (alucinación documentada en las captions).
- La ventana de audio efectiva es de 30 segundos: los fragmentos más largos se recortan y se pierde el resto de la pieza.
- El modelo está especializado en música tradicional coreana; su rendimiento fuera de ese dominio no se documenta y probablemente sea inferior al del modelo base.
- Solo se declaran los idiomas coreano e inglés; no hay soporte documentado de castellano ni de otras lenguas.
- La licencia CC BY-SA 4.0 permite uso comercial y modificación con atribución, pero obliga a redistribuir las obras derivadas bajo la misma licencia. Los datos de entrenamiento (audio y captions) no se incluyen en el repositorio.
- El uso requiere trust_remote_code=True, lo que implica ejecutar código personalizado del autor; conviene revisarlo antes de desplegar en producción.
- El flujo de captioning de ejemplo depende de Gemma 4, que se rige por su propia licencia (Gemma 4 License) y no por la CC BY-SA 4.0 del modelo principal.
- La model card no documenta sesgos específicos ni evaluaciones de robustez fuera del dominio gugak.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xriverAI/midashenglm-7b-kculture
- Modelo base: https://huggingface.co/mispeech/midashenglm-7b-0804-bf16
- Paper de MiDashengLM: https://arxiv.org/abs/2508.03983
- Paper de la métrica FENSE: https://arxiv.org/abs/2110.04684
- Repositorio GitHub de Xiaomi Research: https://github.com/xiaomi-research/dasheng-lm
- Gemma 4 (usado en el ejemplo de captioning): https://huggingface.co/google/gemma-4-31B-it
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/deed.ko
