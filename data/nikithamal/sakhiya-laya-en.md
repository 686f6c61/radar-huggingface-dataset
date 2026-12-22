# NikitHamal/sakhiya-laya-en

## Resumen

Sakhiya Laya EN es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Nikit Hamal, publicado en Hugging Face bajo el identificador `NikitHamal/sakhiya-laya-en`. Se trata de un modelo extremadamente compacto: 4,5 millones de parámetros y apenas 5,18 MB en formato ONNX con cuantización INT8, lo que lo hace apto para inferencia en CPU y en navegador.

La arquitectura combina un encoder-decoder neuronal con un sintetizador acústico de tipo source-filter denominado LayaSF, que genera audio mono a 24 kHz. El modelo se distribuye como dos ficheros ONNX separados (encoder de fonemas y prosodia, y decoder de parámetros acústicos) junto con un `config.json` que contiene la tabla de símbolos fonéticos y los parámetros DSP del sintetizador.

Su relevancia radica en el tamaño reducido y en la posibilidad de ejecución local sin GPU, orientado a aplicaciones web y embebidas. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la licencia es una licencia propia de vista previa (Sakhiya Preview Model License v1.0) con restricciones específicas sobre redistribución y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acústico source-filter (LayaSF) |
| Parametros totales | 4,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ficheros `.int8.onnx`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamano total de pesos | 5,18 MB |
| Libreria | ONNX Runtime |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de dos etapas. La primera es un encoder neuronal que recibe la secuencia de fonemas y produce representaciones de prosodia; la segunda es un decoder que genera parámetros acústicos que alimentan un sintetizador source-filter ligero (LayaSF) encargado de la síntesis de la señal de audio. El resultado es audio mono a 24 kHz.

Los pesos se distribuyen en dos ficheros ONNX cuantizados a INT8: `laya_enc.int8.onnx` (2,04 MB) para el encoder de fonemas y prosodia, y `laya_dec.int8.onnx` (3,14 MB) para el decoder de parámetros acústicos. El fichero `config.json` contiene la tabla de símbolos fonéticos y los parámetros DSP del sintetizador source-filter. La implementación de referencia del sintetizador se encuentra en `docs/laya_sf.js` dentro del repositorio de GitHub del proyecto.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o muestras utilizadas, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio mono a 24 kHz.
- Conversión de texto a fonemas mediante la tabla de símbolos incluida en `config.json`.
- Generación de prosodia y parámetros acústicos mediante el encoder-decoder neuronal.
- Síntesis de la forma de onda mediante el sintetizador source-filter LayaSF.
- Ejecución en CPU y en navegador mediante ONNX Runtime y el SDK web `sakhiya.js`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada).
- No se documenta soporte multilingüe: el modelo está limitado al inglés.

## Casos de uso

- Lectura de texto en aplicaciones web: el modelo puede cargarse en el navegador mediante el SDK `sakhiya.js` y reproducir texto en inglés sin servidor backend, gracias a su tamaño de 5,18 MB en ONNX.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al ejecutarse en CPU con cuantización INT8, es adecuado para dispositivos sin GPU dedicada que necesiten síntesis de voz en inglés.
- Generación de avisos y notificaciones habladas: integrable en pipelines de servidor con ONNX Runtime para convertir mensajes cortos en audio a 24 kHz.
- Accesibilidad web: narración de contenido textual para usuarios con discapacidad visual en páginas que requieran síntesis local sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en inglés con un modelo ligero antes de escalar a soluciones mayores.
- Sistemas de kiosco o terminales interactivas: síntesis de respuestas en inglés en tiempo real en hardware de bajo consumo, con la ventaja de no requerir conexión a internet.
- Investigación en síntesis source-filter: el modelo y su sintetizador de referencia (`docs/laya_sf.js`) sirven como base reproducible para experimentos académicos sobre arquitecturas compactas de TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el modelo está diseñado para CPU. Los pesos ocupan 5,18 MB en INT8.
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Compatibilidad con GPU consumer: irrelevante dado el tamaño; puede ejecutarse en cualquier CPU moderna.
- Opciones de despliegue: ONNX Runtime (servidor o local), SDK web `sakhiya.js` en navegador, e integración personalizada siguiendo `INTEGRATION.md` del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de TTS ultracompacto en ONNX para CPU, pero no se han encontrado métricas que permitan una comparación cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Sakhiya Laya EN | 4,5 M | no disponible | Sakhiya Preview Model License v1.0 | ONNX (INT8) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks de calidad, inteligibilidad ni naturalidad, por lo que el rendimiento real no está verificado.
- La licencia Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria (`Voice by Sakhiya` más enlace al repositorio), pero prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con las salidas o los pesos, y la suplantación de identidad.
- El repositorio presenta 0 descargas y 0 likes, lo que indica un modelo recién publicado y sin validación comunitaria.
- No se documenta el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos potenciales en la voz generada.
- Al ser un modelo de síntesis de voz, existe riesgo de uso indebido para suplantación, explícitamente prohibido por la licencia.
- No se dispone de información sobre latencia, throughput ni calidad subjetiva (MOS) en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-en
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
