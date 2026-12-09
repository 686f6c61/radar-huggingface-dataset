# pshetye/onnx-community-whisper-tiny

## Resumen

`pshetye/onnx-community-whisper-tiny` es una copia sin modificaciones de los ficheros del repositorio `onnx-community/whisper-tiny` en su revision `ff4177021cc41f7db950912b73ea4fdf7d01d8e7`. No se trata de un modelo entrenado por el autor del repositorio (pshetye), sino de un espejo (mirror) creado para que la plataforma TinyBench.Tools pueda descargar los pesos de forma fiable. El autor original del modelo es OpenAI (Whisper), y la conversion a formato ONNX corresponde a la comunidad `onnx-community`.

Se trata de Whisper Tiny, la variante mas pequena de la familia Whisper de reconocimiento automatico del habla (ASR). Es un modelo encoder-decoder basado en transformer, disenado para transcripcion de audio multilingue y traduccion de voz a texto. Su interes radica en que, al estar cuantizado y en formato ONNX, puede ejecutarse en entornos con recursos muy limitados (navegador, dispositivos de borde, CPU sin GPU) con un coste de almacenamiento de aproximadamente 41 MB entre encoder y decoder.

La relevancia de esta ficha es acotada: el repositorio es un artefacto de distribucion, no una publicacion de investigacion. No aporta mejoras tecnicas sobre el Whisper Tiny original y no incluye model card propia mas alla de la nota de copia. Toda la informacion tecnica sustantiva procede del modelo original de OpenAI/onnx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | no disponible en la informacion proporcionada (Whisper Tiny se situa en el orden de 39 M, dato no confirmado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de Whisper procesa ventanas de audio de 30 s, dato no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | cuantizacion ONNX (ficheros `encoder_model_quantized.onnx` y `decoder_model_merged_quantized.onnx`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder y decoder separados, decoder fusionado, cuantizados) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Tiny de OpenAI, un transformer encoder-decoder para reconocimiento automatico del habla. El encoder procesa espectrogramas Mel del audio de entrada y el decoder genera tokens de texto de forma autorregresiva. La variante Tiny es la de menor capacidad de la familia Whisper, pensada para inferencia de baja latencia y despliegue en recursos restringidos.

La informacion proporcionada no incluye detalles sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas especificas. Lo unico verificable es el proceso de conversion: los pesos originales se exportaron a ONNX y se cuantizaron, generando dos grafos (`encoder_model_quantized.onnx` de 10.124.990 bytes y `decoder_model_merged_quantized.onnx` de 30.719.241 bytes). El repositorio incluye `config.json`, `generation_config.json` y `tokenizer.json` para la ejecucion con runtime ONNX.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun el modelo Whisper original.
- Traduccion de voz a texto (capacidad nativa de Whisper, no confirmada de forma explicita en la informacion proporcionada).
- Ejecucion en formato ONNX cuantizado, apta para entornos de inferencia ligeros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): solo audio de entrada; sin vision ni modo de razonamiento.

## Casos de uso

- Transcripcion de audio en el navegador: al estar en ONNX cuantizado, puede cargarse con ONNX Runtime Web para transcribir notas de voz o reuniones directamente en el cliente, sin enviar el audio a un servidor.
- Subtitulado en tiempo casi real en dispositivos de borde: su tamano reducido (unos 41 MB de pesos) permite ejecutarlo en Raspberry Pi o moviles para generar subtitulos de videos cortos.
- Preprocesado de pipelines de voz: usar el modelo como primer paso de transcripcion en un sistema mayor (por ejemplo, un asistente conversacional) donde la latencia importa mas que la precision maxima.
- Prototipado rapido de aplicaciones ASR: util para validar una idea de producto de voz antes de invertir en modelos mayores o en APIs de pago.
- Verificacion de integridad en TinyBench: el propio proposito del repositorio, que sirve como fuente fiable con comprobacion SHA-256 de cada fichero para la plataforma TinyBench.Tools.
- Transcripcion offline en entornos sin conectividad: al no requerir servicio remoto, encaja en escenarios de campo o sistemas air-gapped con CPU.
- Indexacion de archivos de audio en busquedas: transcribir lotes de grabaciones para hacerlas buscables por texto en un catalogo interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros cuantizados (unos 41 MB en total) la huella de pesos es muy baja y cabe en memoria de CPU.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion en CPU y entornos ligeros; cualquier GPU moderna puede ejecutarlo, pero no hay datos de rendimiento publicados.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano reducido de los pesos; no se dispone de cifras de VRAM exactas.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web), transformers.js y cualquier runtime compatible con grafos ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pshetye/onnx-community-whisper-tiny (este) | no disponible (variante Tiny) | no disponible | Apache-2.0 | ONNX cuantizado | Copia espejo de onnx-community/whisper-tiny |
| onnx-community/whisper-tiny | no disponible (variante Tiny) | no disponible | Apache-2.0 | ONNX | Repositorio original del que se copia |
| Otras variantes Whisper (base, small, medium, large) | no disponible | no disponible | MIT/Apache-2.0 segun variante | no disponible | Mayor capacidad y coste; no comparadas con datos en esta ficha |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es una copia byte a byte de otro repositorio; no debe citarse como trabajo original ni atribuirse a pshetye.
- No incluye model card propia con detalles de entrenamiento, sesgos o evaluacion; cualquier analisis de calidad debe remitirse al Whisper Tiny original.
- Whisper Tiny, por su tamano, tiene menor precision que variantes mayores; no se dispone de cifras concretas en esta informacion.
- Riesgo de alucinacion en transcripciones de audio con ruido o silencios, comportamiento conocido de la familia Whisper; no cuantificado aqui.
- Idiomas soportados no confirmados en la informacion proporcionada; verificar en la documentacion de Whisper original antes de usarlo en produccion multilingue.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y el contenido de la carpeta `original/` incluida en el repositorio.
- La fecha de creacion indicada (2026-12-08) resulta anomala; conviene verificar la procedencia y los hashes SHA-256 antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/onnx-community-whisper-tiny
- Repositorio original: https://huggingface.co/onnx-community/whisper-tiny/tree/ff4177021cc41f7db950912b73ea4fdf7d01d8e7
- Plataforma TinyBench.Tools: https://tinybench.tools
