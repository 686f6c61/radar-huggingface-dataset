# stavros-gnp/echo-pocket-tts-onnx

## Resumen

Echo Pocket TTS ONNX (repositorio `stavros-gnp/echo-pocket-tts-onnx`) es un paquete de modelos ONNX cuantizados y autocontenidos pensado para ejecucion 100 % offline en dispositivos moviles dentro de la aplicacion de accesibilidad Echo, orientada a la lengua de signos griega (GSL). El repositorio no contiene un unico modelo, sino varios subdirectorios independientes, cada uno con su propia licencia upstream (MIT, Apache-2.0, CC BY 4.0, CC0 1.0 y Gemma Terms of Use), distribuidos mediante un `manifest.json`.

La pieza principal, y la que determina la pipeline declarada en Hugging Face, es la de sintesis de voz: exportaciones INT8 en un solo paso de Pocket TTS para griego y griego chipriota (`el/`, derivada de `myned-ai/pocket-tts-greek`) e ingles (`en/` y `en_light/`, derivadas de `kyutai/pocket-tts`), con caches KV de Flow-LM precalculadas para varias voces. El repo ocupa 2,8 GB en total e incluye ademas modulos de reconocimiento de voz (INT4), conversion de voz (S3Gen de Chatterbox-Turbo), OCR movil, etiquetado de audio ambiental y un traductor bidireccional texto ↔ glosas GSL derivado de `google/gemma-3-270m-it`.

Su relevancia reside en el empaquetado: pesos ONNX cuantizados, tamano reducido por modulo (desde 7,7 MB hasta 266,8 MB) y ejecucion en el dispositivo sin conexion, lo que facilita desplegar accesibilidad multilingue en moviles sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-modelo ONNX; TTS de un solo paso tipo Flow-LM (Pocket TTS), STT encoder-decoder con decoder cacheado, S3Gen 1-Step MeanFlow, transformer (Gemma 3 270M) para glosas, PP-OCRv5 Mobile y EfficientAT mn10 |
| Parametros totales | no disponible (no se especifican recuentos por pack) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (TTS `el/`, `en/`, `en_light/`; glosas con embeddings INT8 y `MatMulNBits` INT8, grupo 64), INT4 (STT `stt/el/`), Q4/FP16 (conversion de voz `vc/s3gen/`) |
| Idiomas soportados | TTS: griego (incluido chipriota) e ingles; STT: 14 idiomas con refuerzo de griego; la model card lista tambien es, fr, de, it, pt, nl, pl, ar, zh, ja, ko, vi como idiomas del proyecto, sin detallar por pack |
| Licencia | Mixta por subdirectorio (`mixed-per-model`): CC BY 4.0 + MIT para los packs TTS, Apache-2.0 para STT y OCR, MIT para conversion de voz y radar de audio, Gemma Terms of Use para el traductor de glosas |
| Formato de pesos | ONNX (con `manifest.json` y `vocab_trie.bin` en el traductor de glosas) |

## Arquitectura y entrenamiento

El repositorio agrupa exportaciones moviles de modelos de terceros, no un entrenamiento propio. En TTS se usan exportaciones ONNX INT8 de un solo paso con caches KV de Flow-LM precalculadas: seis voces griego-chipriotas (`katerina`, `athina`, `sophia`, `nikos`, `spyros`, `giorgos`) en `el/` y nueve voces inglesas en `en/`/`en_light/` combinando VCTK Corpus (CC BY 4.0) y Voice-Zero (CC0 1.0). El modulo STT es una exportacion INT4 del modelo `cohere-transcribe-2.0-nano` afinado para griego, con decoder cacheado. El modulo de conversion de voz es un export Q4/FP16 podado de Chatterbox-Turbo 1-Step MeanFlow S3Gen. El traductor de glosas es un derivado de Gemma 3 270M-it ajustado con LoRA (r=48) fusionada, podado a un vocabulario de 32 000 tokens griego/ingles/GSL y cuantizado.

No se publican en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO en los modelos base. Las innovaciones tecnicas documentadas son de despliegue: exportaciones ONNX cuantizadas, caches KV precalculadas para reducir pasos de inferencia en TTS, decoder cacheado en STT y un trie de vocabulario GSL (`vocab_trie.bin`) para acelerar la decodificacion de glosas.

## Capacidades

- Sintesis de voz en griego y griego chipriota con seis voces precalculadas y en ingles con voces VCTK y Voice-Zero.
- Version ligera de TTS en ingles (`en_light/`, 49,3 MB) para dispositivos con poco almacenamiento.
- Reconocimiento automatico de voz en 14 idiomas con refuerzo especifico de griego.
- Conversion de voz personal en un paso (S3Gen 1-Step MeanFlow) para el modulo de estudio.
- Traduccion bidireccional texto (griego, griego latinizado y ingles) ↔ glosas de lengua de signos griega.
- OCR de camara para griego y latin con PP-OCRv5 Mobile (7,7 MB).
- Etiquetado de audio ambiental AudioSet-527 y embeddings de 960 dimensiones con EfficientAT mn10.
- Ejecucion 100 % offline en dispositivo mediante ONNX, gestionada por `manifest.json`.
- No se documenta tool calling, function calling ni modo de razonamiento explicito; el traductor de glosas hereda el caracter instructivo del modelo base Gemma 3.

## Casos de uso

- Accesibilidad para personas sordas: la app Echo traduce texto a glosas GSL y de vuelta con el pack `semantic/gsl_gen/`, y puede sintetizar la respuesta en voz con `el/` o `en/`.
- Lectura en voz alta offline en moviles de gama baja: `en_light/` (49,3 MB) permite integrar TTS en ingles sin consumo de red ni cuotas.
- Transcripcion de voz a texto en griego para notas o subtitulos: `stt/el/` aporta un STT INT4 de 266,8 MB en 14 idiomas con refuerzo de griego.
- Digitalizacion de texto con la camara: `ocr/el/` (7,7 MB) lee letreros, documentos o menus en griego y latin y alimenta la pipeline de traduccion a glosas.
- Deteccion de sonidos del entorno: `radar/mn10/` clasifica eventos AudioSet-527 para avisos de accesibilidad (alarmas, timbres, trafico) a partir de embeddings de 960 dimensiones.
- Personalizacion de voz en el dispositivo: `vc/s3gen/` convierte la voz del usuario en un paso para que las lecturas suenen con su timbre.
- Audiolibros o guias turisticas en griego con varias voces: los packs `el/` incluyen seis caches de voz distintas, utiles para narraciones con cambios de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El TTS `el/` requiere 160,4 MB de transferencia en disco; `en/` 136,4 MB y `en_light/` 49,3 MB. El STT INT4 ocupa 266,8 MB, la conversion de voz 251,5 MB, el traductor de glosas 135,5 MB, el OCR 7,7 MB y el radar de audio 21,3 MB. Cualquier movil moderno con unos pocos cientos de MB libres puede albergar un unico pack, e incluso el conjunto completo cabe en menos de 1 GB.
- Al estar pensados para ejecucion en dispositivo via ONNX Runtime, no requieren GPU dedicada; no se documentan requisitos de VRAM (no disponible).
- Opciones de despliegue: el repositorio esta orientado a ONNX Runtime en movil (Android/iOS). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI. La libreria declarada en Hugging Face es `pocket-tts`.
- Latencia y throughput estimados: no disponible. Las exportaciones de un solo paso y las caches KV precalculadas sugieren inferencia en un paso para TTS, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano del paquete | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo Pocket TTS ONNX | Paquete integrado (TTS + STT + VC + OCR + glosas + audio) | 2,8 GB total; 7,7-266,8 MB por pack | Griego, ingles y 14 idiomas en STT | Mixta por pack | Hugging Face |
| `kyutai/pocket-tts` | TTS base, exportacion no movil | no disponible | Ingles (base) | CC BY 4.0 | Hugging Face |
| `myned-ai/pocket-tts-greek` | TTS para griego | no disponible | Griego (incluido chipriota) | CC BY 4.0 | Hugging Face |
| `CohereLabs/cohere-transcribe-2.0-nano` | STT generico | no disponible | 14 idiomas | Apache-2.0 | Hugging Face |

La diferencia practica de Echo Pocket TTS ONNX frente a los modelos base es el empaquetado ONNX cuantizado y unificado con licencias explicitas por modulo, que permite desplegragar sin servidor. No se dispone de comparativa de rendimiento numerico entre variantes.

## Limitaciones y advertencias

- Licencias heterogeneas por subdirectorio: no se puede aplicar una unica licencia al repo completo; el traductor de glosas esta sujeto a Gemma Terms of Use y su politica de uso prohibido, mientras que TTS exige atribucion CC BY 4.0 y ciertas voces son CC0 1.0.
- El uso de sintesis o clonacion de voz para suplantar a personas sin consentimiento o generar audio enganoso esta prohibido por los terminos de Kyutai y `myned-ai`.
- Riesgo de alucinacion en el traductor de glosas por su base Gemma 3 270M ajustada con LoRA; no se documentan evaluaciones de fidelidad en glosas.
- La cobertura de idiomas en TTS se limita a griego e ingles; el resto de idiomas listados lo son a nivel de proyecto y probablemente para STT, no para sintesis.
- Sin datos publicados de benchmarks, latencia, consumo energetico ni calidad percibida (MOS), lo que impide garantizar el comportamiento en produccion.
- Repositorio con 0 descargas y 0 likes en Hugging Face; no hay evidencia de validacion externa.
- El repo pesa 2,8 GB porque agrega muchos packs; un despliegue debe seleccionar subdirectorios, no clonar todo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stavros-gnp/echo-pocket-tts-onnx
- Licencias de los modelos Echo: https://huggingface.co/stavros-gnp/echo-models/blob/main/README.md
- `myned-ai/pocket-tts-greek`: https://huggingface.co/myned-ai/pocket-tts-greek
- `kyutai/pocket-tts`: https://huggingface.co/kyutai/pocket-tts
- `Petrouil/cohere-transcribe-2.0-nano-greek`: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek
- `CohereLabs/cohere-transcribe-2.0-nano`: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- `cstr/cohere-transcribe-2.0-nano-GGUF`: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- `ResembleAI/chatterbox-turbo`: https://huggingface.co/ResembleAI/chatterbox-turbo
- `ResembleAI/chatterbox-turbo-ONNX`: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX
- `google/gemma-3-270m-it`: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- EfficientAT: https://github.com/fschmid56/EfficientAT
