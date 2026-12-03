# voxnexusai/VoxNexus-ASR-zh-28M-v1

## Resumen

VoxNexus-ASR-zh-28M-v1 es un modelo de reconocimiento automatico del habla (ASR) en chino mandarin, desarrollado por voxnexusai. Se distribuye como un modelo compacto de aproximadamente 28 millones de parametros, orientado a inferencia en streaming y despliegue en entornos con recursos limitados. La arquitectura es Zipformer, una variante de conformer empleada habitualmente en la familia de herramientas sherpa-onnx para ASR en tiempo real.

El modelo se publica en formatos ONNX y MNN, lo que facilita su integracion en aplicaciones nativas y moviles a traves de sherpa-onnx. Su tamano reducido (repo de 0,3 GB) y su naturaleza de streaming lo hacen adecuado para transcripcion en vivo de audio en chino, aunque su cobertura linguistica se limita exclusivamente a ese idioma.

La relevancia actual del modelo radica en su perfil de eficiencia: un ASR de streaming en chino con pesos ligeros que puede ejecutarse en CPU y en dispositivos de borde. No obstante, el acceso esta restringido (gated) y la licencia es propietaria (voxnexus-asr-community-1.0), lo que condiciona su uso comercial. La informacion publica disponible es escasa y no incluye detalles sobre datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (variante de conformer para ASR en streaming) |
| Parametros totales | aproximadamente 28 M (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y MNN; no se detallan variantes cuantizadas) |
| Idiomas soportados | chino (zh) |
| Licencia | voxnexus-asr-community-1.0 (licencia propietaria de comunidad, acceso gated) |
| Formato de pesos | ONNX, MNN |

## Arquitectura y entrenamiento

El modelo emplea Zipformer, una arquitectura basada en conformer con atencion y convolucion, disenada especificamente para reconocimiento de voz en streaming con baja latencia. Esta familia de modelos es la utilizada por el ecosistema sherpa-onnx (k2-fsa) para ASR en tiempo real, lo que sugiere compatibilidad con dicho runtime. El modelo se distribuye en ONNX y MNN, formatos orientados a inferencia en produccion y en dispositivos moviles.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion o RLHF, ni innovaciones tecnicas adicionales mas alla de la propia arquitectura Zipformer. Tampoco se detalla si el modelo incorpora decodificacion especulativa u otras optimizaciones. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla en chino mandarin, con soporte de inferencia en streaming.
- Transcripcion de audio en tiempo real gracias a la arquitectura Zipformer orientada a flujo continuo.
- Despliegue en entornos ligeros mediante ONNX y MNN, incluidos dispositivos de borde y moviles.
- Integracion con el runtime sherpa-onnx para pipelines de ASR.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni deteccion de idioma.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidad multilingue limitada exclusivamente al chino.

## Casos de uso

- Transcripcion en vivo de reuniones y videollamadas en chino: el modo streaming permite generar subtitulos a medida que se habla, con baja latencia, adecuado para herramientas de colaboracion.
- Subtitulado automatico de contenido audiovisual en chino: el modelo puede procesar pistas de audio y generar subtitulos sincronizados, integrándose en pipelines de postproduccion.
- Asistentes de voz en aplicaciones moviles: al distribuirse en MNN y ONNX, puede ejecutarse en el dispositivo sin enviar audio a la nube, reduciendo latencia y mejorando la privacidad.
- Dictado y transcripcion en aplicaciones de productividad: integracion en editores de texto o notas de voz para convertir habla en texto en chino en tiempo real.
- Atencion al cliente con analitica de voz: transcripcion de llamadas para su posterior analisis, clasificacion y busqueda, aprovechando el bajo coste computacional del modelo.
- Sistemas de accesibilidad: generacion de subtitulos en directo para personas con discapacidad auditiva en entornos de habla china.
- Procesamiento por lotes de archivos de audio en servidores con CPU: su tamano reducido permite desplegar muchas instancias en paralelo sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 28 M de parametros, la huella de memoria es muy reducida; es probable que quepa en menos de 1 GB en precision FP32, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y dispositivos de borde, por lo que GPUs de consumo como RTX 3060 o superiores no serian necesarias.
- Compatibilidad con GPU de consumo: si, previsiblemente en cualquier GPU moderna, aunque el diseno apunta a inferencia en CPU.
- Opciones de despliegue: sherpa-onnx (runtime principal segun los tags), ONNX Runtime y MNN. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxNexus-ASR-zh-28M-v1 | ~28 M | no disponible | zh | voxnexus-asr-community-1.0 (gated) | Hugging Face, acceso restringido |
| Modelos Zipformer de sherpa-onnx (k2-fsa) | variable (decenas de M) | no disponible | multi (incluye zh) | Apache 2.0 (habitual) | Hugging Face, acceso abierto |
| Whisper small (OpenAI) | 244 M | 30 s de audio | multi (99 idiomas) | MIT | Hugging Face, acceso abierto |

La comparativa se basa en caracteristicas generales de modelos de la misma categoria; no se dispone de datos de rendimiento comparativos para VoxNexus-ASR-zh-28M-v1. Los modelos Zipformer de k2-fsa y Whisper small se citan como alternativas de referencia por tamano y tarea, pero sus cifras concretas no se han verificado en esta ficha.

## Limitaciones y advertencias

- Cobertura linguistica limitada exclusivamente al chino; no soporta otros idiomas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia propietaria (voxnexus-asr-community-1.0): es imprescindible revisar los terminos antes de cualquier uso comercial; no se garantiza permiso de uso en produccion.
- Ausencia de documentacion sobre datos de entrenamiento, lo que impide evaluar sesgos demograficos, dialectales o de dominio.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o terminologia especializada, comun en modelos ASR de este tamano.
- No se documentan mecanismos de puntuacion, normalizacion de texto ni deteccion de hablantes.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.
- El modelo es muy reciente (creado en noviembre de 2026) y cuenta con muy pocas descargas, por lo que su madurez en produccion no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxnexusai/VoxNexus-ASR-zh-28M-v1
- Repositorio sherpa-onnx (runtime compatible segun tags): https://github.com/k2-fsa/sherpa-onnx
- Repositorio k2-fsa (familia Zipformer): https://github.com/k2-fsa
