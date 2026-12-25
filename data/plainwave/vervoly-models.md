# plainwave/vervoly-models

## Resumen

`plainwave/vervoly-models` no es un modelo entrenado por su autor, sino un repositorio espejo que agrupa copias sin modificar de los modelos on-device que descarga la aplicación Vervoly, con el objetivo de que las instalaciones nuevas sigan funcionando aunque los repositorios originales cambien o desaparezcan. Cada carpeta del repositorio sigue la convención `<propietario original>/<repositorio original>` y conserva las licencias de los autores correspondientes.

El contenido abarca modelos de reconocimiento automático del habla (OpenAI Whisper, NVIDIA Parakeet TDT 0.6B v3, Qwen3-ASR, Meta Omnilingual ASR, Cohere Transcribe), segmentación de hablantes (pyannote segmentation 3.0), reconocimiento de locutor (WeSpeaker ResNet34) y un modelo de lenguaje multimodal de Google (Gemma 4 E2B). Los formatos incluidos son ONNX (conversiones del proyecto k2-fsa / sherpa-onnx) y LiteRT-LM (conversión de litert-community).

Su relevancia es práctica: sirve como fuente estable de pesos para aplicaciones de inferencia local en dispositivos, con un tamaño de repositorio de 8,8 GB. No incluye documentación técnica propia, benchmarks ni especificaciones unificadas, por lo que los datos de esta ficha se limitan a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregado de modelos heterogéneos: ASR encoder-decoder, segmentación de hablantes, reconocimiento de locutor y LLM multimodal) |
| Parametros totales | No disponible (varía por submodelo; se cita NVIDIA Parakeet TDT 0.6B v3 con 0,6 B y Google Gemma 4 E2B con 2 B efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en ONNX y LiteRT-LM; no se detallan niveles de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Other (agregada); cada submodelo mantiene su licencia original: MIT, CC-BY-4.0 y Apache-2.0 |
| Formato de pesos | ONNX y LiteRT-LM |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta ningún modelo: empaqueta copias sin modificar de pesos ya entrenados por terceros. Los componentes declarados son OpenAI Whisper (MIT), NVIDIA Parakeet TDT 0.6B v3 (CC-BY-4.0), Qwen3-ASR (Apache-2.0), Meta Omnilingual ASR (Apache-2.0), Cohere Transcribe (Apache-2.0), pyannote segmentation 3.0 (MIT), WeSpeaker ResNet34 (CC-BY-4.0, entrenado sobre VoxCeleb) y Google Gemma 4 E2B (Apache-2.0).

Las conversiones a ONNX provienen del proyecto k2-fsa / sherpa-onnx y la conversión a LiteRT-LM de litert-community. No se documentan en la información disponible detalles de datasets de entrenamiento, número de tokens, composición de los datos ni procesos de alineación como RLHF o DPO. Tampoco se describen innovaciones técnicas propias del autor del repositorio.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante los modelos Whisper, Parakeet TDT 0.6B v3, Qwen3-ASR, Omnilingual ASR y Cohere Transcribe.
- Segmentación de hablantes (diarización) con pyannote segmentation 3.0.
- Reconocimiento e identificación de locutor con WeSpeaker ResNet34.
- Generación de texto y capacidades multimodales mediante Google Gemma 4 E2B, en formato LiteRT-LM.
- Inferencia on-device: todos los componentes están pensados para ejecutarse localmente en dispositivos (ONNX Runtime y LiteRT).
- Soporte de tool calling, agentes, modo thinking o capacidades de visión: no disponible en la información proporcionada.

## Casos de uso

- Transcripción local de audio en aplicaciones móviles o de escritorio: los modelos ASR en formato ONNX permiten ejecutar reconocimiento de voz sin conexión a servidores externos, lo que reduce latencia y evita enviar audio a la nube.
- Diarización de reuniones y entrevistas: combinar pyannote segmentation 3.0 con un modelo ASR permite separar quién habla en cada tramo y generar actas etiquetadas por participante.
- Verificación de locutor en sistemas de acceso o autenticación: WeSpeaker ResNet34, entrenado sobre VoxCeleb, sirve para comparar embeddings de voz y comprobar identidad en flujos locales.
- Subtitulado y generación de actas multilingües: el conjunto incluye modelos con cobertura amplia de idiomas (Whisper, Omnilingual ASR, Qwen3-ASR), adecuados para transcribir contenido audiovisual en varios idiomas.
- Asistentes conversacionales on-device: Gemma 4 E2B en LiteRT-LM permite respuestas generativas en el propio dispositivo, útil para asistentes sin conectividad o con requisitos de privacidad estrictos.
- Replicación y continuidad de builds: el propio repositorio funciona como espejo de pesos para fijar versiones reproducibles en pipelines de empaquetado de aplicaciones.
- Evaluación comparativa de motores ASR: al reunir varios modelos ASR en un mismo repositorio con formatos homogéneos (ONNX), facilita pruebas de precisión y latencia entre alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; el repositorio ocupa 8,8 GB en disco e incluye varios modelos que no se cargan simultáneamente.
- GPU recomendadas: no disponible en la información proporcionada. Los formatos ONNX y LiteRT-LM apuntan a ejecución en CPU, GPU móvil, NPU y aceleradores integrados, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible; los submodelos citados (Parakeet 0.6 B, Gemma 4 E2B con 2 B efectivos) son de tamaño reducido y, en principio, compatibles con hardware de consumo, aunque no se aportan cifras de memoria.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx (k2-fsa) para los modelos ONNX; LiteRT-LM para la conversión de Gemma 4 E2B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| plainwave/vervoly-models (agregado) | Conjunto de ASR, diarización, locutor y LLM | No disponible (incluye 0,6 B y 2 B) | No disponible | Other (agregada); MIT, CC-BY-4.0 y Apache-2.0 por submodelo | ONNX, LiteRT-LM | Hugging Face |
| OpenAI Whisper | ASR | No disponible en la ficha | No disponible | MIT | Múltiple (incluye ONNX vía sherpa-onnx) | Hugging Face |
| NVIDIA Parakeet TDT 0.6B v3 | ASR | 0,6 B | No disponible | CC-BY-4.0 | ONNX (vía sherpa-onnx) | Hugging Face / NVIDIA |
| Qwen3-ASR | ASR | No disponible | No disponible | Apache-2.0 | ONNX (vía sherpa-onnx) | Hugging Face |

La comparativa se limita a los datos declarados en la model card; no hay cifras de rendimiento que permitan contrastar precisión entre ellos.

## Limitaciones y advertencias

- El repositorio no es un modelo único: mezcla pesos de varios autores con licencias distintas (MIT, CC-BY-4.0, Apache-2.0 y una licencia agregada "other"), por lo que cada subcarpeta debe revisarse individualmente antes de su uso comercial.
- El campo `license: other` de la ficha de Hugging Face no refleja las licencias reales de los submodelos; es imprescindible consultar la documentación de cada autor original.
- Al ser copias sin modificar, cualquier error, sesgo o limitación de los modelos originales se hereda sin corrección.
- No se documentan idiomas soportados, longitudes de contexto ni niveles de cuantización, lo que dificulta planificar integraciones en producción.
- Riesgo de alucinación en la transcripción y en la generación de texto: no hay datos publicados sobre tasas de error (WER) ni evaluaciones de robustez.
- No hay benchmarks ni pruebas de latencia publicadas para ninguno de los componentes.
- La fecha de creación y actualización (2026-12-25) y el hecho de que las conversiones dependan de proyectos externos (k2-fsa / sherpa-onnx y litert-community) implican que la reproducibilidad depende de que esos artefactos sigan disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/plainwave/vervoly-models
- Proyecto sherpa-onnx (k2-fsa), citado como origen de las conversiones ONNX: no se proporciona URL en la información disponible
- Conversiones LiteRT-LM de litert-community: no se proporciona URL en la información disponible
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada
