# smallbrightlab/taptranslator-assets

## Resumen

taptranslator-assets no es un modelo de lenguaje, sino un repositorio espejo de artefactos (assets) que utiliza la aplicacion Android TapTranslator de smallbrightlab. Contiene dos paquetes de modelos ONNX empaquetados para inferencia en dispositivo: un conjunto de OCR basado en PP-OCRv5 (deteccion y reconocimiento) y un export INT8 del modelo de sintesis de voz Supertonic 3, tal y como lo distribuye el proyecto sherpa-onnx.

El repositorio existe unicamente para mejorar la fiabilidad de las descargas de la app, que verifica el tamano y el SHA-256 de cada fichero tras la descarga. No se reclama autoria sobre los modelos originales: PP-OCRv5 se redistribuye bajo Apache 2.0 y Supertonic 3 bajo OpenRAIL-M. El repo ocupa aproximadamente 0,2 GB.

Por su naturaleza, esta ficha describe el contenido del repositorio y las capacidades de los modelos que empaqueta, no un modelo unico con parametros y contexto definidos. No hay informacion sobre arquitectura interna, numero de parametros, ventana de contexto ni idiomas soportados mas alla de lo que indican los propios paquetes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (OCR: PP-OCRv5 deteccion/reconocimiento; TTS: Supertonic 3, export ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | INT8 (Supertonic 3); PP-OCRv5 en ONNX sin cuantizacion indicada |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache 2.0 (PP-OCRv5) y OpenRAIL-M (Supertonic 3) |
| Formato de pesos | ONNX (ZIP y tar.bz2) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Agrupa dos artefactos de terceros. El primero, `paddle-ocr-v2.zip`, contiene los modelos ONNX de deteccion y reconocimiento de PP-OCRv5 junto con sus diccionarios, reempaquetados; a los modelos de reconocimiento se les ha anadido una salida ArgMax / ReduceMax. El segundo, `Supertonic-3-INT8.tar.bz2`, corresponde a `sherpa-onnx-supertonic-3-tts-int8-2026-05-11`, un export INT8 a ONNX del modelo Supertonic 3 de Supertone, empaquetado por el proyecto sherpa-onnx.

No se proporcionan datos sobre el entrenamiento de ninguno de los dos modelos (numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas). La unica modificacion documentada es la salida adicional ArgMax / ReduceMax en los modelos de reconocimiento OCR.

## Capacidades

- Reconocimiento optico de caracteres (OCR) mediante deteccion y reconocimiento de texto en imagenes con PP-OCRv5.
- Sintesis de voz (text-to-speech) en dispositivo con Supertonic 3 en INT8.
- Inferencia local en Android mediante ONNX Runtime / sherpa-onnx, sin dependencia de servidores.
- Verificacion de integridad de los ficheros descargados mediante SHA-256 y comprobacion de tamano.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision mas alla del OCR.

## Casos de uso

- Traduccion por camara en movil: la app captura texto con la camara, PP-OCRv5 lo reconoce y el resultado se traduce; el OCR en dispositivo evita enviar imagenes a un servidor.
- Lectura en voz alta de texto reconocido: Supertonic 3 convierte el texto OCR o traducido en audio, util para accesibilidad o para escuchar menus y carteles en otro idioma.
- Traduccion offline en viajes: al ejecutarse ambos modelos en el dispositivo, la funcionalidad basica sigue operativa sin conexion una vez descargados los paquetes.
- Digitalizacion de documentos y carteles: extraccion de texto de fotos para copiarlo, buscarlo o pegarlo en otras apps.
- Aprendizaje de idiomas: reconocimiento de texto en imagenes y reproduccion de la pronunciacion sintetizada para practicar lectura.
- Desarrollo de apps Android con OCR y TTS integrados: reutilizar los paquetes como referencia de empaquetado ONNX y verificacion de integridad en pipelines de distribucion de modelos.
- Pruebas de integracion de sherpa-onnx: usar el export INT8 de Supertonic 3 como base para evaluar TTS en dispositivo en prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; son modelos para inferencia en dispositivo (CPU/NPU de movil), no para GPU de servidor.
- GPU recomendadas: no disponible; el destino es hardware Android con aceleracion ONNX Runtime (CPU, NNAPI o equivalentes).
- Compatibilidad con GPU de consumo: no aplica al caso de uso previsto.
- Despliegue: ONNX Runtime y sherpa-onnx en Android; los paquetes estan pensados para la app TapTranslator.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa aproximadamente 0,2 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| taptranslator-assets (este repo) | Paquete OCR + TTS para Android | ONNX (ZIP, tar.bz2) | Mixta (Apache 2.0 + OpenRAIL-M) | Hugging Face |
| PP-OCRv5 (PaddleOCR) | OCR deteccion/reconocimiento | Modelos Paddle / ONNX | Apache 2.0 | Repos oficiales de PaddleOCR |
| Supertonic 3 (Supertone) | TTS | ONNX (INT8 via sherpa-onnx) | OpenRAIL-M | Hugging Face / sherpa-onnx |
| sherpa-onnx | Runtime y paquetes de modelos | ONNX | Apache 2.0 (runtime) | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor; es un espejo de descarga y no se reclama propiedad sobre los artefactos.
- La licencia es mixta: Supertonic 3 esta bajo OpenRAIL-M, con restricciones de uso (Attachment A) que se aplican a todo uso derivado; PP-OCRv5 es Apache 2.0.
- El uso comercial de Supertonic 3 queda condicionado por las restricciones de OpenRAIL-M; conviene revisar `LICENSE-supertonic.txt` antes de integrarlo en productos.
- No hay informacion sobre idiomas soportados por el OCR ni por el TTS.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto (no aplican como en un LLM, pero el OCR puede fallar en imagenes de baja calidad y el TTS puede producir pronunciaciones incorrectas).
- El repositorio tiene 0 descargas y 0 likes; su mantenimiento y actualizaciones no estan garantizados.
- Los paquetes estan pensados para la app TapTranslator; su reutilizacion fuera de ese contexto requiere verificar compatibilidad con sherpa-onnx y ONNX Runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smallbrightlab/taptranslator-assets
- Sitio de la app: https://smallbrightlab.com/en/
- Licencia Supertonic: https://huggingface.co/smallbrightlab/taptranslator-assets/blob/main/LICENSE-supertonic.txt
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PaddleOCR (PP-OCRv5): https://github.com/PaddlePaddle/PaddleOCR
