# TypeWhisper/cohere-transcribe-2-metal

## Resumen

Cohere Transcribe 2.0 Metal es una versión cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por TypeWhisper para su motor de inferencia Metal en Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución en formato de paquete propietario del motor (versión 1, tipo `typewhisper-cohere-metal-package`) que contiene los pesos ya cuantizados para ejecutarse en la GPU de Macs con macOS 26 o superior. El autor original del modelo base es CohereLabs; el empaquetado y la cuantización corren a cargo de TypeWhisper.

El modelo resuelve transcripción de voz a texto multilingüe con 2.102 millones de parámetros (aproximadamente 2,1 mil millones) y soporte para 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano. La relevancia de esta ficha radica en que documenta un artefacto de despliegue optimizado para hardware de consumo de Apple, con una tasa de error de palabra (WER) declarada del 4,98 % en un benchmark propio de 5.010 clips en 7 idiomas y un rendimiento de unas 220 veces tiempo real en un M5 Pro.

La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial. El repositorio ocupa 2,2 GB y las descargas y likes registrados en el momento de la consulta son cero, lo que indica que es una publicación reciente (creada el 9 de diciembre de 2026) y de nicho, orientada exclusivamente al ecosistema TypeWhisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle (modelo ASR con encoder, decoder, cross-attention, cabezas CTC y de límites de palabra, según los tensores descritos en la model card) |
| Parametros totales | 2.102.215.033 (~2,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decoder: 4 bits en grupos de 64 con escala fp16 y mínimo por grupo; cabeza de salida: 4 bits en grupos de 128 (conserva filas de embedding en bf16 para desempates); encoder y claves/valores de cross-attention: int8 con una escala fp32 por fila; resto de tensores (norms, convoluciones, embeddings, cabezas CTC y de límites de palabra) sin cuantizar |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (paquete `typewhisper-cohere-metal-package`, versión 1); el resto de archivos son copias sin modificar de la revisión fuente |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la estructura de tensores que se cuantizan: un encoder, un decoder con matrices de proyección, cross-attention con claves y valores propios, una cabeza de salida y cabezas auxiliares CTC y de límites de palabra. Esta combinación es coherente con un modelo de reconocimiento del habla de tipo encoder-decoder con atención, pero no se especifica si emplea transformers estándar, conformer u otra variante. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación no está en el entrenamiento sino en el empaquetado para inferencia: la cuantización se aplica solo a las matrices del camino más rápido del motor Metal, con esquemas diferenciados por tipo de tensor (4 bits para decoder y cabeza de salida, int8 para encoder y cross-attention) y conservando los tensores sensibles a precisión en su tipo original. Los metadatos del archivo nombran el formato, la revisión fuente y, para cada matriz cuantizada, su tensor de origen. No se documentan técnicas como decodificación especulativa o attention lineal.

## Capacidades

- Transcripción de voz a texto (ASR) en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Detección de límites de palabra mediante una cabeza dedicada, útil para alineación y segmentación temporal.
- Salida CTC como cabeza auxiliar, según los tensores descritos en la model card.
- Ejecución en GPU de Apple Silicon mediante el motor Metal de TypeWhisper, con requisito de macOS 26 o superior.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento; es un modelo exclusivamente de transcripción.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo transcribe en tiempo real la voz del usuario y la inserta en el campo de texto activo, aprovechando el rendimiento de unas 220 veces tiempo real en M5 Pro para ofrecer latencia baja en dictados cortos.
- Transcripción de reuniones y grabaciones largas: al ejecutarse localmente en el Mac, permite procesar audio confidencial sin enviarlo a la nube, con la ventaja de privacidad que destaca el propio proyecto TypeWhisper.
- Subtitulado y generación de actas en varios idiomas: con soporte para 14 idiomas, se puede usar para transcribir contenido en inglés, español, alemán, japonés o árabe y generar texto base para subtítulos o resúmenes posteriores.
- Automatización de flujos de trabajo con texto dictado: TypeWhisper permite encadenar la transcripción con flujos de procesamiento de texto reutilizables, de modo que el modelo actúa como primer eslabón de un pipeline de productividad.
- Investigación en ASR multilingüe: al ser un paquete cuantizado con licencia Apache-2.0, sirve para reproducir el benchmark declarado y comparar el impacto de la cuantización 4 bits/int8 frente al modelo base en precisión y velocidad.
- Despliegue en entornos con hardware Apple estandarizado: organizaciones que ya usan Macs pueden distribuir la aplicación y el paquete sin depender de GPUs NVIDIA ni de servicios en la nube, simplificando el aprovisionamiento.
- Accesibilidad: transcripción de voz a texto para usuarios con dificultades de escritura, integrada en el sistema operativo mediante la aplicación de escritorio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del benchmark propio de TypeWhisper, no comparables directamente con benchmarks académicos estándar como MMLU o HumanEval (no aplicables a un modelo ASR).

| Metrica | Resultado | Condiciones |
|---|---|---|
| WER | 4,98 % | Benchmark TypeWhisper de 5.010 clips en 7 idiomas, con este paquete cuantizado |
| Velocidad de transcripción | ~220x tiempo real | Conjunto `speed-en-v1` del benchmark, en un M5 Pro |
| Velocidad de referencia | 68x tiempo real | CrispASR con el GGUF Q5_K, en el mismo conjunto |

No se han publicado resultados de benchmarks académicos estándar (por ejemplo, LibriSpeech o Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM/espacio: el paquete ocupa 2,15 GB según la model card (2,2 GB de repositorio); al ejecutarse en memoria unificada de Apple Silicon, el consumo de memoria del sistema será del orden de esa cifra más el overhead del motor.
- GPU recomendadas: Apple Silicon con soporte Metal y macOS 26 o superior; el rendimiento medido se obtuvo en un M5 Pro.
- ¿Cabe en GPU de consumo? Sí, en Macs con Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD en esta publicación.
- Opciones de despliegue: exclusivamente el motor Metal de TypeWhisper (formato de paquete propietario versión 1). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 220 veces tiempo real en M5 Pro sobre el conjunto `speed-en-v1`; no se publican latencias absolutas por clip ni throughput en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/despliegue | Rendimiento declarado |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Metal (este) | ~2,1 mil millones | No disponible | 14 | Apache-2.0 | safetensors cuantizado, motor Metal de TypeWhisper | 4,98 % WER; ~220x tiempo real en M5 Pro |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2,1 mil millones | No disponible | 14 | Apache-2.0 | safetensors sin cuantizar | No disponible en la información proporcionada |
| CrispASR con GGUF Q5_K | No disponible | No disponible | No disponible | No disponible | GGUF Q5_K | 68x tiempo real en el mismo conjunto |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper large-v3) en la información proporcionada, por lo que la comparativa se limita a las alternativas mencionadas en la model card.

## Limitaciones y advertencias

- El paquete está diseñado exclusivamente para el motor Metal de TypeWhisper; no es un checkpoint genérico cargable en frameworks estándar sin conversión, a pesar de usar safetensors.
- Requiere macOS 26 o superior y hardware Apple Silicon; no hay soporte documentado para otras plataformas en esta publicación.
- La cuantización agresiva (4 bits en decoder y cabeza de salida) puede degradar la precisión frente al modelo base en dominios o idiomas poco representados; el WER de 4,98 % corresponde a un benchmark propio y no a una evaluación independiente.
- No se documentan sesgos conocidos, pero al ser un modelo ASR multilingüe es esperable un rendimiento desigual entre idiomas; la información disponible no desglosa el WER por idioma.
- Riesgo de alucinación en segmentos con ruido, silencios o audio de baja calidad, inherente a los modelos ASR; no se han publicado tasas de inserción de texto espurio.
- La licencia Apache-2.0 permite uso comercial, pero el formato de paquete y el motor de ejecución pertenecen a TypeWhisper; conviene revisar los términos de la aplicación antes de redistribuir.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre la longitud máxima de audio procesable ni sobre el comportamiento en conversaciones con múltiples hablantes (diarización).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TypeWhisper/cohere-transcribe-2-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Sitio oficial de TypeWhisper: https://www.typewhisper.com/en/
- Organización TypeWhisper en GitHub: https://github.com/TypeWhisper
- TypeWhisper para Windows (GitHub): https://github.com/TypeWhisper/typewhisper-win
- Documentación de instalación en Windows: https://www.typewhisper.com/en/docs/windows/installation/
- Ficha en Microsoft Store: https://apps.microsoft.com/detail/9pf42zcr0jr0
