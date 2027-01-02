# zooai/zen-musician

## Resumen

Zen Musician (edición Zoo Labs Foundation, publicada bajo el identificador `zooai/zen-musician`) es un modelo de generación de música a partir de texto y letra, correspondiente a la etapa 1 del pipeline YuE. Lo desarrolla Hanzo AI junto con la Zoo Labs Foundation como distribución de investigación abierta derivada del modelo canónico `zenlm/zen-musician`, a su vez un reempaquetado de `m-a-p/YuE-s1-7B-anneal-en-cot` del equipo M-A-P. No se han entrenado pesos desde cero: el repositorio redistribuye el modelo original con la misma arquitectura y pesos.

Técnicamente es un transformer de tipo LlamaForCausalLM con 6.224.613.376 parámetros (etiquetado como 7B), 32 capas, dimensión oculta 4096 y un vocabulario de 83.968 tokens característico de YuE. Genera la representación intermedia de la canción (tokens de audio/letra) que después debe procesar el modelo de etapa 2, `m-a-p/YuE-s2-1B-general`, para producir audio final; no es, por tanto, un generador de audio autónomo.

Su relevancia radica en que ofrece una distribución Apache 2.0 de un modelo de música abierto con pesos en safetensors y compatibilidad con transformers y text-generation-inference, orientada a investigación colectiva y evolución federada en zoo.network. El repositorio ocupa 12,5 GB y, en el momento de la consulta, no registraba descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), 32 capas, dimensión oculta 4096 |
| Parametros totales | 6.224.613.376 (etiquetado como 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (los pesos se distribuyen en safetensors; admite cuantización posterior con herramientas estándar de llama.cpp/AWQ/GPTQ, aunque no se documenta) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 12,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama (`LlamaForCausalLM`) con 32 capas y dimensión oculta 4096, y emplea el vocabulario de 83.968 tokens propio de YuE, diseñado para tokenizar tanto texto/letra como representaciones de audio. Corresponde a la etapa 1 del pipeline YuE: dado un prompt textual y una letra, genera la secuencia intermedia (tokens de audio en el espacio de codecs) que la etapa 2 (`m-a-p/YuE-s2-1B-general`, 1B parámetros) convierte en audio.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que Zen no entrenó pesos desde cero y que este repositorio es un reempaquetado de `m-a-p/YuE-s1-7B-anneal-en-cot`; por tanto, las innovaciones técnicas (anotación de cadena de pensamiento en la variante "anneal-en-cot", tokenización musical de YuE) proceden del proyecto YuE original y no se detallan aquí.

## Capacidades

- Generación de música a partir de texto y letra (text-to-music / lyrics-to-song), como etapa 1 del pipeline YuE.
- Generación de texto autoregresiva estándar al ser un LlamaForCausalLM (capacidad derivada de la arquitectura, no documentada específicamente para este uso).
- Procesamiento de prompts largos con letra estructurada (etiquetas de sección tipo `[verse]`, `[chorus]`, etc., propias de YuE), aunque la longitud de contexto no está especificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language: en` de la model card.
- Capacidad especial: requiere emparejarse con el modelo de etapa 2 para obtener audio reproducible; la etapa 1 por sí sola no produce un archivo de audio final.

## Casos de uso

- Composición asistida de canciones a partir de letra: un usuario proporciona la letra y un estilo en texto, el modelo genera la representación musical intermedia y la etapa 2 la convierte en audio; útil para prototipado rápido de demos.
- Generación de música de fondo para vídeo o podcast: prompts descriptivos de género, tempo y estado de ánimo producen pistas instrumentales o con voz (en inglés), integrables en pipelines de producción de contenido.
- Investigación en generación musical: distribución Apache 2.0 que permite experimentar con el pipeline YuE sin restricciones de licencia, explorar el espacio latente de tokens de audio y comparar variantes.
- Evolución federada en zoo.network: el modelo está pensado para investigación colectiva y ajuste fino distribuido; sirve como base para que distintos nodos contribuyan mejoras.
- Prototipado de aplicaciones de karaoke o letras cantadas: dado que YuE acepta letra y etiquetas de estructura, permite generar versiones cantadas de letras existentes.
- Educación y divulgación en música generativa: su licencia permisiva y su formato estándar (safetensors + transformers) facilitan su uso en cursos y talleres sobre modelos generativos de audio.
- Integración en servicios de inferencia: compatible con text-generation-inference y endpoints compatible, lo que permite desplegarlo detrás de una API HTTP estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors ocupan alrededor de 12,5 GB (6.224 millones de parámetros a 16 bits). Para inferencia en fp16 se necesitan aproximadamente 13–14 GB de VRAM, más el espacio del KV-cache, que depende de la longitud de contexto no especificada.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM, por ejemplo A100 40/80 GB, H100 80 GB o RTX 4090 (24 GB) para el modelo en precisión nativa.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) en fp16; en tarjetas de 16 GB (RTX 4080, A4000) con cuantización de 8 bits; en GPUs de 8–12 GB solo con cuantización de 4 bits, que no está documentada oficialmente en la model card.
- Opciones de despliegue: transformers, text-generation-inference (el repo está marcado como `text-generation-inference` y `endpoints_compatible`). llama.cpp o Ollama podrían funcionar tras conversión a GGUF, si bien no se documenta soporte explícito para esta arquitectura especializada de YuE.
- Latencia y throughput estimados: no disponibles. Además, debe sumarse el coste de la etapa 2 (`m-a-p/YuE-s2-1B-general`) para obtener el audio final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-musician (este) | 6.224.613.376 | No disponible | Text-to-music, etapa 1 YuE | Apache 2.0 | Hugging Face (zooai) |
| zenlm/zen-musician (canónico) | 6.224.613.376 (misma arquitectura) | No disponible | Text-to-music, etapa 1 YuE | Apache 2.0 (según derivación) | Hugging Face (zenlm) |
| m-a-p/YuE-s1-7B-anneal-en-cot | Etiquetado 7B | No disponible | Text-to-music, etapa 1 YuE | Apache 2.0 | Hugging Face (m-a-p) |
| m-a-p/YuE-s2-1B-general | 1B | No disponible | Etapa 2: audio a partir de tokens de la etapa 1 | Apache 2.0 | Hugging Face (m-a-p) |

El modelo es, en la práctica, el mismo conjunto de pesos que `m-a-p/YuE-s1-7B-anneal-en-cot`, redistribuido; la diferencia con el original se limita al empaquetado, la atribución y la gobernanza (Zoo Labs Foundation). No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo nuevo: no aporta mejoras sobre `m-a-p/YuE-s1-7B-anneal-en-cot`; cualquier limitación del original aplica igualmente.
- Dependencia obligatoria de la etapa 2: requiere `m-a-p/YuE-s2-1B-general` para generar audio; la etapa 1 sola no produce un archivo utilizable.
- Idioma: únicamente inglés según `language: en`; la letra en otros idiomas no está soportada oficialmente.
- Riesgo de alucinación y artefactos: como modelo generativo de audio, puede producir letras incoherentes, melodías repetitivas o audio con artefactos; no se documenta ningún control de calidad.
- Sesgos: los sesgos del corpus de música de entrenamiento (estilos, géneros y voces dominantes) se heredan del modelo original; no se documenta análisis de sesgos.
- Longitud de contexto: no especificada, lo que complica planificar canciones de larga duración y el dimensionado del KV-cache.
- Licencia: Apache 2.0 permite uso comercial, pero exige conservar avisos de atribución a M-A-P; la model card incluye un archivo NOTICE que debe respetarse.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta: sin validación comunitaria observada, por lo que conviene contrastar la integridad de los pesos frente al original.
- Colisión de etiquetas en el Hub: el repositorio aparece con `pipeline_tag: text-to-audio` pero etiquetas `text-generation` y `text-to-music`, lo que indica una categorización mixta que puede afectar a herramientas que filtren por pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen-musician
- Modelo canónico: https://huggingface.co/zenlm/zen-musician
- Modelo base original (etapa 1): https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot
- Modelo de etapa 2: https://huggingface.co/m-a-p/YuE-s2-1B-general
- Repositorio GitHub de YuE: https://github.com/multimodal-art-projection/YuE
- Colección Zen Musician: https://huggingface.co/collections/zenlm/zen-musician-music-generation
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo AI: https://hanzo.ai
- Red de evolución federada: https://zoo.network
