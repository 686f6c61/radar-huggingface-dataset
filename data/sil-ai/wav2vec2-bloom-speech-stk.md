# sil-ai/wav2vec2-bloom-speech-stk

## Resumen

wav2vec2-bloom-speech-stk es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI, la division de inteligencia artificial de SIL International, una organizacion con amplia trayectoria en documentacion linguistica y traduccion de lenguas minoritarias. El modelo se basa en la arquitectura wav2vec2 de Meta y ha sido ajustado especificamente para el idioma stk, una lengua de la familia austronesia hablada en Papuasia, dentro del proyecto Bloom Speech, una iniciativa orientada a crear tecnologia del habla para lenguas con pocos recursos digitales.

El modelo resuelve el problema de la transcripcion automatica de audio en una lengua de bajos recursos, un escenario donde los sistemas ASR comerciales suelen fallar por falta de datos de entrenamiento. Con un tamano de repositorio de 2.5 GB, corresponde a la variante base de wav2vec2 (aproximadamente 95 millones de parametros) ajustada mediante fine-tuning supervisado sobre el conjunto de datos bloom_speech en la configuracion stk.

Es relevante ahora porque forma parte de un esfuerzo mas amplio por democratizar el acceso a tecnologia del habla para comunidades linguisticas desatendidas, y porque su publicacion bajo acceso restringido refleja las practicas de gobernanza de datos habituales en proyectos que trabajan con comunidades indigenas. El rendimiento reportado (WER de 53.12 y CER de 16.4) debe interpretarse como una linea base para una lengua de muy bajos recursos, no como un resultado de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer) |
| Parametros totales | no disponible (variante base de wav2vec2, ~95 M estimados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; wav2vec2 base procesa ventanas de audio de varios segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | stk |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | pytorch (repositorio de transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2, que combina un extractor de caracteristicas convolucional que procesa la forma de onda de audio en bruto con un encoder transformer que genera representaciones contextuales de la secuencia. Sobre estas representaciones se anade una cabeza de clasificacion CTC para la transcripcion a nivel de caracter o subpalabra. El ajuste se realizo mediante fine-tuning supervisado sobre el dataset bloom_speech en su configuracion stk, partiendo de pesos preentrenados de wav2vec2.

No se dispone de informacion detallada sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de aumento de datos o regularizacion especificas. El modelo fue generado con la libreria transformers y el Trainer de Hugging Face, segun indica la etiqueta generated_from_trainer. No consta que se hayan aplicado etapas de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripcion automatica de audio en lengua stk a texto.
- Reconocimiento de habla continua con salida a nivel de caracter (CTC).
- Procesamiento de audio en bruto sin necesidad de transcripcion fonetica previa.
- Integracion con el pipeline automatic-speech-recognition de transformers.
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales mas alla del audio de entrada.
- Capacidad multilingue limitada al idioma stk.

## Casos de uso

- Documentacion linguistica de campo: investigadores y linguistas pueden transcribir grabaciones de hablantes nativos de stk para construir corpus anotados, acelerando el trabajo que tradicionalmente se hace a mano.
- Preservacion del patrimonio oral: digitalizacion y transcripcion de relatos, canciones y tradiciones orales en stk para archivos comunitarios.
- Subtitulado de material audiovisual comunitario: generacion de transcripciones para videos educativos o culturales en stk, con revision humana posterior dada la tasa de error.
- Herramientas de alfabetizacion: apoyo a programas de lectoescritura en la lengua local mediante transcripcion de ejercicios orales de estudiantes.
- Asistencia a traductores: pretranscripcion de audio en stk como paso previo a la traduccion a otras lenguas por parte de equipos de SIL u organizaciones similares.
- Investigacion en ASR de bajos recursos: linea base reproducible para comparar tecnicas de adaptacion (transfer learning, data augmentation) en lenguas austronesias con pocos datos.
- Prototipos de interfaz por voz: experimentacion con comandos o dictado en stk en entornos controlados, siempre con validacion humana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reconocimiento de habla | Bloom Speech stk | Test WER | 53.12 |
| Reconocimiento de habla | Bloom Speech stk | Test CER | 16.4 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para la variante base de wav2vec2; el repositorio ocupa 2.5 GB por incluir pesos y artefactos de entrenamiento.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 o superior, RTX 2060, RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para audio de duracion moderada.
- Cabe holgadamente en GPU consumer, incluidas las de gama baja y placas integradas con suficiente memoria.
- Opciones de despliegue: pipeline de transformers, vLLM no aplica (no es un modelo generativo de texto), llama.cpp no aplica; se puede servir con FastAPI o con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en GPU consumer se espera procesamiento en tiempo real o superior para audio de 16 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (stk) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-stk | ~95 M (estimado) | no disponible | 53.12 | other (gated) | Hugging Face, acceso restringido |
| wav2vec2-base-960h | ~95 M | no disponible | no evaluado en stk | Apache 2.0 | Hugging Face, abierto |
| whisper-small | ~244 M | 30 s de audio | no evaluado en stk | MIT | Hugging Face, abierto |
| MMS (Meta) | ~300 M por lengua | no disponible | no evaluado en stk | CC-BY-NC 4.0 | Hugging Face, abierto |

No se dispone de resultados de benchmarks comparativos en stk para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El WER de 53.12 es elevado: mas de la mitad de las palabras pueden contener errores, lo que limita su uso sin revision humana.
- El CER de 16.4 indica que la transcripcion a nivel de caracter es mas fiable que a nivel de palabra, pero aun requiere correccion.
- Entrenado unicamente para el idioma stk; no generaliza a otras lenguas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Licencia "other": es imprescindible revisar los terminos concretos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Riesgo de sesgo hacia las variedades dialectales y los hablantes presentes en el dataset de entrenamiento.
- Riesgo de alucinacion o sustitucion de palabras en audio con ruido, acentos no representados o vocabulario tecnico.
- No apto para produccion sin una etapa de validacion y correccion humana.
- No se dispone de informacion sobre el tamano ni la composicion del dataset de entrenamiento, lo que dificulta evaluar su cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-stk
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
- Documentacion de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
