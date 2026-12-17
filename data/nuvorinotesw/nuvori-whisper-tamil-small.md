# nuvorinotesw/nuvori-whisper-tamil-small

## Resumen

Nuvori Whisper Tamil small es una conversión a ONNX de 8 bits del modelo vasista22/whisper-tamil-small, desarrollado originalmente por el Speech Lab del IIT Madras. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper small de OpenAI, ajustado específicamente para el idioma tamil y empaquetado para su ejecución en navegador mediante Transformers.js.

La relevancia de esta ficha radica en que permite ejecutar ASR en tamil directamente en el cliente (navegador web) sin necesidad de infraestructura de servidor, gracias a la cuantización a 8 bits y al formato ONNX. El modelo original reporta una tasa de error del 9,11 % en Google FLEURS y del 7,95 % en Common Voice 11 (datos autodeclarados por los autores).

El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible (modelo base "small" de Whisper, del orden de 244 M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX cuantizado) |
| Idiomas soportados | tamil (modelo ajustado para tamil; no se detallan otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para Transformers.js) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla. La versión original (vasista22/whisper-tamil-small) fue ajustada por el Speech Lab del IIT Madras sobre el modelo Whisper small para el idioma tamil. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta copia concreta es su conversión a ONNX con cuantización de 8 bits para su uso con Transformers.js, lo que permite la inferencia en navegador. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en tamil.
- Ejecución en navegador mediante Transformers.js y formato ONNX.
- Inferencia con pesos cuantizados a 8 bits para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del tamil.
- No se documentan capacidades especiales como modo thinking, visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de audio en tamil en aplicaciones web: el modelo puede ejecutarse íntegramente en el navegador del usuario mediante Transformers.js, eliminando la necesidad de enviar audio a un servidor y reduciendo la latencia de red.
- Subtitulado automático de vídeos en tamil: integrado en un reproductor web, permite generar subtítulos en tiempo real o en diferido sin infraestructura backend.
- Accesibilidad para personas con discapacidad auditiva: transcripción de contenido hablado en tamil directamente en el cliente, con la privacidad que supone no salir del dispositivo.
- Dictado por voz en aplicaciones web en tamil: captura de voz del usuario y conversión a texto para formularios, notas o búsquedas dentro de una aplicación web.
- Procesamiento de grabaciones de reuniones en tamil: transcripción de audio almacenado localmente en el navegador para generar actas o resúmenes posteriores.
- Aplicaciones educativas de aprendizaje de tamil: transcripción de pronunciaciones del alumno para evaluar o comparar con texto de referencia, ejecutándose en el dispositivo sin coste de servidor.

## Benchmarks y rendimiento

La model card reporta los siguientes datos autodeclarados por los autores del modelo original:

| Benchmark | Tasa de error |
|---|---|
| Google FLEURS (tamil) | 9,11 % |
| Common Voice 11 (tamil) | 7,95 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,7 GB en disco; con cuantización de 8 bits, la huella en memoria es del orden de cientos de megabytes (estimación no confirmada en la información).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el objetivo declarado es la ejecución en navegador (CPU/WebGPU del cliente), no en GPU dedicada de servidor.
- Opciones de despliegue: Transformers.js (navegador); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvori-whisper-tamil-small (ONNX 8-bit) | no disponible | no disponible | 9,11 % FLEURS / 7,95 % CV11 (heredado) | Apache 2.0 | Hugging Face, Transformers.js |
| vasista22/whisper-tamil-small | no disponible | no disponible | 9,11 % FLEURS / 7,95 % CV11 | Apache 2.0 | Hugging Face |
| Whisper small (original, OpenAI) | ~244 M (no confirmado) | no disponible | no disponible para tamil | MIT (no confirmado en la informacion) | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: el modelo está ajustado para tamil; no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo está empaquetado para Transformers.js en navegador; no se documenta su uso en servidores con frameworks de inferencia habituales. La cuantización a 8 bits puede degradar la precisión respecto al modelo original, aunque no se reportan métricas de la versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/nuvorinotesw/nuvori-whisper-tamil-small
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-small
