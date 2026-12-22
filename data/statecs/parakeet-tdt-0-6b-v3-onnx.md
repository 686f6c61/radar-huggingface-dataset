# statecs/parakeet-tdt-0.6b-v3-onnx

## Resumen

`statecs/parakeet-tdt-0.6b-v3-onnx` es un espejo (mirror) de los ficheros ONNX cuantizados a int8 del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3, exportados originalmente por el usuario istupakov. El repositorio no introduce ninguna modificacion sobre los artefactos originales: su unico proposito es fijar una direccion estable para los ficheros del tag `onnx-asr-v0.13`, de modo que pipelines de descarga no se rompan si el repositorio fuente cambia o desaparece.

El modelo subyacente es un sistema ASR de aproximadamente 0,6 mil millones de parametros basado en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, disenada para transcribir audio a texto con una gestion explicita de la duracion de cada token. La version ONNX int8 reduce el peso del repositorio a unos 0,7 GB, lo que facilita el despliegue en CPU y en entornos sin GPU dedicada mediante la libreria `onnx-asr`.

Su relevancia practica es acotada pero util: no es un modelo nuevo ni una mejora tecnica, sino un paquete de distribucion reproducible bajo licencia CC BY 4.0, orientado a desarrolladores que necesitan integrar transcripcion de voz en produccion con un runtime ligero y sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) sobre encoder tipo FastConformer, exportada a ONNX (segun el modelo base NVIDIA) |
| Parametros totales | Aproximadamente 0,6 B (segun el nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio dependiente del encoder; no especificada en la informacion) |
| Tipos de cuantizacion | int8 (unica variante incluida en este repositorio) |
| Idiomas soportados | No disponible en esta ficha (heredado del modelo base NVIDIA; no detallado en la informacion proporcionada) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8) |
| Tamano del repositorio | 0,7 GB |
| Libreria | onnx |
| Pipeline | automatic-speech-recognition |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento: se limita a redistribuir los ficheros int8 generados por istupakov a partir de `nvidia/parakeet-tdt-0.6b-v3`. Por el nombre y la referencia al modelo base, se trata de un transductor TDT de NVIDIA, una variante de los modelos RNN-T en la que el predictor emite conjuntamente un token y una duracion, lo que reduce el numero de pasos de decodificacion y mejora la eficiencia frente a CTC o RNN-T clasico. El encoder suele ser un FastConformer, optimizado para secuencias de audio largas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco habitual en ASR) ni innovaciones adicionales. La unica transformacion aplicada en esta cadena es la exportacion a ONNX y la cuantizacion a int8, que reduce el tamano y acelera la inferencia en CPU a costa de una posible perdida menor de precision en la transcripcion.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) a partir de audio en formato estandar.
- Decodificacion TDT con prediccion conjunta de token y duracion, lo que permite manejar audio de longitud variable.
- Inferencia mediante ONNX Runtime a traves de la libreria `onnx-asr`, sin necesidad de PyTorch.
- Ejecucion en CPU y en GPU con soporte ONNX Runtime.
- Cuantizacion int8 para reducir huella de memoria y latencia.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion, timestamps por palabra, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte audio grabado en texto para actas automaticas, aprovechando su tamano reducido para ejecutarse en servidores sin GPU.
- Subtitulado de video: integrado en un pipeline que extrae audio con ffmpeg y lo pasa por `onnx-asr`, genera subtitulos en lotes con coste computacional bajo.
- Atencion al cliente con analitica de voz: transcripcion de grabaciones de call center para busqueda, clasificacion y cumplimiento normativo, con despliegue en contenedores ligeros.
- Asistentes de voz en local: transcripcion en el dispositivo en aplicaciones de escritorio o moviles donde no se quiere enviar audio a la nube, gracias al formato ONNX int8.
- Accesibilidad: generacion de transcripciones en directo para personas con discapacidad auditiva en entornos educativos o corporativos.
- Pipelines de datos para entrenamiento de modelos de lenguaje: conversion masiva de corpus de audio a texto para construir datasets, con un runtime estable fijado por este mirror.
- Verificacion de calidad de audio en produccion: transcripcion de muestras para detectar silencios, ruido o fallos en grabaciones antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos int8 de aproximadamente 0,7 GB, la huella en memoria es del orden de 1 GB o inferior, pero no se confirma en la documentacion.
- GPU recomendadas: no especificadas en la informacion; al ser ONNX, es compatible con cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque el dato no esta confirmado.
- Opciones de despliegue: ONNX Runtime, libreria `onnx-asr`, y cualquier runtime compatible con ONNX (incluido ONNX Runtime Web para navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| statecs/parakeet-tdt-0.6b-v3-onnx | ~0,6 B | No disponible | ONNX int8 | CC BY 4.0 | Hugging Face (mirror) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6 B | No disponible | ONNX int8 | CC BY 4.0 | Hugging Face (fuente) |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | No disponible | PyTorch (NeMo) | No disponible en esta ficha | Hugging Face (modelo base) |

No se dispone de datos de rendimiento para comparar numericamente con alternativas como Whisper o Wav2Vec2; la comparativa se limita a aspectos de formato, licencia y origen.

## Limitaciones y advertencias

- Es un mirror no oficial: no esta mantenido por NVIDIA ni por istupakov, por lo que no habra soporte ni actualizaciones garantizadas.
- Solo incluye la variante int8; la cuantizacion puede degradar ligeramente la precision frente al modelo en punto flotante.
- No se documentan los idiomas soportados en esta ficha; hay que consultar el modelo base NVIDIA para confirmar cobertura linguistica.
- Riesgo de alucinacion en ASR: en audio ruidoso o con habla solapada pueden aparecer transcripciones incorrectas o texto inventado, comportamiento comun en modelos transductores.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria a NVIDIA e istupakov; no se permite reclamar endoso.
- No se especifican requisitos de preprocesado (frecuencia de muestreo, normalizacion) en la informacion disponible; deben consultarse en la documentacion de `onnx-asr`.
- El repositorio se creo y actualizo en diciembre de 2026 segun los metadatos; verificar la fecha real antes de confiar en el como fuente fija.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/statecs/parakeet-tdt-0.6b-v3-onnx
- Repositorio fuente (istupakov): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
