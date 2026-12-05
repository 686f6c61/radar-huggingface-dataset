# touati-kamel/Hadra-TTS-xtts

## Resumen

Hadra-TTS XTTS-v2 es un modelo de síntesis de voz (text-to-speech) y clonación de voz basado en Coqui XTTS-v2, ajustado mediante fine-tuning por el usuario touati-kamel para el árabe argelino coloquial (Darja) y sus patrones característicos de code-switching con el francés magrebí. El modelo parte de la arquitectura XTTS-v2, que combina un Transformer causal (GPT) como generador de tokens acústicos, un Perceiver Resampler para la condicionamiento del hablante y un vocoder neuronal HiFi-GAN, con aproximadamente 1.800 millones de parámetros.

El problema que aborda es la escasez de sistemas TTS de calidad para dialectos árabes magrebíes, que habitualmente quedan mal cubiertos por los modelos entrenados en árabe estándar moderno (MSA). El ajuste se realizó sobre el corpus OddAdmix Algerian Speech Corpus, con 10.000 clips de estudio y pódcast, e incorpora tres personas vocales precondicionadas (Kahwa, Rawi y Loubna) además de soporte de clonación zero-shot a partir de 3-10 segundos de audio de referencia.

Es relevante por su enfoque específico en fonología argelina (consonantes regionales como la oclusiva velar sonora /g/ y la oclusiva uvular /q/), por el tratamiento explícito del code-switching árabe-francés y por incluir un normalizador de ortografía Darja para evitar el colapso de tokens desconocidos en el vocabulario BPE de XTTS-v2. La licencia es Coqui Public Model License (CPML 1.0.0), heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Coqui XTTS-v2: Transformer causal (GPT) + Perceiver Resampler + vocoder HiFi-GAN |
| Parámetros totales | ~1.800 millones (~1,8 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud se mide en caracteres de texto y segundos de audio, no en tokens de contexto) |
| Tipos de cuantización | no disponible (entrenamiento en FP32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Árabe argelino (Darja, `arq`) y árabe (`ar`); code-switching con francés |
| Licencia | Coqui Public Model License 1.0.0 (CPML 1.0.0), licencia `other` |
| Formato de pesos | `model.pth` (PyTorch) + `config.json` + `vocab.json`; audio de salida WAV 16-bit mono PCM a 24.000 Hz |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura XTTS-v2 de Coqui: un Transformer causal autorregresivo que predice tokens acústicos a partir de texto tokenizado por BPE, condicionado por latentes de hablante obtenidos mediante un Perceiver Resampler a partir de audio de referencia, y un vocoder HiFi-GAN que convierte los tokens acústicos en forma de onda. El procesamiento interno de audio se realiza a 22.050 Hz y la salida se reescala a 24.000 Hz (16-bit mono PCM).

El fine-tuning se ejecutó en precisión FP32 completa (según la model card, para eliminar divergencias de pérdida NaN y estabilizar la convergencia de la entropía cruzada), con un tamaño de lote efectivo de 126 (lote físico de 1 con 126 pasos de acumulación de gradientes), tasa de aprendizaje de 5,0e-6 con optimizador AdamW y 10 épocas completadas sobre dos GPU NVIDIA Tesla T4. El corpus de entrenamiento principal es el OddAdmix Algerian Speech Corpus, con 10.000 clips curados de estudio y pódcast de las colecciones Kahwa, Rawi y Loubna. La model card no documenta el uso de RLHF ni DPO. Como innovación destacable, se incluye un normalizador de ortografía Darja que mapea variantes de letras (گ, ݣ, ڨ a ق; ڤ a ف; پ a ب) para alinear la entrada con el vocabulario BPE de XTTS-v2 y evitar el colapso de tokens `[UNK]`.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe argelino coloquial y árabe, con fonología magrebí auténtica.
- Clonación de voz zero-shot a partir de 4-8 segundos de audio de referencia limpio (WAV 16-bit mono, 22.050 Hz recomendado o 24.000 Hz).
- Tres personas vocales precondicionadas: Kahwa (presentador energético, cadencia urbana costera, /g/ velar), Rawi (narrador clásico, ritmo de narración larga, /q/ uvular) y Loubna (voz femenina clara, ritmo equilibrado, orientada a contenido educativo y documental).
- Manejo de code-switching árabe-francés (préstamos y frases en francés dentro del discurso Darja).
- Normalización de ortografía Darja previa a la tokenización para preservar la pronunciación dialectal.
- Síntesis multi-hablante mediante latentes de condicionamiento por voz.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Audiolibros y narración de historias en Darja: la persona Rawi está optimizada para narración de formato largo y ritmo clásico, lo que permite generar capítulos completos con una voz consistente a partir de una referencia de 4-8 segundos.
- Pódcasts y contenido conversacional: la persona Kahwa reproduce la cadencia urbana costera y la articulación de /g/, adecuada para magazines, entrevistas simuladas y contenido de actualidad dirigido a audiencia argelina.
- Contenido educativo y documental: la persona Loubna, con ritmo equilibrado y dicción clara, sirve para materiales formativos, cursos y narración documental en árabe argelino.
- Localización de contenidos para el Magreb: doblaje o sustitución de voz en vídeos y aplicaciones dirigidos a Argelia, incluyendo segmentos con préstamos franceses habituales en el habla cotidiana.
- Asistentes de voz y atención al cliente regional: síntesis de respuestas en Darja con clonación de una voz corporativa concreta, usando el pipeline nativo con latentes precalculados para reducir la latencia por petición.
- Accesibilidad y lectura de textos: conversión de texto a voz para usuarios argelinos, con la posibilidad de clonar la voz del propio usuario a partir de una muestra corta.
- Preservación lingüística y archivo: generación de material sonoro en Darja con voces controladas para proyectos de documentación dialectal.

## Benchmarks y rendimiento

La model card declara métricas de evaluación (RTF, energía de formantes del habla y centroide espectral) y enlaza un panel interactivo de benchmarks, pero no se han publicado los valores numéricos en la información disponible.

| Métrica | Resultado |
|---|---|
| RTF (real-time factor) | no disponible |
| Energía de formantes del habla | no disponible |
| Centroide espectral | no disponible |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~1,8 B parámetros; en FP32 los pesos ocupan aproximadamente 7,2 GB, por lo que se recomienda al menos 8-10 GB de VRAM para inferencia en FP32 y margen para el vocoder y los latentes de condicionamiento.
- GPU recomendadas: NVIDIA Tesla T4 (usadas en el entrenamiento), RTX 3090, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti/3070 en adelante); en 6 GB puede ser ajustado según el lote y la longitud de la secuencia.
- Opciones de despliegue: librería Coqui TTS (`TTS.api`), pipeline nativo PyTorch con `Xtts` y `XttsConfig`, y servidores de inferencia compatibles con Coqui. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no están orientadas a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles; la model card menciona RTF como métrica pero no publica su valor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadra-TTS XTTS-v2 | ~1,8 B | Darja argelino, árabe, code-switching francés | Sí (4-8 s de referencia) | CPML 1.0.0 | Hugging Face (touati-kamel/Hadra-TTS-xtts) |
| Coqui XTTS-v2 (base) | ~1,8 B | 17 idiomas, incluido árabe estándar | Sí | CPML 1.0.0 | Hugging Face (coqui/XTTS-v2) |
| Alternativas TTS multilingües de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros sistemas TTS específicos para dialectos magrebíes no está disponible en la información proporcionada. Frente al XTTS-v2 base, Hadra-TTS aporta ajuste específico en Darja, personas vocales argelinas y normalización ortográfica dialectal, a costa de un alcance idiomático más reducido.

## Limitaciones y advertencias

- El alcance idiomático es limitado: está ajustado para Darja argelino y árabe, con code-switching francés; el rendimiento en otros dialectos árabes o idiomas no está documentado.
- Riesgo de alucinación acústica y artefactos en la síntesis, especialmente con texto fuera de distribución o con ortografía no normalizada; la model card recomienda aplicar el normalizador Darja antes de la tokenización.
- La clonación de voz exige audio de referencia limpio (sin ruido, música ni silencios largos) de 4-8 segundos; referencias de mala calidad degradan el resultado.
- La licencia CPML 1.0.0 impone restricciones para uso comercial; es necesario revisar los términos en el enlace de licencia antes de desplegar en producción.
- No se documentan evaluaciones de sesgo, robustez ni seguridad; el modelo puede reproducir sesgos presentes en el corpus OddAdmix.
- El entrenamiento se realizó en 10 épocas sobre dos T4, lo que limita la evidencia sobre estabilidad y calidad en dominios muy alejados del corpus (estudio y pódcast).
- El uso de clonación de voz plantea riesgos de suplantación y requiere consentimiento explícito de la persona cuya voz se clona y cumplimiento normativo.
- El repositorio ocupa 28,3 GB, lo que implica requisitos de almacenamiento considerables para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/touati-kamel/Hadra-TTS-xtts
- Panel de benchmarks: https://hadra-xtts-benchmark.netlify.app
- Modelo base: https://huggingface.co/coqui/XTTS-v2
- Licencia CPML: https://coqui.ai/cpml
- Dataset Kahwa: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset Rawi: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
- Dataset Loubna: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
