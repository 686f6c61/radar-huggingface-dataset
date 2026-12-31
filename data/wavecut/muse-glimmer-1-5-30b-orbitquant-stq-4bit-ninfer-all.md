# WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all

## Resumen

Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all es una cuantización de 4 bits del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario WaveCut. El paquete integra en un único archivo de 15,92 GiB (17,1 GB de repositorio) el modelo de texto cuantizado, la torre de visión y el modelo borrador DFlash2 empleado para decodificación especulativa, lo que permite ejecutar inferencia multimodal (texto, imagen y vídeo) con un único artefacto.

La cuantización se ha realizado con OrbitQuant sobre los pesos BF16 originales de Meta (no sobre otra cuantización previa) y utiliza STQ, el formato de pesos con codificación trellis del proyecto sushi. El modelo de texto promedia 4 bits por peso y ocupa 14,3 GB; el autor reporta una divergencia KL de 0,029 frente al modelo original, más cercana que la versión oficial de 4 bits de Meta (0,011 con 2,1 GB más) y que UD-Q4_K_XL de Unsloth (0,043 con 1,4 GB más).

Su relevancia radica en que comprime un modelo multimodal de 30B en un espacio apto para GPU de consumo de 24 GB (18,6 GiB con imágenes, borrador y 65.536 tokens de contexto), a costa de depender de un runtime específico: NInfer-all, que no es compatible con vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal texto-imagen-video; cuantizacion STQ con codificacion trellis) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536`) |
| Tipos de cuantizacion | 4 bits por peso de media (STQ / OrbitQuant); existe una variante de 3,3 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (archivo único de 15,92 GiB) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal que procesa texto, imágenes y vídeo. Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: los pesos se derivaron directamente de los BF16 originales de Meta mediante OrbitQuant, el cuantizador del autor, y se almacenan en STQ, el formato de pesos con codificación trellis del proyecto sushi.

El paquete incluye tres componentes comprimidos: el modelo de texto (14,3 GB, ~4 bits por peso), la torre de visión y DFlash2, el modelo borrador de la release original que habilita decodificación especulativa. El autor indica que la cuantización se evaluó frente a nueve versiones alternativas midiendo la divergencia KL de las respuestas del propio modelo respecto al original, obteniendo 0,029 para esta versión de 4 bits. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto, imagen y vídeo (pipeline `image-text-to-text`).
- Razonamiento configurable: la API expone el parámetro `reasoning_effort` (por ejemplo, `"low"`), lo que sugiere modos de razonamiento ajustables.
- Decodificación especulativa mediante DFlash2, el modelo borrador incluido en el archivo, para acelerar la generación.
- Servidor compatible con la API de chat completions de estilo OpenAI (`/v1/chat/completions`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPU de consumo: con 18,6 GiB de memoria para imágenes, borrador y 65.536 tokens de contexto, el modelo cabe en una tarjeta de 24 GB, lo que permite análisis de imágenes y vídeo en estaciones de trabajo locales sin GPU de datacenter.
- Descripción y análisis de vídeo: el modelo lee vídeo además de imagen, por lo que puede emplearse para resumir clips, extraer eventos o generar descripciones indexables en pipelines de catalogación de archivos.
- Asistentes de documentación técnica con imágenes: al combinar contexto de 65.536 tokens con entrada de imagen, puede responder preguntas sobre capturas de pantalla, diagramas de arquitectura o documentación escaneada en conversaciones multi-turno.
- Despliegue de bajo coste en servidor propio: el runtime NInfer-all ofrece un servidor HTTP con API compatible con OpenAI, de modo que se puede sustituir una API en la nube por un endpoint local con una sola GPU de 24 GB.
- Prototipado de aplicaciones de visión por computador con LLM: el formato de archivo único y el comando de descarga con `hf` simplifican la distribución del modelo a equipos de desarrollo, reduciendo el tiempo de puesta en marcha.
- Evaluación de cuantizaciones: por su métrica de divergencia KL publicada, es útil como referencia para comparar el impacto de distintas cuantizaciones de 4 bits en un modelo multimodal de 30B antes de decidir una versión para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización frente al modelo original:

| Version | Divergencia KL | Tamano del modelo de texto |
|---|---|---|
| OrbitQuant STQ 4 bits (esta version) | 0,029 | 14,3 GB |
| Release oficial de Meta en 4 bits | 0,011 | 16,4 GB (2,1 GB mas) |
| Unsloth UD-Q4_K_XL | 0,043 | 15,7 GB (1,4 GB mas) |
| OrbitQuant STQ 3,3 bits | ~3x el error de la version de 4 bits | 11,7 GB (2,6 GB menos) |

## Requisitos de hardware

- VRAM estimada: 18,6 GiB de memoria de GPU con imágenes, modelo borrador DFlash2 y 65.536 tokens de contexto; el modelo de texto por sí solo ocupa 14,3 GB.
- GPU recomendadas: cualquier GPU con 24 GB de VRAM o más; el autor menciona explícitamente una tarjeta de 24 GB como objetivo. Para tarjetas de 16 GB recomienda la variante de 3,3 bits del mismo autor.
- Compatibilidad CUDA: el runtime ofrece imágenes Docker para CUDA 13.4 y CUDA 12.9 (esta última para Pascal y Volta), lo que indica soporte de GPU antiguas.
- Opciones de despliegue: exclusivamente NInfer-all (2026-12-27.18 o posterior), disponible para Linux y Windows, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit (esta ficha) | 30B | 65.536 | 14,3 GB (texto) | Apache 2.0 | NInfer-all |
| Muse Glimmer 1.5 30B, release 4 bits de Meta | 30B | no disponible | 16,4 GB (texto) | no disponible | no disponible |
| Muse Glimmer 1.5 30B UD-Q4_K_XL (Unsloth) | 30B | no disponible | 15,7 GB (texto) | no disponible | llama.cpp y derivados |
| Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit | 30B | 65.536 | 11,7 GB (texto) | Apache 2.0 | NInfer-all |

La comparativa se limita a versiones cuantizadas del mismo modelo base, ya que la información disponible no incluye modelos de otros fabricantes con los que contrastar. La ventaja de esta versión es el menor tamaño con menor divergencia KL que las alternativas de 4 bits; la desventaja es la dependencia de NInfer-all frente a runtimes ampliamente adoptados como llama.cpp.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el archivo `.ninfer` no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue al mantenimiento de un runtime de un solo desarrollador.
- Divergencia KL de 0,029 frente al original: aunque es la mejor de las versiones comparadas por tamaño, la cuantización introduce desviaciones en las probabilidades predichas que pueden afectar a tareas sensibles a la precisión.
- Proyecto con financiación incierta: el autor solicita patrocinadores a largo plazo porque paga las GPU de desarrollo de su bolsillo, lo que supone un riesgo para la continuidad del soporte.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta cuantización.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta, cuya licencia no se detalla en la información disponible.
- Uso comercial en producción: la combinación de licencia Apache 2.0 con un runtime específico exige revisar la licencia de NInfer-all y la del modelo base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all
- Archivo de pesos: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-ninferall-v4.ninfer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante de 3,3 bits: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-27.18
- Guia de Muse Glimmer en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#orbitquant-stq
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor: https://selit.ski/#contact
