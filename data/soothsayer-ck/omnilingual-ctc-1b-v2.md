# Soothsayer-CK/omnilingual-ctc-1b-v2

## Resumen

Omnilingual ASR CTC 1B v2 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Meta y redistribuido en este repositorio por Soothsayer-CK para su uso en el proyecto Soothsayer Saga. El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) con aproximadamente 976 millones de parámetros y está diseñado para transcribir voz en alrededor de 1.600 idiomas, lo que lo convierte en una de las propuestas más amplias en cobertura lingüística dentro del ecosistema open source.

La relevancia de esta ficha radica en que el repositorio ofrece conversiones listas para producción en formatos GGUF (16 bits) y ONNX (cuantizado a 7 bits por canal con preparación de audio integrada), lo que facilita el despliegue en CPU sin AVX2 y en entornos con recursos limitados. El modelo se presenta como una versión más precisa pero más lenta que su variante de 300M parámetros, pensada para aplicaciones donde la exactitud de transcripción prima sobre la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) para ASR |
| Parametros totales | 975.674.928 (~976M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F16 (16 bits), ONNX int8 (7 bits por canal, algunas capas en 16 bits) |
| Idiomas soportados | ~1.600 idiomas (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura basada en CTC para reconocimiento automático del habla, con 975.674.928 parámetros. La model card indica que es una versión más precisa y más lenta que la variante de 300M parámetros del mismo proyecto. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable en este repositorio es la conversión del modelo original de Meta a dos formatos: un GGUF en 16 bits (1.95 GB) y un ONNX cuantizado a 7 bits por canal (0.99 GB en el archivo de datos), con la preparación de audio integrada para aceptar directamente audio a 16 kHz. Esta versión ONNX está pensada para CPU sin AVX2, lo que amplía la compatibilidad de despliegue.

## Capacidades

- Reconocimiento automático del habla en aproximadamente 1.600 idiomas.
- Transcripción de audio a texto con precisión superior a la variante de 300M.
- Procesamiento de audio a 16 kHz integrado en la versión ONNX.
- Ejecución en CPU sin AVX2 mediante la conversión ONNX cuantizada.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales adicionales.
- No se dispone de información sobre modos especiales como thinking mode, visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y conferencias multilingües: el modelo puede procesar audio en cualquiera de los ~1.600 idiomas soportados, lo que lo hace adecuado para entornos internacionales donde se requiere una única solución de ASR.
- Subtitulado automático de vídeo: la versión GGUF F16 permite integrarse en pipelines de generación de subtítulos con buena fidelidad, priorizando la precisión sobre la velocidad.
- Atención al cliente por voz: la cobertura multilingüe permite transcribir llamadas en distintos idiomas sin necesidad de desplegar modelos separados por lengua.
- Archivado y búsqueda de contenido audiovisual: la transcripción de grabaciones históricas o archivos de audio permite indexar y buscar por texto en múltiples idiomas.
- Despliegue en dispositivos edge sin AVX2: la versión ONNX cuantizada a 7 bits por canal está diseñada específicamente para CPU sin AVX2, lo que permite ejecutar ASR en hardware antiguo o embebido.
- Investigación lingüística: la amplia cobertura de idiomas facilita la recopilación de transcripciones para estudios comparativos entre lenguas.
- Accesibilidad: generación de transcripciones en tiempo diferido para personas con discapacidad auditiva en contenido multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para la versión GGUF F16 (1.95 GB de pesos) y alrededor de 1 GB para la versión ONNX cuantizada (0.99 GB de datos más 2.8 MB del modelo).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU, especialmente la versión ONNX sin AVX2.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-3 GB de VRAM para la versión F16; la versión ONNX puede ejecutarse en CPU.
- Opciones de despliegue: GGUF (compatible con llama.cpp y derivados), ONNX Runtime para CPU sin AVX2.
- Latencia y throughput estimados: no disponibles; la model card indica que es más lento que la variante de 300M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| Omnilingual ASR CTC 1B v2 | ~976M | no disponible | ~1.600 | Apache-2.0 | GGUF, ONNX |
| Omnilingual ASR CTC 300M | ~300M | no disponible | ~1.600 | Apache-2.0 | no disponible |
| Whisper large-v3 | ~1.550M | 30 s de audio | ~99 | MIT | safetensors, GGUF, ONNX |

La comparativa se limita a la variante de 300M del mismo proyecto (más rápida pero menos precisa según la model card) y a Whisper large-v3 como referencia de ASR multilingüe ampliamente adoptado. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos del modelo.
- Riesgo de alucinación: no se dispone de información específica; en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o idiomas poco representados.
- Limitaciones de contexto o idioma: aunque se declaran ~1.600 idiomas, no se detalla la calidad por idioma ni el soporte real de cada uno.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio es una redistribución no oficial; Meta no respalda esta copia.
- Caveats para producción: la model card advierte de que el modelo es más lento que la variante de 300M; la versión ONNX está cuantizada a 7 bits por canal, lo que puede degradar la precisión frente a la versión F16. El repositorio tiene pocas descargas (105) y ningún like, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Soothsayer-CK/omnilingual-ctc-1b-v2
- Repositorio original de Meta: https://github.com/facebookresearch/omnilingual-asr
