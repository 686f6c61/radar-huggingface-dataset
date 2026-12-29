# Trelis/speaker-separation-1

## Resumen

Trelis/speaker-separation-1 es un modelo de separación de hablantes (speaker separation) y extracción de hablante objetivo (target speaker extraction) desarrollado por Trelis. Su pipeline es audio-to-audio y opera de forma nativa a 48 kHz, frente a los 24 kHz habituales en la categoría. Separa mezclas mono con entre 1 y N hablantes (la API alojada admite hasta 14) sin necesidad de pistas de inscripción externas ni marcas temporales manuales: el propio modelo infiere la actividad de los hablantes a partir de la mezcla.

Cuenta con 638.772.865 parámetros (unos 639 millones) y se distribuye exclusivamente como pesos `.safetensors` (tamaño de repo de 8,4 GB, incluyendo los pesos del decodificador a 48 kHz). Soporta 9 idiomas (inglés, español, portugués, francés, alemán, chino mandarín, japonés, árabe e hindi) y se publica bajo licencia Apache-2.0, lo que permite uso comercial amplio.

Su relevancia actual radica en combinar separación nativa a 48 kHz sin pérdidas con funcionamiento sin sugerencias del usuario (zero caller hints) y una licencia permisiva, algo poco habitual en esta categoría, donde predominan alternativas con licencias no comerciales (CC-BY-NC) o resolución de 24 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dividido tipo w2v-BERT 2.0 de 24 capas, con atención cruzada entre hablantes (CS-MHA) en la capa 18, bridge DiT RoPE-Conformer con AdaLN para flow matching de 4 pasos y decodificador AudioVAE V2 |
| Parametros totales | 638.772.865 (aproximadamente 639 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de audio; procesa la mezcla completa en pasos de 4 y referencias de hasta 3 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), español (es), portugués (pt), francés (fr), alemán (de), mandarín (zh), japonés (ja), árabe (ar) e hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors y audiovae.safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre una variante dividida (split) del encoder de `facebook/w2v-bert-2.0` (24 capas, licencia MIT). Las capas 0 a 11 codifican la mezcla mono una sola vez; a partir de la capa 12, la red se bifurca en ramas por hablante condicionadas por probabilidades continuas de actividad del hablante a 12,5 Hz con cuatro estados (silencio, objetivo, no objetivo y solapamiento, en inglés «Soft-STNO») y por una referencia vocal extraída automáticamente de la propia mezcla. En la capa 18, una atención multi-cabeza cruzada entre hablantes (Cross-Speaker Self-Attention, CS-MHA) coordina de forma conjunta los tramos solapados entre las distintas ramas.

La referencia vocal se obtiene sin inscripción externa mediante diarización de toda la grabación con `nvidia/Nemotron-3-Diarization`, que detecta tramos solistas limpios (`p_target > 0.55`, `max_other < 0.15`) y extrae hasta 3 s de habla por hablante para construir un latente de timbre. Si un hablante tiene menos de 0,96 s de habla solista, el modelo recurre a la condicionación exclusiva por Soft-STNO. Sobre el encoder, un bridge DiT de 48,8 millones de parámetros (RoPE-Conformer con AdaLN) realiza un flujo de correspondencia óptima (Optimal-Transport Flow Matching) destilado de un profesor de 8 pasos a 4 pasos sin CFG (`cfg_scale=1.0`), con una pérdida perceptual log-STFT multirresolución y regularización explícita de energía en silencios. El decodificador es un `AudioVAE V2` congelado de `openbmb/VoxCPM2` que convierte latentes de 25 Hz × 64 dimensiones a audio de 48 kHz, sin puerta de supresión de inactividad posterior.

## Capacidades

- Separación de hablantes (speaker separation) en mezclas mono con un número variable de hablantes, desde 1 hasta N.
- Extracción de hablante objetivo (target speaker extraction), con opción de proporcionar turnos o pistas de voz personalizadas.
- Funcionamiento sin sugerencias externas (zero caller hints): no requiere clips de inscripción ni marcas temporales manuales.
- Diarización integrada mediante `nvidia/Nemotron-3-Diarization` para identificar tramos solistas y construir referencias vocales.
- Síntesis nativa a 48 kHz mediante el decodificador AudioVAE V2, sin pérdida de muestreo.
- Multilingüe: 9 idiomas en una sola arquitectura.
- Inferencia offline con PyTorch y `transformers>=5.27.0`; también disponible como API alojada.
- Salida en ficheros WAV a 48 kHz, un fichero por hablante detectado.
- No dispone de capacidades de texto, razón, código ni visión; es un modelo estrictamente de audio.

## Casos de uso

- Transcripción de reuniones y llamadas multihablante: el modelo separa primero las pistas de cada participante y permite después aplicar ASR por hablante, lo que reduce la confusión de atribución en conversaciones con solapamientos.
- Análisis forense y periodístico de grabaciones: la separación libre de sugerencias permite aislar voces individuales en mezclas de origen desconocido sin necesidad de disponer de muestras de referencia.
- Limpieza de audio para producción de contenidos (pódcast, entrevistas, programas de radio): la salida nativa a 48 kHz evita remuestreos posteriores y preserva la calidad del máster.
- Generación de subtítulos con etiquetado de hablante: combinado con un sistema de reconocimiento de voz, permite emitir subtítulos con identificador de interlocutor por turno.
- Aplicaciones de accesibilidad y audición asistida: el aislamiento de un hablante concreto en tiempo cuasi-real facilita la escucha selectiva en entornos con ruido de otras voces.
- Preprocesado de datasets para entrenamiento de modelos de voz o ASR: el modelo permite generar pistas limpias por hablante a partir de grabaciones crudas multihablante, useful para construir corpus etiquetados.
- Atención al cliente y trazabilidad de llamadas: las grabaciones de centro de contacto pueden descomponerse por agente y cliente antes de pasar el pipeline de transcripción y análisis.
- Sistemas de resumen de reuniones en conferencia: la separación por hablante mejora la asignación de intervenciones en el posterior resumen con un LLM.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtienen sin sugerencias del usuario (zero caller hints) y se miden con el Word Error Rate macro (menor es mejor):

| Benchmark | Metrica | Trelis/speaker-separation-1 (Apache-2.0, 48 kHz) | MT-Sidon (CC-BY-NC-4.0 ref, 24 kHz) | FastDialogueSidon-v2 (Apache-2.0, 24 kHz) |
|---|---|---:|---:|---:|
| Llamadas dúplex reales en 9 idiomas | Macro Word Error Rate | 9,8 % | 22,3 % | 26,8 % |
| Estudio no visto en 9 idiomas | Macro Word Error Rate | 6,4 % | 8,7 % | 13,8 % |

No se han publicado en la información disponible resultados de benchmarks estándar de la categoría (como MMLU, HumanEval o GSM8K), que además no aplican a un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 639 millones de parámetros en punto flotante de 32 bits los pesos ocupan aproximadamente 2,5 GB, y en 16 bits alrededor de 1,3 GB, más el decodificador y los pesos de diarización auxiliares.
- GPU recomendadas: no disponible; el modelo se ha ejecutado en el hardware ZeroGPU de Hugging Face Spaces y en CUDA con PyTorch.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 8 GB para el conjunto completo a 16 bits, aunque no se especifica requisito oficial.
- Opciones de despliegue: PyTorch con `transformers>=5.27.0`, `safetensors`, `librosa` y `soundfile`; existe un Space de demostración ZeroGPU y una API alojada en Trelis.com. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Resolucion | Idiomas | Sugerencias requeridas | Rendimiento (Macro WER llamadas 9 idiomas) |
|---|---|---|---|---|---|
| Trelis/speaker-separation-1 | Apache-2.0 | 48 kHz | 9 | No | 9,8 % |
| MT-Sidon | CC-BY-NC-4.0 | 24 kHz | No disponible | No disponible | 22,3 % |
| FastDialogueSidon-v2 | Apache-2.0 | 24 kHz | No disponible | No disponible | 26,8 % |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo no se ha evaluado por sesgos de género, edad, acento o variedades dialectales dentro de los 9 idiomas.
- Riesgo de alucinación en el sentido de artefactos de audio: el decodificador generativo (flow matching y AudioVAE) puede introducir restos sintéticos o ultrajes espectrales en los tramos de silencio si la regularización energética falla; no se documenta su comportamiento en condiciones extremas de ruido.
- Limitaciones de idioma: la evaluación publicada es agregada en 9 idiomas; no se detalla el rendimiento desglosado por idioma, por lo que el rendimiento en árabe o hindi puede ser inferior al de inglés.
- Longitud de las entradas: no se especifica límite máximo de duración de la mezcla; el ejemplo usa procesamiento íntegro de la grabación.
- Dependencia de modelos externos: requiere `nvidia/Nemotron-3-Diarization`, `facebook/w2v-bert-2.0`, `openbmb/VoxCPM2` y `SeamlessM4TFeatureExtractor`, con sus propias licencias y requisitos.
- Restricciones de licencia: el modelo es Apache-2.0, pero los modelos auxiliares empleados tienen licencias propias que deben verificarse por separado antes de su uso comercial en producción.
- Caveats de producción: el soporte de cuantización no está documentado; el despliegue recomendado es PyTorch y la API alojada; el repo ocupa 8,4 GB, lo que requiere almacenamiento y ancho de banda significativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/speaker-separation-1
- Space de demostración (ZeroGPU): https://huggingface.co/spaces/Trelis/speaker-separation-1
- API alojada de Trelis: https://trelis.com/api/speaker-separation/
- Diarizador auxiliar: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Encoder base: https://huggingface.co/facebook/w2v-bert-2.0
- Decodificador AudioVAE V2: https://huggingface.co/openbmb/VoxCPM2
