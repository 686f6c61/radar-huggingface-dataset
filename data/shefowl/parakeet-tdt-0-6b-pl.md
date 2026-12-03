# shefowl/parakeet-tdt-0.6b-pl

## Resumen

Parakeet TDT 0.6B — Polish es un modelo de reconocimiento automático del habla (ASR) para polaco, desarrollado por el usuario shefowl como fine-tune de FluidVoice-Labs/fluid-speech-pro, que a su vez desciende de nvidia/parakeet-tdt-0.6b-v3. Se trata de un modelo FastConformer con decodificación TDT (Token-and-Duration Transducer) que opera de forma totalmente offline y genera texto ya puntuado y con mayúsculas, lo que lo hace directamente utilizable en transcripción sin post-procesado.

El modelo tiene 627 millones de parámetros y fue afinado sobre aproximadamente 800 horas de habla en polaco, entrenado en una única GPU de consumo AMD. Su especialización es notable: frente al modelo base mejora en 15 de los 16 conjuntos de prueba en polaco, con la ganancia más acentuada en dictado médico (alrededor de un 25 % menos de errores) y en habla de campo lejano (far-field), mientras que en habla leída la mejora es marginal.

Es relevante porque cubre un nicho concreto —ASR en polaco con dominio médico— con un modelo compacto, licencia permisiva y opciones de despliegue tanto en Transformers como en NeMo y en formato GGUF para CPU sin Python, lo que facilita su integración en entornos clínicos o de transcripción de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.057.286 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se ofrece versión GGUF para NeMo-Speech.cpp |
| Idiomas soportados | polaco (pl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (Transformers), .nemo (NeMo), GGUF (repo separado) |

## Arquitectura y entrenamiento

La arquitectura es un FastConformer con cabecera TDT (Token-and-Duration Transducer), un esquema de decodificación no autorregresivo que predice conjuntamente tokens y duraciones, lo que permite transcripción rápida y estable. El modelo parte de FluidVoice-Labs/fluid-speech-pro, descendiente de nvidia/parakeet-tdt-0.6b-v3, y fue afinado sobre aproximadamente 800 horas de habla en polaco.

El entrenamiento se realizó en una sola GPU de consumo AMD, y el checkpoint final (paso 10.000) se seleccionó monitorizando las primeras 300 locuciones de los conjuntos de evaluación durante el entrenamiento. Se aplicó aumento de datos con simulación de respuestas al impulso de sala y ruido (con un conjunto separado de salas y ficheros de ruido respecto a los usados en evaluación). No se detalla en la información disponible el uso de RLHF, DPO ni la composición exacta del corpus de entrenamiento más allá de las referencias a los corpus empleados en evaluación (ADMEDVOICE, Sejm, FLEURS, CLARIN-PL, PWr AZON, PELCRA, LUNA, DiaBiz).

Una innovación práctica destacable es la inclusión del tokenizador SentencePiece original dentro del checkpoint NeMo, junto con la advertencia de que el tokenizador de Transformers tiene dos fallos que perjudican al polaco: fusiona tokens repetidos al estilo CTC ("11 ml" pasa a "1 ml", "200" a "20") y descarta la pieza de frontera de palabra antes de dígitos.

## Capacidades

- Reconocimiento automático del habla en polaco, offline.
- Generación de texto puntuado y con mayúsculas de forma nativa.
- Buen rendimiento en dictado médico (clínica y portal online).
- Robusto en habla de campo lejano (far-field) simulada con ruido.
- Transcripción de habla leída, espontánea, conversaciones, entrevistas y diálogos telefónicos.
- Manejo de audio telefónico de 8 kHz (con limitaciones, ver benchmarks).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR).
- Capacidades multilingües: no, solo polaco.
- Capacidades especiales: decodificación TDT no autorregresiva, salida con puntuación, despliegue en CPU vía GGUF/NeMo-Speech.cpp.

## Casos de uso

- Dictado médico en consulta: el modelo reduce el error a 12,8 % en salas de clínica y 13,3 % en portal online, por lo que puede integrarse en software de historia clínica para transcribir notas dictadas por el facultativo con revisión posterior.
- Transcripción de actas parlamentarias: con un 3,3 % de WER en sesiones de comisión del Sejm, es adecuado para generar borradores de actas y búsqueda full-text de intervenciones.
- Subtitulado y transcripción de entrevistas: 14,7 % de WER en entrevistas de PELCRA SpokesMix, útil para periodismo y archivos orales.
- Atención al cliente y call centers: aunque el WER en audio telefónico de 8 kHz es alto (47,2 %), puede emplearse para analítica de llamadas y clasificación por palabras clave, no para transcripción literal.
- Asistentes de voz en polaco en dispositivos de bajo consumo: la versión GGUF para NeMo-Speech.cpp permite ejecución en CPU sin Python, adecuada para entornos embebidos o servidores sin GPU.
- Investigación lingüística y corpus orales: permite transcribir grandes volúmenes de grabaciones (conversaciones, habla espontánea) de forma offline y con licencia CC-BY-4.0.
- Accesibilidad: generación de subtítulos automáticos para contenido en polaco en entornos con requisitos de privacidad (procesamiento local, sin envío a la nube).

## Benchmarks y rendimiento

Word error rate (%, menor es mejor). Texto en minúsculas y sin puntuación antes de puntuar. Todos los modelos ejecutados offline sobre los mismos ficheros.

| Conjunto de prueba | parakeet-tdt-0.6b-v3 | fluid-speech-pro (base) | Este modelo | Whisper large-v3-turbo | Canary-1B-v2 |
|---|---|---|---|---|---|
| Dictado médico, salas de clínica (ADMEDVOICE) | 23,9 | 16,6 | **12,8** | **11,7** | 21,8 |
| Dictado médico, portal online (ADMEDVOICE) | 22,4 | 17,8 | **13,3** | 20,2 | 25,4 |
| Dictado médico, far-field simulado | 31,9 | 26,2 | **21,1** | 31,7 | 36,1 |
| Parlamento (Sejm, retenido) | 5,9 | 3,7 | **3,3** | 6,0 | 6,7 |
| FLEURS pl (leído) | 7,3 | 6,4 | 6,2 | **5,4** | 7,8 |
| FLEURS, far-field simulado | 18,6 | 16,8 | **16,0** | 18,2 | 21,5 |
| CLARIN-PL Mobile (leído, teléfono) | 8,9 | 8,6 | **8,6** | 10,9 | 9,7 |
| CLARIN-PL Mobile, far-field simulado | 18,5 | 17,6 | **16,6** | 21,8 | 26,0 |
| PWr AZON (leído) | 7,2 | 5,9 | 5,8 | **4,7** | 8,2 |
| PWr AZON (espontáneo) | 12,8 | 11,6 | **10,9** | 11,2 | 15,5 |
| Conversaciones (PELCRA SpokesBiz) | 22,2 | 20,8 | **19,1** | 24,2 | 24,1 |
| Conversaciones, far-field simulado | 32,2 | 31,3 | **28,4** | 66,6 | 39,6 |
| Conversaciones, otras (SpokesBiz) | 17,7 | **17,4** | 18,1 | 19,7 | 21,0 |
| Entrevistas (PELCRA SpokesMix) | 14,9 | 15,3 | **14,7** | 19,1 | 19,5 |
| Diálogos telefónicos (LUNA) | 27,5 | 27,2 | **25,5** | 34,7 | 31,2 |
| Call center, 8 kHz (DiaBiz) | **45,9** | 47,7 | 47,2 | 47,2 | 56,1 |

Notas: algunos conjuntos comparten hablantes o sesiones del mismo corpus con el entrenamiento (disjuntos por hablante o sesión, pero en dominio). Las versiones far-field fueron simuladas por el autor con respuestas al impulso y ruido, y el entrenamiento usó el mismo tipo de simulación con salas y ruidos distintos, por lo que pueden favorecer ligeramente a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 627 M de parámetros en bfloat16, aproximadamente 1,3 GB de pesos; en la práctica, entre 2 y 4 GB de VRAM contando activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; A100, H100 o RTX 4090 ofrecen margen sobrado y alto throughput en lote.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas vía CPU con GGUF.
- Opciones de despliegue: Transformers (`ParakeetForTDT`), NeMo (checkpoint `.nemo`), NeMo-Speech.cpp con GGUF (CPU, sin Python). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | WER dictado médico (clínica) | Disponibilidad |
|---|---|---|---|---|---|---|
| Parakeet TDT 0.6B — Polish (este) | 0,627 B | pl | CC-BY-4.0 | no disponible | 12,8 | HF (safetensors, .nemo, GGUF) |
| fluid-speech-pro (base) | no disponible | pl | no disponible | no disponible | 16,6 | HF |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | multilingüe | no disponible | no disponible | 23,9 | HF |
| Whisper large-v3-turbo | ~0,8 B | multilingüe | no disponible | no disponible | 11,7 | HF |
| Canary-1B-v2 | ~1 B | multilingüe | no disponible | no disponible | 21,8 | HF |

En habla leída limpia Whisper large-v3-turbo sigue siendo mejor (FLEURS 5,4 frente a 6,2), pero es peor en campo lejano y conversaciones. En audio telefónico de 8 kHz el mejor de la comparativa es el parakeet original (45,9).

## Limitaciones y advertencias

- Solo soporta polaco; no es multilingüe.
- El tokenizador de Transformers tiene fallos documentados (fusión de tokens repetidos y pérdida de frontera de palabra antes de dígitos): debe decodificarse con SentencePiece (`tokenizer.model`) y no usarse para generar etiquetas de entrenamiento.
- El modelo puede emitir `<unk>` (id 0) donde iría una comilla o un guion; el filtrado de ids debe contemplarlo.
- En habla leída limpia la mejora frente al base es marginal y Whisper large-v3-turbo obtiene mejor WER.
- Un conjunto empeoró ligeramente respecto al base: conversaciones "otras" de SpokesBiz (17,4 → 18,1).
- En audio telefónico de 8 kHz el WER es alto (47,2 %), superior al parakeet original; no es adecuado para transcripción literal de call centers.
- Las evaluaciones far-field usan simulación del propio autor con el mismo tipo de aumento que el entrenamiento, lo que puede favorecer al modelo.
- Riesgo de alucinación y errores en nombres propios, cifras y terminología médica especializada; se recomienda revisión humana en contextos clínicos.
- Sesgos: no documentados en la información disponible; al entrenarse con corpus polacos concretos puede reflejar sesgos de dominio y de registro.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones de los corpus de entrenamiento subyacentes.
- El checkpoint se seleccionó observando las primeras 300 locuciones de los conjuntos de prueba, lo que introduce un posible sesgo de selección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl
- Versión GGUF: https://huggingface.co/shefowl/parakeet-tdt-0.6b-pl-GGUF
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Modelo original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
