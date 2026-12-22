# Soothsayer-CK/titanet-small

## Resumen

TitaNet-S es un modelo de clasificacion de audio orientado a la extraccion de huellas de voz (voiceprints), originalmente desarrollado por NVIDIA NeMo y redistribuido en este repositorio por el usuario Soothsayer-CK como parte del proyecto Soothsayer Saga. El modelo esta pensado para tareas de reconocimiento de hablante y verificacion de locutor a partir de embeddings de audio, y se distribuye aqui en formato GGUF tras su conversion desde la exportacion ONNX de sherpa-onnx.

Con 6.818.864 parametros (aproximadamente 6,8 millones), es una variante ligera dentro de la familia TitaNet, disenada para ofrecer huellas de voz mas compactas que alternativas como ReDimNet2+. Su relevancia actual radica en que permite ejecutar verificacion de hablante en entornos con recursos limitados, integrarse en pipelines de audio ligeros y desplegarse en formato GGUF compatible con motores de inferencia locales.

Este repositorio no es trabajo propio del autor: es una copia de conveniencia para que el proyecto Soothsayer Saga pueda descargar el modelo, y NVIDIA NeMo no respalda esta distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para extraccion de embeddings de voz, familia TitaNet de NVIDIA NeMo) |
| Parametros totales | 6.818.864 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (unica variante publicada: F32 en GGUF) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma en principio, aunque no se especifica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (titanet-small-F32.gguf, 27,3 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento de esta variante. Se sabe que pertenece a la familia TitaNet de NVIDIA NeMo, orientada a la extraccion de embeddings de hablante, y que este repositorio contiene una conversion a GGUF realizada a partir de la exportacion ONNX de sherpa-onnx. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de refinamiento como RLHF o DPO, ya que se trata de un modelo de clasificacion de audio y no de un modelo generativo de texto.

La innovacion practica de este repositorio es la disponibilidad del modelo en formato GGUF con un fichero de 27,3 MB, lo que facilita su uso en motores de inferencia ligeros y su integracion en aplicaciones de escritorio o embebidas. El repositorio incluye un fichero SHA256SUMS con las sumas de verificacion de cada fichero.

## Capacidades

- Clasificacion de audio y extraccion de embeddings de hablante (voiceprints).
- Verificacion e identificacion de locutor a partir de audio.
- Modelo de audio, por lo que no genera texto ni razona en el sentido de un LLM.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifica).
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Verificacion de locutor en aplicaciones de autenticacion por voz: el modelo genera un embedding del audio entrante que se compara con el voiceprint registrado del usuario para aceptar o rechazar la identidad.
- Identificacion de hablante en grabaciones: dado un conjunto de voiceprints de referencia, el modelo permite asignar segmentos de audio al locutor correspondiente en tareas de diarizacion o etiquetado.
- Integracion en asistentes de voz locales: al ser un modelo de 6,8 millones de parametros y 27,3 MB en GGUF, puede ejecutarse en dispositivos con recursos limitados para personalizar respuestas segun el hablante.
- Pipelines de transcripcion con atribucion de hablante: combinado con un sistema ASR, el modelo aporta la etiqueta de locutor a cada segmento transcrito en reuniones o entrevistas.
- Control de acceso en aplicaciones de escritorio o embebidas: el formato GGUF y el reducido tamano permiten desplegar la verificacion de voz sin depender de servicios en la nube.
- Filtrado y organizacion de archivos de audio: el modelo puede agrupar grabaciones por similitud de voz para clasificar o indexar grandes colecciones de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF F32 ocupa 27,3 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer; la VRAM necesaria sera del orden de decenas de MB, dependiendo del motor y del tamano de los segmentos de audio procesados.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, series RTX 30/40) es mas que suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: motores compatibles con GGUF; el modelo original se distribuye tambien como exportacion ONNX de sherpa-onnx. No se documentan integraciones especificas con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TitaNet-S (este repositorio) | 6.818.864 | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face; original en NVIDIA NGC |
| ReDimNet2+ | no disponible | no disponible | no disponible | no disponible | mencionado en la model card como alternativa con voiceprints mas pesados |
| Otras variantes TitaNet de NVIDIA NeMo | no disponible | no disponible | no disponible | Apache-2.0 (segun el original) | catalogo de NVIDIA NGC |

La unica comparacion documentada en la model card es frente a ReDimNet2+, del que se indica que produce voiceprints mas pesados, sin cifras concretas de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de reconocimiento de hablante, es previsible que el rendimiento varie segun condiciones acusticas, idioma, edad y caracteristicas del locutor, aunque no se documenta.
- Riesgo de alucinacion: no aplica en el sentido de un LLM generativo, pero si existe riesgo de falsos positivos o falsos negativos en la verificacion de locutor.
- Limitaciones de contexto o idioma: no se especifican; el modelo es de audio y no se documenta su comportamiento por idioma.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con la obligacion de conservar avisos de licencia y atribucion. El texto de la licencia esta en el fichero LICENSE del repositorio.
- Caveats para produccion: este repositorio es una copia de terceros (Soothsayer-CK) de un modelo de NVIDIA NeMo, no respaldada por NVIDIA; conviene verificar la integridad con SHA256SUMS y, para produccion, considerar el modelo original en el catalogo de NVIDIA NGC. Solo se publica la variante F32 en GGUF y no hay datos de benchmarks ni de latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soothsayer-CK/titanet-small
- Modelo original en NVIDIA NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/titanet_small
- Exportacion ONNX de referencia (sherpa-onnx): no disponible como enlace directo en la informacion proporcionada.
