# PageEcho/supertonic-3

## Resumen

Supertonic 3 es un modelo de síntesis de voz (text-to-speech) desarrollado por Supertone Inc., diseñado para ejecutarse íntegramente en dispositivo (on-device) sobre CPU mediante ONNX Runtime. El repositorio aquí descrito, `PageEcho/supertonic-3`, no es un modelo nuevo: es un espejo (mirror) byte a byte de los archivos ONNX públicos del modelo original `Supertone/supertonic-3`, publicado por PageEcho (una aplicación de lectura offline para iOS/iPadOS) para garantizar la disponibilidad de los archivos exactos con los que se verificó su integración.

El modelo consta de unos 99 millones de parámetros distribuidos en cuatro grafos ONNX que se ejecutan en secuencia: un predictor de duración, un codificador de texto, un estimador vectorial y un vocoder. Ofrece diez estilos de voz predefinidos (F1–F5 y M1–M5) como vectores de estilo en JSON y cubre 31 idiomas según la model card original. No se proporciona información sobre arquitectura interna detallada, datos de entrenamiento ni benchmarks en la información disponible.

La relevancia de este repositorio es logística más que técnica: al tratarse de un espejo inmutable con hashes SHA-256 verificables, permite a desarrolladores reproducir exactamente el entorno de inferencia verificado en producción. Para cualquier dato actualizado, demos, benchmarks o SDK, la model card remite al repositorio original de Supertone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro grafos ONNX en secuencia: duration predictor, text encoder, vector estimator, vocoder |
| Parametros totales | ~99M (según model card, sobre los activos ONNX públicos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el espejo no aplica conversión ni cuantización; archivos byte a byte) |
| Idiomas soportados | 31 (lista no incluida en este repositorio; remite a la model card original) |
| Licencia | BigScience OpenRAIL-M |
| Formato de pesos | ONNX (`.onnx`), vectores de estilo en JSON, índice Unicode en JSON |
| Runtime | ONNX Runtime, CPU |
| Voces | 10 estilos predefinidos (F1–F5, M1–M5) como vectores JSON |
| Tamano del repositorio | 401,3 MB (16 archivos) |
| Frecuencia de muestreo de salida | Leída en tiempo de carga desde `onnx/tts.json` (no fijada en código) |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura como una cadena de cuatro grafos ONNX ejecutados en secuencia: `duration_predictor.onnx` (3,7 MB), `text_encoder.onnx` (36,4 MB), `vector_estimator.onnx` (256,5 MB) y `vocoder.onnx` (101,4 MB). El estimador vectorial es el componente de mayor tamaño y presumiblemente concentra la mayor parte de los parámetros. El modelo incorpora un índice Unicode (`unicode_indexer.json`, 0,3 MB) y un archivo de configuración (`tts.json`, 8,3 KB) del que se lee la frecuencia de muestreo de salida en tiempo de carga.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la documentación de este espejo. La model card remite al repositorio original para detalles de arquitectura y entrenamiento. PageEcho documenta únicamente tres decisiones de integración: lectura dinámica de la frecuencia de muestreo desde `tts.json`, limitación de hilos intra-op de ONNX Runtime a `min(4, núcleos activos)` y segmentación del texto en frases sintetizadas una a una.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida de audio en la frecuencia de muestreo configurada en `tts.json`.
- Diez estilos de voz predefinidos: cinco femeninos (F1–F5) y cinco masculinos (M1–M5), seleccionables mediante vectores de estilo JSON.
- Soporte multilingüe: 31 idiomas según la model card original (la lista concreta no está incluida en este repositorio).
- Ejecución on-device sobre CPU mediante ONNX Runtime, sin dependencia de GPU ni de servicios en la nube.
- Procesamiento por frases: el texto se divide en oraciones y se sintetiza secuencialmente, lo que permite streaming parcial de audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento (thinking); el modelo es exclusivamente TTS.

## Casos de uso

- Lectura de libros en voz alta en aplicaciones iOS/iPadOS: es el caso de uso verificado por PageEcho, que integra el modelo en su app de lectura offline. La segmentación por frases y la ejecución en CPU permiten sintetizar capítulos largos sin conexión.
- Accesibilidad para personas con discapacidad visual: el modelo puede narrar contenido textual de aplicaciones y documentos directamente en el dispositivo, sin enviar datos a servidores externos, lo que preserva la privacidad del usuario.
- Asistentes de voz offline: integración en dispositivos sin conectividad o con requisitos de privacidad estrictos (kioscos, terminales industriales, vehículos), donde la inferencia en CPU con ~99M de parámetros es viable en hardware modesto.
- Audiolibros y contenido educativo: generación de narraciones con distintos estilos de voz (F1–F5, M1–M5) para diferenciar personajes o secciones, con selección de voz por vector JSON.
- Localización de contenido multilingüe: al cubrir 31 idiomas, puede emplearse para doblar o narrar contenido en múltiples lenguas desde un único modelo on-device, útil en apps de aprendizaje de idiomas.
- Sistemas de navegación y avisos por voz en tiempo real: la inferencia en CPU y el procesamiento por frases permiten generar avisos cortos con baja latencia en dispositivos embebidos, sin GPU dedicada.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten un TTS ligero y reproducible (hashes SHA-256 verificables) para pipelines de prueba o CI, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este espejo indica explícitamente que PageEcho no ha registrado mediciones de velocidad ni de memoria, y remite a la sección "Performance highlights" de la model card original de Supertone para cifras de precisión de lectura, latencia y memoria.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime. El tamaño total de los pesos ONNX es de ~398 MB (excluyendo vectores de estilo y JSON auxiliares).
- GPU recomendadas: no disponibles; no se documenta soporte GPU. El runtime declarado es ONNX Runtime sobre CPU.
- Cabida en GPU consumer: no aplica según la documentación; el despliegue previsto es en CPU.
- Memoria RAM estimada: no disponible en la información proporcionada; el tamaño de los archivos (~401 MB) da una cota inferior orientativa, pero no se han publicado mediciones.
- Opciones de despliegue: ONNX Runtime (CPU) es el runtime documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS en ONNX.
- Latencia y throughput: no disponibles; PageEcho no registró mediciones y remite a la model card original.
- Ajuste de hilos: la integración de referencia limita los hilos intra-op de ONNX Runtime a `min(4, núcleos activos)`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de TTS on-device que permitan una comparación rigurosa (parámetros, contexto, benchmarks, licencia). Cualquier comparación requeriría consultar la model card original de Supertone y fuentes externas.

## Limitaciones y advertencias

- Este repositorio es un espejo, no un modelo nuevo: no debe citarse como modelo original ni asumirse que recibe actualizaciones. Para versiones nuevas, acudir a `Supertone/supertonic-3`.
- La licencia BigScience OpenRAIL-M impone restricciones de uso (párrafo 5 y Anexo A): prohibido usar el modelo para infringir la ley, dañar a menores, difundir información falsa con intención de perjudicar, suplantar la identidad de personas sin su consentimiento o presentar contenido generado sin declarar que es sintético.
- Obligación de conservar avisos de atribución y copyright (Copyright (c) 2026 Supertone Inc.) y de acompañar el modelo con una copia de la licencia.
- El espejo no está afiliado ni respaldado por Supertone; "Supertonic" y "Supertone" son marcas de Supertone Inc.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo TTS, el riesgo principal es la pronunciación incorrecta o la entonación inadecuada, no la generación de contenido factual.
- Idiomas: se declaran 31, pero la lista concreta no está incluida en este repositorio, por lo que no puede verificarse la cobertura real sin consultar la model card original.
- Longitud de contexto y límites de entrada de texto: no disponibles. La integración de referencia segmenta por frases, lo que sugiere que entradas muy largas deben dividirse.
- No se documentan mediciones de latencia, memoria ni calidad (MOS) en este repositorio; para producción, es necesario validar el rendimiento en el hardware objetivo.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/PageEcho/supertonic-3
- Modelo original de Supertone: https://huggingface.co/Supertone/supertonic-3
- Revisión upstream referenciada: `Supertone/supertonic-3@3cadd1ee6394adea1bd021217a0e650ede09a323`
- Sección de rendimiento de la model card original: https://huggingface.co/Supertone/supertonic-3#performance-highlights
- Página de PageEcho: https://page-echo.com
- App de PageEcho en App Store: https://apps.apple.com/app/id6755965837
