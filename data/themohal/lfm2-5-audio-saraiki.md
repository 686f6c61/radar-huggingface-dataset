# themohal/lfm2.5-audio-saraiki

## Resumen

LFM2.5-Audio-Saraiki es un ajuste fino (fine-tune) del modelo de audio LiquidAI/LFM2.5-Audio-1.5B, desarrollado por el usuario themohal, orientado a habilitar conversacion de voz a voz (speech-to-speech) en saraiki (skr), una lengua indoaria de bajos recursos hablada principalmente en el sur de la provincia de Punjab (Pakistan). El modelo parte de la arquitectura multimodal de audio de Liquid AI y se reentrena sobre el dataset themohal/saraiki-s2s-dataset para cubrir reconocimiento de voz (ASR), sintesis de voz (TTS) y dialogo oral extremo a extremo en ese idioma.

La relevancia del modelo es doble: por un lado aborda un caso de lengua de bajos recursos donde practicamente no existen sistemas de voz comercialmente disponibles; por otro, demuestra que un modelo base compacto de 1.500 millones de parametros puede adaptarse a tareas de audio-to-audio con recursos limitados. El pipeline declarado en Hugging Face es audio-to-audio y la libreria de inferencia es liquid-audio.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es CC-BY-NC-4.0, lo que limita el uso a fines no comerciales. El repositorio ocupa aproximadamente 227,1 GB, un tamano muy superior al esperado para un modelo de 1,5B, lo que sugiere la presencia de multiples checkpoints, estados de entrenamiento o artefactos auxiliares en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de audio Liquid AI; arquitectura exacta no detallada en la informacion proporcionada) |
| Parametros totales | 1.500 millones (heredados del modelo base LFM2.5-Audio-1.5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | saraiki (skr); el resto no disponible |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | no disponible (libreria liquid-audio; repo de 227,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint LiquidAI/LFM2.5-Audio-1.5B, un modelo multimodal de audio de Liquid AI disenado para tareas de reconocimiento de voz, sintesis de voz y dialogo de voz a voz. La informacion proporcionada no detalla la arquitectura interna (si es transformer puro, hibrida o basada en capas de estado recurrente propias de la familia LFM), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO.

El ajuste fino se realizo sobre el dataset themohal/saraiki-s2s-dataset, que presumiblemente contiene pares de audio y transcripciones en saraiki para tareas de ASR, TTS y speech-to-speech. No se especifican en la informacion disponible el volumen del dataset, la composicion exacta, el numero de horas de audio ni la metodologia de alineacion o filtrado. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las que ya incorpora el modelo base.

## Capacidades

- Reconocimiento automatico de voz (ASR) en saraiki.
- Sintesis de voz (TTS) en saraiki.
- Dialogo de voz a voz (speech-to-speech) extremo a extremo.
- Pipeline audio-to-audio declarado en Hugging Face.
- Capacidades multilingues: limitadas al saraiki segun la informacion disponible; el modelo base podria conservar capacidades en otros idiomas, pero no se documenta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio adicional: no documentado.

## Casos de uso

- Accesibilidad para hablantes de saraiki: el modelo permite construir interfaces de voz que reconocen y responden en saraiki, facilitando el acceso a servicios digitales a comunidades con baja alfabetizacion o sin herramientas de voz en su idioma.
- Asistentes conversacionales locales: integracion en aplicaciones de asistencia por voz para tareas cotidianas (consultas de informacion, recordatorios) donde el usuario prefiere hablar en saraiki.
- Transcripcion de audio en saraiki: uso del modo ASR para generar transcripciones de reuniones, entrevistas o material educativo oral, habilitando su indexacion y busqueda.
- Preservacion linguistica: grabacion y sintesis de voz en saraiki para archivos sonoros, materiales didacticos o contenidos culturales, dado el escaso soporte comercial del idioma.
- Investigacion en lenguas de bajos recursos: punto de partida para experimentos de adaptacion de modelos de audio a idiomas con pocos datos, comparando estrategias de fine-tune sobre un backbone de 1,5B.
- Prototipos de telefonia o atencion automatizada en saraiki: sistemas de respuesta interactiva de voz (IVR) en entornos donde el saraiki es la lengua principal, siempre que el uso sea no comercial por la licencia.
- Demos educativas de speech-to-speech: uso en docencia o talleres para ilustrar pipelines de audio a audio con modelos compactos y datasets especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,5B en precision FP16 se puede estimar en torno a 3-4 GB de pesos, mas overhead de audio y activaciones, aunque no se confirma en la informacion.
- GPU recomendadas: no disponibles en la documentacion proporcionada; por tamano, una GPU consumer moderna (RTX 3060 12 GB, RTX 4090) o una A100/H100 deberian ser suficientes en teoria, pero no hay confirmacion oficial.
- Viabilidad en GPU consumer: probable por el tamano del modelo base (1,5B), aunque no verificado.
- Opciones de despliegue: la libreria declarada es liquid-audio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themohal/lfm2.5-audio-saraiki | 1,5B | no disponible | saraiki | CC-BY-NC-4.0 | Gated en HF |
| LiquidAI/LFM2.5-Audio-1.5B | 1,5B | no disponible | no disponible | no disponible en esta ficha | Publico en HF |
| Otros fine-tunes de audio para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas para saraiki no esta disponible en la informacion proporcionada; no se conocen modelos publicos comparables en este idioma dentro de los datos consultados.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idioma limitado: el ajuste esta orientado a saraiki; el rendimiento en otros idiomas no esta documentado y podria degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir transcripciones o respuestas incorrectas, especialmente con audio ruidoso o acentos no representados en el dataset.
- Sesgos: no documentados, pero probables dado el caracter de bajos recursos del dataset y su posible desequilibrio de hablantes, genero o registro.
- Datos de entrenamiento no publicos en detalle: se desconoce el volumen, la calidad y la cobertura del dataset saraiki-s2s-dataset.
- Tamano del repositorio (227,1 GB): implica costes de almacenamiento y descarga elevados; conviene revisar que artefactos contiene antes de clonarlo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Uso en produccion: no recomendado sin evaluacion previa en el dominio objetivo, dada la ausencia de metricas y de documentacion sobre robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/lfm2.5-audio-saraiki
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-s2s-dataset
- Repositorio o paper de Liquid AI: no disponible en la informacion proporcionada.
- Demos o blogs adicionales: no disponibles en la informacion proporcionada.
