# renyxin/LocalAlbum-Models

## Resumen

LocalAlbum-Models es un repositorio de paquetes de modelos de IA empaquetados para su uso offline por parte de la aplicacion LocalAlbum (edicion `full` para Android) y su companero de escritorio (`pc_scanner`). Lo mantiene el usuario renyxin y no es un modelo unico, sino un catalogo de mas de treinta modelos convertidos a formatos ligeros (ONNX y TFLite) que cubren cuatro ranuras funcionales: busqueda semantica de imagenes (codificadores duales tipo CLIP), reconocimiento y agrupacion de caras (SCRFD + ArcFace), clasificacion de escenas y etiquetado multilabel, y OCR y transcripcion de audio (ASR).

El objetivo del proyecto es dotar a una aplicacion de gestion de fotos de capacidades de indexado, busqueda por texto, deteccion facial y transcripcion sin enviar datos a la nube: la app Android nunca descarga modelos directamente, sino que el usuario importa archivos ZIP mediante el selector SAF local. El repositorio ocupa 18,8 GB y agrupa pesos de modelos upstream de terceros (EVA-02-CLIP, MobileCLIP 2, SigLIP 2, Chinese-CLIP, MetaCLIP 2, InsightFace, PP-OCR, Whisper, Paraformer, entre otros) redistribuidos o indexados bajo la licencia de cada proyecto original.

Su relevancia actual radica en el enfoque de privacidad y ejecucion local en dispositivos moviles y PC, con un catalogo que empareja modelos de PC de alta precision con "companion packages" de texto podados para movil, de modo que las consultas en lenguaje natural se codifican en el telefono y se comparan con embeddings precalculados en el escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: codificadores duales CLIP (ViT, ConvNeXt), detectores SCRFD + ArcFace, clasificadores de imagen (ResNet-50, MobileNetV3), taggers multilabel (SwinV2, ConvNeXt, ViT, RAM), OCR PP-OCR (DB + CTC), ASR (Whisper, Paraformer, FireRed) |
| Parametros totales | No disponible (varia por modelo; el paquete mas pequeno ocupa 14,3 MB y el mayor 2005,0 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (incluye un paquete INT8: `wd-vit-tagger-v3-mobile-int8`) y TFLite; no se detallan otros esquemas |
| Idiomas soportados | No disponibles de forma global; por modelo: chino e ingles (PP-OCR, Chinese-CLIP, FG-CLIP 2, RAM+), 99 idiomas en Whisper Large-v3-Turbo, multilingue en XLM-RoBERTa, SigLIP 2 y MetaCLIP 2 |
| Licencia | `other` para el repositorio; cada modelo upstream conserva su licencia (MIT, Apache-2.0, CC-BY-4.0, Apple AMLR y "Non-Commercial Research Only" para InsightFace) |
| Formato de pesos | ONNX y TFLite, distribuidos en archivos ZIP con `catalog.json` |

## Arquitectura y entrenamiento

El repositorio no define un entrenamiento propio: agrupa pesos convertidos de proyectos upstream. Las ranuras `semantic` usan codificadores duales imagen-texto de tipo CLIP, con variantes ViT-B/16, ViT-L/14-336, MobileCLIP 2 (S2 y S4), SigLIP 2 (base-224 y SO400M-384), FG-CLIP 2 (base y SO400M), Chinese-CLIP y MetaCLIP 2 Worldwide Huge-378. La ranura `face` combina deteccion SCRFD con embeddings ArcFace (buffalo_l/s/m, antelopev2, auraface-v1, adaface-ir101). La ranura `scene` incluye clasificadores de escena (MobileNetV3-Large, Places365 ResNet-50, WD SwinV2/ConvNeXt/ViT taggers, RAM+ Swin-Large con 4.585 clases). Las ranuras `ocr` y `asr` usan PP-OCR (DB + CTC) y modelos de reconocimiento de voz con VAD (Whisper Large-v3-Turbo, Paraformer-zh, FireRed ASR2 CTC).

La innovacion practica del proyecto es el empaquetado por "slots" y "batches" (starter, A, B, C) que empareja modelos de PC con paquetes de texto companion podados para movil (`cn-clip-vit-l14-336-text`, `siglip2-so400m-384-text`, `fg-clip2-so400m-text`, `metaclip2-worldwide-huge-378-text`). Esto permite codificar la consulta textual en el telefono con un modelo reducido y compararla contra embeddings generados por el modelo grande en PC. No se documentan datos de entrenamiento, numero de tokens, ni procesos de RLHF o DPO, ya que el repositorio solo redistribuye pesos convertidos.

## Capacidades

- Busqueda semantica de imagenes por texto en ingles, chino y multilingue segun el modelo elegido (CLIP, Chinese-CLIP, SigLIP 2, MetaCLIP 2, XLM-RoBERTa).
- Comprension de texto en imagen y OCR en chino e ingles (PP-OCR v5/v6, deteccion DB + reconocimiento CTC).
- Deteccion, reconocimiento y agrupacion (clustering) de caras con SCRFD + ArcFace, incluyendo variantes para baja luz, desenfoque y poses grandes (adaface-ir101).
- Clasificacion de escenas en 365 clases (Places365) y etiquetado multilabel de ilustraciones/anime (WD taggers) y de fotos realistas en 4.585 clases (RAM+).
- Transcripcion de audio y subtitulado con deteccion de actividad de voz (VAD): chino puro (Paraformer), chino-ingles mixto (FireRed ASR2) y 99 idiomas (Whisper Large-v3-Turbo).
- Ejecucion completamente offline: modelos en ONNX/TFLite, sin llamadas a red en tiempo de inferencia.
- Soporte de espejo domestico (`hf-mirror.com`) y descarga mediante `scripts/model_hub.py`.

## Casos de uso

- Busqueda de fotos en lenguaje natural en el movil: el usuario escribe una consulta en chino o ingles y la app la codifica con un modelo companion podado (`cn-clip-vit-l14-336-text`, `siglip2-so400m-384-text`) para compararla con embeddings precalculados, sin salir del dispositivo.
- Organizacion automatica de albumes por personas: los modelos `insightface-buffalo-*`, `antelopev2-mobile` o `adaface-ir101` detectan caras con SCRFD y generan embeddings ArcFace que se agrupan por similitud para crear albumes por persona, con opciones de bajo consumo (buffalo-s, 14,3 MB) para telefonos antiguos.
- Indexado y busqueda de capturas y documentos: PP-OCR (`ppocr-v5-server` en PC, `ppocr-v6det-v5rec` en movil) extrae texto de capturas y documentos para permitir busqueda por contenido textual.
- Etiquetado masivo de una biblioteca fotografica en PC: `ram-plus-swin-large` asigna etiquetas entre 4.585 clases en chino e ingles y `places365-resnet50-zh` clasifica escenas, habilitando filtros y albumes automaticos.
- Subtitulado de videos grabados con el movil: `whisper-large-v3-turbo-vad` transcribe 99 idiomas con VAD incluido para generar subtitulos offline; `paraformer-zh-vad` y `firered-asr2-ctc-vad` ofrecen alternativas mas rapidas o especificas para chino.
- Etiquetado de ilustraciones y colecciones anime: `wd-swinv2-tagger-v3` y `wd-vit-tagger-v3-mobile-int8` generan etiquetas multilabel para catalogar fanarts e ilustraciones.
- Despliegue en entornos con restricciones de red o privacidad: el flujo de importacion por ZIP con SAF permite usar todo el catalogo en dispositivos sin conexion y sin transferir imagenes a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma agregada; los paquetes individuales van de 14,3 MB (`insightface-buffalo-s`) a 2005,0 MB (`metaclip2-worldwide-huge-378`), por lo que los modelos "starter" y "A" caben holgadamente en memoria de movil y los de batch "C" estan pensados para PC.
- GPU recomendadas: no se especifican; los modelos estan en ONNX/TFLite y estan disenados para ejecucion en CPU/NPU movil y en PC sin requisitos de GPU dedicada documentados.
- Compatibilidad con GPU consumer: no disponible; al ser formatos ONNX/TFLite, la ejecucion en GPU consumer dependeria de los proveedores de ejecucion (ONNX Runtime, TFLite) y no se documenta soporte especifico.
- Opciones de despliegue: aplicacion Android LocalAlbum (edicion `full`), PC Companion (`pc_scanner`), y descarga/importacion mediante `scripts/model_hub.py` y selector SAF local; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelos).
- Latencia y throughput: no disponibles; solo se indica cualitativamente "lightweight/fast" en algunos modelos (EVA-02-CLIP B/16, MobileNetV3, MobileCLIP 2).

## Comparativa con modelos similares

| Aspecto | LocalAlbum-Models | InsightFace (upstream) | OpenCLIP / SigLIP (upstream) |
|---|---|---|---|
| Tipo | Catalogo de paquetes ONNX/TFLite para app offline | Libreria de reconocimiento facial | Codificadores imagen-texto |
| Parametros | No disponible (por paquete, 14 MB a 2 GB) | No disponible | No disponible |
| Contexto | No aplica | No aplica | No aplica |
| Rendimiento | Sin benchmarks publicados | Sin datos en esta ficha | Sin datos en esta ficha |
| Licencia | `other` + licencias upstream (incluye no comercial) | Non-Commercial Research Only (buffalo/antelopev2) | MIT / Apache-2.0 / Apple AMLR |
| Disponibilidad | Hugging Face (renyxin/LocalAlbum-Models) y hf-mirror | Hugging Face / GitHub | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencias restrictivas: los pesos de InsightFace (`buffalo_*`, `antelopev2`) son solo para investigacion no comercial; para uso comercial deben usarse `auraface-v1` (Apache-2.0) o `adaface-ir101` (MIT).
- Licencia del repositorio marcada como `other`: es necesario revisar la licencia de cada modelo upstream antes de redistribuir o usar en produccion.
- No es un modelo de lenguaje generativo: no hay generacion de texto, razonamiento ni tool calling; las capacidades se limitan a vision, OCR y ASR.
- Idiomas dependientes del modelo elegido: algunos codificadores son solo en ingles (MobileCLIP 2 S4, EVA-02-CLIP) o solo en chino (Paraformer-zh); hay que seleccionar el paquete adecuado.
- Tamano del repositorio (18,8 GB): la descarga completa es pesada; conviene descargar solo los paquetes necesarios con `model_hub.py`.
- Riesgo de errores en OCR y ASR en condiciones de baja calidad, ruido o idiomas no cubiertos por el paquete seleccionado; no se documentan tasas de error.
- Dependencia de la app LocalAlbum y su formato de catalogo (`catalog.json`): los pesos no estan pensados para uso generico fuera de ese ecosistema sin conversion adicional.
- Fechas del repositorio (creado y actualizado en 2026) y ausencia de descargas/likes: no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/renyxin/LocalAlbum-Models
- Espejo para China continental: https://hf-mirror.com (mencionado en la model card para descargas via `scripts/model_hub.py`)
- No se proporcionan enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
