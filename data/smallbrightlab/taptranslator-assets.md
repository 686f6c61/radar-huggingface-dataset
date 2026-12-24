# smallbrightlab/taptranslator-assets

## Resumen

TapTranslator assets es un repositorio de Hugging Face mantenido por smallbrightlab que actúa como espejo de descarga de los paquetes de modelos para la app Android TapTranslator, una aplicación de traducción de pantalla en dispositivo. No contiene modelos propios: cada archivo es una redistribución de un proyecto de terceros, listado con su licencia correspondiente.

El repositorio incluye dos paquetes: `paddle-ocr-v2.zip`, que empaqueta los modelos de detección y reconocimiento PP-OCRv5 en formato ONNX junto con diccionarios, y `Supertonic-3-INT8.tar.bz2`, una exportación ONNX en INT8 del modelo de texto a voz Supertonic 3 de Supertone, tal y como la empaqueta el proyecto sherpa-onnx. El tamaño total del repositorio es de 0,2 GB.

La relevancia de este repositorio es logística: la app verifica el tamaño y el SHA-256 de cada archivo tras la descarga, y el espejo en el Hub ofrece una ruta más rápida para usuarios en regiones donde el bucket de Cloudflare R2 del autor es lento, por ejemplo a través de hf-mirror.com.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de artefactos: modelos PP-OCRv5 en ONNX y TTS Supertonic 3 en ONNX INT8) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Supertonic 3); cuantizacion de PP-OCRv5 no disponible |
| Idiomas soportados | no disponible |
| Licencia | Mixta: Apache License 2.0 (PP-OCRv5) y BigScience OpenRAIL-M (Supertonic 3) |
| Formato de pesos | ONNX (ambos paquetes) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de un espejo de paquetes de otros proyectos. El paquete `paddle-ocr-v2.zip` contiene los modelos de detección y reconocimiento PP-OCRv5 en ONNX más sus diccionarios, con una modificación concreta: los modelos de reconocimiento incorporan salidas adicionales ArgMax y ReduceMax. El paquete `Supertonic-3-INT8.tar.bz2` corresponde a `sherpa-onnx-supertonic-3-tts-int8-2026-05-11`, una exportación ONNX en INT8 del modelo Supertonic 3 de Supertone empaquetada por el proyecto sherpa-onnx.

No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO. El autor indica explícitamente que no publica modelos originales y que los archivos se redistribuyen únicamente para mejorar la fiabilidad de las descargas.

## Capacidades

- OCR en dispositivo: detección y reconocimiento de texto en imágenes mediante PP-OCRv5 en ONNX.
- Texto a voz en dispositivo: síntesis de voz mediante Supertonic 3 en ONNX INT8.
- Traducción de pantalla: la app TapTranslator traduce texto extranjero in situ con un botón flotante.
- Traducción de chats: mensajes de WhatsApp, Telegram, LINE, Instagram, TikTok y 8 apps más, traducidos uno a uno.
- Traducción de pantalla completa in situ: sobre cualquier app y pantalla, dibujando la traducción sobre el texto original (Android 13 o superior).
- Fotos y documentos: menús, carteles, capturas de pantalla y texto importado.
- Consulta de palabras y lectura en voz alta.
- Modo en dispositivo u online: con modelo local, el texto no sale del teléfono.
- Verificación de integridad: la app comprueba tamaño y SHA-256 de cada archivo descargado.

## Casos de uso

- Traducción de chats en tiempo real: la app intercepta los mensajes de apps de mensajería y los traduce uno a uno con los paquetes OCR y TTS del repositorio, sin salir de la aplicación.
- Traducción de menús y carteles con la cámara: el paquete PP-OCRv5 en ONNX extrae el texto de la foto y la app lo traduce y lo superpone en pantalla.
- Accesibilidad en dispositivos Android: el paquete Supertonic 3 INT8 permite leer en voz alta el texto traducido o consultado, útil para personas con dificultades de lectura.
- Aplicaciones de traducción offline: desarrolladores Android que quieran integrar OCR y TTS sin depender de servicios en la nube pueden reutilizar estos paquetes ONNX con verificación SHA-256 ya documentada.
- Distribución en regiones con acceso lento al bucket R2 del autor: el espejo en el Hub, accesible vía hf-mirror.com, reduce tiempos de descarga para usuarios de esas regiones.
- Traducción de documentos y capturas de pantalla: el texto importado o capturado se procesa con OCR y se traduce in situ en pantallas Android 13 o superiores.
- Integración en pipelines de OCR y TTS con sherpa-onnx: los formatos ONNX permiten usar los paquetes en entornos de inferencia en dispositivo con sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 0,2 GB en total (`paddle-ocr-v2.zip` y `Supertonic-3-INT8.tar.bz2`).
- RAM en dispositivo: la app indica que un modelo local requiere aproximadamente 8 GB de RAM.
- Sistema operativo: Android 11 o superior; la traducción in situ a pantalla completa requiere Android 13 o superior.
- VRAM para inferencia: no disponible.
- GPU recomendadas: no aplica para el caso de uso principal (inferencia en dispositivo Android); no disponible para escritorio.
- Opciones de despliegue: formato ONNX, compatible con sherpa-onnx y otros runtimes ONNX (por ejemplo, ONNX Runtime) en Android; no disponible para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| smallbrightlab/taptranslator-assets | PP-OCRv5 (ONNX) y Supertonic 3 INT8 (ONNX) empaquetados | ONNX | Mixta (Apache 2.0 y OpenRAIL-M) | Hugging Face (espejo) |
| Repositorios originales de PP-OCRv5 | Modelos OCR de PaddlePaddle | Varios (incluye ONNX) | Apache 2.0 | Repositorio de PaddlePaddle |
| sherpa-onnx-supertonic-3-tts-int8 | Exportación ONNX INT8 de Supertonic 3 | ONNX | OpenRAIL-M | Proyecto sherpa-onnx |
| Modelos comparables de OCR o TTS en ONNX | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene modelos propios: el autor no reclama propiedad sobre los archivos y solo los redistribuye por fiabilidad de descarga.
- Licencia mixta: PP-OCRv5 está bajo Apache 2.0, pero Supertonic 3 está bajo BigScience OpenRAIL-M, con restricciones de uso (Attachment A) que se aplican a todo uso posterior. Cualquier uso comercial o de producción debe revisar dichas restricciones.
- El uso en la app es gratuito solo 7 días; la app es un producto comercial y no es software libre.
- Requisito de 8 GB de RAM en dispositivo para el modo local, lo que excluye muchos teléfonos de gama media.
- La traducción in situ a pantalla completa solo funciona en Android 13 o superior.
- Riesgo de alucinación y sesgos: no disponible para estos paquetes; aplican los del modelo OCR y TTS originales.
- Idiomas soportados: no disponibles en la ficha del repositorio.
- No hay benchmarks ni medidas de latencia o throughput publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smallbrightlab/taptranslator-assets
- Aplicación TapTranslator: https://smallbrightlab.com/en/
- Licencia de Supertonic 3: https://huggingface.co/smallbrightlab/taptranslator-assets/blob/main/LICENSE-supertonic.txt
