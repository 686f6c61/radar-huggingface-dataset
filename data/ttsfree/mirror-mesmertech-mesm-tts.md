# ttsfree/mirror-mesmertech-mesm-tts

## Resumen

Este repositorio es un espejo sin modificar del modelo de síntesis de voz **mesmertech/mesm-tts**, publicado por el usuario `ttsfree` para garantizar que la aplicación TTSFree4U (https://ttsfree4u.vercel.app) siga funcionando si el repositorio original se mueve o desaparece. No es un modelo nuevo ni una versión derivada: los archivos se copian tal cual desde una revisión fijada del repositorio de origen (`40a3b2aa25ac9f1eea64b7ecb1da39891590820e`) y se verifican con SHA-256.

El contenido consiste en una colección de voces en formato ONNX (nueve archivos de entre 5,3 y 6,5 MB), un `tokenizer.json` de 3.497 bytes y artefactos de frontend web (`plx2_nn.wasm` y `us.plx2`) para el runtime en navegador. Según las notas de atribución de TTSFree4U, los profesores de entrenamiento son Phonon-31m-en y gradium/phonon-voices, ambos bajo Apache-2.0, con el frontend misaki (Apache-2.0).

Su relevancia es logística y de reproducibilidad: permite a desarrolladores auditar exactamente los binarios que consume el servicio, verificar integridad y disponer de una copia estable con licencia Apache-2.0, independientemente del estado del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de TTS; pesos en ONNX) |
| Parametros totales | no disponible (ficheros ONNX de 5,3-6,5 MB por voz) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefactos ONNX; nivel de cuantizacion no especificado) |
| Idiomas soportados | no disponible (los profesores citados son `en`, pero no se declara oficialmente) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/voices/*.onnx`), tokenizer JSON, WASM, `plx2` |
| Voces incluidas | 9: bryony, edwin, everly, hadley, hugh, maeve, miles, trevor, wren |
| Tamano del repo | 0,0 GB (aprox. 50 MB de archivos listados) |
| Revision de origen fijada | `40a3b2aa25ac9f1eea64b7ecb1da39891590820e` |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. El paquete se distribuye como artefactos ONNX ejecutables, lo que sugiere un runtime de inferencia portátil (incluye un módulo WASM para ejecución en navegador). El tamaño de cada fichero de voz (≈5,3 MB para la mayoría, 6,5 MB para `edwin`) indica modelos compactos, pero no se especifica si son modelos acústicos completos, vocoders o embeddings por voz.

Según las notas de licencia del emisor del espejo, los profesores de destilación son Phonon-31m-en y gradium/phonon-voices (Apache-2.0), con frontend misaki (Apache-2.0). No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste por RLHF o DPO. Tampoco se describe ninguna innovación técnica concreta (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Síntesis de voz (texto a habla) en tiempo de ejecución mediante ONNX, con nueve voces predefinidas.
- Ejecución potencial en navegador gracias al módulo WASM incluido (`web/v3/frontend/plx2_nn.wasm`).
- Tokenización acompañada (`tokenizer.json`) para el pipeline de entrada.
- Idiomas: no se declara oficialmente; los profesores citados son en inglés.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Integración en aplicaciones web sin backend pesado: el paquete incluye WASM y archivos ONNX, por lo que puede ejecutarse la síntesis en el cliente con las nueve voces disponibles.
- Reproducibilidad y auditoría de integridad: usar los SHA-256 del README para verificar que los binarios en producción coinciden exactamente con el origen, útil en pipelines de cumplimiento.
- Archivado de dependencias: mantener una copia estable del modelo para evitar roturas si el repositorio `mesmertech/mesm-tts` cambia de revisión o se retira.
- Lectura de contenidos en inglés (si se confirma el idioma): narración de artículos o guiones con voces variadas para demos o prototipos.
- Evaluación rápida de calidad TTS: comparar las nueve voces con el mismo texto para seleccionar la más adecuada en un producto o prueba A/B.
- Orquestación en pipelines de CI: descargar y validar el espejo con las sumas SHA-256 antes de desplegar el runtime de TTSFree4U.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los archivos ONNX de 5,3-6,5 MB sugieren inferencia en CPU o GPU muy modesta, pero no hay cifras oficiales.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: probable según el tamaño de los archivos, pero no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (inferencia estándar), y el runtime WASM incluido para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no de TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano aprox. | Licencia | Disponibilidad |
|---|---|---|---|---|
| mesmertech/mesm-tts (espejo `ttsfree/mirror-mesmertech-mesm-tts`) | TTS, ONNX + WASM | 5,3-6,5 MB por voz | Apache-2.0 | Hugging Face |
| Kokoro-82M | TTS | ~82 M parámetros | Apache-2.0 | Hugging Face (hexgrad) |
| Chotu-TTS v0.3 | TTS (destilado de Kokoro) | no disponible | Apache-2.0 | Hugging Face (KingNish) |
| kale-tts-1-nano | TTS | no disponible (nano) | Apache-2.0 (pesos y código) | Hugging Face (KaleComputer) |

Las referencias a Kokoro, Chotu-TTS y kale-tts provienen de las notas de licencia del README del espejo, no de comparativas de rendimiento del propio `mesm-tts`; no se dispone de métricas comparativas (MOS, WER, latencia).

## Limitaciones y advertencias

- Es un espejo, no un modelo original: cualquier corrección o mejora debe obtenerse del repositorio de origen `mesmertech/mesm-tts`.
- El autor del espejo no declara idiomas soportados ni detalles de entrenamiento; la única pista sobre idioma es el sufijo `en` de los profesores citados.
- Riesgo de alucinación en TTS: no se documenta; no es aplicable de la misma forma que en LLM, pero sí existe riesgo de pronunciación incorrecta en textos fuera de dominio.
- Licencia Apache-2.0 en los artefactos listados, pero las notas de TTSFree4U advierten de que su *tier* Premium usa Phonon 40M bajo CC BY-NC 4.0 (no comercial); verificad que la integración no mezcle componentes no comerciales si se va a monetizar.
- El phonemizer `phonemizer` envuelve eSpeak-NG (GPL-3.0-or-later): revisar implicaciones de licencia si se distribuye en un producto propietario.
- No hay garantía de integridad más allá de las sumas SHA-256 publicadas; el repositorio no incluye firma criptográfica verificable.
- El pipeline declarado en Hugging Face es "no disponible"; algunas herramientas de automatización pueden no reconocerlo automáticamente.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-mesmertech-mesm-tts
- Repositorio de origen: https://huggingface.co/mesmertech/mesm-tts
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Referencia de profesores (citada en atribución): https://huggingface.co/gradium/phonon-voices
- Referencia del frontend misaki (citada en atribución, Apache-2.0)
- Referencia Kokoro-82M (citada en comparativa): https://huggingface.co/hexgrad/Kokoro-82M
- Referencia Chotu-TTS v0.3: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Referencia kale-tts-1-nano: https://huggingface.co/KaleComputer/kale-tts-1-nano
