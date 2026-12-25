# Sarius9/nyxa-voices

## Resumen

Nyxa voices es un repositorio de ficheros de voz empaquetados para la aplicación de asistente Nyxa. No es un modelo entrenado por el autor: agrupa pesos ONNX de síntesis de voz de terceros, concretamente el modelo Kokoro-82M (exportado a ONNX) y una colección de voces Piper en inglés británico, inglés estadounidense y español, que la aplicación descarga cuando el usuario elige una voz.

El repositorio tiene un tamaño de 0,9 GB y se distribuye bajo una licencia mixta ("mixed-open-licenses"): cada fichero conserva la licencia de su fuente original, que va desde Apache 2.0 para Kokoro hasta CC BY 4.0, CC BY-SA 4.0, CC BY 3.0, CC0, dominio público y Unlicense para las distintas voces Piper. Es relevante porque ofrece un paquete listo para usar en pipelines de text-to-speech locales con ONNX Runtime, sin necesidad de ensamblar manualmente voces de Piper y Kokoro.

La librería declarada en Hugging Face es `piper` y el pipeline es `text-to-speech`. El repositorio no incluye un modelo de lenguaje ni capacidades de razonamiento: su función es exclusivamente convertir texto en audio con voces preentrenadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos TTS neuronales: Kokoro-82M (exportación ONNX) y voces Piper (VITS, formato ONNX) |
| Parametros totales | Kokoro-82M: 82 millones; voces Piper: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de síntesis de voz, no de texto) |
| Tipos de cuantizacion | Kokoro: int8 (`kokoro-v1.0.int8.onnx`); Piper: variantes low, medium y x_low según la voz |
| Idiomas soportados | Inglés británico (en_GB), inglés estadounidense (en_US), español de España (es_ES) y español de México (es_MX) |
| Licencia | Mixta: Apache 2.0 (Kokoro y estilos), CC BY 4.0, CC BY-SA 4.0, CC BY 3.0, CC0, dominio público y Unlicense según el fichero |
| Formato de pesos | ONNX (`.onnx`) con ficheros de configuración `.onnx.json` y estilos `.bin` para Kokoro |

## Arquitectura y entrenamiento

El repositorio combina dos familias de modelos TTS. Por un lado, Kokoro-82M de hexgrad, exportado a ONNX por thewh1teagle/kokoro-onnx, que se distribuye en cuantización int8 junto con ficheros de estilos `.bin` (algunos mezclados) que definen las características de cada voz. Por otro, voces Piper procedentes de rhasspy/piper-voices, cada una con su propio `.onnx.json` de configuración y entrenadas sobre corpus distintos: VCTK (Universidad de Edimburgo, CSTR), Alba, Cori, Hi-Fi TTS (hablante 92), datasets colaborativos de Google para inglés del norte y del sur, Sharvard y otras voces con licencias más permisivas (joe, davefx, kristin, carlfm, ald).

No se dispone de información sobre el proceso de entrenamiento, número de tokens, composición de los datasets ni técnicas de ajuste (RLHF/DPO) porque el repositorio no entrena modelos: únicamente redistribuye artefactos ya publicados por sus autores originales. No consta ninguna innovación técnica propia del autor del repositorio.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés británico, inglés estadounidense, español de España y español de México.
- Múltiples voces por idioma y variante regional, con estilos de voz para Kokoro y voces individuales para Piper.
- Ejecución local en ONNX Runtime, sin dependencia de servicios en la nube.
- Compatibilidad con el ecosistema Piper para las voces Piper y con kokoro-onnx para Kokoro.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio generado.
- No es un modelo de lenguaje: no genera texto, código, matemáticas ni visión.

## Casos de uso

- Asistente de voz local en aplicaciones de escritorio: la aplicación Nyxa descarga la voz elegida y sintetiza respuestas en el dispositivo mediante ONNX Runtime, sin enviar texto a servicios externos.
- Lectura de contenidos en español de España o México: las voces es_ES (sharvard, davefx, carlfm) y es_MX (ald) cubren ambas variantes para narración de artículos, noticias o documentación.
- Audiolibros y narración de textos largos: las voces medium de Piper ofrecen una calidad equilibrada para procesar lotes de texto en pipelines offline.
- Sistemas de accesibilidad: generación de avisos hablados en inglés o español para usuarios con discapacidad visual, ejecutándose en CPU sin GPU.
- Doblaje y prototipado de contenido: pruebas rápidas de locuciones en inglés británico (VCTK, Alba, Cori, northern/southern English) y estadounidense (joe, kristin, Hi-Fi TTS) para vídeos o demos.
- Integración en pipelines de CI/CD o servidores ligeros: al ser ficheros ONNX, las voces se pueden servir con ONNX Runtime o los runners de Piper en contenedores sin aceleración GPU.
- Personalización de voces en aplicaciones de chat: selección dinámica entre voces de distintos acentos y géneros según la preferencia del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad (MOS, WER de ASR sobre audio generado) ni comparativas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. Kokoro-82M en int8 ocupa del orden de decenas de MB de pesos; las voces Piper medium son también ligeras (el repositorio completo ocupa 0,9 GB por incluir varias voces).
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- Consumer GPU: cabe sobradamente en cualquier GPU consumer, e incluso en Raspberry Pi o dispositivos embebidos, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: ONNX Runtime, Piper (librería `piper`), kokoro-onnx y cualquier runner compatible con ficheros `.onnx` y `.onnx.json`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nyxa voices (este repo) | Kokoro-82M + voces Piper | en_GB, en_US, es_ES, es_MX | Mixta (Apache 2.0, CC BY, CC0, etc.) | ONNX | Hugging Face (Sarius9/nyxa-voices) |
| hexgrad/Kokoro-82M | 82 M | Multilingüe (según versión) | Apache 2.0 | PyTorch, ONNX | Hugging Face |
| rhasspy/piper-voices | Variable por voz | Múltiples idiomas | Variada por voz | ONNX | Hugging Face |
| Coqui TTS (XTTS v2) | no disponible en la información | Multilingüe | Coqui Public Model License (no comercial) | PyTorch | Hugging Face |

La ventaja de Nyxa voices frente a Kokoro-82M o piper-voices por separado es la agregación de voces listas para la aplicación Nyxa con sus licencias documentadas fichero a fichero; la desventaja es que no añade modelos propios ni mejoras sobre las fuentes originales.

## Limitaciones y advertencias

- No es un modelo original: redistribuye artefactos de terceros, por lo que las limitaciones de calidad, sesgos y cobertura idiomática son las de Kokoro-82M y las voces Piper subyacentes.
- Licencia mixta: cada fichero mantiene su licencia original. Algunas voces (northern_english_male, southern_english_female) son CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir-igual; sharvard es CC BY 3.0; es necesario revisar la licencia de cada voz antes de uso comercial.
- Cobertura lingüística limitada a inglés británico, inglés estadounidense, español de España y español de México; no hay soporte para otras lenguas ni para castellano de otras regiones.
- No se documentan sesgos específicos de las voces, pero al provenir de corpus de hablantes concretos pueden reflejar sesgos de acento, género o procedencia.
- Riesgo de alucinación no aplica en el sentido de texto, pero las voces TTS pueden producir pronunciaciones erróneas en palabras poco frecuentes o extranjerismos, especialmente en español.
- No hay garantía de mantenimiento ni soporte del autor original de las voces; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El tamaño del repositorio (0,9 GB) puede ser excesivo si solo se necesita una voz concreta; conviene descargar únicamente los ficheros requeridos.

## Enlaces

- Hugging Face: https://huggingface.co/Sarius9/nyxa-voices
- rhasspy/piper-voices: https://huggingface.co/rhasspy/piper-voices
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M (referenciado en la model card)
- kokoro-onnx (thewh1teagle): https://github.com/thewh1teagle/kokoro-onnx (referenciado en la model card)
