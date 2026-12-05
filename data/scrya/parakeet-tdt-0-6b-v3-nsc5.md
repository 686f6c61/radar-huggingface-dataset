# Scrya/parakeet-tdt-0.6b-v3-nsc5

## Resumen

Parakeet-TDT-0.6B-v3-nsc5 es un modelo de reconocimiento automático del habla (ASR) especializado en inglés de Singapur (singlish) conversacional, desarrollado por el usuario Scrya como ajuste fino del modelo NVIDIA Parakeet-TDT-0.6B-v3. Emplea una arquitectura transducer TDT (Token-and-Duration Transducer) con 627 millones de parámetros y está diseñado específicamente para audio de salas de reuniones, con énfasis en conversaciones entre dos personas en una misma habitación.

El modelo se entrenó sobre 1.386 horas del IMDA National Speech Corpus (NSC), de las cuales 702 horas corresponden a dos hablantes en una misma sala. Incorpora aumentación de datos orientada a entornos de oficina: ruido de teclado, ventiladores, conversaciones de fondo y eco sintético de sala en el 30% de los clips. Genera texto con puntuación, mayúsculas y números escritos con palabras.

Su relevancia radica en cubrir un nicho concreto —transcripción de reuniones en inglés singapurense— donde los modelos ASR genéricos rinden peor. Se distribuye en formatos transformers (safetensors fp32), NeMo (.nemo) y GGUF para NeMo-Speech.cpp, con licencia CC-BY-4.0 que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), encoder-decoder con predictor y joint network |
| Parámetros totales | 627.057.286 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la información) |
| Tipos de cuantización | fp32 (safetensors y .nemo); f16 y q8_0 (GGUF para NeMo-Speech.cpp) |
| Idiomas soportados | en (inglés, con foco en inglés de Singapur / singlish) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, .nemo (NeMo checkpoint), GGUF (f16, q8_0) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Parakeet-TDT-0.6B-v3, un transducer TDT que combina un encoder acústico con un decoder predictor y una red conjunta que predice simultáneamente tokens y duraciones. El ajuste fino se realizó sobre 1.386 horas del IMDA National Speech Corpus, usando las partes 3 (Same Room y SDM), 4, 5 y 6.3. Se excluyó la parte 4 Different Room por corresponder a llamadas online en lugar de conversación presencial. Aproximadamente la mitad del corpus (702 horas) contiene dos hablantes en una misma sala.

El entrenamiento incorpora aumentación específica de oficina: ruido de equipos, ventiladores, sonidos de cocina, teclado y hablantes de fondo singapurenses mezclados en la mitad de los clips, además de eco sintético de sala en el 30% de las muestras. Un cambio técnico relevante respecto al modelo base es el parámetro `decoding.greedy.max_symbols`, fijado en 3 en lugar de 10, lo que limita los tokens que el decoder puede emitir por frame de audio durante entrenamiento e inferencia. El modelo produce salida con puntuación, mayúsculas y números escritos como palabras.

## Capacidades

- Reconocimiento automático del habla en inglés de Singapur (singlish) conversacional.
- Transcripción con puntuación y mayúsculas automáticas.
- Normalización de números a palabras ("twenty five" en lugar de "25").
- Robustez frente a ruido de oficina: teclado, equipos, ventiladores y conversaciones de fondo.
- Tolerancia a eco y reverberación de sala.
- Optimizado para audio de reuniones con dos hablantes en la misma habitación.
- Compatible con la pipeline `automatic-speech-recognition` de transformers mediante `ParakeetForTDT`.
- Compatible con NVIDIA NeMo (`ASRModel.restore_from`) y con NeMo-Speech.cpp vía GGUF.
- Soporte de tool calling / function calling: no disponible (modelo ASR, no generativo conversacional).
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: limitadas al inglés; no disponible soporte de otros idiomas.
- Modo thinking, visión o audio generativo: no disponibles.

## Casos de uso

- Transcripción de reuniones de empresa en Singapur: el modelo está entrenado específicamente con audio de dos hablantes en una misma sala, por lo que transcribe reuniones presenciales con WER normalizado en torno al 10% en las particiones Same Room del NSC.
- Generación de actas automáticas: al producir texto con puntuación y mayúsculas, la salida puede alimentar directamente pipelines de resumen sin post-procesado de formato.
- Subtitulado de vídeollamadas y grabaciones de oficina: la aumentación con ruido de teclado y hablantes de fondo lo hace adecuado para grabaciones tomadas con micrófonos de sala o teléfonos a unos 2 metros.
- Análisis de calidad en centros de contacto locales: permite transcribir conversaciones en singlish para auditoría, análisis de sentimiento o cumplimiento, donde modelos ASR genéricos en inglés estándar fallan más.
- Indexación y búsqueda de archivos de audio corporativos: la transcripción con puntuación facilita la construcción de índices de texto sobre archivos de reuniones archivadas.
- Despliegue en entornos con recursos limitados: con 627 millones de parámetros y variantes GGUF q8_0 para NeMo-Speech.cpp, puede ejecutarse en CPU o GPU modesta para transcripción por lotes.
- Investigación en ASR de variedades del inglés: sirve como referencia de ajuste fino sobre Parakeet para estudiar el efecto del ruido y la reverberación en el rendimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el IMDA National Speech Corpus:

| Conjunto de test | WER normalizado | WER con formato (mayúsculas y puntuación) |
|---|---|---|
| NSC Part 3 SDM | 10,01 | 16,68 |
| NSC Part 3 Same Room | 9,99 | 15,81 |
| NSC Part 4 | 14,48 | 22,92 |
| NSC Part 5 | 6,40 | 12,63 |
| NSC Part 6.3 | 6,26 | 13,82 |

El autor indica que la versión 2 del modelo (Scrya/parakeet-tdt-0.6b-singlish-v2) comete menos errores en todos los conjuntos de test del NSC. No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-2,5 GB en fp32 para los pesos; el consumo real depende de la longitud del audio y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; A100, H100 o RTX 4090 sobredimensionadas para este tamaño, útiles para procesamiento por lotes de alta concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (`ParakeetForTDT`), NVIDIA NeMo (`nemo_toolkit` 2.7.3 verificado por el autor), NeMo-Speech.cpp con GGUF f16 o q8_0.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto / formato | Notas |
|---|---|---|---|---|---|
| Scrya/parakeet-tdt-0.6b-v3-nsc5 | 627 M | en (singlish) | cc-by-4.0 | ASR; safetensors, .nemo, GGUF | Ajuste fino específico para salas de reuniones en Singapur |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible en la información | en (general) | no disponible en la información | ASR; modelo base | Modelo de partida; menor especialización en singlish |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | no disponible en la información | en (singlish) | no disponible en la información | ASR | Versión posterior con menos errores en todos los test del NSC según el autor |

No se dispone en la información proporcionada de comparativas con otros modelos ASR de la misma categoría (por ejemplo, Whisper o Conformer) en los conjuntos del NSC.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con inglés de Singapur; puede presentar sesgos hacia patrones lingüísticos y acústicos de esa variedad y de los hablantes del corpus NSC.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto incorrecto en audio con ruido extremo, solapamiento de hablantes o acentos fuera de distribución.
- Limitaciones de contexto o idioma: solo soporta inglés; no se ha validado para otros idiomas ni para variedades del inglés distintas de la singapurense.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener el aviso de licencia.
- El modelo está optimizado para audio de dos hablantes en una misma sala; su rendimiento puede degradarse en llamadas online, audio de un solo hablante o entornos con muchas fuentes simultáneas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La salida escribe números como palabras, lo que puede requerir post-procesado si se necesita formato numérico.
- Existe una versión 2 del modelo con mejor rendimiento según el autor; para nuevos despliegues conviene evaluarla antes que esta versión 1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scrya/parakeet-tdt-0.6b-v3-nsc5
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión 2 del modelo: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
- GGUF f16 para NeMo-Speech.cpp: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v1-nemo-speech-cpp-f16
- GGUF q8_0 para NeMo-Speech.cpp: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v1-nemo-speech-cpp-q8_0
- Repositorio NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
