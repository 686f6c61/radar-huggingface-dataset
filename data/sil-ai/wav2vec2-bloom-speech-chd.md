# sil-ai/wav2vec2-bloom-speech-chd

## Resumen

wav2vec2-bloom-speech-chd es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) y publicado en Hugging Face. Se trata de un ajuste fino de la arquitectura wav2vec2 sobre el corpus Bloom Speech, un conjunto de datos multilingue orientado a lenguas de bajos recursos. El identificador "chd" corresponde al codigo ISO 639-3 de la lengua chontal de Oaxaca (tambien conocida como chontal de la sierra alta), una lengua indigena de Mexico.

El modelo resuelve la tarea de transcripcion automatica de audio a texto para esta lengua concreta, un escenario tipico de lenguas con pocos recursos digitales donde los sistemas ASR comerciales no ofrecen cobertura. Su relevancia radica en la preservacion y digitalizacion de lenguas minoritarias, asi como en la posibilidad de construir herramientas de documentacion linguistica y accesibilidad.

Con un tamano de repositorio de 2.5 GB, se trata de un modelo basado en wav2vec2 (arquitectura transformer convolucional para audio), entrenado con la libreria transformers y generado mediante la infraestructura de entrenamiento de Hugging Face. El acceso esta restringido y requiere aceptar condiciones en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional para audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la configuracion de wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chd (chontal de Oaxaca) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | pytorch (transformers), tensorboard como artefacto de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un modelo preentrenado de forma autosupervisada sobre audio sin etiquetar y posteriormente ajustado para reconocimiento del habla. La libreria indicada es transformers y el modelo se genero con la herramienta `generated_from_trainer`, lo que sugiere un ajuste fino supervisado sobre el corpus Bloom Speech en la variante chd. No se dispone en la informacion proporcionada de detalles sobre el numero de horas de audio, la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a ASR).

El tag `sil-ai/bloom-speech` indica que el modelo forma parte de una familia de adaptaciones de wav2vec2 a distintas lenguas del corpus Bloom Speech. No se han publicado en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; se trata de un ajuste fino estandar de wav2vec2 para ASR.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) para la lengua chd.
- Generacion de transcripciones a nivel de utterance a partir de audio de entrada.
- Integracion con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada: el modelo esta especializado en chd; no se declaran otros idiomas.

## Casos de uso

- Documentacion linguistica: transcripcion automatica de grabaciones de campo en chontal de Oaxaca para acelerar la anotacion manual por parte de linguistas, reduciendo el tiempo de transcripcion de horas de audio.
- Preservacion digital de lenguas minoritarias: generar corpus textuales a partir de audio oral para archivos y repositorios linguisticos, dado que el modelo esta especializado en una lengua con escasa cobertura comercial.
- Subtitulado y accesibilidad: producir subtitulos para materiales audiovisuales en chd destinados a comunidades hablantes y a programas de revitalizacion linguistica.
- Investigacion en ASR de bajos recursos: servir como linea base o punto de comparacion en estudios sobre adaptacion de wav2vec2 a lenguas con pocos datos.
- Educacion bilingue: apoyo a la transcripcion de materiales didacticos orales en chd para su uso en entornos escolares interculturales.
- Analisis de corpus orales: convertir entrevistas y testimonios en texto para analisis sociolinguistico o etnografico, con revision humana posterior dada la tasa de error.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Speech Recognition | Bloom Speech chd | Test WER | 107,27 |
| Speech Recognition | Bloom Speech chd | Test CER | 61,63 |

El WER superior al 100 % indica que el numero de errores (sustituciones, inserciones y eliminaciones) supera el numero de palabras de referencia, lo que refleja un rendimiento muy limitado y probablemente un corpus de evaluacion muy pequeno o condiciones acusticas dificiles. No se han publicado en la informacion disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 2.5 GB, lo que sugiere pesos en formato pytorch de tamano moderado (compatible con GPUs de gama media).
- GPU recomendadas: no disponibles de forma especifica; por el tamano del repositorio, una GPU consumer como RTX 3060/4090 o una T4 deberia ser suficiente para inferencia.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se confirma en la informacion.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a wav2vec2).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-chd | no disponible | no disponible | WER 107,27 / CER 61,63 (chd) | other (gated) | Hugging Face, acceso restringido |
| Otras variantes bloom-speech (otras lenguas) | no disponible | no disponible | no disponible | other | Hugging Face |
| wav2vec2-base (original) | ~95 M | no aplica | no disponible para chd | Apache 2.0 / MIT segun variante | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo segun los propios datos del autor (WER 107,27 %, CER 61,63 %), lo que limita su uso en produccion sin revision humana intensiva.
- Sesgos desconocidos: no se documenta la composicion demografica ni la variacion dialectal del corpus de entrenamiento.
- Riesgo de alucinacion y errores de transcripcion elevado, especialmente en audio con ruido o hablantes no representados en el corpus.
- Cobertura limitada a una unica lengua (chd); no debe esperarse un comportamiento correcto en otros idiomas.
- Licencia "other" con acceso restringido: es necesario aceptar condiciones en Hugging Face y verificar los terminos para uso comercial antes de desplegarlo.
- No se documentan restricciones especificas de contexto ni de duracion de audio; el comportamiento en audios largos no esta validado en la informacion disponible.
- Modelo publicado en 2022 y actualizado en 2026; conviene verificar si existen versiones mas recientes o correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-chd
- Corpus Bloom Speech (referencia en tags): https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI: https://huggingface.co/sil-ai
- Documentacion de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
