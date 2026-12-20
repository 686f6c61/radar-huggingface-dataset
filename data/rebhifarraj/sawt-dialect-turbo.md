# RebhiFarraj/sawt-dialect-turbo

## Resumen

sawt-dialect-turbo es una version cuantizada a 8 bits en formato ONNX de oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2, un modelo de reconocimiento automatico del habla (ASR) basado en Whisper large-v3-turbo y ajustado para dialectos del arabe. Lo publica el usuario RebhiFarraj con el objetivo declarado de ejecutar transcripcion de voz a texto directamente en el navegador mediante la libreria Transformers.js.

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo y el entrenamiento original del autor del modelo base; esta ficha no aporta pesos nuevos ni entrenamiento adicional, solo una exportacion ONNX de 8 bits (el repositorio ocupa 0,9 GB). Su relevancia practica es que permite desplegar ASR de arabe dialectal en entornos web sin servidor GPU, aunque los datos publicados sobre el modelo son muy escasos: 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) |
| Parametros totales | no disponible (heredados del modelo base; Whisper large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja sobre ventanas de audio de 30 s, dato de la arquitectura base, no confirmado en la ficha) |
| Tipos de cuantizacion | 8 bits (ONNX) |
| Idiomas soportados | arabe (ar), incluidos dialectos segun el modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para Transformers.js) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2 |
| Libreria | transformers.js |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper large-v3-turbo, un modelo encoder-decoder de tipo transformer disenado para transcripcion y traduccion de voz, en su variante "turbo" con menos capas de decodificacion que large-v3. El ajuste a dialectos arabes y el entrenamiento provienen integramente de oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2; la model card indica explicitamente que "los pesos originales y el entrenamiento son de los propietarios del modelo original".

Esta version concreta es una exportacion cuantizada a 8 bits en ONNX, generada a partir de la exportacion ONNX de OpenVoiceOS-Model-Exports (whisper-large-v3-turbo-arabic-dialectal-v2-onnx), pensada para inferencia en navegador con Transformers.js. No se dispone de informacion sobre el numero de tokens de audio utilizados en el ajuste del modelo base, la composicion del dataset dialectal ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) en arabe, con enfasis en variantes dialectales segun el modelo base.
- Ejecucion en navegador del cliente mediante Transformers.js y pesos ONNX, sin necesidad de backend.
- Inferencia cuantizada a 8 bits para reducir el tamano del modelo (0,9 GB en el repositorio).
- Integracion con el pipeline `automatic-speech-recognition` de Hugging Face y Transformers.js.
- Soporte de tool calling: no disponible (no es una capacidad de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al arabe (etiqueta `ar`); no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles.

## Casos de uso

- Transcripcion en el navegador de notas de voz o grabaciones de usuarios en arabe dialectal: el modelo se carga con Transformers.js y procesa el audio localmente, evitando enviar datos de voz a un servidor y reduciendo costes de infraestructura.
- Subtitulado de videos y contenido audiovisual en arabe dialectal: al ser un modelo ASR ajustado a dialectos, es adecuado para generar subtitulos de material informal (entrevistas, podcasts, redes sociales) donde los modelos genericos de arabe estandar fallan mas.
- Aplicaciones web de dictado o busqueda por voz: integrado en una PWA o extension, permite convertir consultas habladas en texto para buscadores internos o formularios sin backend dedicado.
- Accesibilidad para personas con discapacidad auditiva en sitios web arabofonos: transcripcion en tiempo casi real de audio incrustado en la pagina, ejecutandose en el dispositivo del usuario.
- Prototipado rapido de pipelines ASR: al estar en ONNX y ser ligero (0,9 GB), sirve para validar ideas de producto de voz a texto en arabe antes de invertir en infraestructura GPU.
- Procesamiento por lotes de archivos de audio en entornos sin GPU: la cuantizacion a 8 bits reduce requisitos de memoria y permite ejecutar la transcripcion en CPU o en dispositivos de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos ONNX de 8 bits y un repositorio de 0,9 GB, la huella en memoria es del orden de 1 GB o algo inferior, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponibles; al ser un modelo ONNX para Transformers.js, el caso de uso principal es ejecucion en navegador (WebGPU/WebAssembly) o en CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano cuantizado, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Transformers.js (navegador), runtime ONNX (onnxruntime-web, onnxruntime), y potencialmente llama.cpp/Ollama no aplican (no es un modelo GGUF); vLLM y TGI no estan soportados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sawt-dialect-turbo | no disponible (hereda Whisper large-v3-turbo) | no disponible | arabe (dialectal) | Apache 2.0 | ONNX, Transformers.js |
| oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2 | no disponible | no disponible | arabe (dialectal) | no disponible en la informacion | Hugging Face, pesos originales |
| OpenVoiceOS-Model-Exports/whisper-large-v3-turbo-arabic-dialectal-v2-onnx | no disponible | no disponible | arabe (dialectal) | no disponible en la informacion | ONNX |
| Whisper large-v3-turbo (OpenAI) | ~809 M (dato externo no confirmado en la ficha) | ventanas de 30 s (dato externo no confirmado) | multilingue | MIT (dato externo no confirmado) | safetensors, ONNX, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar ajustado a dialectos arabes, puede tener un rendimiento desigual entre variantes regionales y peor en arabe estandar formal.
- Riesgo de alucinacion: los modelos Whisper son conocidos por generar texto plausible en silencios o audio ruidoso; no hay evaluacion publicada para esta version.
- Limitaciones de contexto o idioma: solo se declara arabe (`ar`); no se garantiza soporte de otros idiomas ni de audio fuera de las ventanas tipicas de Whisper.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2, que no aparece en la informacion proporcionada.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no hay benchmarks ni evaluaciones publicadas, y la cuantizacion a 8 bits puede degradar la precision respecto al modelo original; se recomienda validar con un conjunto propio antes de desplegar.
- Dependencia de Transformers.js y ONNX: el despliegue en navegador depende del soporte de WebGPU/WebAssembly del cliente y del tamano de descarga (0,9 GB), que puede ser elevado para usuarios moviles.

## Enlaces

- Hugging Face: https://huggingface.co/RebhiFarraj/sawt-dialect-turbo
- Modelo base: https://huggingface.co/oddadmix/whisper-large-v3-turbo-arabic-dialectal-v2
- Exportacion ONNX de origen: https://huggingface.co/OpenVoiceOS-Model-Exports/whisper-large-v3-turbo-arabic-dialectal-v2-onnx
- Libreria Transformers.js: https://github.com/huggingface/transformers.js
