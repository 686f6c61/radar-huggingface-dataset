# raidwaleed/granite-speech-5.0-470m-turboctc-ONNX

## Resumen
Granite Speech 5.0 470M TurboCTC (ONNX) es una exportación no oficial a formato ONNX del modelo de reconocimiento automático del habla ibm-granite/granite-speech-5.0-470m-turboctc de IBM, publicada por el usuario raidwaleed. El modelo original es un sistema ASR multilingüe de 470 millones de parámetros basado en la familia Granite Speech 5, pensado para transcripción de voz en siete idiomas (inglés, francés, alemán, español, portugués, italiano y japonés) con un coste computacional moderado.

Esta versión concreta está optimizada para ejecutarse con Transformers.js, lo que permite desplegar la transcripción directamente en navegador o en Node.js sin infraestructura de servidor dedicada. La exportación cuantiza los pesos en cuatro precisiones (fp32, fp16, q8, q4, q4f16), reduciendo el tamaño del modelo desde 1,9 GB hasta 297 MB.

Su relevancia actual radica en la combinación de dos factores: la adopción del formato ONNX para inferencia ligera en entornos web, y la disponibilidad de un modelo ASR multilingüe con licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. Se requiere una versión aún no publicada de Transformers.js con soporte para Granite Speech 5.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Granite Speech 5 (familia oficial ibm-granite); detalles arquitectónicos del encoder/decoder no disponibles en la información proporcionada |
| Parametros totales | 470 millones |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (1,9 GB), fp16 (949 MB), q8 (536 MB), q4 (364 MB), q4f16 (297 MB) |
| Idiomas soportados | multilingual, en, fr, de, es, pt, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para Transformers.js) |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 4,0 GB |

## Arquitectura y entrenamiento
La model card de esta exportación no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Se indica explícitamente que la información sobre datos de entrenamiento, evaluaciones y uso previsto se encuentra en la model card original de ibm-granite/granite-speech-5.0-470m-turboctc. En la información disponible no se detallan el tipo de arquitectura (transformer, CNN, híbrida), el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO.

La innovación técnica destacable de esta versión es la exportación a ONNX con cuantización en varias precisiones y la integración con Transformers.js. Según la model card, esta librería requiere una versión con soporte para Granite Speech 5 que todavía no ha sido publicada. El autor incluye una comprobación superficial de la conversión midiendo las palabras cambiadas frente al modelo PyTorch original sobre cinco clips cortos en inglés (189 palabras): fp32 y fp16 cambian 0 palabras, q8 cambia 6 y q4/q4f16 cambian 21, principalmente por pérdida de puntuación y mayúsculas. El autor advierte que esta prueba no es una evaluación de precisión.

## Capacidades
- Reconocimiento automático del habla (ASR) en node árabe? no, en: inglés, francés, alemán, español, portugués, italiano y japonés, según los idiomas declarados en el repositorio.
- Transcripción de voz en entornos JavaScript (Node.js y navegador) mediante el pipeline automatic-speech-recognition de Transformers.js.
- Ejecución en CPU con Node.js (todas las versiones probadas) y en WASM con Chromium (q8 y q4).
- Uso con WebGPU no verificado por el autor.
- No se mencionan otras capacidades (traducción, diarización, timestamps, tool calling, agentes, visión, razonamiento) ni constan en la información proporcionada.

## Casos de uso
- Transcripción en el navegador: integrar el pipeline de Transformers.js en una aplicación web para transcribir audio del usuario sin enviar datos a un servidor, usando la variante q8 (536 MB) como equilibrio entre calidad y tamaño.
- Herramientas de accesibilidad: subtitulado en tiempo real de contenido en inglés, español, francés o japonés en aplicaciones de escritorio basadas en Node.js, aprovechando el modelo multilingüe y la licencia permisiva.
- Procesamiento local de reuniones: transcripción de grabaciones en portugués, italiano o alemán en un ordenador de escritorio con CPU, empleando la variante q4f16 (297 MB) cuando la puntuación y mayúsculas no son críticas.
- Servicio de backend ligero: generar transcripciones de audio en un servicio Node.js sin dependencias de Python, reduciendo la huella de memoria gracias a la versión q8 o q4.
- Prototipado rápido de pipelines de voz: validar prototipos de transcripción multilingüe con una API JavaScript sencilla (pipeline("automatic-speech-recognition", ...)) sin instalar PyTorch.
- Pipelines de minería de audio: procesar lotes de clips cortos en inglés con fp16 (949 MB) cuando se requiere fidelidad de puntuación y mayúsculas similar al modelo original (0 palabras cambiadas en la prueba del autor).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor únicamente incluye una comprobación de conversión ("Words changed") que no constituye una evaluación de precisión, con estos valores:

| dtype | Tamano | Palabras cambiadas (189 palabras) |
|---|---|---|
| fp32 | 1,9 GB | 0 |
| fp16 | 949 MB | 0 |
| q8 | 536 MB | 6 |
| q4 | 364 MB | 21 |
| q4f16 | 297 MB | 21 |

## Requisitos de hardware
- VRAM/RAM estimada según cuantización: 1,9 GB (fp32), 949 MB (fp16), 536 MB (q8), 364 MB (q4), 297 MB (q4f16), más el overhead del entorno de ejecución.
- GPU: no especificadas en la información proporcionada; no se ha probado WebGPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (470 M parámetros), las variantes q8 y q4 deberían caber holgadamente en cualquier GPU de consumo, aunque el autor no ha verificado el rendimiento en WebGPU.
- Opciones de despliegue: Transformers.js (Node.js y WASM en navegador). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para esta exportación ONNX.
- Latencia y throughput: no disponibles.
- Entorno probado: CPU (Node.js, todas las versiones probadas) y WASM (Chromium, q8 y q4).

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparaciones con modelos alternativos en la información proporcionada; la model card remite a la ficha del modelo original de IBM para más detalles. La única comparación disponible es entre las cuantizaciones de esta misma exportación (ver tabla de benchmarks y especificaciones).

## Limitaciones y advertencias
- Exportación no oficial: no está publicada por IBM, sino por el usuario raidwaleed; cualquier comportamiento fuera del modelo original es responsabilidad de la conversión.
- Requiere una versión de Transformers.js con soporte para Granite Speech 5 todavía no publicada (issue #1996), por lo que el uso está bloqueado hasta que se lance.
- Las versiones de 4 bits (q4, q4f16) pierden mayoritariamente puntuación y mayúsculas, además de algunos errores de palabras (21 de 189 en la prueba del autor); no son adecuadas cuando la fidelidad tipográfica es importante.
- WebGPU no ha sido probado; el rendimiento en GPU no está verificado.
- Datos de entrenamiento, sesgos y evaluación ausentes en esta model card: deben consultarse en la ficha del modelo original ibm-granite/granite-speech-5.0-470m-turboctc.
- Contexto máximo y rendimiento por idioma no disponibles.
- Licencia Apache 2.0: permite uso comercial y modificación, sin restricciones adicionales indicadas en la información proporcionada.
- Riesgo de alucinación: no documentado para este modelo ASR; se recomienda revisar la ficha original para advertencias específicas sobre transcripciones erróneas.

## Enlaces
- Repositorio ONNX: https://huggingface.co/raidwaleed/granite-speech-5.0-470m-turboctc-ONNX
- Modelo base original: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Transformers.js: https://github.com/huggingface/transformers.js
- Issue de soporte Granite Speech 5 en Transformers.js: https://github.com/huggingface/transformers.js/issues/1996
- Audio de ejemplo usado en el código de la model card: https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/jfk.wav
