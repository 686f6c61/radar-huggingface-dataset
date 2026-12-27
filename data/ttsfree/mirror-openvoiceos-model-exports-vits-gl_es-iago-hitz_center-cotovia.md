# ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-iago-hitz_center-cotovia

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-iago-hitz_center-cotovia` es un espejo sin modificaciones del repositorio `OpenVoiceOS-Model-Exports/vits-gl_es-iago-hitz_center-cotovia`, un export ONNX de un modelo de síntesis de voz VITS entrenado por HiTZ Center (Universidad del País Vasco) para gallego (`gl-ES`) a partir de la voix `HiTZ/TTS-gl_iago`. El modelo original está empaquetado para la librería phoonnx de TigreGotico y se utiliza como motor TTS dentro del ecosistema OpenVoiceOS (OVOS).

El problema que resuelve es la disponibilidad de una voz en gallego ejecutable en navegador y en entornos ligeros sin GPU: un único archivo `model.onnx` de 60.333.923 bytes (0,1 GB de repo) con pesos verificados por SHA-256. El espejo existe para que la voz `hitz/gl_iago-vits` siga funcionando si el repositorio de origen se mueve, y añade únicamente un archivo binario sin nuevos derechos.

La relevancia es acotada pero concreta: es una voz TTS de un solo locutor, con un único idioma (gallego de España) y un front end fonemizador específico (Cotovia). No es un modelo de lenguaje, sino un modelo acústico VITS, y su uso está condicionado a la licencia GPL-3.0-or-later del fonemizador Cotovia que se usa para preparar la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto a voz, end-to-end) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache-2.0 (pesos y export); front end Cotovia en GPL-3.0-or-later |
| Formato de pesos | ONNX (`model.onnx`, 60.333.923 bytes) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que aprende conjuntamente un codificador de texto, un flujo normalizante con posteriores condicionales y un decoder generativo (éste basado en HiFi-GAN), de modo que el modelo produce directamente la forma de onda a partir de la secuencia de fonemas sin modelo acústico ni vocoder separados en tiempo de ejecución. En esta ficha, el modelo está exportado a un único grafo ONNX listo para inferencia; la exportación la realizan OpenVoiceOS Model Exports y el empaquetado para phoonnx.

Los datos de entrenamiento, el número de tokens, la composición del dataset y el proceso de alineación se desconocen en la información disponible; el modelo original es `HiTZ/TTS-gl_iago` de HiTZ Center, y esta ficha no contiene detalle sobre si se aplicó filtrado, ajuste de prosodia o reentrenamiento. La innovación técnica específica de este export es la integración del front end: el texto se normaliza y se convierte a fonemas con `CotoviaPhonemizer` (paquete `scriptconv-copyleft`, extra `scriptconv[gl]`), que implementa el sistema de pronunciación Cotovia de la Universidade de Santiago de Compostela, portado de `pycotovia`. La entrada del modelo son fonemas en alfabeto Cotovia, y la salida es audio WAV escrito directamente por la librería phoonnx.

## Capacidades

- Síntesis de voz en gallego (`gl-ES`) de un solo locutor, a partir de texto normalizado.
- Inferencia mediante un archivo ONNX único, ejecutable con phoonnx en Python y en navegador (gracias al export ONNX).
- Integración como plugin de OpenVoiceOS: `ovos-tts-plugin-phoonnx`, con la voz `hitz/gl_iago-vits`.
- Front end de normalización de texto y fonemización Cotovia; no requiere normalización externa manual.
- Escritura directa de audio a archivo WAV (`voice.synthesize_wav(text, wav_file)`).
- No dispone de capacidades multimodales, ni de tool calling, ni de agentes, ni de razonamiento multi-paso: es un modelo acústico, no uno de lenguaje.
- Sin soporte multilingüe documentado fuera del gallego.

## Casos de uso

- Asistentes de voz domésticos en OpenVoiceOS: configurar `ovos-tts-plugin-phoonnx` con la voz `hitz/gl_iago-vits` en `mycroft.conf` da una voz gallega para respuestas habladas en un sistema de altavoz inteligente.
- Aplicaciones web con TTS en cliente: el ONNX de unos 60 MB puede descargarse y ejecutarse en el navegador, de modo que un lector de noticias o un formulario en gallego genere audio sin servidor.
- Accesibilidad para personas con discapacidad visual: leer en voz alta contenido en gallego en un navegador o una aplicación ligera sin cómputo en la nube.
- Señalética y locuciones estáticas: generar avisos, paradas de transporte o mensajes de megafonía en gallego como WAV en un pipeline offline.
- Generación de audio para contenidos formativos: producir narraciones en gallego para cursos o vídeos, con la advertencia de que una única locutor limita la variedad de voz.
- Lectura por voz de interfaces de domótica: integrar la voz en un firmware o servicio de un dispositivo de bajo consumo, usando el ONNX y la API de phoonnx.
- Pruebas de idioma en sistemas de OCR o lectura asistida: servir como referencia de pronunciación gallega en pipelines de evaluación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay evaluaciones de MOS, WER perceptual, RTF ni comparativas numéricas en la model card ni en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. Un archivo ONNX de ~60 MB sugiere un modelo pequeño que cabe holgadamente en memoria principal; en ausencia de datos, no se especifica un mínimo de VRAM.
- GPU recomendadas: no disponibles. Al ser un export ONNX, es ejecutable en CPU y en GPU vía ONNX Runtime; los proveedores compatibles no se documentan.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del grafo (0,1 GB de repositorio), pero la información disponible no confirma requisitos de runtime.
- Opciones de despliegue: phoonnx en Python, plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS, y export ONNX para navegador o servidores ligeros. No se menciona soporte directo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles; la card no reporta medidas de RTF ni de tiempo por segundo de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`vits-gl_es-iago-hitz_center-cotovia`) | TTS VITS/ONNX | gl-ES | no aplica | Apache-2.0 (front end GPL-3.0-or-later) | Mirror y origen en Hugging Face |
| `HiTZ/TTS-gl_iago` | TTS VITS (upstream) | gl-ES | no aplica | Apache-2.0 | Hugging Face (modelo de origen) |
| Otros VITS de la colección Phoennx | TTS VITS/ONNX | varios | no aplica | no disponible | Colección `Phoonnx/vits` en Hugging Face |
| Modelos TTS multilingües tipo XTTS | TTS | multilingüe | no disponible | no disponible | no disponible en esta búsqueda |

No se dispone de comparativas numéricas entre estas alternativas en la información propiamente disponible.

## Limitaciones y advertencias

- Es un espejo: no añade licencia ni derechos nuevos; cualquier condición del modelo de origen (`HiTZ/TTS-gl_iago`) sigue aplicando.
- Licencia del front end: el fonemizador Cotovia se distribuye bajo GPL-3.0-or-later; su uso en un producto puede imponer obligaciones de licencia compatibles con GPL, a verificar por el integrador.
- Voz única: un solo locutor y un solo idioma documentado (`gl-ES`); no hay soporte multilingüe ni cambio de hablante.
- Dependencia de dependencias externas: phoonnx, scriptconv y el extra `scriptconv[gl]` deben instalarse; una versión incompatible puede romper la inferencia.
- Riesgo de alucinación: no aplica en sentido estricto, pero sí existen riesgos de mala pronunciación ante texto no normalizado, nombres propios, números o código, que dependen del front end Cotovia.
- Sin benchmarks: no hay datos públicos de calidad, latencia ni robustez, por lo que la evaluación en producción exige pruebas propias.
- Sesgo y cobertura: los sesgos del hablante y del dataset de origen no están documentados en la información disponible.
- Reproducibilidad: el espejo fija una revisión concreta del origen (`0b295c27423a55d46d29e0777e27be120ee1c4b4`) y verifica SHA-256 del peso, lo que facilita la auditoría pero no garantiza actualizaciones de calidad.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-iago-hitz_center-cotovia
- Repositorio de origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-gl_es-iago-hitz_center-cotovia
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_iago
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoennx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
